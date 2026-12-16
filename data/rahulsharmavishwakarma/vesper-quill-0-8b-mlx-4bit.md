# rahulsharmavishwakarma/vesper-quill-0.8b-MLX-4bit

## Resumen

Vesper Quill 0.8B MLX 4-bit es una version cuantizada a 4 bits en formato MLX del modelo Vesper Quill 0.8B, desarrollado por rahulsharmavishwakarma. Se trata de un modelo especializado en post-procesamiento de texto dictado (ASR post-processing): anade puntuacion y mayusculas (truecasing) a transcripciones sin alterar el contenido, en 21 idiomas mas Hinglish y Tanglish. Esta construido sobre Qwen3.5-0.8B y distribuido bajo licencia Apache-2.0.

El modelo esta pensado para ejecutarse en Apple silicon mediante la libreria MLX, con un peso de repositorio de aproximadamente 0.5 GB. La cuantizacion afin de 4 bits (group size 64) reduce el tamano a 472 MB, con una perdida de calidad medida de unos 0.7 puntos de F1 respecto al modelo original en bf16. Es relevante para desarrolladores que integran dictado por voz en aplicaciones y necesitan limpiar transcripciones en local, sin enviar audio ni texto a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-0.8B) |
| Parametros totales | no disponible (el nombre indica 0.8B, dato no verificado) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (affine, group size 64); existe build de 8 bits del mismo autor |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, pa, or, ur, de, es, fr, it, ja, nl, pl, pt, ru; ademas Hinglish y Tanglish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; el tag `qwen3_5` y la referencia al modelo base Qwen3.5-0.8B indican que deriva de esa familia. La cuantizacion es afin de 4 bits con group size 64, generada con mlx-lm 0.32.2. La plantilla de chat mantiene siempre el modo de razonamiento desactivado (etiquetas think).

El entrenamiento se realizo sobre el dataset Vesper Quill data, publicado por el mismo autor. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La tarea objetivo es la puntuacion y el truecasing de texto dictado sin anadir contenido, evaluada con un subconjunto fijo de 3.138 prompts de un conjunto de test reservado.

## Capacidades

- Puntuacion automatica de transcripciones de ASR (insercion de comas, puntos, signos de interrogacion, etc.).
- Truecasing: restauracion de mayusculas en nombres propios, inicios de frase y acronimos.
- Post-procesamiento de dictado sin anadir contenido: el modelo esta disenado para no inventar texto.
- Generacion de texto conversacional (pipeline text-generation).
- Cobertura multilingue en 21 idiomas, con enfasis en lenguas indicas (hindi, bengali, tamil, telugu, kannada, malayalam, marati, gujarati, punyabi, oriya, urdu) y europeas (ingles, aleman, espanol, frances, italiano, neerlandes, polaco, portugues, ruso, japones).
- Soporte de Hinglish y Tanglish (mezclas de ingles con hindi y tamil).
- No consta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Dictado por voz en aplicaciones de notas: el modelo recibe la transcripcion cruda de un motor ASR y devuelve el texto con puntuacion y mayusculas, ejecutandose en local en un Mac con Apple silicon gracias al formato MLX 4-bit.
- Subtitulado y transcripcion de reuniones: se usa como etapa posterior al ASR para segmentar frases y corregir capitalizacion antes de almacenar o mostrar las actas, sin enviar datos a la nube.
- Asistentes de voz en dispositivos: al ocupar 472 MB y soportar inferencia con mlx-lm, puede integrarse en apps de escritorio o moviles Apple para limpiar comandos dictados antes de pasarlos a un modulo de intenciones.
- Procesamiento de dictado multilingue en India: la cobertura de 11 lenguas indicas mas Hinglish y Tanglish permite limpiar transcripciones de usuarios que alternan idiomas en una misma frase.
- Accesibilidad: conversion de voz a texto legible para personas con movilidad reducida, con puntuacion correcta que mejora la comprension de textos largos.
- Preprocesado en pipelines de datos: normalizacion de transcripciones de audio almacenadas (podcasts, entrevistas) antes de indexarlas o alimentar modelos de resumen, manteniendo el contenido intacto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un subconjunto fijo de 3.138 prompts del test reservado, medidos en un Apple M5 Pro:

| Metrica | Vesper Quill 0.8B MLX 4-bit | Vesper Quill 0.8B (bf16) |
|---|---:|---:|
| Punct F1 | 78.2 | 78.9 |
| Fail % (fallos de comprobacion de significado) | 1.21 | 0.80 |
| Tamano | 472 MB | no disponible |

La cuantizacion a 4 bits pierde aproximadamente 0.7 puntos de F1 y aumenta ligeramente los fallos de comprobacion de significado; el autor recomienda usar la version de 8 bits cuando el espacio lo permita. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio: 472 MB de pesos en 4 bits; el repositorio completo ocupa 0.5 GB.
- Hardware objetivo: Apple silicon (la libreria MLX solo funciona en chips Apple M1/M2/M3/M4/M5 y posteriores). Los resultados publicados se midieron en un Apple M5 Pro.
- Cabe en cualquier Mac con Apple silicon, incluidos modelos con 8 GB de memoria unificada.
- No es compatible con GPU NVIDIA ni AMD mediante MLX; para esas plataformas habria que usar otra build del modelo base.
- Despliegue: mlx-lm (version 0.32.2 en la evaluacion). Ejemplo de la card: `mlx_lm.generate --model rahulsharmavishwakarma/vesper-quill-0.8b-MLX-4bit --temp 0 --system-prompt "$MINIMAL_PROMPT" --prompt "..."`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punct F1 | Licencia | Formato |
|---|---|---|---|---|---|
| Vesper Quill 0.8B MLX 4-bit | no disponible (nombre: 0.8B) | no disponible | 78.2 | Apache-2.0 | MLX safetensors 4-bit |
| Vesper Quill 0.8B (bf16) | no disponible (nombre: 0.8B) | no disponible | 78.9 | Apache-2.0 | safetensors bf16 |
| Vesper Quill 0.8B MLX 8-bit | no disponible (nombre: 0.8B) | no disponible | no disponible | Apache-2.0 | MLX safetensors 8-bit |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: 0.7 puntos de F1 y mayor tasa de fallos de comprobacion de significado (1.21 % frente a 0.80 % en bf16). El autor recomienda la build de 8 bits si hay memoria suficiente.
- Exclusivo de Apple silicon: al usar MLX, no puede desplegarse en GPU NVIDIA/AMD ni en CPUs x86 sin conversion previa.
- Riesgo de alucinacion: aunque el modelo esta disenado para no anadir contenido, la tasa de fallos de comprobacion de significado no es cero (1.21 %).
- Longitud de contexto no documentada, lo que dificulta planificar entradas de dictado muy largas.
- Cobertura de benchmarks limitada a la tarea de puntuacion/truecasing; no hay evaluaciones publicadas de capacidades generales de generacion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones heredadas del modelo base Qwen3.5-0.8B (tambien Apache-2.0).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b-MLX-4bit
- Modelo base: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/rahulsharmavishwakarma/vesper-quill-data
- Codigo y resultados completos: https://github.com/rahulsharmavishwakarma/quill
- Prompts de sistema y ejemplos: https://huggingface.co/rahulsharmavishwakarma/vesper-quill-0.8b#use
