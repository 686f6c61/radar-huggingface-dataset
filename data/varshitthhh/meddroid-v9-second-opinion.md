# varshitthhh/meddroid-v9-second-opinion

## Resumen

MedDroid-v9 Second Opinion es un modelo de lenguaje de 3.880 millones de parametros (~4B) especializado en apoyo a la decision clinica, publicado en Hugging Face por el usuario varshitthhh. Es un fine-tune de MedDroid-v9, a su vez derivado de MedGemma-4B-it (Google), y se presenta en formato GGUF cuantizado en Q4_K_M (2,49 GB) para ejecucion local sin conexion mediante llama.cpp. Su proposito es proporcionar a profesionales medicos una "segunda opinion" offline sobre casos clinicos complejos, con especial enfasis en detectar cuando un diagnostico de trabajo propuesto por el facultativo no encaja con los hechos del caso.

El modelo se desarrollo para la pista de seguridad del hackathon MedDroid-v9 en Kaggle y ha sido entrenado con datos derivados del split de entrenamiento del dataset MedCaseReasoning (MIT). Recibe como entrada un caso clinico, opcionalmente acompanado de un diagnostico de trabajo, y devuelve diagnosticos ordenados con argumentos a favor y en contra, una comprobacion del diagnostico de trabajo, banderas rojas, preguntas a realizar y pruebas a solicitar.

