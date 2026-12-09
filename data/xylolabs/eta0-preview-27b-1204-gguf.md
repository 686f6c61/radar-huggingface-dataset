# Xylolabs/ETA0-preview-27B-1204-GGUF

## Resumen

ETA0-preview-27B-1204-GGUF es la version cuantizada en formato GGUF del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B que continua el entrenamiento del checkpoint step6000 de ETA0-preview-27B durante 1.575 pasos adicionales sobre datos de entrenamiento de tool calling en XML. El resultado es un modelo de 26.896 millones de parametros con arquitectura hibrida (Gated DeltaNet + atencion completa) y capacidad de entrada imagen-texto.

La relevancia de esta publicacion es doble: por un lado, ofrece el modelo en una escalera completa de cuantizaciones GGUF (desde IQ1_S de 6,23 GB hasta Q8_0 de 28,60 GB) con metricas de divergencia KL y acuerdo top-1 medidas contra una referencia BF16 en GPU; por otro, incluye los proyectores multimodales en tres precisiones (BF16, F16, Q8_0) y una imatrix de 512x4096, lo que permite ejecutar vision en llama.cpp con control explicito del compromiso precision/memoria.

El modelo declara una ventana de contexto de 262.144 tokens y licencia Apache 2.0 heredada del modelo original. Su interes practico esta en desplegar un modelo de ~27B con vision y tool calling en hardware de consumo o en servidores con VRAM limitada, eligiendo la cuantizacion segun la tolerancia a la perdida de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet + atencion completa (clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q2_K, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina capas Gated DeltaNet con capas de atencion completa, segun la clase de configuracion Qwen3_5ForConditionalGeneration registrada con Transformers 5.12.1. La componente multimodal se implementa mediante proyectores de vision separados que se distribuyen como archivos GGUF independientes (mmproj-BF16, mmproj-F16 y mmproj-Q8_0). El checkpoint exportado consta de 18 shards de pesos en safetensors junto con configuracion, tokenizer, processor y plantilla de chat.

El entrenamiento parte de Qwen3.8-27B, pasa por ETA0-preview-27B (checkpoint step6000) y anade 1.575 pasos adicionales sobre datos de tool calling en XML; el checkpoint publicado es hf-step-0001575 de esa continuacion. La model card advierte explicitamente que las evaluaciones del step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada. La cuantizacion GGUF aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque y seleccion de tres brazos de texto, e incluye una imatrix CLEAN de 512x4096.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens configurados).
- Entrada imagen-texto: procesa imagenes mediante los proyectores mmproj en BF16, F16 o Q8_0.
- Tool calling nativo en XML, activable con `--jinja` en llama.cpp; verificado en la tabla de precision con "XML tool-call OK" en todas las cuantizaciones y "answer check" 7/7 desde Q2_K.
- Razonamiento multi-paso y uso como agente, derivado del entrenamiento adicional sobre datos de tool calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, audio) en la informacion disponible.

## Casos de uso

- Asistente conversacional con vision en hardware de consumo: con la cuantizacion Q4_K_M (16,30 GB) y `mmproj-Q8_0.gguf` se puede desplegar un modelo imagen-texto en una GPU de 24 GB, gestionando conversaciones multi-turno con contexto amplio.
- Automatizacion de agentes con tool calling: el soporte XML nativo con `--jinja` permite integrar el modelo en orquestadores que exponen funciones (APIs, bases de datos, shell) y encadenar llamadas multi-paso.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, formularios o diagramas combinando el proyector de vision con la ventana de contexto de 262.144 tokens para adjuntar multiples imagenes y texto en una sola peticion.
- Despliegue en entornos con VRAM muy limitada: las variantes IQ1_S (6,23 GB) e IQ2_XXS (7,34 GB) permiten ejecutar el modelo en GPUs de 8 GB, aceptando una perdida de fidelidad medida (KL de 0,608 y 0,261 respectivamente) a cambio de mantener el tool calling XML operativo.
- Servicio de inferencia local con llama.cpp: la escalera completa de cuantizaciones permite ajustar el binomio latencia/calidad por instancia sin cambiar de modelo ni de runtime.
- Evaluacion y prototipado de pipelines multimodales: la imatrix y las metricas KL/top-1 publicadas permiten comparar el efecto de la cuantizacion en un pipeline concreto antes de fijar la variante de produccion.
- Fine-tuning o investigacion sobre modelos hibridos: el checkpoint base en safetensors (18 shards) sirve como punto de partida para experimentos con arquitecturas Gated DeltaNet.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16 en GPU (control de auto-KL 0,000000), no benchmarks de tareas estandar:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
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

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~6,5 GB con IQ1_S hasta ~29 GB con Q8_0, mas el proyector de vision (BF16, F16 o Q8_0) y el espacio de contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q4_K_S con vision; A100 40/80 GB o H100 para Q6_K y Q8_0; GPUs de 8 GB para IQ1_S e IQ2_XXS.
- Cabe en GPU de consumo: si, desde IQ1_S en 8 GB hasta Q4_K_M en 24 GB; Q5_K_M y superiores requieren 24 GB o mas segun el contexto configurado.
- Opciones de despliegue: llama.cpp reciente con soporte de Qwen3.5/Qwen3.8 hibrido Gated DeltaNet + atencion completa; pasar `--jinja` para tool calling XML y `--mmproj mmproj-BF16.gguf` o `mmproj-Q8_0.gguf` para vision. No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato disponible |
|---|---:|---:|---|---|---|
| ETA0-preview-27B-1204-GGUF | ~26,9B | 262.144 | Si (mmproj) | Apache 2.0 | GGUF (11 cuantizaciones) |
| OpenMOSS-Team/ETA0-preview-27B-1204 | ~26,9B | 262.144 | Si | Apache 2.0 | Safetensors BF16 |
| OpenMOSS-Team/ETA0-preview-27B | no disponible | no disponible | no disponible | Apache 2.0 | Safetensors |
| Qwen3.8-27B (ancestro declarado) | ~27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas miden fidelidad de cuantizacion (KL y top-1 frente a BF16), no calidad absoluta del modelo en tareas; no hay benchmarks de MMLU, HumanEval o GSM8K.
- Las evaluaciones del checkpoint step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada, segun advierte la model card.
- El limite de contexto de 262.144 tokens es una configuracion; la capacidad real de servicio depende del runtime, la memoria disponible y los ajustes de despliegue.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_XXS, Q2_K, IQ3_S, Q3_K_M, IQ4_XS) estan marcadas por el autor como "para uso con memoria limitada" y muestran perdida medible de fidelidad; IQ1_S e IQ2_XXS solo superan 6 de 7 comprobaciones de respuesta.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los riesgos genericos de un modelo derivado de Qwen3.8-27B sin evaluacion publicada.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue mas alla de la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base declara ser un derivado de Qwen3.8-27B con pesos modificados; conviene revisar las condiciones del linaje antes de produccion.
- El repositorio ocupa 166,4 GB por incluir todas las cuantizaciones y proyectores; la descarga selectiva de un solo archivo es imprescindible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-GGUF/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
