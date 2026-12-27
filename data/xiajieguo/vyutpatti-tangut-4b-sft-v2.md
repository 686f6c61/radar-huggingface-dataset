# XiajieGuo/vyutpatti-tangut-4b-sft-v2

## Resumen

Vyutpatti-Tangut-4B v2 (checkpoint `vyutpatti-tangut-4b-sft-v2`) es un modelo de lenguaje de 4.441.898.496 parametros especializado en tangut (xixia), una lengua sino-tibetana extinta con escritura logografica propia, desarrollado por XiajieGuo. Se construye como un ajuste fino supervisado (SFT) de un modelo base Qwen3 y amplia el vocabulario con 6.176 tokens atomicos de Unicode tangut, lo que permite generar y analizar directamente caracteres tangut sin transliteraciones intermedias.

El modelo resuelve tareas de filologia historica: alineacion de texto, glosado interlineal segun convenciones de Leipzig, morfologia verbal, fonologia basada en el *Wenhai*, lexico budista y traduccion entre tangut y chino, ingles, tibetano y sanscrito. Su relevancia actual radica en que palia la escasez de herramientas computacionales para una lengua con corpus muy limitado, y lo hace con datos estrictamente abiertos (textos de dominio publico, `UD_Tangut-MiCA` y `FlagRain/Tangut-dictionary` bajo CC BY-SA 4.0).

El checkpoint corresponde a la etapa 1 de entrenamiento sobre 19.356 ejemplos multitarea, con `sft_train_loss=0.3066` y `sft_eval_loss=0.3076`, y licencia Apache-2.0. Existe una etapa 2 con GRPO/RLVR publicada por el mismo autor como modelo complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (modelo base Qwen/Qwen3-4B); decodificador denso, sin detalles adicionales en la informacion disponible |
| Parametros totales | 4.441.898.496 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en precision completa; el repo ocupa 8,9 GB) |
| Idiomas soportados | txg (tangut), zh (chino), en (ingles), bo (tibetano), sa (sanscrito) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y aplica un ajuste fino supervisado sobre un vocabulario extendido con 6.176 tokens atomicos de Unicode tangut, sumados a un vocabulario base de Qwen3 de unos 151.000 tokens, lo que explica el total de 4.441.898.496 parametros. El checkpoint v2 se entrena desde la version previa `vyutpatti-tangut-4b-sft` ('pre-drift') con 19.356 ejemplos multitarea 'Open-Safe', que cubren alineacion V4, morfologia verbal, fonologia *Wenhai*, lexico budista y traduccion. No se informa del numero de tokens de entrenamiento, de la composicion exacta del dataset ni de si se emplearon tecnicas de RLHF o DPO en esta etapa.

La innovacion principal es la tokenizacion nativa de caracteres tangut, que permite tareas de alineacion exacta 1:1 sobre el texto original y glosado Leipzig sin perder grafias. El autor documenta metricas de higiene de salida: 0,0 % de texto plantilla, 0,0 % de prosa arcaica, 0,0 % de etiquetas V3 heredadas y 100 % de conservacion de caracteres en la evaluacion RLVR V4. La etapa posterior (`vyutpatti-tangut-4b-rlvr-v2`) aplica GRPO/RLVR para mejorar el rendimiento global.

## Capacidades

