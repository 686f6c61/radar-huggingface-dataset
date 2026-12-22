# Xylolabs/ETA0-preview-27B-1204-GGUF

## Resumen

ETA0-preview-27B-1204-GGUF es la version cuantizada en formato GGUF del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B que continua el entrenamiento desde el checkpoint step6000 del ETA0-preview-27B original con 1.575 pasos adicionales sobre datos de entrenamiento de tool calling en XML. La configuracion utiliza la arquitectura `Qwen3_5ForConditionalGeneration`, con una ventana de contexto declarada de 262.144 tokens y capacidad de entrada imagen-texto.

Esta publicacion GGUF es relevante porque ofrece pesos cuantizados con tecnicas OBS/GPTQ e imatrix, acompanados de projectores multimodales (`mmproj-BF16.gguf`, `mmproj-F16.gguf`, `mmproj-Q8_0.gguf`) y una matriz de calibracion `imatrix-ETA0-preview-27B-1204.gguf`. El repositorio incluye una tabla detallada de fidelidad frente a la referencia BF16 (divergencia KL y top-1 en WikiText-2, chat y conjunto held-out) para once niveles de cuantizacion, lo que permite elegir el compromiso entre tamano y precision con datos medidos.

Con 26.895.998.464 parametros (aproximadamente 27B) y un repo de 166,4 GB que agrupa todos los ficheros, el modelo esta pensado para despliegue local con llama.cpp reciente, que soporta la arquitectura hibrida Gated DeltaNet + full-attention de la familia Qwen3.5/Qwen3.8. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida Gated DeltaNet + full-attention (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q2_K, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas projectores mmproj en BF16, F16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas de Gated DeltaNet (una variante de atencion lineal/SSM) con capas de full-attention, segun indica la model card al referirse al soporte de "Qwen3.5/Qwen3.8 hybrid Gated DeltaNet + full-attention" en llama.cpp. La configuracion se registra como `Qwen3_5ForConditionalGeneration` con version de Transformers 5.12.1. El checkpoint es multimodal (pipeline `image-text-to-text`) e incluye projectores de vision separados en los ficheros `mmproj-*.gguf`.

El entrenamiento parte del checkpoint step6000 de ETA0-preview-27B y aplica 1.575 pasos adicionales sobre datos de tool calling en XML, dando como resultado el checkpoint `hf-step-0001575`. El modelo es un derivado fine-tuned de Qwen3.8-27B a traves de ETA0-preview-27B. La model card advierte explicitamente de que las puntuaciones de evaluacion del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion GGUF se realizo con tecnicas OBS/GPTQ e imatrix, con calibracion especifica (`imatrix-ETA0-preview-27B-1204.gguf`) y medicion de fidelidad frente a la referencia BF16.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Entrada multimodal imagen-texto mediante projectores `mmproj` (BF16, F16, Q8_0).
- Tool calling nativo en XML, activado con `--jinja` en llama.cpp; el entrenamiento de continuacion se centro precisamente en datos de tool calling XML.
- Razonamiento multi-paso y uso como agente, segun el pipeline `image-text-to-text` y el soporte de tool calling.
- Ventana de contexto de hasta 262.144 tokens configurados, sujeta a la memoria y al runtime disponibles.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana configurada de 262.144 tokens, manteniendo el historial completo de la interaccion sin truncar.
- Agentes con tool calling en produccion: el entrenamiento adicional de 1.575 pasos sobre datos de tool calling XML y el soporte de `--jinja` en llama.cpp permiten integrar el modelo en pipelines que invocan funciones externas (APIs, consultas a bases de datos) con formato XML nativo.
- Analisis de documentos con imagenes: al aceptar entrada imagen-texto mediante `mmproj`, puede procesar capturas, diagramas o formularios escaneados junto con texto para extraer y resumir informacion.
- Despliegue local en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M (16,30 GB) y Q4_K_S (15,25 GB) caben en GPUs de 24 GB como la RTX 4090, con fidelidad top-1 del 96,11% y 95,40% respectivamente frente a BF16.
- Entornos con memoria muy limitada: las variantes IQ2_XXS (7,34 GB) e IQ1_S (6,23 GB) permiten ejecutar el modelo en equipos con 8-12 GB de VRAM, aceptando una caida de fidelidad (top-1 del 77,32% y 66,55%) documentada en la tabla de precision.
- Asistente de codigo y automatizacion de CI/CD: con tool calling XML y contexto largo puede integrarse en flujos que leen ficheros, ejecutan comandos y encadenan pasos de razonamiento sobre repositorios extensos.
- Servicio de inferencia cuantizada con llama.cpp: el repo incluye todos los niveles de cuantizacion y la imatrix, lo que facilita seleccionar el fichero segun el presupuesto de memoria del servidor sin re-cuantizar.

## Benchmarks y rendimiento

La model card proporciona una tabla de fidelidad de cada cuantizacion frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2, chat y conjunto held-out, mas una comprobacion de respuesta):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 6,23 GB | 0,608048 | 66,55% | 0,882514 | 70,78% | 0,733624 | 66,25% | 6/7 |
| IQ2_XXS | 7,34 GB | 0,261421 | 77,32% | 0,778636 | 77,01% | 0,403874 | 75,25% | 6/7 |
| Q2_K | 9,68 GB | 0,084556 | 86,60% | 0,469434 | 84,91% | 0,164338 | 85,65% | 7/7 |
| IQ3_S | 12,00 GB | 0,041059 | 90,77% | 0,313068 | 88,80% | 0,074534 | 90,19% | 7/7 |
| Q3_K_M | 12,94 GB | 0,024408 | 93,10% | 0,248587 | 91,53% | 0,052269 | 91,85% | 7/7 |
| IQ4_XS | 14,07 GB | 0,016148 | 94,53% | 0,164535 | 93,27% | 0,032049 | 93,57% | 7/7 |
| Q4_K_S | 15,25 GB | 0,011103 | 95,40% | 0,132933 | 93,92% | 0,026052 | 94,71% | 7/7 |
| Q4_K_M | 16,30 GB | 0,007351 | 96,11% | 0,104730 | 94,85% | 0,016047 | 95,45% | 7/7 |
| Q5_K_M | 19,70 GB | 0,002962 | 97,36% | 0,074789 | 96,51% | 0,005244 | 97,35% | 7/7 |
| Q6_K | 21,77 GB | 0,001792 | 98,03% | 0,063705 | 97,17% | 0,002881 | 98,16% | 7/7 |
| Q8_0 | 28,60 GB | 0,000849 | 98,72% | 0,039970 | 97,75% | 0,000873 | 98,73% | 7/7 |

