# sensenova/NavInOne-8B

## Resumen

NavInOne-8B es un modelo multimodal imagen-texto desarrollado por SenseNova (OpenSenseNova) para navegacion secuencial multiobjetivo en entornos 3D. Se inicializa a partir del checkpoint SenseNova-SI-1.4-InternVL3-8B y se entrena durante una epoca sobre aproximadamente 13,03 millones de ejemplos, repartidos a partes iguales entre los conjuntos LHPR-VLN y MultiON. El modelo aprende de forma conjunta a descomponer instrucciones en subobjetivos ordenados, predecir acciones, identificar regiones, determinar si dos vistas pertenecen a la misma region y comprobar la visibilidad del objetivo.

La relevancia de NavInOne-8B radica en que aborda la navegacion multiobjetivo como una tarea de razonamiento espacial secuencial: el agente mantiene un grafo de memoria espacial entre subobjetivos y verifica las observaciones recientes antes de detenerse. Con 7.944.373.760 parametros de pesos completos (aproximadamente 8 mil millones) y licencia Apache 2.0, compite en la categoria de modelos fundacionales para navegacion encarnada basada en vision y lenguaje.

La ficha se elabora a partir de la informacion disponible en el Hub y la model card del autor; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer basada en InternVL3-8B (tag `internvl_chat`), adaptada para navegacion espacial secuencial |
| Parametros totales | 7.944.373.760 (metadatos Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Otros datos del Hub: library `transformers`, pipeline `image-text-to-text`, tags de capacidades `feature-extraction`, `conversational` y `custom_code`; tamano del repositorio de 15,9 GB; modelo base `sensenova/SenseNova-SI-1.4-InternVL3-8B`; dataset de entrenamiento `sensenova/NavInOne-Spatial`; descargas y likes registrados en el momento de la consulta: 465 y 5 respectivamente; fechas de creacion 2026-12-17 y actualizacion 2026-12-27.

## Arquitectura y entrenamiento

NavInOne-8B sigue la arquitectura InternVL3-8B, un modelo multimodal de vision y lenguaje que combina un codificador de vision con un modelo de lenguaje de aproximadamente 8 mil millones de parametros. Sobre esa base, SenseNova aplica un entrenamiento conjunto para tareas especificas de navegacion: descomposicion de instrucciones en subobjetivos ordenados, prediccion de acciones, identificacion de regiones, verificacion de que dos vistas pertenecen a la misma region y comprobacion de visibilidad del objetivo. En inferencia, el agente mantiene un grafo de memoria espacial a lo largo de los subobjetivos y revisa las observaciones recientes antes de ejecutar la parada.

El entrenamiento parte de SenseNova-SI-1.4-InternVL3-8B y se realiza durante una epoca sobre aproximadamente 13,03 millones de ejemplos, repartidos de forma equilibrada entre LHPR-VLN y MultiON. El dataset publicado es `sensenova/NavInOne-Spatial`. La evaluacion se realiza con el mismo checkpoint en LHPR-VLN-114 y en los cuatro ajustes de MultiON 2.0. No se detalla en la informacion disponible el uso de tecnicas como RLHF, DPO o decodificacion especulativa, ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Razonamiento multimodal de vision y lenguaje sobre observaciones visuales de entornos 3D.
- Descomposicion de instrucciones en subobjetivos ordenados.
- Prediccion de acciones de navegacion asociadas a cada subobjetivo.
- Identificacion de regiones y comparacion de vistas para determinar si pertenecen a la misma region.
- Comprobacion de visibilidad del objetivo antes de detenerse.
- Mantenimiento de un grafo de memoria espacial entre subobjetivos durante la navegacion.
- Tareas de extraccion de caracteristicas (`feature-extraction`) y conversacion (`conversational`) segun los tags del Hub.
- Integracion con la libreria `transformers` y con `vLLM` para servir el modelo en evaluacion.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Navegacion de robots de interior en tareas de "ve a A, luego a B, luego a C": el modelo descompone la instruccion en subobjetivos ordenados y predice acciones por cada uno, usando el grafo de memoria espacial para no perder la secuencia.
- Evaluacion en simuladores de navegacion encarnada (Habitat-Sim con escenas HM3D): el checkpoint se integra en los pipelines de evaluacion de MultiON 2.0 y LHPR-VLN-114, donde se mide Success, Progress, SPL y PPL en episodios de 3 y 5 objetivos.
- Asistentes de movilidad indoor: en un escenario de edificio, el modelo puede recibir vistas del entorno y la peticion del usuario para guiar un recorrido por varios puntos, verificando la visibilidad del objetivo antes de indicar parada.
- Investigacion en vision y lenguaje encarnado: como base para experimentos de razonamiento espacial, comparacion de vistas y verificacion de regiones en entornos 3D realistas.
- Busqueda y recuperacion de objetos en almacenes o tiendas: el agente identifica regiones y comprueba si el objeto objetivo es visible en las observaciones recientes, reduciendo falsas paradas.
- Servicios de inspeccion y vigilancia con robots: el modelo puede seguir rutas de inspeccion con multiples puntos de interes y registrar si cada objetivo ha sido avistado.
- Prototipos de agentes con tool calling o llamadas a funciones: no hay informacion explicita sobre soporte de tool calling en la model card; su uso como agente se limitaria a los modulos de navegacion descritos.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a tareas de navegacion y se expresan en porcentajes. SR y Success miden la frecuencia con la que el agente alcanza todos los objetivos en orden.

LHPR-VLN-114 (114 episodios de test):

| Metodo | SR | ISR | CSR | CGT |
|---|---:|---:|---:|---:|
| NavInOne | 11,40 | 31,63 | 25,77 | 27,20 |

MultiON 2.0 (1.050 episodios de validacion por ajuste):

| Ajuste | Success | Progress | SPL | PPL |
|---|---:|---:|---:|---:|
| 3ON-CYL | 41,33 | 54,03 | 12,00 | 17,39 |
| 3ON-NAT | 39,24 | 53,68 | 11,54 | 17,49 |
| 5ON-CYL | 25,90 | 44,32 | 6,91 | 12,46 |
| 5ON-NAT | 22,76 | 42,76 | 6,09 | 12,08 |

3ON y 5ON indican secuencias de 3 y 5 objetivos; CYL son cilindros y NAT son objetos naturales. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos son de 7.944.373.760 parametros con un repositorio de 15,9 GB en safetensors. En precision completa (BF16) el checkpoint ocupa aproximadamente 15-16 GB de VRAM; no se proporcionan datos de cuantizacion para estimar necesidades reducidas.
- GPUs recomendadas: el flujo de evaluacion oficial utiliza vLLM, que en la practica requiere una GPU con al menos 16 GB de VRAM para BF16; no hay lista explicita de GPUs en la informacion disponible.
- Compatibilidad con GPU de consumo: no se indica de forma explicita; con cerca de 16 GB de VRAM en BF16 encajaria en GPUs de gama alta como RTX 4080, RTX 4090 o RTX 5090, pero es una estimacion derivada y no un dato oficial.
- Opciones de despliegue: la evaluacion oficial usa un servidor vLLM (`scripts/run_eval.sh serve`) y la libreria `transformers`. No se mencionan llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles.
- Otros requisitos del entorno: CUDA, EGL y Habitat-Sim para la evaluacion; acceso a HM3D y token de Matterport para descargar las escenas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavInOne-8B | 7.944.373.760 | No disponible | Navegacion multimodal secuencial multiobjetivo | Apache 2.0 | Hugging Face, ModelScope |
| SenseNova-SI-1.4-InternVL3-8B (modelo base) | No disponible (base de 8B) | No disponible | Vision-lenguaje general | No disponible en la informacion | Hugging Face (referenciado) |
| InternVL3-8B | No disponible (arquitectura base de 8B) | No disponible | Vision-lenguaje general | No disponible en la informacion | No verificada en esta ficha |

La model card no incluye comparativas con otros modelos de navegacion (por ejemplo, agentes basados en LLM o VLM), por lo que no hay datos de comparacion frente a alternativas de la misma tarea. La unica comparacion publicada es la de los resultados propios de NavInOne en LHPR-VLN-114 y MultiON 2.0, sin baseline explicitado.

## Limitaciones y advertencias

- Tasas de exito moderadas en navegacion multiobjetivo: 11,40 % de SR en LHPR-VLN-114, 41,33 % en 3ON-CYL y 22,76 % en 5ON-NAT; los escenarios con 5 objetivos reducen significativamente el exito frente a los de 3.
- Riesgo de alucinacion: no se documenta de forma especifica, pero es esperable en un modelo de lenguaje multimodal que genera acciones y afirmaciones sobre regiones y visibilidad; la model card recomienda comprobar observaciones recientes antes de detenerse.
- La longitud de contexto y los idiomas soportados no se detallan, lo que limita la evaluacion de escenarios de contexto largo o peticiones multilingues.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion de avisos; no obstante, el uso de HM3D requiere el acuerdo de Matterport y un token de API, lo que condiciona la evaluacion y el entrenamiento con esas escenas.
- Dependencia del entorno de simulacion: la evaluacion oficial requiere Habitat-Sim con CUDA y EGL, lo que anade complejidad de despliegue frente a modelos VLM genericos.
- No se especifican cuantizaciones ni格式 de pesos alternativos (GGUF); el despliegue en CPU o en GPU de poca VRAM no esta documentado.
- El modelo esta especializado en navegacion multiobjetivo: no hay datos que demuestren rendimiento generalista en generacion de texto, codigo, matematicas o tool calling.
- Fecha de publicacion temprana en el Hub (diciembre de 2026, con 465 descargas y 5 likes): el ecosistema de terceros y los reposts de cuantizaciones son escasos en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensenova/NavInOne-8B
- Modelo base: https://huggingface.co/sensenova/SenseNova-SI-1.4-InternVL3-8B
- Dataset: https://huggingface.co/datasets/sensenova/NavInOne-Spatial
- ModelScope (modelo): https://modelscope.cn/models/SenseNova/NavInOne-8B
- ModelScope (dataset): https://modelscope.cn/datasets/SenseNova/NavInOne-Spatial
- Paper: https://arxiv.org/abs/2612.37792
- Codigo: https://github.com/OpenSenseNova/NavInOne
- Pagina del proyecto: https://opensensenova.github.io/NavInOne/
- Guia de entorno: https://github.com/OpenSenseNova/NavInOne/blob/main/docs/environment.md
- Guia de evaluacion: https://github.com/OpenSenseNova/NavInOne#evaluation
- Dataset HM3D de Matterport: https://matterport.com/habitat-matterport-3d-research-dataset
- Token de Matterport: https://my.matterport.com/settings/account/devtools
