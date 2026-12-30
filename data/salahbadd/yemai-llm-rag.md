# salahbadd/yemai-llm-rag

## Resumen

YemAI LLM + RAG v1.0.0 es un sistema de generacion aumentada por recuperacion (RAG) para preguntas sobre embarazo, parto, lactancia, nutricion infantil y salud infantil, con respuestas en darija argelina en escritura arabe. Lo desarrolla el autor de Hugging Face `salahbadd` como prototipo academico del curso de PLN de la ENSIA. El nucleo generativo es un adaptador LoRA de rango 16 (122,4 millones de parametros entrenables) sobre el modelo base `google/gemma-4-31B-it`, acompanado de una base de conocimiento de 3.875 pasajes, recuperacion hibrida BM25 + densa + preguntas generadas, reranking y reglas de seguridad.

El repositorio no contiene solo el adaptador: incluye la base de conocimiento, el pipeline de recuperacion, los prompts, las reglas de escalado por signos de peligro y una interfaz Python. El autor advierte explicitamente de que cargar solo el adaptador produce un Gemma ajustado a darija sin evidencia, sin comprobacion de citas y sin guardas de respuesta, por lo que las aplicaciones deben usar el sistema completo.

Estado declarado: candidato de integracion interna. No ha sido validado por personal clinico ni por un panel de hablantes nativos, y no debe ofrecerse al publico sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con adaptador LoRA sobre capas de atencion y MLP de las 60 capas de lenguaje |
| Parametros totales | Modelo base de 31B (aproximadamente); adaptador LoRA de 122,4 M de parametros en 820 tensores |
| Parametros activos | No aplica (no es MoE); el adaptador entrena 122,4 M |
| Longitud de contexto | Limite de prompt de 6.000 tokens; entrenamiento con longitud maxima de 1.536 tokens |
| Tipos de cuantizacion | 4-bit nf4 con doble cuantizacion (bitsandbytes), computo en bf16 |
| Idiomas soportados | Arabe estandar (`ar`), darija argelina (`arq`, en escritura arabe y arabizi), frances (`fr`); entradas tambien mixtas frances-darija |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se descarga por separado |

Componentes del sistema RAG:

| Componente | Valor |
|---|---|
| Modelo base | `google/gemma-4-31B-it` (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`) |
| Adaptador | LoRA rango 16, alpha 32, dropout 0,05, 820 tensores, sin tokens nuevos ni `modules_to_save` |
| Entrenamiento | QLoRA, 3.096 filas sinteticas de pregunta-respuesta en darija ligadas a pasajes, 2 epocas, 386 pasos, LR 1e-4, semilla 14 |
| Decodificacion | Greedy, maximo 300 tokens nuevos |
| Embeddings | `BAAI/bge-m3` (revision `5617a9f61b028005a4858fdac845db406aefb181`) |
| Reranker | `BAAI/bge-reranker-v2-m3` (revision `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`) |
| Fusion | BM25 peso 0,8; densa 1,0; preguntas generadas 1,1; 40 candidatos por canal; los 20 mejores se rererankean |
| Pasajes finales | 5 a 9 pasajes, con un maximo de 2 a 4 por documento |
| Reescritura de consulta por LLM | Ninguna |

Base de conocimiento: 3.875 pasajes en 1.209 secciones procedentes de 19 documentos (Ministerio de Salud de Argelia e INSP, UNICEF, HAS/ANAES, CDC, entre otros) mas 40 pasajes de tarjetas de datos. Distribucion por idioma: 2.803 en frances, 811 en arabe, 245 mixtos y 16 en ingles. Cada seccion incluye preguntas generadas por un modelo de lenguaje en darija, arabizi, frances y arabe estandar que sirven unicamente para la busqueda.

## Arquitectura y entrenamiento

El pipeline combina reglas de deteccion de signos de peligro con un recuperador hibrido de tres canales: BM25 sobre pasajes y preguntas generadas, busqueda densa BGE-M3 sobre pasajes y busqueda densa BGE-M3 sobre preguntas generadas. Los resultados se fusionan por rango ponderado, se rererankean con `bge-reranker-v2-m3` aplicando una bonificacion menor a fuentes argelinas, y se seleccionan entre 5 y 9 pasajes (maximo 2 a 4 por documento). El prompt final incluye pasajes numerados y los dos ultimos turnos de conversacion, y se envia al modelo base Gemma 4 de 31B en 4 bits con el adaptador LoRA activo.

Tras la generacion, un guard comprueba el rango de citas, la aparicion de dosis inventadas y numeros de telefono. Si alguna regla de signos de peligro se dispara, el mensaje de escalado se emite primero (derivacion al hospital o al 14, Proteccion Civil). El adaptador se entreno con QLoRA sobre 3.096 filas sinteticas de pregunta-respuesta en darija vinculadas a pasajes, durante 2 epocas y 386 pasos, con tasa de aprendizaje 1e-4 y longitud maxima de 1.536 tokens. No se anaden tokens nuevos al vocabulario ni se usa `modules_to_save`.

## Capacidades

- Generacion de texto en darija argelina en escritura arabe a partir de fuentes citadas y numeradas.
- Acepta entradas en darija en escritura arabe, arabizi (`wach nakol f lhaml?`), frances mezclado con darija, frances y arabe estandar.
- Recuperacion aumentada sobre una base de 3.875 pasajes con citas verificadas por rango.
- Deteccion de signos de peligro con mensaje de escalado prioritario hacia hospitales o el 14.
- Manejo de conversaciones multi-turno con los dos ultimos turnos en el prompt.
- Limpieza de consulta, gestion de preguntas de seguimiento, division de preguntas y expansion de terminos frances/arabe.
- Guarda de salida contra dosis inventadas y numeros de telefono no verificados.
- Interfaz Python con modo `mock=True` para probar la interfaz sin GPU.
- No se declara soporte de tool calling, function calling, agentes ni vision.

## Casos de uso

- Informacion sobre nutricion en el embarazo en darija: el sistema recupera pasajes de documentos del Ministerio de Salud e INSP y responde con citas numeradas, util como material de consulta en centros de salud primaria.
- Atencion sobre lactancia y alimentacion infantil: el recuperador combina BM25 y busqueda densa sobre 3.875 pasajes, de modo que las respuestas sobre introduccion de alimentos o frecuencia de tomas quedan ancladas en fuentes identificables.
- Escalado de signos de peligro: las reglas previas al modelo detectan sintomas criticos y emiten primero el mensaje de derivacion al 14 o al hospital, lo que sirve como capa de seguridad en aplicaciones de triaje informativo.
- Integracion en aplicaciones de salud comunitaria: el paquete incluye `INTEGRATION.md`, prompts, reglas y una interfaz Python, lo que permite a un equipo con un L40S o GPU equivalente montar el sistema completo en lugar de solo el adaptador.
- Evaluacion academica de RAG multilingue: permite comparar el efecto de la fusion de rangos, el reranking y la bonificacion a fuentes locales sobre un dominio concreto, con 268 peticiones de desarrollo registradas.
- Generacion de preguntas de busqueda en cuatro variedades linguisticas: las preguntas generadas en darija, arabizi, frances y arabe estandar se usan para ampliar la recuperacion en un escenario con usuarios que escriben en registros mezclados.
- Demostracion docente del curso de PLN de la ENSIA: el modo `mock=True` permite mostrar la interfaz sin GPU, mientras que las pruebas reales requieren una GPU con soporte bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Mediciones de rendimiento operativo publicadas por el autor (GPU NVIDIA L40S):

| Medicion | Valor |
|---|---|
| Memoria GPU tras cargar | 17,9 GiB |
| Memoria GPU con prompt de 4.445 tokens | 22,6 GiB asignados; 23,7 GiB de dispositivo |
| Tokens del prompt en desarrollo | Mediana 1.343; maximo 2.190 en 268 peticiones |
| Tiempo de carga | 235 s (una medicion, disco de red, solo generador) |
| Tiempo de generacion | 8,7 s para 85 tokens; 19,0 s para 176 tokens (una peticion) |
| Recuperacion en CPU | No medida por separado |

## Requisitos de hardware

- GPU: una NVIDIA con soporte bf16, minimo 24 GB y 32 GB o mas recomendado. El autor indica que nunca se probo una tarjeta de 24 GB.
- Memoria GPU tras carga: 17,9 GiB medidos en L40S; 22,6 GiB asignados con un prompt de 4.445 tokens.
- RAM: 32 GB (estimacion).
- Disco: unos 70 GB en total: 63 GB del modelo base, 2,3 GB por cada modelo de recuperacion y 0,5 GB de este repositorio.
- No se conoce si cabe en GPU de consumo; con 24 GB como minimo declarado, tarjetas como RTX 4090 quedan en el limite no verificado.
- No funciona en CPU ni en hardware Apple. La interfaz puede probarse con `mock=True`.
- Sistema probado: Linux x86_64, Ubuntu 22.04, Python 3.11.11, driver 580.82.07, torch 2.14.0 para CUDA 13.0.
- Opciones de despliegue: la interfaz Python del repositorio con bitsandbytes 4-bit; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia: 8,7 s para 85 tokens y 19,0 s para 176 tokens en L40S, sin contar la recuperacion en CPU.
- Acceso: el repositorio es privado y requiere `hf auth login`; los tres modelos externos eran publicos y sin gating el 30 de diciembre de 2026.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni comparaciones con otros sistemas de RAG o modelos ajustados a darija.

## Limitaciones y advertencias

- Prototipo academico sin validacion clinica ni revision por hablantes nativos; no debe ofrecerse al publico sin supervision.
- No es apto para diagnostico, dosis de medicamentos, triaje sin supervision ni para sustituir a un medico o matrona.
- Cargar solo el adaptador no proporciona evidencia, comprobacion de citas, reglas de escalado ni guarda de respuesta: hay que usar el sistema completo.
- Riesgo de alucinacion mitigado por citas y guardas, pero no eliminado; el guard solo comprueba rango de citas, dosis inventadas y numeros de telefono.
- El adaptador se entreno con 3.096 filas sinteticas, no con datos clinicos revisados.
- El contexto de entrenamiento es de 1.536 tokens, muy inferior al limite de prompt de 6.000 tokens, lo que puede afectar a prompts largos.
- Licencia no disponible: no se aclaran las condiciones de uso comercial ni la redistribucion del adaptador o del modelo base.
- La recuperacion solo devuelve pasajes en frances, arabe, mixtos e ingles; el catalogo de documentos es limitado (19 documentos y 40 tarjetas de datos).
- Salida unicamente en darija con escritura arabe, aunque la entrada admita frances y arabe estandar.
- Dependencia de acceso privado al repositorio y de descargas externas de 63 GB para el modelo base.
- No se ha medido la latencia de la recuperacion en CPU, que se suma a los tiempos de generacion.
- El autor no ha probado el sistema en tarjetas de 24 GB ni en GPU de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/salahbadd/yemai-llm-rag
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo de embeddings: https://huggingface.co/BAAI/bge-m3
- Reranker: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Documentacion en el repositorio citada en la model card: `INTEGRATION.md`, `MODEL_LIMITATIONS.md`, `docs/architecture.md`, `docs/configuration.md`, `docs/troubleshooting.md`