El tool calling XML se marca como correcto en todos los niveles; en las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_XXS, Q2_K, IQ3_S) la model card lo senala como apto para uso con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 6,23 GB (IQ1_S) hasta 28,60 GB (Q8_0) solo para pesos; hay que anadir el coste de la cache KV para el contexto utilizado, que con 262.144 tokens puede ser considerable.
- GPUs recomendadas: A100 o H100 para Q6_K/Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M (16,30 GB) y Q4_K_S (15,25 GB) con margen para cache KV; GPUs de 16 GB para IQ4_XS (14,07 GB) o Q3_K_M (12,94 GB).
- Cabe en GPU consumer: si, desde IQ1_S/IQ2_XXS en GPUs de 8-12 GB hasta Q4_K_M en RTX 4090.
- Opciones de despliegue: llama.cpp reciente (requerido para la arquitectura hibrida Gated DeltaNet + full-attention), con `--jinja` para tool calling XML y `--mmproj mmproj-Q8_0.gguf` (o BF16) para vision. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-GGUF (este) | ~27B | 262.144 | GGUF cuantizado + mmproj | Apache 2.0 | Tool calling XML, multimodal, 11 niveles de cuantizacion con tabla de fidelidad |
| OpenMOSS-Team/ETA0-preview-27B-1204 | ~27B | 262.144 | Safetensors BF16 (18 shards) | Apache 2.0 | Modelo base sin cuantizar; referencia BF16 para las metricas KL |
| OpenMOSS-Team/ETA0-preview-27B | no disponible | no disponible | Safetensors | Apache 2.0 | Checkpoint step6000 original; la model card advierte de no atribuirle las metricas del 1204 |
| Qwen3.8-27B | ~27B | no disponible | no disponible | no disponible | Modelo original del que deriva ETA0-preview-27B |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de entrenamiento continuado: las puntuaciones de evaluacion del step6000 original no deben atribuirse a este modelo sin una evaluacion separada, segun advierte la propia model card.
- El limite de contexto de 262.144 tokens es una configuracion, no una evaluacion de comportamiento; la capacidad real de servicio depende del runtime, la memoria disponible y los ajustes de despliegue.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_XXS, Q2_K, IQ3_S) degradan notablemente la fidelidad (top-1 entre 66,55% y 90,77% en WikiText-2) y estan pensadas para entornos con memoria limitada.
- Requiere una version reciente de llama.cpp con soporte para la arquitectura hibrida Gated DeltaNet + full-attention; versiones antiguas no cargaran el modelo.
- El tool calling XML nativo depende de pasar `--jinja`; sin esa opcion el formato de llamadas a herramientas puede no funcionar correctamente.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue sin evaluacion propia.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; como modelo de ~27B caben esperar los riesgos habituales de generacion, pero no hay datos especificos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un derivado fine-tuned de Qwen3.8-27B; conviene revisar las condiciones heredadas en el repositorio del modelo base.
- El repositorio agrupa todos los ficheros (166,4 GB); descargar solo el GGUF y el mmproj deseados para evitar consumir el espacio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-GGUF
- Modelo base (BF16): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint step6000 original: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