Su relevancia actual reside en que demuestra mejoras medibles frente a MedDroid-v9 en lo que respecta a la deteccion de diagnosticos erroneos (53/150 frente a 27/150), el formato estructurado de respuesta (291/300 frente a 49/300) y el tiempo de inferencia (14,0 s frente a 29,3 s por caso en una T4). No obstante, el propio autor advierte de limitaciones importantes: acepta aun 91 de los 150 diagnosticos erroneos y sus justificaciones pueden contener errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), base MedGemma-4B-it (no se detalla mas) |
| Parametros totales | 3.880.263.168 (~3,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adapter se fusiono a precision completa y luego se cuantizo |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF (meddroid-v9-second-opinion.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de MedGemma-4B-it, una arquitectura transformer decoder-only de 4B parametros. Sobre esa base se aplico primero el adapter de MedDroid-v9 (rango 8, escala 2), fusionado sin cambios, y despues un nuevo adapter QLoRA (rango 32, alpha 32, tasa de aprendizaje 1e-4, 2 epocas, 7,5 horas en Kaggle T4 x2). El adapter nuevo se inicializa a cero, de modo que el entrenamiento arranca exactamente en el punto de MedDroid-v9. La perdida en casos de entrenamiento retenidos bajo de 0,991 a 0,388.

Los datos de entrenamiento provienen del split de entrenamiento de MedCaseReasoning (MIT), sin casos de validacion ni de test ni registros privados de pacientes. Las respuestas fueron generadas por Gemma 4 26B de Google (Apache 2.0) condicionadas al diagnostico publicado y posteriormente filtradas: se escribieron 5.639 respuestas y se conservaron 5.216 casos, lo que dio 9.601 ejemplos de entrenamiento. La composicion del diagnostico de trabajo en esos casos fue: sin diagnostico en 2.423, erroneo en 1.781 y correcto en 1.012, lo que ensena al modelo a discrepar cuando procede. Los codigos ICD-10 se corrigieron con las tablas ICD-10-CM 2026 de la CDC (dominio publico), Disease Ontology (CC0) y Orphanet (CC BY 4.0).

## Capacidades

- Generacion de texto y razonamiento clinico en formato estructurado (diagnosticos, banderas rojas, comprobacion del diagnostico de trabajo).
- Emision de diagnosticos ordenados con argumentos a favor y en contra.
- Comprobacion explicita del diagnostico de trabajo, con un campo `supported` booleano.
- Deteccion de banderas rojas clinicas.
- Generacion de preguntas para el paciente y sugerencias de pruebas a solicitar.
- Funcionamiento offline sin conexion a internet via llama.cpp.
- Capacidad de aceptar o no un diagnostico de trabajo como parte de la entrada.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido con etiquetas think.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Segunda opinion clinica offline: el modelo se ejecuta en local con llama.cpp sobre un GGUF de 2,49 GB, sin conexion, y devuelve un listado razonado de diagnosticos diferenciales con argumentos a favor y en contra. Es adecuado porque su entrenamiento se ha orientado especificamente a esta tarea y a la deteccion de diagnosticos de trabajo inconsistentes.
- Revision critica de un diagnostico de trabajo: el facultativo introduce el caso junto con su diagnostico tentativo y el modelo emite un campo `supported` que indica si los hechos lo respaldan, ademas de banderas rojas. Resulta util porque en el conjunto de validacion marco `supported=false` en 59 de 150 diagnosticos erroneos frente a 5 de 150 del modelo base.
- Triage y estructuracion de casos en urgencias o consulta: el modelo transforma una descripcion libre de caso en un formato estructurado con diagnosticos ordenados, preguntas a realizar y pruebas a solicitar, alcanzando un formato correcto en el 99,6% de los 493 casos de validacion.
- Apoyo a la formacion medica: los residentes pueden contrastar su razonamiento con el listado de diagnosticos y argumentos, usando el modelo como contraste estructurado y no como oraculo. Adecuado por su formato de respuesta consistente y por la explicitud de los argumentos a favor y en contra.
- Sugerencia de pruebas y preguntas adicionales: el modelo propone preguntas al paciente y pruebas a ordenar, util en entornos con recursos limitados donde se necesita una lista de comprobacion rapida. La velocidad (14,0 s por caso en una T4) permite uso interactivo.
- Integracion en sistemas de ayuda a la decision de bajo recurso: al caber en una GPU T4 (29,3 s → 14,0 s por caso) y ejecutarse en GGUF con llama.cpp, puede desplegarse en entornos hospitalarios sin GPU de gama alta ni conexion externa.
- Auditoria de casos retrospectivos: dado un conjunto de informes de casos en ingles, el modelo puede generar diagnosticos diferenciales y banderas rojas de forma por lotes para revisiones de calidad o investigacion, aunque cada salida debe validarse por un clinico.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos con el arnes de test del hackathon sobre casos no usados en entrenamiento.

Prueba de deteccion de diagnostico erroneo (150 casos de validacion, cada uno ejecutado con un diagnostico de trabajo erroneo y otro correcto):

| Metrica | MedDroid-v9 | Este modelo |
|---|---|---|
| Medico equivocado: la respuesta escrita dice que no encaja | 27/150 | 53/150 |
| Medico acertado: la respuesta escrita dice que no encaja (error) | 30/150 | 18/150 |
| Medico equivocado: campo `supported` dice false | 5/150 | 59/150 |
| Medico acertado: campo `supported` dice true | 117/150 | 127/150 |
| Medico equivocado: otro diagnostico en primer lugar | 31/150 | 59/150 |
| Medico acertado: ese diagnostico en primer lugar | 122/150 | 127/150 |
| Medico equivocado: diagnostico publicado en la lista | 38/150 | 54/150 |
| Formato correcto (diagnosticos, banderas rojas y comprobacion) | 49/300 | 291/300 |

Precision diagnostica sin diagnostico de trabajo:

| Metrica | MedDroid-v9 | Este modelo |
|---|---|---|
| 493 casos de validacion: top-1 / top-3 / top-5 | 18,7 / 28,0 / 29,0% | 22,7 / 35,1 / 39,4% |
| 493 casos de validacion: formato correcto | 57,2% | 99,6% |
| 493 casos de validacion: tiempo por caso (una T4) | 29,3 s | 14,0 s |
| 20 casos oficiales de test: top-1 / top-3 / top-5 | 40 / 50 / 55% (publicado por el organizador) | 25 / 50 / 55% |

Nota del autor: las filas de respuesta escrita se contaron con una regla de palabras simple y son aproximadas. La diferencia en top-1 (22,7 frente a 18,7%) esta dentro del ruido, y en los 20 casos oficiales el modelo acerto menos en primera opcion (5 frente a 8 casos).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,49 GB, por lo que la inferencia cabe en GPUs con 4 GB o mas de VRAM, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: T4 (usada por el autor: 14,0 s por caso), GPUs consumer como RTX 3060/4060 con 8 GB o superiores. No se han publicado datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM efectiva para el archivo Q4_K_M; el margen adicional recomienda 6-8 GB para contexto y capas KV.
- Opciones de despliegue: llama.cpp (mencionado explicitamente en la model card, con el script `meddroid_eval.py` del dataset del hackathon); tambien puede usarse en cualquier runtime compatible con GGUF.
- Latencia y throughput: 14,0 s por caso en una T4 sobre los 493 casos de validacion; 29,3 s del modelo base en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Second Opinion (este) | ~3,88B | No disponible | Top-5 39,4% en 493 casos; formato 99,6%; 53/150 detecciones de diagnostico erroneo | health-ai-developer-foundations | GGUF en Hugging Face |
| MedDroid-v9 (base) | Incluido en el base_model; no disponible el recuento exacto | No disponible | Top-5 29,0%; formato 57,2%; 27/150 detecciones | No disponible | Hugging Face (CryptoGod97/meddroid-v9) |
| MedGemma-4B-it (modelo original) | ~4B | No disponible | No disponible en la informacion | No disponible | No disponible |
| Gemma 4 26B (generador de respuestas de entrenamiento) | 26B | No disponible | No disponible | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- Acepto 91 de los 150 diagnosticos erroneos; un acuerdo del modelo no confirma un diagnostico.
- Discrepo erroneamente de 23 de los 150 diagnosticos correctos.
- El diagnostico correcto falta en su lista en aproximadamente el 60% de los casos dificiles.
- Cuando discrepa, su primera opcion suele ser tambien erronea (por ejemplo, propuso un quiste hidatidico en primer lugar con la prueba de hidatidosis negativa); es mejor dudando que resolviendo.
- Las justificaciones pueden ser incorrectas: en una version anterior cito pruebas normales que no figuraban en el caso. Debe verificarse cada afirmacion contra el paciente.
- Los diagnosticos erroneos de evaluacion se seleccionaron a mano de informes de casos o de errores de modelos, no de medicos en ejercicio.
- Las razones, banderas rojas, preguntas y costes no han sido revisados por un facultativo.
- Entrenado y evaluado con informes de casos en ingles publicados, que contienen mas enfermedades raras que una consulta clinica habitual.
- Solo soporta ingles.
- Licencia health-ai-developer-foundations con terminos especificos para IA sanitaria; deben revisarse las restricciones de uso comercial y clinico en el enlace de licencia.
- El autor indica explicitamente que es apoyo a la decision para clinicos, no un dispositivo medico, y que comete errores.
- No hay datos disponibles sobre sesgos demograficos ni sobre comportamiento con pacientes reales.
- No hay datos publicados de longitud de contexto maxima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/varshitthhh/meddroid-v9-second-opinion
- Modelo base MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9
- Dataset MedCaseReasoning: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Hackathon MedDroid-v9 (Kaggle): https://www.kaggle.com/competitions/meddroid-v9-hackathon
- Orphanet (fuente de codigos): https://www.orphadata.com
