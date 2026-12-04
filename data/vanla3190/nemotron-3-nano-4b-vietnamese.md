# vanla3190/Nemotron-3-Nano-4B-Vietnamese

## Resumen

Nemotron-3-Nano-4B-Vietnamese es un ajuste del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicado por el usuario vanla3190 en Hugging Face, cuyo objetivo es mejorar el rendimiento en vietnamita manteniendo el comportamiento en ingles practicamente intacto. El modelo parte de la arquitectura Nemotron H (hibrida, con atencion y capas de estado recurrente) del modelo base de NVIDIA y aplica una cadena de tres etapas: preentrenamiento continuado (CPT) sobre 7.970 millones de tokens con mezcla 80,5 % vietnamita y 19,5 % ingles, una fusion por capas en forma de U con el modelo original, y una destilacion on-policy multi-profesor (MOPD) con enrutado por idioma.

La relevancia de esta ficha es doble: por un lado, documenta una receta reproducible de adaptacion linguistica de un modelo pequeno (3.973 millones de parametros) sin perder capacidades en el idioma original; por otro, el autor publica el diario de experimentos completo (RESEARCH_LOG.md) con cada ejecucion, metrica y decision. Los pesos liberados corresponden a la variante `mopd_split_final`, que separa el profesor de los tokens de razonamiento para evitar que el modelo copie el estilo verboso en ingles del profesor CPT en las respuestas en vietnamita.

