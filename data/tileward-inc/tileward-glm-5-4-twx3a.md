# Tileward-Inc/Tileward-GLM-5.4-TWX3a

## Resumen
Tileward-GLM-5.4-TWX3a es una version comprimida y cuantizada del modelo GLM-5.4 de Z.ai (identificador base zai-org/GLM-5.4), distribuida por Tileward-Inc dentro de su linea de investigacion R-024. El modelo conserva la arquitectura MoE del original y aplica un esquema de compresion propio denominado TWX3a, que reduce el peso en disco a 341,56 GB: un 27 % menos (1,4x mas pequeno) que la build NVFP4 de RadixArk y un 55 % menos (2,2x) que la release FP8 oficial de Z.ai.

La relevancia practica del modelo esta en el ahorro de recursos por nodo: con ocho GPU H200 (90 % de cada tarjeta reservada al servidor), el modelo se ejecuta como dos copias simultaneas a la ventana completa de 262.144 tokens, mientras que la release FP8 y la build NVFP4 solo admiten una copia. Cada tarjeta carga 44,74 GiB por copia (frente a 91,87 GiB en FP8 y 59,24 GiB en NVFP4) y la cache admite 1.274.302 tokens con una copia repartida en ocho tarjetas.

El modelo se declara solo para ingles (language: en), con cuantizacion comprimida y etiquetas de text-generation-inference. Los pesos no estan publicados en el repositorio de Hugging Face: el autor indica que se facilitan bajo peticion previa reunion con un ingeniero.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts; variante GLM-5.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (ventana completa) |
| Tipos de cuantizacion | TWX3a (compresion propietaria de Tileward); build cuantizada del base |
| Idiomas soportados | ingles (segun model card) |
| Licencia | glm-5.4 (licencia propia; enlace a la licencia de zai-org/GLM-5.4) |
| Formato de pesos | no disponible en la model card (el aviso de pesos no publicados impide confirmar safetensors/GGUF) |

Datos adicionales de la model card: tamano en disco de 341,56 GB; carga de 44,74 GiB por tarjeta al repartir una copia entre ocho GPU H200; 1.274.302 tokens de capacidad de cache a ventana completa; 401.432 y 1.006.500 tokens para las releases FP8 y NVFP4 respectivamente.

## Arquitectura y entrenamiento
El modelo es una cuantizacion/compresion de zai-org/GLM-5.4, cuya configuracion base es MoE segun las etiquetas del repositorio. Tileward no publica detalles de la arquitectura interna ni del numero de parametros totales o activos. El procedimiento propio es TWX3a, que reduce el espacio en disco respecto a FP8 (756,95 GB) y NVFP4 (466,14 GB) manteniendo 86,7 % de coincidencia en la prediccion de la siguiente palabra con la release FP8.

La model card documenta tres metricas de calidad frente a las release base: MMLU 86,8 (frente a 87,4 en FP8 y NVFP4), AIME 2025 94,6 (igual que NVFP4 y 0,8 puntos por encima de FP8) y GPQA Diamond 90,4 (frente a 90,2 de FP8 y 91,2 de NVFP4). En respuestas de razonamiento largo el autor afirma que el modelo se sitúa al nivel de ambas builds. No se detalla si la compresion usa calibracion post-entrenamiento, knowledge distillation ni datos de recuperacion de precision, ni se indica composicion del dataset o si hubo RLHF/DPO.

Segun la propia ficha, MMLU se mide con 5-shot sobre 14.042 preguntas y media de dos pasadas (una sola pasada en FP8); AIME 2025 con ocho muestras por problema y temperatura 1,0 con respuestas de hasta 131.072 tokens; GPQA Diamond con cuatro pasadas sobre las 198 preguntas. El autor marca sus resultados como no verificados (verified: false) y los asocia a la nota de investigacion R-024.