- Generacion de texto en tangut nativo, chino, ingles, tibetano y sanscrito.
- Alineacion exacta 1:1 de segmentos tangut con su traduccion o glosa (96,67 % en el conjunto held-out V4 *Leilin*).
- Glosado interlineal segun convenciones de Leipzig.
- Analisis de morfologia verbal tangut (57,11 % en `verb_morphology`, +15,19 puntos frente a v1.4).
- Fonologia historica basada en el *Wenhai* (80,67 %, +8,67 puntos frente a v1.4).
- Consulta y generacion de lexico budista (52,15 %, +3,75 puntos frente a v1.4).
- Traduccion entre tangut y las lenguas restantes (55,40 %).
- Tareas de analisis gramatical (`ud_parse`) y restauracion de texto con huecos (`cloze_restore`), documentadas para la version RLVR.
- Conversacion multiturno segun la etiqueta `conversational` del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Edicion critica de manuscritos tangut: el modelo alinea cada caracter con su glosa en formato Leipzig, lo que acelera la transcripcion de fragmentos danados y reduce el trabajo manual de cotejo.
- Estudio del lexico budista: permite consultar equivalencias entre terminos tangut y sus correspondientes en chino, tibetano y sanscrito, util para investigadores de budismo tanguy.
- Analisis de morfologia verbal: sirve como asistente para identificar prefijos y sufijos verbales en corpus tangut, tarea donde la version v2 rinde un 57,11 % frente a versiones anteriores.
- Reconstruccion fonologica: dado un caracter tangut, el modelo consulta el sistema del *Wenhai* y devuelve la lectura reconstruida con un 80,67 % de acierto, util como primera pasada antes de la revision filologica.
- Traduccion asistida: traduccion de pasajes tangut al chino, ingles, tibetano o sanscrito con un 55,40 % de calidad medida en el benchmark interno, adecuada para borradores que despues revisa un especialista.
- Restauracion de texto con huecos: util para completar lagunas en inscripciones o manuscritos fragmentados, tarea evaluada como `cloze_restore`.
- Docencia universitaria: generacion de ejercicios de glosado y analisis morfologico para asignaturas de linguistica historica sino-tibetana.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion interna del autor (benchmark `Tangut-Bench` y evaluacion RLVR V4). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica (held-out) | vyutpatti-tangut-4b-sft-v2 | vyutpatti-tangut-4b-rlvr-v2 | Observaciones |
|---|---|---|---|
| Alineacion V4 *Leilin* exacta 1:1 | 96,67 % | No disponible | Maximo documentado del autor |
| Score medio V4 RLVR | 92,21 % | No disponible | 0,0 % de texto plantilla, 0,0 % de prosa arcaica, 0,0 % de etiquetas V3, 100 % conservacion de caracteres |
| `phonology_wenhai` | 80,67 % | No disponible | +8,67 puntos frente a v1.4 |
| `verb_morphology` | 57,11 % | 58,53 % | +15,19 puntos frente a v1.4 en SFT |
| `translation` | 55,40 % | No disponible | |
| `buddhist_lexicon` | 52,15 % | 52,65 % | +3,75 puntos frente a v1.4 en SFT |
| `Tangut-Bench` global | No disponible | 43,73 % | Mejor resultado global en la version RLVR |
| `ud_parse` / `cloze_restore` | No disponible | No disponible | Documentado que mejoran en la version RLVR |

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) se situa en torno a 9-10 GB de pesos mas cache KV; en cuantizacion de 8 bits, aproximadamente 5-6 GB; en cuantizacion de 4 bits, aproximadamente 3-3,5 GB. No se publican valores oficiales.
- GPU recomendadas: para precision completa, A100 40 GB, H100 80 GB o dos RTX 4090 de 24 GB; en cuantizacion de 4 bits cabe en una RTX 4090, una RTX 3090 o incluso una RTX 4060 Ti de 16 GB con margen.
- Cabe en GPU de consumo: si, con cuantizaciones de 4 y 8 bits; en fp16 requiere al menos 12 GB de VRAM.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (etiqueta `text-generation-inference`) y endpoints compatibles; llama.cpp y Ollama no estan documentados por el autor, pero el formato safetensors permite conversion posterior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se identifican en la informacion disponible modelos publicos comparables de tamano similar especializados en tangut. La unica alternativa documentada por el autor es su propio modelo en etapa 2.

| Modelo | Parametros | Contexto | Tangut-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vyutpatti-tangut-4b-sft-v2 | 4,44 B | No disponible | No disponible (V4 RLVR 92,21 %) | Apache-2.0 | Hugging Face |
| vyutpatti-tangut-4b-rlvr-v2 | No disponible | No disponible | 43,73 % | No disponible | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | 4 B | No disponible | No aplica (sin tok. tangut) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No se documentan sesgos especificos; al tratarse de un modelo entrenado sobre corpus historico y textos budistas, puede reflejar el sesgo de las fuentes de origen.
- Riesgo de alucinacion: no se publican tasas de alucinacion. En credibilidad de caracteres tangut el autor si documenta 100 % de conservacion de caracteres, pero la precision en tareas de traduccion ronda el 55 %, por lo que las salidas deben revisarse.
- Limitaciones de contexto: la longitud de contexto no se especifica, lo que impide garantizar el procesamiento de textos largos completos.
- Limitaciones de idioma: las tareas estan orientadas a tangut y lenguas del entorno; en idiomas sin entrenamiento puede degradarse la calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, aunque el entrenamiento parte de `UD_Tangut-MiCA` y `FlagRain/Tangut-dictionary` bajo CC BY-SA 4.0, por lo que las condiciones de atribucion de esas fuentes deberian respetarse al redistribuir.
- Caveat de produccion: no tiene validez como fuente documental sin revision humana; el modelo complementario RLVR v2 supera a este checkpoint en el global de `Tangut-Bench`, por lo que conviene seleccionarlo segun la tarea.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v2
- Checkpoint base (etapa 1 previa): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft
- Modelo complementario RLVR: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-rlvr-v2
- Modelo Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de codigo e informes de evaluacion: https://github.com/LeonieGUO/vyutpatti-tangut
- Dataset UD_Tangut-MiCA: no disponible enlace directo en la informacion
- Dataset FlagRain/Tangut-dictionary: no disponible enlace directo en la informacion