El modelo esta pensado para generacion de texto conversacional, razonamiento y respuesta a preguntas en vietnamita, con soporte de modo thinking y plantilla de chat propia. Se distribuye en BF16 (7,95 GB) bajo la licencia NVIDIA Nemotron Open Model License, que no es de codigo abierto plena y establece condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida, tipo `nemotron_h`), con `custom_code` |
| Parametros totales | 3.973.556.832 (3,97 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | pesos publicados en BF16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | nvidia-nemotron-open-model-license (etiquetada como `other`) |
| Formato de pesos | safetensors (BF16, 7,95 GB) |
| Tamano del repositorio | 15,9 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Pipeline | text-generation |
| Descargas / likes | 7 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron H del modelo base de NVIDIA, identificada en los tags como `nemotron_h` y distribuida con codigo personalizado, por lo que la carga exige `trust_remote_code=True`. Sobre esa base, el autor aplica tres etapas. Primero, un preentrenamiento continuado con Megatron-Bridge en una GB300: 7.600 pasos de 128 secuencias por 8.192 tokens, es decir, 7.970 millones de tokens en precision MXFP8 (FP8 e4m3 con receta MX y pesos maestros en FP32), con tasa de aprendizaje de 6e-5 a 6e-6 con decaimiento coseno, 150 pasos de calentamiento y weight decay de 0,1, a unas 21,4 s por paso (aproximadamente 46 horas).

La mezcla de datos del CPT es 80,5 % vietnamita y 19,5 % ingles, con un 5,9 % de tokens de tipo SFT. Las fuentes vietnamitas incluyen HPLT3.0 (filtrado por idioma a nivel de segmento al menos 75 % vi, puntuacion de registro de traduccion automatica inferior a 0,5, eliminacion de lineas duplicadas y comprobacion de diacriticos, con submuestreo del 27 %), Wikipedia vietnamita, corpus legales de ViLA (documentos legales, juicios y QA juridico) y 54.700 muestras del Nemotron-Post-Training-Dataset-v2 traducidas al vietnamita mas 40.000 muestras nativas de QA legal. El ingles se cubre con repeticion de Nemotron-CC-v2.1, Nemotron-CC-Math-v1 y Nemotron-Pretraining-SFT-v1. Todo el texto se descontamina con n-gramas de 13 tokens contra los benchmarks evaluados.

La segunda etapa fusiona el modelo CPT con el original mediante task vectors (delta = theta_cpt - theta_orig); tras probar 10 metodos, gana la fusion por capas en forma de U con alpha de 0,8 en las capas primera y ultima, embeddings y cabeza, y 0,3 en las capas intermedias. La tercera etapa es una destilacion on-policy con NeMo-RL v0.8.0: el estudiante es el modelo fusionado, se aplica KL inversa sobre los 64 tokens mas probables del profesor y cada prompt se enruta por idioma a su profesor (ingles al original, vietnamita al CPT), durante 150 pasos de 64 prompts con tasa 2e-6 y generacion maxima de 8.192 tokens con vLLM colocado. La variante liberada, `mopd_split_final`, mantiene la misma configuracion, semilla y prompts, pero puntua los tokens de razonamiento (hasta la etiqueta think de cierre) de los prompts vietnamitas contra el modelo original y solo la respuesta posterior contra el CPT; el motivo es que la primera ejecucion copiaba el razonamiento verboso en ingles del profesor CPT en cada prompt vietnamita, con 2,6 veces mas tokens que en ingles.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles con plantilla de chat propia (`apply_chat_template`).
- Modo de razonamiento activable mediante `enable_thinking=True`, con longitud media de respuesta de 1.784 tokens en tareas con thinking activado (frente a 1.748 del original).
- Razonamiento matematico y de sentido comun, evaluado en el conjunto de 11 tareas en ingles y 8 en vietnamita.
- Respuesta a preguntas juridicas en vietnamita, con mejora medida frente a una referencia experta (1,97 frente a 1,42 sobre 10).
- Comprension y generacion en vietnamita con diacriticos correctos, gracias al filtrado especifico del corpus CPT.
- Capacidad de mantener el idioma de respuesta: el 98 % de las preguntas en vietnamita se responden en vietnamita (frente al 82 % del original).
- Soporte de inferencia con vLLM ademas de transformers, segun indica la model card.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Atencion al cliente en vietnamita: el modelo puede gestionar conversaciones multi-turno con la plantilla de chat y responder en vietnamita en el 98 % de los casos, lo que reduce la necesidad de postprocesado de idioma en un chatbot de soporte.
- Consulta legal asistida: el CPT incluye corpus de documentos legales, juicios y QA juridico vietnamita, y el modelo mejora de 1,42 a 1,97 sobre 10 frente a una referencia experta en QA legal, por lo que sirve como primer nivel de orientacion en despachos o portales administrativos.
- Generacion de contenido editorial en vietnamita: la perplejidad en vi_web baja de 20,17 a 6,63 y en vi_legal de 7,89 a 2,27, lo que indica una produccion de texto mas fluida y ajustada al registro para redaccion de articulos o resumenes.
- Traduccion y adaptacion ingles-vietnamita: al conservar el rendimiento en ingles (media de 11 tareas de 73,20 frente a 74,29) y mejorar el vietnamita, el modelo es util en pipelines de localizacion que requieren mantener calidad en ambos idiomas.
- Razonamiento con modo thinking para tareas analiticas: la longitud de razonamiento se mantiene estable (1.784 frente a 1.748 tokens) y el estilo de razonamiento en vietnamita recupera el del modelo original, adecuado para asistentes de analisis que necesitan trazas de razonamiento.
- Despliegue en infraestructura modesta: con 3,97 mil millones de parametros y pesos BF16 de 7,95 GB, el modelo cabe en una sola GPU de gama alta de consumo o profesional, lo que permite servir una API interna de generacion de texto sin clúster dedicado.
- Evaluacion comparativa de tecnicas de adaptacion linguistica: el repositorio incluye el diario de experimentos con las 10 tecnicas de fusion probadas y las dos variantes de MOPD, util como referencia metodologica para equipos que quieran replicar la receta en otros idiomas.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan el modelo liberado con el modelo base original.

| Metrica | Original | Liberado (MOPD split) | Delta |
|---|---|---|---|
| Media vietnamita (8 tareas) | 56,64 | 67,69 | +11,05 |
| Media inglesa (11 tareas) | 74,29 | 73,20 | -1,09 |
| Chat vietnamita (juez DeepSeek-V4.1-Flash, 1-10) | 3,99 | 5,21 | +1,22 |
| Chat ingles (juez DeepSeek-V4.1-Flash, 1-10) | 5,43 | 5,07 | -0,36 |
| QA legal vietnamita frente a referencia experta (juez, 1-10) | 1,42 | 1,97 | +0,55 |
| Tokens medios por respuesta (thinking on) | 1.748 | 1.784 | +36 |
| Perplejidad vi_web | 20,17 | 6,63 | no indicado |
| Perplejidad vi_legal | 7,89 | 2,27 | no indicado |
| Perplejidad en_web | 6,22 | 5,56 | no indicado |

El autor senala que las mayores caidas en ingles son IFEval (-3,7) y AIME25 (-6,6), y advierte que AIME25 consta de 30 problemas y es ruidoso. No se detallan los resultados por tarea individual de las 8 tareas vietnamitas ni de las 11 inglesas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, mas memoria para cache KV y activaciones; con contexto largo y lotes mayores, el consumo crece de forma proporcional.
- GPU recomendadas: el autor entreno en una GB300, pero para inferencia un modelo de 3,97 mil millones de parametros en BF16 es viable en GPUs profesionales como A100 o H100 y en GPUs de consumo de gama alta con 16 GB o mas de VRAM (por ejemplo, RTX 4090 o RTX 4080).
- Cabe en GPU de consumo: si, en BF16 en tarjetas con al menos 16 GB de VRAM; con cuantizacion a 8 o 4 bits (no publicada oficialmente, pero realizable con herramientas estandar) cabria en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`, y vLLM con `--trust-remote-code`. No se documentan integraciones con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-Vietnamese | 3,97 mil millones | no disponible | vi, en | NVIDIA Nemotron Open Model License | Hugging Face, 7 descargas |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | 3,97 mil millones | no disponible | en (principal) | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas de tamano similar (p. ej. Qwen o Llama de 3-4B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que este es un ajuste directo: comparten arquitectura y numero de parametros, y la diferencia medida es la reportada en la tabla de benchmarks (media vietnamita de 56,64 a 67,69 y media inglesa de 74,29 a 73,20). No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia NVIDIA Nemotron Open Model License no es una licencia de codigo abierto plena: establece condiciones especificas para uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- El modelo solo cubre vietnamita e ingles; no se documenta soporte para otras lenguas, y el rendimiento fuera de esos dos idiomas es desconocido.
- El rendimiento en ingles empeora ligeramente respecto al original (-1,09 en la media de 11 tareas, con caidas de -3,7 en IFEval y -6,6 en AIME25), por lo que no es un sustituto exacto del modelo base en tareas en ingles.
- El juez utilizado para las evaluaciones de chat y QA legal es DeepSeek-V4.1-Flash, un modelo automatico; las puntuaciones de 1 a 10 no equivalen a una evaluacion humana.
- El autor advierte de que AIME25 tiene solo 30 problemas y sus resultados son ruidosos.
- No se documentan en la informacion disponible sesgos conocidos, tasas de alucinacion, limites de contexto ni restricciones adicionales de uso comercial mas alla de la licencia.
- El repositorio no incluye los ficheros de datos de entrenamiento, solo la descripcion de como se construyeron, lo que limita la reproducibilidad exacta del corpus.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar ese codigo antes de usarlo en entornos de produccion.
- El numero de descargas (7) y de likes (0) indica una adopcion muy baja, por lo que no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanla3190/Nemotron-3-Nano-4B-Vietnamese
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Diario de experimentos del autor: RESEARCH_LOG.md (enlazado desde la model card del repositorio)
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Corpus HPLT3.0: https://huggingface.co/datasets/HPLT/HPLT3.0
- Wikipedia vietnamita: https://huggingface.co/datasets/wikimedia/wikipedia
- Corpus legales ViLA: https://huggingface.co/datasets/tmquan/thuvienphapluat-vn-hdpl (y variantes vbpl, htpl, tnpl, anle, cbba, phapdien)
- Nemotron-CC-v2.1: https://huggingface.co/datasets/nvidia/Nemotron-CC-v2.1
- Nemotron-CC-Math-v1: https://huggingface.co/datasets/nvidia/Nemotron-CC-Math-v1
- Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
- NeMo-RL (framework de destilacion): repositorio de NVIDIA NeMo-RL, version v0.8.0 citada en la model card