## Capacidades
- Generacion de texto y razonamiento de largo alcance, con ventana completa de 262.144 tokens.
- Resolucion de problemas matematicos complejos: AIME 2025 con 94,6 % de precision y 82,8 puntos de consistencia sobre NVFP4 (AIME 2025: 94,6 en ambas).
- Razonamiento cientifico avanzado: GPQA Diamond 90,4.
- Evaluacion de conocimiento general en ingles: MMLU 86,8.
- Capacidad MoE heredada de GLM-5.4 para modulos especializados de experto.
- Soporte de text-generation-inference (TGI) segun las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la model card.
- Multilingue: no disponible; la model card solo declara ingles.

## Casos de uso
- Servicio de inferencia de alto rendimiento en nodo unico de ocho H200: al caber dos copias a ventana completa en 90 % de la VRAM, el modelo permite servir dos replicas simultaneas en un mismo nodo y aumentar el throughput agregado sin comprar hardware adicional.
- Atendimiento de contexto largo (documentos tecnicos, normativa, codebases): con 262.144 tokens de ventana y 1.274.302 tokens de cache en las ocho tarjetas, se pueden procesar contratos, expedientes o repositorios completos en una sola llamada.
- Razonamiento matematico y modelado cuantitativo: AIME 2025 con 94,6 % y respuestas de hasta 131.072 tokens lo hacen apto para generacion de demostraciones formales y calculo simbólico asistido.
- Evaluacion cientifica y QA avanzado en ingles: GPQA Diamond 90,4 permite cuestionarios de fisica, quimica y biologia de posgrado en pipelines de investigacion interna.
- Despliegue en entornos con restricciones de memoria: la reduccion a 341,56 GB y 44,74 GiB por tarjeta habilita ejecutar GLM-5.4 en nodos de H200 o H100 de 80/96 GB con margen para cache y batching.
- Generacion de codigo asistida en ingles: el modelo hereda la base GLM-5.4 para tareas de programacion; debe validarse con benchmarks propios porque la ficha no aporta HumanEval ni MBPP.
- Inferencia conforme a TGI para servir mediante API: las etiquetas del repositorio indican compatibilidad con text-generation-inference, util para desplegar endpoints HTTP con batching continuo.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados) en la model card y en la nota R-024:

| Modelo | Tamano en disco | MMLU (5-shot) | AIME 2025 | GPQA Diamond |
|---|---|---|---|---|
| GLM-5.4 en 16 bits | 1.508,0 GB | no disponible | no disponible | no disponible |
| GLM-5.4, release FP8 de Z.ai | 756,95 GB | 87,4 | 93,8 | 90,2 |
| GLM-5.4, build NVFP4 de RadixArk | 466,14 GB | 87,4 | 94,6 | 91,2 |
| Tileward GLM-5.4 TWX3a | 341,56 GB | 86,8 | 94,6 | 90,4 |

Comparacion de despliegue en ocho H200 (90 % de cada tarjeta para el servidor):

| Metrica | FP8 | NVFP4 | TWX3a |
|---|---|---|---|
| Copias a ventana completa (262.144) | 1 | 1 | 2 |
| Carga por tarjeta (una copia en ocho) | 91,87 GiB | 59,24 GiB | 44,74 GiB |
| Tokens que caben en cache | 401.432 | 1.006.500 | 1.274.302 |
| Coincidencia de siguiente palabra con FP8 | — | 90,3 % | 86,7 % |

Notas metodologicas del autor: MMLU con 5-shot y media de dos pasadas (FP8 una sola pasada); TWX3a queda 0,6 puntos por debajo de FP8, con intervalo del 95 % de 0,20 a 0,97 emparejando por pregunta. AIME 2025 y GPQA Diamond con temperatura 1,0 y respuestas de hasta 131.072 tokens.

