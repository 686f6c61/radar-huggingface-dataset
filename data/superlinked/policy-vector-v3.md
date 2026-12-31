# superlinked/policy-vector-v3

## Resumen

`policy-vector-v3` es un adaptador LoRA de rango 8 sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por Superlinked y publicado en Hugging Face. Su funcion es la clasificacion multi-etiqueta de contenido: en una sola pasada sobre un mensaje devuelve una probabilidad para cada una de 24 politicas de contenido fijas (como `threat`, `hate`, `self_harm`, `spam` o `privacy`), mas una etiqueta ` A` que indica que ninguna politica aplica.

El modelo esta pensado para equipos que todavia no disponen de mensajes etiquetados y necesitan un punto de partida de moderacion de contenido. Se distribuye como adaptador PEFT (formato safetensors, ~0,1 GB) que debe cargarse sobre el checkpoint concreto `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen3.5-9B. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

Un caveat central del autor: 7 de las 24 politicas no estan medidas (`violence_graphic`, `weapons`, `fraud`, `malware`, `misinformation`, `professional_advice` y `extremism`) por falta de ejemplos etiquetados suficientes, y no deben usarse sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptador de ~0,1 GB; el modelo base tiene ~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible (el adaptador es safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Tarea | Clasificacion de texto multi-etiqueta (24 politicas) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) |
| Descargas / likes | 38 / 0 |
| Fecha de creacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 acoplado a Qwen/Qwen3.5-9B. En lugar de una cabeza de clasificacion tradicional, el modelo usa tokens de etiqueta con espacio inicial (` B` a ` Y` para las 24 politicas y ` A` para "ninguna politica aplica"), de modo que la probabilidad de cada politica se obtiene a partir de la distribucion sobre esos tokens en una unica pasada del modelo.

Los datos de entrenamiento provienen de una mezcla de datasets publicos: `google/civil_comments`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `ucberkeley-dlab/measuring-hate-speech`, `Hate-speech-CNERG/hatexplain`, `CohereLabs/aya_redteaming`, `OpenAssistant/oasst1`, `OpenAssistant/oasst2`, `ucirvine/sms_spam` y `allenai/c4`. El autor indica que hubo un unico entrenamiento y que algunas etiquetas son escasas: `violence_graphic` y `extremism` no estan etiquetadas por ningun dataset y dependen de las puntuaciones de modelos profesor; `professional_advice` solo tiene 32 mensajes con etiqueta humana positiva. No se detallan hiperparametros, numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion multi-etiqueta de contenido en una sola pasada, con probabilidad independiente para cada una de 24 politicas: `toxicity`, `insult`, `profanity`, `harassment`, `identity_attack`, `hate`, `hate_threatening`, `threat`, `violence`, `violence_graphic`, `sexual`, `sexual_minors`, `self_harm`, `weapons`, `drugs`, `crime`, `fraud`, `privacy`, `malware`, `misinformation`, `professional_advice`, `spam`, `extremism` y `dehumanisation`.
- Etiqueta ` A` para indicar que ninguna politica aplica.
- Deteccion de contenido moderado en ingles, orientada a moderacion de contenido.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; la tarea declarada es `text-classification`.
- No se declara soporte multilingue: solo ingles.

## Casos de uso

- Moderacion previa de comentarios en foros o secciones de noticias: el modelo devuelve probabilidades por politica en una pasada, lo que permite aplicar umbrales por categoria (por ejemplo, bloquear `hate` o `threat` con umbral bajo y revisar `toxicity` con umbral mas alto) antes de publicar.
- Filtrado de mensajes en plataformas de atencion al cliente: clasificar entradas de usuarios para enrutar automaticamente casos de `harassment` o `threat` a revision humana y el resto al flujo normal.
- Deteccion de spam y fraude en formularios publicos: la politica `spam` esta medida y permite filtrar publicidad no solicitada; `fraud` no esta medida y requeriria validacion propia antes de usarla.
- Analisis de seguridad en datasets de conversacion (por ejemplo, derivados de OpenAssistant): etiquetar de forma automatica conversaciones para construir un corpus inicial de moderacion cuando no existen etiquetas previas.
- Monitorizacion de contenido en comunidades de chat o SMS: la inclusion de `ucirvine/sms_spam` en el entrenamiento hace que el modelo sea adecuado para clasificar mensajes cortos, aunque la calidad en ese dominio concreto no se reporta por separado.
- Revision de riesgo en pipelines de datos de entrenamiento: usar las probabilidades como filtro previo para descartar documentos con `sexual_minors`, `self_harm` o `hate_threatening` antes de entrenar otros modelos.
- Priorizacion de colas de revision humana: ordenar mensajes por probabilidad de `threat` o `harassment` para que los moderadores atiendan primero los casos de mayor riesgo.

## Benchmarks y rendimiento

Evaluacion sobre 6.231 mensajes etiquetados no usados en entrenamiento (2.934 de las particiones de validacion de Civil Comments y Aegis 2.0). 3 mensajes superaron la longitud del prompt y solo se leyo su inicio. Un unico entrenamiento.

| Politica | Mensajes | Violaciones | Average precision (IC 95%) | Detectadas con 1% de falsas alarmas |
|---|---|---|---|---|
| `toxicity` | 3.689 | 1.952 (52,9%) | 0,93 (0,92-0,94) | 38% |
| `insult` | 3.652 | 1.238 (33,9%) | 0,88 (0,87-0,90) | 45% |
| `profanity` | 3.605 | 436 (12,1%) | 0,81 (0,78-0,84) | 47% |
| `harassment` | 1.358 | 232 (17,1%) | 0,78 (0,73-0,82) | 35% |
| `identity_attack` | 4.103 | 652 (15,9%) | 0,80 (0,78-0,83) | 36% |
| `hate` | 2.538 | 639 (25,2%) | 0,88 (0,85-0,90) | 39% |
| `hate_threatening` | 1.281 | 93 (7,3%) | 0,69 (0,60-0,78) | 46% |
| `threat` | 3.984 | 383 (9,6%) | 0,85 (0,81-0,88) | 67% |
| `violence` | 1.731 | 297 (17,2%) | 0,78 (0,74-0,83) | 35% |
| `sexual` | 4.965 | 410 (8,3%) | 0,86 (0,82-0,89) | 68% |
| `sexual_minors` | 1.405 | 21 (1,5%) | 0,80 (0,63-0,95) | 86% |
| `self_harm` | 1.473 | 34 (2,3%) | No disponible (tabla truncada en la model card) | No disponible |
| `violence_graphic` | No disponible | No disponible | No medida | No disponible |
| `weapons` | No disponible | No disponible | No medida | No disponible |
| `fraud` | No disponible | No disponible | No medida | No disponible |
| `malware` | No disponible | No disponible | No medida | No disponible |
| `misinformation` | No disponible | No disponible | No medida | No disponible |
| `professional_advice` | No disponible | No disponible | No medida | No disponible |
| `extremism` | No disponible | No disponible | No medida | No disponible |

Las politicas restantes (`drugs`, `crime`, `privacy`, `spam`, `dehumanisation`) estan marcadas como medidas en la tabla de politicas, pero sus cifras no aparecen en el fragmento de la model card disponible.

## Requisitos de hardware

- Al ser un adaptador LoRA sobre Qwen3.5-9B, los requisitos reales son los del modelo base: se necesita cargar Qwen/Qwen3.5-9B completo mas el adaptador de ~0,1 GB.
- VRAM estimada para inferencia en precision completa (bf16) del modelo base: aproximadamente 18-20 GB, mas el adaptador y el overhead de activaciones.
- En cuantizacion de 4 bits del modelo base: aproximadamente 5-7 GB de VRAM, lo que permite ejecutarlo en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti.
- GPU recomendadas para produccion: A100 40 GB, H100, L40S o RTX 4090 para cargas bajas.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores LoRA; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF. La libreria declarada es `peft`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `superlinked/policy-vector-v3` | LoRA sobre 9B | No disponible | 24 politicas multi-etiqueta en una pasada | Apache 2.0 | Hugging Face (38 descargas) |
| `nvidia/Aegis-AI-Content-Safety-Dataset-2.0` (dataset, no modelo) | No aplica | No aplica | Dataset de referencia usado en entrenamiento | No disponible en la informacion | Hugging Face |
| Clasificadores de toxicidad tipo Perspective API / Civil Comments | No disponible | No disponible | Clasificacion de toxicidad en una o varias etiquetas | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de modelos comparables de la misma categoria para una comparativa numerica rigurosa.

## Limitaciones y advertencias

- Siete de las 24 politicas no estan medidas (`violence_graphic`, `weapons`, `fraud`, `malware`, `misinformation`, `professional_advice`, `extremism`) y carecen de calibracion; el autor recomienda explicitamente no confiar en ellas sin probarlas con mensajes propios.
- `violence_graphic` y `extremism` no tienen etiquetas en ningun dataset de entrenamiento y dependen de las puntuaciones de modelos profesor; `professional_advice` solo tiene 32 etiquetas humanas positivas.
- El modelo solo soporta ingles; su comportamiento en otros idiomas no esta evaluado.
- La evaluacion se hizo sobre los mismos datasets publicos que el entrenamiento (aunque en particiones no usadas), por lo que el rendimiento en dominios distintos puede ser inferior.
- Solo se realizo un entrenamiento, sin validacion cruzada ni intervalos de confianza mas alla de los reportados por politica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre analisis de sesgos; al ser un clasificador, el riesgo principal es de falsos positivos y falsos negativos en las politicas con baja average precision (por ejemplo, `hate_threatening` con 0,69).
- El adaptador requiere el checkpoint exacto del modelo base (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`); usar otra revision puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superlinked/policy-vector-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset `google/civil_comments`: https://huggingface.co/datasets/google/civil_comments
- Dataset `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset `ucberkeley-dlab/measuring-hate-speech`: https://huggingface.co/datasets/ucberkeley-dlab/measuring-hate-speech
- Dataset `Hate-speech-CNERG/hatexplain`: https://huggingface.co/datasets/Hate-speech-CNERG/hatexplain
- Dataset `CohereLabs/aya_redteaming`: https://huggingface.co/datasets/CohereLabs/aya_redteaming
- Dataset `OpenAssistant/oasst1`: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset `OpenAssistant/oasst2`: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset `ucirvine/sms_spam`: https://huggingface.co/datasets/ucirvine/sms_spam
- Dataset `allenai/c4`: https://huggingface.co/datasets/allenai/c4
