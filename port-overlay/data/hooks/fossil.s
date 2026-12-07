#include "constants/global.h"
#include "constants/flags.h"
#include "constants/vars.h"
	.include "asm/macros.inc"
	.include "asm/macros/event.inc"
	.set FALSE, 0
	.set TRUE, 1
	.section .rodata
	.align 2

@ グレンの けんきゅうじょ：「ぜんぶ ふっかつ した？」の しらべ
@ （CinnabarIsland_PokemonLab_ExperimentRoom_EventScript_CheckRevivedMtMoonFossil の かわり）
@ もとは おつきみやまの カセキを 1つしか もらえない つもりで、さいしょに もらった ほうしか みていなかった。
@ 151匹揃う版では 2つとも もらえるので、もう1つが のこっていても「ぜんぶ ふっかつ した」に なっていた。
@ もらった カセキが すべて ふっかつ ずみの ときだけ TRUE に する。
EventScript_JpFossilCheckAll::
	setvar VAR_RESULT, FALSE
	goto_if_unset FLAG_GOT_HELIX_FOSSIL, EventScript_JpFossilCheckDome
	goto_if_unset FLAG_REVIVED_HELIX, EventScript_JpFossilCheckEnd
EventScript_JpFossilCheckDome::
	goto_if_unset FLAG_GOT_DOME_FOSSIL, EventScript_JpFossilCheckAllDone
	goto_if_unset FLAG_REVIVED_DOME, EventScript_JpFossilCheckEnd
EventScript_JpFossilCheckAllDone::
	setvar VAR_RESULT, TRUE
EventScript_JpFossilCheckEnd::
	return
