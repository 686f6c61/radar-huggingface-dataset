# tunedtensor/Qwen3.5-4B-TT-INT4-KD

## Resumen

Qwen3.5-4B-TT-INT4-KD es un checkpoint experimental de generacion de texto publicado por tunedtensor, derivado del modelo Qwen/Qwen3.5-4B (Qwen) mediante cuantizacion INT4 y destilacion de conocimiento. El modelo extrae unicamente la parte textual del Qwen3.5-4B original, descartando los pesos de vision y auxiliares, y retiene 4.206 millones de parametros en representacion de 4 bits con una correccion aprendida de rango 8.

La propuesta principal es el ahorro de almacenamiento: los pesos textuales ocupan 2,40 GB (2,42 GB contando tokenizador y configuracion), frente a los 8,412 GB del profesor BF16. La destilacion anade una correccion de 30,5 MB (15.237.120 parametros) que se entrena para igualar las probabilidades next-token del profesor sobre un conjunto de prompts deduplicados.

Es relevante como ejemplo reproducible de compresion por cuantizacion combinada con destilacion de conocimiento: el autor publica el pipeline completo (v0.36.0 de la herramienta TT), las metricas de entrenamiento y los resultados de evaluacion. Sin embargo, el propio autor advierte de que el checkpoint usa un layout de safetensors personalizado y no se puede cargar con `from_pretrained` estandar, GGUF ni llama.cpp, y que la ganancia de precision observada no es consistente entre ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (texto), derivada de Qwen/Qwen3.5-4B; cuantizacion INT4 con escala y offset afines por cada 64 pesos, mas correccion de rango 8 |
| Parametros totales | 4.206 miles de millones de parametros textuales |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-4B, no especificada en la informacion) |
| Tipos de cuantizacion | INT4 (control empaquetado) y correccion de rango 8 entrenada; reconstruccion a BF16 en memoria |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout personalizado (no compatible con GGUF ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5 en version texto, obtenido extrayendo del Qwen3.5-4B original solo los pesos textuales y excluyendo vision y pesos auxiliares. Retiene 4.206 miles de millones de parametros. Las matrices elegibles se cuantizan con una escala y un offset afines por cada 64 pesos; los parametros mas pequenos y sensibles conservan la precision del modelo fuente. Sobre la base cuantizada se aprende una correccion de rango 8 de 15.237.120 parametros.

El entrenamiento se realizo con el profesor BF16 y el estudiante empaquetado congelados: 96 pasos de AdamW sobre 49.152 tokens procedentes de 2.872 prompts deduplicados de harmless Alpaca, con el objetivo de igualar las probabilidades next-token del profesor. La seleccion se hizo con una muestra de validacion disjunta de 2.048 tokens procedente de 119 prompts; el mejor KL de validacion se alcanzo en el paso 96. La carga requiere el loader de compresion de TT 0.36.0, que reconstruye los tensores BF16 en memoria.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de opcion multiple (evaluado en ARC-Challenge, WinoGrande, HellaSwag y MMLU).
- Capacidad de seguir instrucciones de formato breve (respuestas cortas verificables).
- Descarte explicito de capacidades multimodales: los pesos de vision se excluyeron del checkpoint.
- Soporte de tool calling / function calling: no evaluado y no documentado.
- Soporte de agentes y razonamiento multi-paso: no evaluado y no documentado.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento extendido: no documentado en la model card.
- No se documenta evaluacion de seguridad ni de chat abierto.

## Casos de uso

- Investigacion sobre compresion de modelos: el pipeline `tt pipeline run --spec builtin:qwen35-4b-int4` permite reproducir la cuantizacion INT4 y la destilacion sobre un profesor BF16, util para comparar variantes de cuantizacion en entornos academicos.
- Analisis de destilacion de conocimiento a bajo rango: el checkpoint sirve para estudiar si una correccion de rango 8 aprende a repuchar la perdida de precision de una matriz cuantizada, con resultados publicados por paso y por suite.
- Evaluacion comparada de cuantizacion frente a BF16: el reparto de 2,42 GB frente a 8,412 GB permite medir el compromiso entre almacenamiento y precision en despliegues con disco limitado.
- Prototipado de benchmarks sobre multiples suites: los scripts de resultados (`scripts/spark-kd/results-4b`) permiten reutilizar la evaluacion de ARC-Challenge, WinoGrande, HellaSwag y MMLU con el mismo protocolo.
- Pruebas de infraestructura de carga personalizada: el loader de `compression_codec.py` sirve para validar despliegues que necesitan reconstruccion en memoria de tensores BF16 con residuos de correccion.
- Docencia y formacion tecnica: el ejemplo de cargar y consultar con `reply.py` (p. ej. "What is the capital of France?") ilustra el flujo completo de descarga, carga y generacion.

## Benchmarks y rendimiento

Evaluacion con 2.000 preguntas de opcion multiple; dos muestras disjuntas de 250 preguntas por suite (ARC-Challenge, WinoGrande, HellaSwag y MMLU). Puntuaciones ponderadas por pregunta con igualdad de pesos.

| Variante | Pesos de texto | Ejecucion original | Repeticion |
|---|---:|---:|---:|
| Profesor BF16 | 8,412 GB | 78,15% | 78,15% |
| Control 4-bit | 2,373 GB | 76,60% | 76,60% |
| 4-bit con correccion rango 8 | 2,403 GB | 77,00% | 76,55% |

El estudiante publicado conservo el 98,53% de la puntuacion de su profesor. La repeticion reprodujo exactamente los pesos 4-bit pero aprendio una correccion distinta: la primera correccion gano ocho respuestas netas sobre el control y la repeticion perdio una, por lo que los ensayos no demuestran una mejora consistente de precision por destilacion. Los resultados por suite, el analisis pareado y los ficheros `benchmark.json`, `training.json`, `SHA256SUMS`, `NOTICE` y `LICENSE` estan referenciados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte que la carga reconstruye tensores BF16 en memoria, por lo que se debe presupuestar el modelo expandido, tensores temporales, cache de generacion y sobrecarga del runtime; el ahorro en disco no implica menor RAM maxima.
- El entrenamiento original uso aproximadamente 26,3 GB de asignaciones tensorales CUDA, ademas de memoria host y sobrecarga del runtime.
- GPU recomendadas: maquina CUDA con soporte BF16; el autor solo cita el DGX Spark del experimento original.
- Compatibilidad con GPU de consumo: no se documenta; no hay datos de VRAM maxima para inferencia.
- Opciones de despliegue: solo el loader propio de TT 0.36.0 (`training/adapter/src/compression_codec.py`, `scripts/spark-kd/reply.py`). No compatible con Transformers `from_pretrained`, GGUF, llama.cpp, vLLM, Ollama ni TGI en su estado actual.
- Latencia y throughput: no disponibles; la model card indica que el ahorro de disco no demuestra inferencia mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion opcion multiple | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-TT-INT4-KD | 4,206 B textuales (INT4 + correccion r8) | no disponible | 77,00% (original) / 76,55% (repeticion) | Apache-2.0 | Hugging Face, con loader TT 0.36.0 y CUDA BF16 |
| Qwen/Qwen3.5-4B (profesor BF16) | 4,206 B textuales | no disponible | 78,15% | Apache-2.0 (segun herencia) | Hugging Face |
| Control 4-bit de TT (sin correccion) | 4,206 B textuales | no disponible | 76,60% | Apache-2.0 | Mismo pipeline TT 0.36.0 |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible comparaciones frente a modelos externos al propio Qwen3.5-4B.

## Limitaciones y advertencias

- El formato de pesos usa un layout safetensors personalizado: Transformers `from_pretrained`, GGUF y llama.cpp no pueden cargarlo directamente; es obligatorio usar el loader de TT 0.36.0.
- La carga reconstruye tensores BF16 en memoria, de modo que el ahorro de disco (2,42 GB frente a 8,412 GB) no se traduce en menor consumo de RAM maxima ni en mayor velocidad de inferencia.
- El benchmark solo cubre opcion multiple restringida a las opciones de respuesta; no mide tool calling, seguridad, chat abierto, calidad multilingue ni latencia.
- No se realizo evaluacion de seguridad separada; las respuestas generadas se consideran no verificadas.
- La mejora por destilacion no es reproducible de forma consistente entre ejecuciones (77,00% frente a 76,55% en repeticion), por lo que no debe asumirse un beneficio de precision estable.
- Solo se declara ingles; el rendimiento en otros idiomas no esta documentado.
- Los pesos de vision y auxiliares se excluyeron explicitamente, por lo que no hay capacidades multimodales.
- La licencia es Apache-2.0, permisiva para uso comercial, pero el modelo se etiqueta como experimental y depende de un runtime propio no estandar.
- El modelo se entreno con harmless Alpaca (2.872 prompts deduplicados); no hay informacion sobre sesgos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/tunedtensor/Qwen3.5-4B-TT-INT4-KD
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio TT v0.36.0: https://github.com/tunedtensor/TT/releases/tag/v0.36.0
- Repositorio TT: https://github.com/tunedtensor/TT
- Loader de compresion: https://github.com/tunedtensor/TT/blob/v0.36.0/training/adapter/src/compression_codec.py
- Resultados completos: https://github.com/tunedtensor/TT/tree/v0.36.0/scripts/spark-kd/results-4b
- Dataset harmless Alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Spec de entrenamiento (fichero incluido en el repo): `tunedtensor.json`
- Metricas de entrenamiento (fichero incluido en el repo): `training.json`
- Resultados de benchmark (fichero incluido en el repo): `benchmark.json`
- Checksums (fichero incluido en el repo): `SHA256SUMS`
- Cambios y licencia (ficheros incluidos en el repo): `NOTICE`, `LICENSE`
