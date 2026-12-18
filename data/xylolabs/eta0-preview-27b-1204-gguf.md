# Xylolabs/ETA0-preview-27B-1204-GGUF

## Resumen

ETA0-preview-27B-1204-GGUF es la version cuantizada en formato GGUF del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado afinado de Qwen3.8-27B que continua el entrenamiento desde el checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales con datos de entrenamiento para tool calling en XML. El resultado es un modelo de 26.895.998.464 parametros (aproximadamente 27B) con arquitectura hibrida Gated DeltaNet mas atencion completa, capaz de procesar imagen y texto.

La relevancia de esta publicacion reside en que ofrece pesos GGUF listos para inferencia local con llama.cpp, incluyendo proyectores de vision (`mmproj`) en varias precisiones y una matriz de importancia (`imatrix`) para cuantizacion, junto con una tabla detallada de degradacion por cuantizacion medida contra la referencia BF16. Esto permite a desarrolladores desplegar un modelo multimodal de 27B en hardware consumer con cuantizaciones desde 6,23 GB (IQ1_S) hasta 28,60 GB (Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion completa (configuracion `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 26.895.998.464 (aprox. 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q2_K, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en BF16, F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo base en Safetensors BF16, 18 shards) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion completa, segun la configuracion `Qwen3_5ForConditionalGeneration` registrada con Transformers 5.12.1. Esta combinacion busca reducir el coste computacional en secuencias largas manteniendo capacidad de recuperacion de informacion a traves de las capas de atencion completa. El limite de contexto configurado es de 262.144 tokens, aunque el autor advierte que este limite no constituye una evaluacion del comportamiento real en todas las longitudes.

El entrenamiento parte de Qwen3.8-27B, pasa por ETA0-preview-27B (checkpoint step6000) y continua 1.575 pasos adicionales con datos de tool calling en XML, dando lugar al checkpoint `hf-step-0001575`. El modelo es multimodal (pipeline `image-text-to-text`) y requiere proyectores de vision separados en formato GGUF. La cuantizacion de Xylolabs utiliza el metodo OBS/GPTQ con matriz de importancia (`imatrix-ETA0-preview-27B-1204.gguf`) para minimizar la degradacion respecto a BF16. No se dispone de datos sobre numero total de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto).
- Razonamiento multi-paso y soporte de agentes.
- Tool calling nativo en formato XML, activable con `--jinja` en llama.cpp.
- Procesamiento de imagenes mediante proyectores `mmproj-BF16.gguf`, `mmproj-F16.gguf` o `mmproj-Q8_0.gguf`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Compatible con endpoints (`endpoints_compatible` segun tags del Hub).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en conversaciones multi-turno, aprovechando la ventana de 262.144 tokens para mantener historial extenso.
- Automatizacion de agentes con tool calling: el entrenamiento adicional en XML tool-call permite integrar el modelo en pipelines de agentes que invocan APIs externas, con salida estructurada parseable mediante `--jinja`.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados combinando el proyector de vision con el contexto largo para procesar lotes de documentos.
- Asistente de codigo en local: despliegue en estaciones de trabajo con GPU consumer usando Q4_K_M (16,30 GB) para generacion y revision de codigo sin dependencia de la nube.
- Generacion de descripciones y etiquetado de imagenes a escala: uso del modelo con cuantizacion Q8_0 (28,60 GB) para tareas de vision por computador donde la fidelidad respecto a BF16 es critica (98,73% de top-1 en held-out).
- Despliegue en entornos con memoria limitada: variantes IQ2_XXS (7,34 GB) o Q2_K (9,68 GB) permiten ejecutar el modelo en GPUs de 8-12 GB para prototipado y pruebas, aceptando la degradacion documentada en la tabla de precision.
- Investigacion en cuantizacion: la publicacion incluye datos detallados de KL divergence y top-1 por cuantizacion, util para estudios comparativos de metodos de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona metricas de fidelidad de cuantizacion respecto a BF16:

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

Las cuantizaciones por debajo de 4,5 bits por peso se marcan como uso para memoria limitada, con tool-call XML operativo pero con mayor degradacion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6,23 GB (IQ1_S) y 28,60 GB (Q8_0) solo para pesos; anadir margen para KV cache (contexto de 262.144 tokens puede requerir decenas de GB adicionales segun batch y longitud efectiva) y proyectores de vision.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo y Q8_0; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU consumer: si, en GPUs de 16-24 GB con cuantizaciones Q3_K_M a Q5_K_M; en GPUs de 8-12 GB con IQ2_XXS a IQ3_S.
- Opciones de despliegue: llama.cpp (recomendado, con soporte Qwen3.5/Qwen3.8 hybrid Gated DeltaNet + full-attention), con `--jinja` para tool calling y `--mmproj` para vision. No se mencionan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-GGUF | 26,9B | 262.144 | Apache-2.0 | GGUF | Multimodal, tool calling XML, cuantizaciones detalladas |
| OpenMOSS-Team/ETA0-preview-27B-1204 | 26,9B | 262.144 | Apache-2.0 | Safetensors BF16 | Modelo base sin cuantizar, 18 shards |
| OpenMOSS-Team/ETA0-preview-27B | no disponible | no disponible | Apache-2.0 | Safetensors | Checkpoint step6000 previo, sin entrenamiento XML tool-call |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Modelo origen del que deriva ETA0 |

## Limitaciones y advertencias

- Evaluacion: el autor advierte explicitamente que las puntuaciones del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada.
- Contexto: el limite configurado de 262.144 tokens no implica comportamiento verificado en todas las longitudes; la capacidad real depende del runtime y la memoria.
- Cuantizacion: las variantes por debajo de 4,5 bits por peso presentan degradacion notable (IQ1_S con 66,25% top-1 en held-out frente a 98,73% en Q8_0) y se recomiendan solo para entornos con memoria limitada.
- Tool calling: requiere `--jinja` en llama.cpp para el formato XML nativo; sin el flag el comportamiento puede degradarse.
- Vision: requiere cargar el proyector `mmproj` correspondiente; sin el, el modelo no procesa imagenes.
- Idiomas: no se especifican idiomas soportados en la informacion disponible.
- Licencia: Apache-2.0 heredada del modelo base, permite uso comercial con atribucion.
- Alucinacion y sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: archivo `BENCHMARKS.md` dentro del repositorio GGUF
