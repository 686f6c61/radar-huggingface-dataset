# rariruluis/Qwen4-35B-A3B-NVFP4-Abliterated-JP

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated-JP es un checkpoint derivado del modelo Qwen4-35B-A3B de Alibaba Cloud, en su variante MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo distribuye el usuario rariruluis y combina dos linajes: la cuantizacion NVFP4 en formato abliterated de satellitedown (sobre la cuantizacion original de Integral Inference) y un adaptador LoRA de correccion multilingue de LPFchan, fusionado unicamente en la capa `lm_head`.

El objetivo declarado es reducir la mezcla de caracteres no japoneses (especialmente latin y kanji fuera de JIS X 0213:2004) en respuestas en japones. No se trata de un modelo reentrenado en japones, sino de un ajuste de la capa de salida sobre un modelo ya cuantizado a 4 bits en punto flotante (NVFP4), pensado para servir con SGLang sobre hardware Blackwell. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

Es relevante por dos motivos: demuestra un flujo de trabajo de merge de LoRA sobre pesos NVFP4 sin re-cuantizar los expertos, y publica una evaluacion reproducible y honesta sobre la tasa de contaminacion de escritura en japones, con comparacion frente al FP8 oficial de Qwen y frente a otra version japonesa. El modelo tiene un uso muy nicho (generacion en japones sobre GPU Blackwell) y un volumen de descargas bajo (130).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 39.858.509.680 (segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), BF16 en `lm_head` tras el merge; repo etiquetado como 8-bit / modelopt |
| Idiomas soportados | Japones (declarado); el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards), libreria sglang |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen4, con unos 39.860 millones de parametros totales y alrededor de 3.000 millones activos por token. La cadena de derivacion es la siguiente: Qwen4-35B-A3B original de Qwen/Alibaba Cloud, cuantizado a NVFP4 por Integral Inference, convertido a variante abliterated (v2) por satellitedown, y finalmente fusionado con un LoRA de correccion multilingue (Global v2.0, PEFT) de LPFchan.

La innovacion tecnica concreta de este checkpoint es el procedimiento de merge: se anade `B @ A` en FP32 unicamente a `lm_head.weight` y se devuelve a BF16, con rango y alpha de 29 y factor 1. No se re-cuantizan los expertos NVFP4. Solo cambia el fichero `model-00003-of-00003.safetensors` (SHA-256 `f7c8206cf57da8832f017d1a259254e698059aa22a27eccc5e16aabfabdd7019`); el resto de pesos, indices, tokenizer y procesador de imagen son identicos a la revision base. No hay informacion sobre el volumen de tokens de entrenamiento del modelo original ni sobre el proceso de RLHF/DPO, mas alla de lo que publique Qwen para el modelo base.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno, heredado del modelo base Qwen4.
- Capacidades multimodales de entrada (pipeline image-text-to-text): procesa imagenes junto con texto.
- Respuestas en japones con menor tasa de insercion de caracteres latinos o kanji fuera de JIS X 0213:2004 respecto al checkpoint abliterated sin merge.
- Soporte de decodificacion especulativa mediante un drafter DFlash2 distribuido aparte por Integral Inference (no incluido en el repo).
- Compatibilidad con SGLang para servir el formato NVFP4.
- No hay confirmacion en la informacion disponible sobre tool calling, function calling, agentes o modo thinking especificos de este checkpoint; deben asumirse los del modelo base Qwen4-35B-A3B.

## Casos de uso

- Generacion de contenido en japones en produccion: el merge reduce la contaminacion de escritura (de 35 a 21 respuestas con mezcla en la evaluacion del autor), lo que lo hace util para articulos, resumenes o respuestas de soporte dirigidas a usuarios japoneses.
- Atencion al cliente en japones: conversaciones multi-turno con entrada de imagenes (capturas, fotos de producto) gracias al pipeline image-text-to-text.
- Despliegue en infraestructura Blackwell: al estar en NVFP4, encaja en servidores con RTX PRO 6000 Blackwell o GPUs de la misma generacion donde el FP8 o BF16 no caben con holgura.
- Servicio de inferencia con SGLang y decodificacion especulativa: usando el drafter DFlash2 se puede aumentar el throughput en cargas de generacion larga.
- Traduccion y localizacion asistida hacia japones: util como borrador con supervision humana, dado que la evaluacion mide mezcla de escritura pero no calidad ni naturalidad.
- Experimentacion con tecnicas de merge LoRA sobre pesos cuantizados: el repo documenta el procedimiento (solo `lm_head`, FP32, sin re-cuantizar expertos) y es replicable.
- Procesamiento de documentos con imagen y texto en japones (facturas, formularios, capturas) en pipelines internos.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de contaminacion de escritura en japones sobre 52 preguntas fijas, con decodificacion greedy, mismo GPU (Blackwell) y SGLang, medida el 2026-12-10. No son benchmarks estandar (MMLU, HumanEval, GSM8K); no se han publicado resultados de benchmarks convencionales en la informacion disponible.

