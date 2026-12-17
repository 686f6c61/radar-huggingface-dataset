# Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated es una variante del modelo Qwen4-35B-A3B de Qwen a la que se le han eliminado los mecanismos de rechazo mediante abliteration, una tecnica que identifica y sustrae de los pesos la direccion de activacion asociada a las negativas. Lo publica Oathbreaker-AI, un proyecto que ofrece este tipo de modificaciones como servicio (Oathburn sobre Oathbreaker Cloud), y el checkpoint resultante mantiene la misma arquitectura, nombres de tensores y tokenizador que el modelo base, salvo que no incluye las capas de prediccion multi-token (`mtp.*`).

El modelo base es un transformer de mezcla de expertos (MoE) con 56,8 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, con capacidad de entrada de imagen ademas de texto. La relevancia de esta variante radica en que reduce los rechazos de 91 a 1 sobre un conjunto de 100 prompts reservados, con una divergencia KL de 0,34 en prompts inocuos, lo que indica que la modificacion es agresiva pero no destruye del todo el comportamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con codificador de imagen; 40 capas en el modelo de lenguaje |
| Parametros totales | 56,8B (segun la model card del autor) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF 4-bit (~35,5 GB) en repo separado; cuantizaciones comunitarias Q2_K (25,2 GB) a Q8_0 (59,4 GB) e IQ1_S (19,8 GB) a Q6_K (51,0 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 17 shards, ~112 GB); GGUF en repositorios derivados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,8B de parametros totales y unos 3B activos por token, complementado con un codificador de imagen que permite entrada multimodal (image-text-to-text). El checkpoint aqui presentado conserva la arquitectura y los nombres de tensores del base, pero omite las capas de prediccion multi-token (`mtp.*`), por lo que la decodificacion especulativa basada en MTP no funciona.

La modificacion se realizo mediante abliteration, sin datos de entrenamiento ni fine-tuning: se localiza la direccion en las activaciones que induce el rechazo y se elimina de los pesos. Oathburn probo 100 combinaciones de ajustes y selecciono la que mas reducia los rechazos manteniendo las respuestas a prompts ordinarios lo mas cerca posible del original. Se editaron las capas 16 a 39 de las 40 del modelo de lenguaje; el codificador de imagen quedo sin cambios. El informe completo con los ajustes elegidos esta en `oathburn-report.json` dentro del repositorio.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat del modelo base.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado de forma independiente en esta variante).
- Capacidad de seguir instrucciones que el modelo base rechaza, gracias a la eliminacion de los mecanismos de rechazo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se comporta un modelo sin mecanismos de rechazo frente a prompts sensibles, comparando sus respuestas con las del base para analizar sesgos y direcciones de activacion.
- Evaluacion de tecnicas de abliteration: al publicarse el informe `oathburn-report.json` con los ajustes y metricas (rechazos y divergencia KL), sirve como caso de estudio reproducible de como afecta la edicion de capas 16-39 al comportamiento del modelo.
- Red teaming y auditoria de sistemas: util para generar respuestas que un modelo alineado bloquearia y asi probar filtros, clasificadores de contenido o politicas de moderacion en pipelines propios.
- Generacion de codigo en entornos controlados: al conservar la arquitectura MoE del base y el soporte de tool calling, puede integrarse en pipelines de desarrollo donde no se desea que el modelo rechace peticiones tecnicas legitimas (por ejemplo, analisis de seguridad ofensiva en un entorno autorizado).
- Asistente conversacional sin restricciones de negativa: para aplicaciones donde el filtrado se gestiona en la capa de aplicacion y no en el modelo, evitando rechazos innecesarios en dominios como ficcion, creatividad o documentacion tecnica sensible.
- Despliegue local con cuantizacion: la version GGUF 4-bit (~35,5 GB) permite ejecutar el modelo en un Mac con 64 GB de memoria o en una GPU de 48 GB o mas, adecuado para prototipos y experimentos sin infraestructura de datacenter.
- Analisis de imagenes en flujos internos: el codificador de imagen se mantiene intacto, por lo que puede usarse para tareas image-text-to-text en entornos donde se acepte el riesgo de respuestas sin filtro.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos (de 100 prompts reservados) | 91 | 1 |
| Divergencia KL en prompts inocuos | 0 (por definicion) | 0,34 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son las de la tabla anterior, medidas sobre el modelo en BF16.

## Requisitos de hardware

- VRAM estimada en BF16: unos 120 GB, segun la model card (una tarjeta de 141 GB o dos de 80 GB).
- GPU recomendadas: H100 de 141 GB o configuracion de dos A100/H100 de 80 GB.
- Version GGUF 4-bit (~35,5 GB): cabe en un Mac con 64 GB de memoria unificada o en una GPU de 48 GB o mas (por ejemplo, RTX A6000, L40S o similar).
- Cuantizaciones comunitarias: desde IQ1_S (19,8 GB) hasta Q8_0 (59,4 GB), lo que permite ajustar el modelo a GPUs consumer de gama alta (24-48 GB) con perdida de calidad variable.
- Opciones de despliegue: transformers 5.26 o superior (`AutoModelForImageTextToText`), vLLM, SGLang, llama.cpp, Ollama y LM Studio (estos ultimos con los GGUF). Para entrada de imagen en llama.cpp se requieren los archivos `mmproj` de las cuantizaciones comunitarias.
- Nota de despliegue: desactivar la decodificacion especulativa MTP, ya que las capas `mtp.*` no estan incluidas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated | 56,8B totales / ~3B activos | No disponible | 1 | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Qwen4-35B-A3B (base) | 56,8B totales / ~3B activos | No disponible | 91 | Apache 2.0 | Hugging Face |
| oathbreaker-qwen4-35b-a3b (API) | 56,8B totales / ~3B activos | No disponible | No disponible | Servicio gestionado | API de Oathbreaker (checkpoint abliterado distinto) |

No se dispone de datos de benchmarks comparativos con otros modelos abliterados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones que el base rechaza; el usuario es responsable de su uso y del cumplimiento legal en su jurisdiccion.
- La divergencia KL de 0,34 en prompts inocuos indica que las respuestas a peticiones normales se desvian del comportamiento original, aunque el autor la considera aceptable.
- Las capas `mtp.*` no estan incluidas: la decodificacion especulativa con MTP no funciona.
- El procesador de imagen no se copia en el repositorio (el del base ejecuta codigo personalizado); hay que cargarlo desde `Qwen/Qwen4-35B-A3B` con `trust_remote_code=True`.
- Las cuantizaciones comunitarias (mradermacher) no han sido producidas ni probadas por el autor; las metricas reportadas corresponden al modelo BF16.
- La API gestionada de Oathbreaker sirve un checkpoint abliterado distinto, no estos pesos.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas en la informacion disponible; al eliminar los mecanismos de rechazo es previsible una mayor propension a generar contenido sensible o incorrecto sin advertencia.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF 4-bit oficial: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Cuantizaciones estaticas (mradermacher): https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- Cuantizaciones ponderadas imatrix (mradermacher): https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF
- Repositorio Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Oathbreaker Cloud: https://oathbreaker.ai/cloud
- API del modelo: https://oathbreaker.ai/models/qwen4-35b-a3b-abliterated
- Comparativa de APIs sin censura: https://oathbreaker.ai/compare/uncensored-llm-api-providers