## Requisitos de hardware
- VRAM en disco del modelo: 341,56 GB totales. Repartido en ocho GPU H200 (una copia): 44,74 GiB por tarjeta.
- Configuracion recomendada por el autor: 8 GPU H200 con 90 % de cada tarjeta asignado al servidor y dos copias del modelo.
- Capacidad de cache: 1.274.302 tokens con una copia en ocho tarjetas, 401.432 en FP8 y 1.006.500 en NVFP4.
- H100 y GPU de 80/96 GB: no se documenta un calculo de particion, pero el peso por tarjeta (44,74 GiB en H200) permite estimar factibilidad en nodos de 8x H100 80 GB dejando alrededor de un tercio para KV cache y batching; no hay datos confirmados en la ficha.
- GPU consumer (RTX 4090, 24 GB): no cabe en una unica tarjeta ni en configuraciones habituales de 1-4 GPU consumer; no se ofrece build GGUF ni cuantizacion int4 accesible.
- Despliegue: la etiqueta text-generation-inference sugiere TGI; no se documentan vLLM, llama.cpp, Ollama ni TensorRT-LLM en la ficha.
- Latencia y throughput: no disponibles. Solo se declara el aumento del 76 % en capacidad de servicio frente a la build NVFP4 al ejecutar dos copias en el mismo nodo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | MMLU | AIME 2025 | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Tileward GLM-5.4 TWX3a | no disponible (MoE) | 262.144 | 86,8 | 94,6 | 90,4 | glm-5.4 | bajo peticion |
| GLM-5.4, release FP8 | no disponible | 262.144 | 87,4 | 93,8 | 90,2 | glm-5.4 | publica (zai-org) |
| GLM-5.4, build NVFP4 de RadixArk | no disponible | 262.144 | 87,4 | 94,6 | 91,2 | glm-5.4 | publica (RadixArk) |
| GLM-5.4 en 16 bits | no disponible | 262.144 | no disponible | no disponible | no disponible | glm-5.4 | publica (zai-org) |

Las tres versiones compiten sobre la misma ventana de contexto y el mismo entrenamiento base; la diferencia es el tamanio en disco, la densidad de despliegue por nodo y ligeras variaciones de precision en los tres benchmarks. No se dispone de comparativas con modelos de otros fabricantes en la informacion facilitada.

## Limitaciones y advertencias
- Pesos no publicados: los archivos del modelo se facilitan bajo peticion previa reunion con un ingeniero; no se puede descargar ni auditar directamente.
- Resultados no verificados: el model-index declara verified: false en las tres metricas y las evaluaciones provienen de la propia nota R-024 del autor.
- Perdida de precision frente a FP8: 86,7 % de coincidencia en la siguiente palabra y 0,6 puntos de caída en MMLU; en tareas de generacion sensible puede acumular deriva.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano u otras lenguas no esta medido.
- Licencia: licencia propia glm-5.4 con terminos adicionales que hay que revisar antes de uso comercial; no es una licencia abierta estandar (no es Apache, MIT ni Llama).
- Sesgos y alucinaciones: no hay analisis publicado de sesgos ni de tasas de alucinacion especificas de esta cuantizacion; al ser el mismo base que GLM-5.4, hereda los del modelo original.
- Hardware: no hay build ligera para GPU consumer; requiere nodo multi-GPU de datacenter, lo que restringe su uso a entornos con capacidad de despliegue propio.
- Tamano de los pesos en disco (341,56 GB) hace inviable el despliegue monousuario en estaciones de trabajo.
- Datos ausentes: no hay parametros totales, ni detalles del dataset de entrenamiento, ni resultados de HumanEval, GSM8K, SWE-bench u otros; no se puede evaluar comportamiento en agentes ni tool calling.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-GLM-5.4-TWX3a
- Nota de investigacion R-024: https://tileward.com/research/a-smaller-glm-5-4/
- Investigacion de Tileward: https://tileward.com/research/
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Release FP8 de GLM-5.4: https://huggingface.co/zai-org/GLM-5.4-FP8
- Build NVFP4 de RadixArk: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Licencia GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- Contacto del autor: https://calendar.app.google/hg2DzFTxKJgwFWm19