| Metrica (51 preguntas comunes) | Merge previo (satellitedown v2) | Qwen oficial FP8 | JP publicado |
|---|---:|---:|---:|
| Respuestas completas | 51 / 52 | 52 / 52 | 52 / 52 |
| Tasa de mezcla de caracteres | 5,07% (1.467 / 28.943) | 2,21% (509 / 23.063) | 3,09% (791 / 25.628) |
| Respuestas con mezcla | 68,63% (35 / 51) | 62,75% (32 / 51) | 41,18% (21 / 51) |
| Caracteres latinos | 1.450 en 33 respuestas | 493 en 28 respuestas | 772 en 21 respuestas |
| Kanji fuera de JIS | 17 en 9 respuestas | 16 en 7 respuestas | 19 en 1 respuesta |

Comparacion adicional frente a la version japonesa FP8 de sakamakismile (licencia no comercial), sobre las 52 preguntas:

| Ejecucion | Completas | Tasa de mezcla | Respuestas con mezcla | Kanji fuera de JIS |
|---|---:|---:|---:|---:|
| JP publicado (Blackwell) | 52 / 52 | 3,05% (799 / 26.207) | 42,31% (22 / 52) | 19 en 1 respuesta |
| JP fix FP8 (Blackwell) | 52 / 52 | 0,29% (45 / 15.732) | 11,54% (6 / 52) | 0 |
| JP fix FP8 (CMP 170HX) | 52 / 52 | 0,50% (85 / 16.898) | 11,54% (6 / 52) | 0 |

El autor advierte que la metrica cuenta caracteres latinos naturales (`JR`, `cm`) y no detecta chino escrito solo con kanji compartidos; no mide calidad de traduccion ni naturalidad.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,1 GB en safetensors; en NVFP4 la inferencia requiere del orden de 40-50 GB de VRAM contando pesos y overhead de contexto/KV cache (estimacion, no publicada por el autor).
- GPU recomendadas: RTX PRO 6000 Blackwell (entorno de referencia del autor); cualquier GPU Blackwell con soporte NVFP4 y suficiente memoria.
- No cabe en GPUs de consumo convencionales de 24 GB (RTX 4090); requiere clase profesional o数据中心 con 48 GB o mas.
- Despliegue: SGLang con `--model-path ./qwen4-jp --trust-remote-code`. No se documenta soporte para llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Decodificacion especulativa: descargar el drafter DFlash2 de Integral Inference por separado (Apache 2.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Mezcla de escritura JA | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (JP) | ~39,9 B totales, ~3 B activos | no disponible | NVFP4 | 3,05% (22/52 respuestas) | Apache 2.0 |
| Qwen4-35B-A3B-FP8 (oficial) | ~35 B, ~3 B activos | no disponible | FP8 | 2,26% (33/52 respuestas) | Apache 2.0 |
| Qwen4-35B-A3B-Uncensored-ja-fixed-FP8 (sakamakismile) | ~35 B, ~3 B activos | no disponible | FP8 | 0,29% (6/52 respuestas) | No comercial |
| satellitedown Qwen4-35B-A3B-NVFP4-Abliterated v2 | ~39,9 B totales | no disponible | NVFP4 | 5,07% (35/51 respuestas) | Apache 2.0 |

En tasa de caracteres mezclados el FP8 oficial es mejor; en numero de respuestas afectadas el mejor es el fix FP8 no comercial. Este checkpoint queda en posicion intermedia, con la ventaja de ser Apache 2.0 y NVFP4.

## Limitaciones y advertencias

- No es un modelo reentrenado en japones: el merge solo corrige la capa de salida y no garantiza ausencia de mezcla de escrituras.
- En la evaluacion del autor, una respuesta (pregunta 32) paso parcialmente a chino, concentrando 19 kanji fuera de JIS en un solo caso.
- La variante abliterated elimina mecanismos de rechazo del modelo original; puede generar contenido que el modelo base filtraria. Riesgo relevante en produccion.
- La metrica de evaluacion no mide calidad, naturalidad ni correccion de traduccion; solo cuenta caracteres fuera de lugar.
- El modelo base tiene sesgos propios de Qwen4 no documentados en esta ficha; no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los adaptadores deben respetar sus propias condiciones; el autor lo declara compatible.
- Requiere hardware Blackwell y SGLang; no hay evidencia de funcionamiento en otros motores.
- Volumen de adopcion muy bajo (130 descargas, 1 like): poca validacion externa.
- No hay datos publicados de rendimiento estandar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rariruluis/Qwen4-35B-A3B-NVFP4-Abliterated-JP
- Modelo base abliterated: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Cuantizacion NVFP4 original: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4/tree/763c554c71cddfb177471a2437292ce180ea009a/dflash2
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version japonesa FP8 de referencia: https://huggingface.co/sakamakismile/Qwen4-35B-A3B-Uncensored-ja-fixed-FP8
- Reproduccion de la evaluacion: https://huggingface.co/rariruluis/Qwen4-35B-A3B-NVFP4-Abliterated-JP/tree/main/benchmarks/ja-script-mixing-2026-12-10
