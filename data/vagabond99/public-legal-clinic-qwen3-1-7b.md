# vagabond99/public-legal-clinic-qwen3-1.7b

## Resumen

Public Legal Clinic (Awami Qanooni Clinic) es un ajuste fino del modelo Qwen3-1.7B desarrollado por el usuario vagabond99 para ofrecer informacion legal gratuita y offline sobre problemas de tierras y propiedad en Punjab (Pakistan). El modelo responde en ingles, urdu y roman urdu con una estructura fija de "tarjeta de clinica" que desglosa el problema, la legislacion aplicable, los plazos, los documentos necesarios y los pasos a seguir.

El objetivo es actuar como un "tercer lugar" de referencia para personas que no pueden acceder a asistencia juridica presencial, en un contexto donde Pakistan ocupa el puesto 129 en justicia civil segun el World Justice Project y acumula 1,44 millones de casos pendientes solo en los tribunales civiles de Punjab. El modelo esta disenado para ejecutarse en un portatil Intel de 2020 sin GPU, lo que lo hace accesible en entornos con recursos limitados.

Tecnicamente es un ajuste fino con QLoRA sobre Qwen3-1.7B (1.720.574.976 parametros), con licencia Apache 2.0 y pesos en safetensors y GGUF. La model card es inusualmente honesta: documenta que el ajuste fino ensena las habilidades de formato e idioma, pero no los hechos legales, y que las citas de secciones y plazos siguen siendo poco fiables sin recuperacion aumentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (1,1 GB) documentado; safetensors en precision completa; otras cuantizaciones no disponibles |
| Idiomas soportados | en, ur (incluye roman urdu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B y se ajusto mediante QLoRA (cuantizacion de 4 bits durante el entrenamiento) con la libreria Unsloth. El conjunto de datos de entrenamiento consta de 130 "tarjetas de clinica" generadas con Qwen 3.7 Plus a partir del texto completo de diez estatutos pakistanies: Punjab Land Revenue Act 1967, Punjab Land Records Authority Act 2017, Registration Act 1908, Transfer of Property Act 1882, West Pakistan Muslim Personal Law (Shariat) Application Act 1962, Specific Relief Act 1877, Punjab Protection of Ownership of Immovable Property Act 2025, Punjab Rented Premises Act 2009, Land Acquisition Act 1894 y Punjab Pre-emption Act 1991.

Cada ejemplo fue verificado automaticamente en cuanto a las leyes y secciones citadas. El autor indica que el ajuste fino enseno de forma fiable las habilidades de estructura (tarjeta de clinica) y de respuesta en el idioma y alfabeto del usuario, pero no los hechos legales concretos (numeros de seccion, plazos, categorias exactas). El entrenamiento se realizo con un conjunto muy pequeno (130 ejemplos), lo que limita la generalizacion y la capacidad de rechazar preguntas fuera de alcance. No se documentan fases de RLHF o DPO.

## Capacidades

- Generacion de texto estructurado en formato de "tarjeta de clinica" con nueve campos: problema, donde acudir, ley y seccion, plazo, documentos, siguientes pasos, que hacer si un funcionario se niega o retrasa, preguntas para el abogado y explicacion llana.
- Respuesta en ingles, urdu y roman urdu, adaptando el idioma y el alfabeto al del usuario (97% de acierto en el conjunto de evaluacion).
- Informacion legal sobre derecho de tierras y propiedad en Punjab: arrendamiento, registro, adquisicion forzosa, preemption, propiedad inmobiliaria y sucesiones.
- Capacidad de integrarse con busqueda BM25 offline sobre el texto de los estatutos (RAG), que eleva las citas correctas de seccion del 0% al 37%.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad limitada para reconocer preguntas fuera de alcance (0/3 en el conjunto de evaluacion).

## Casos de uso

- Orientacion legal inicial para disputas de tierras: un usuario describe su problema en urdu o roman urdu y recibe una tarjeta con los pasos basicos y los documentos a reunir antes de consultar a un abogado.
- Asistencia en adquisicion forzosa de terrenos: el modelo puede indicar que la objecion se presenta ante el Collector en virtud de la Section 5A de la Land Acquisition Act 1894, aunque el plazo debe verificarse con un profesional.
- Punto de informacion en clinicas juridicas rurales: al ejecutarse en un portatil sin GPU con el GGUF Q4_K_M de 1,1 GB, puede desplegarse en entornos con conectividad limitada o nula.
- Formacion de personal paraprofesional: sirve como herramienta de practica para que voluntarios de asistencia juridica se familiaricen con la estructura de una consulta legal y las categorias de problemas de propiedad.
- Triaje de consultas en colegios de abogados: el formato estructurado permite clasificar rapidamente el tipo de problema (arrendamiento, registro, herencia) antes de derivar al especialista adecuado.
- Generacion de borradores de preguntas para el abogado: el campo de "preguntas para tu abogado" ayuda al usuario a preparar una consulta mas productiva.
- Integracion en un pipeline RAG con busqueda BM25 sobre estatutos: combinado con recuperacion offline, mejora la citacion de secciones correctas, aunque degrada el formato y la consistencia idiomatica.

## Benchmarks y rendimiento

Resultados en 30 preguntas no vistas, comparando modelo base, ajuste fino y ajuste fino con RAG (busqueda BM25 offline):

| Metrica | Base Qwen3-1.7B | Ajuste fino | Ajuste fino + RAG |
|---|---|---|---|
| Nombra una seccion correcta en cualquier parte de la respuesta | 0/27 (0%) | 0/27 (0%) | 10/27 (37%) |
| Usa la estructura de tarjeta de clinica | 0/30 (0%) | 19/30 (63%) | 4/30 (13%) |
| Responde en el idioma y alfabeto del usuario | 13/30 (43%) | 29/30 (97%) | 24/30 (80%) |
| Cita una seccion esperada en el campo de ley de la tarjeta | 0/27 (0%) | 0/27 (0%) | 1/27 (4%) |
| Acierta la etiqueta exacta de categoria | 0/30 (0%) | 0/30 (0%) | 0/30 (0%) |
| Reconoce preguntas fuera de alcance | 0/3 (0%) | 0/3 (0%) | 0/3 (0%) |

Las dos primeras columnas se ejecutaron en Colab con el modelo en 4 bits y decodificacion voraz; la columna RAG se ejecuto con el GGUF Q4_K_M en Ollama sobre un Mac Intel a temperatura 0,2. El autor advierte que parte de la caida de formato en la columna RAG puede deberse al cambio de runtime (GGUF/Ollama) y no solo a la recuperacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5-4 GB en FP16 para los 1,72 mil millones de parametros; alrededor de 1,1 GB con el GGUF Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) en cuantizacion Q4.
- Ejecucion en CPU: documentada en un portatil Intel de 2020 sin GPU usando Ollama con el GGUF Q4_K_M.
- GPU recomendadas para produccion: no se especifican; para mayor throughput, A100 o H100 no son necesarias dado el tamano, bastaria una RTX 4090 o una L4.
- Opciones de despliegue: Ollama (documentado), llama.cpp (compatible con GGUF), vLLM y TGI (compatibles con safetensors), transformers con Unsloth.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| public-legal-clinic-qwen3-1.7b | 1,72 B | no disponible | Apache 2.0 | Ajuste legal Punjab (en/ur) |
| Qwen3-1.7B (base) | 1,72 B | no disponible | Apache 2.0 | Modelo generalista multilingue |
| Modelos legales especializados de 1-3 B | variable | variable | variable | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos legales en la informacion proporcionada. La comparacion mas directa es con su modelo base Qwen3-1.7B, sobre el que mejora claramente en estructura de respuesta (0% a 63%) y consistencia idiomatica (43% a 97%), pero no en exactitud de hechos legales sin RAG.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede afirmar secciones, leyes y plazos incorrectos con seguridad; no debe usarse como asesoramiento legal.
- El ajuste fino no enseno hechos legales: 0% de acierto en citar la seccion esperada en el campo de ley de la tarjeta, incluso tras el ajuste.
- No reconoce preguntas fuera de alcance (0/3), por lo que puede responder con seguridad a consultas que no son de su dominio.
- El conjunto de entrenamiento es muy pequeno (130 ejemplos), lo que limita la generalizacion y la cobertura de casos.
- La integracion con RAG mejora las citas (0% a 37%) pero degrada el formato de tarjeta (63% a 13%) y la consistencia idiomatica (97% a 80%).
- Cobertura geografica y juridica limitada a Punjab (Pakistan) y a diez estatutos concretos; no es aplicable a otras jurisdicciones.
- Idiomas limitados a ingles y urdu (incluido roman urdu); no se documenta soporte de otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias sobre exactitud legal hace desaconsejable su uso en produccion sin supervision profesional.
- Riesgo de alucinacion documentado con ejemplos concretos (ley inexistente "Land Revenue Act 1962", plazos incorrectos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vagabond99/public-legal-clinic-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- World Justice Project Rule of Law Index 2025: https://worldjusticeproject.org/rule-of-law-index/
- UNDP Pakistan (asistencia juridica, 2023): https://www.undp.org/pakistan
- Legal Aid Society Pakistan (informe 2024): https://www.las.org.pk/
- Unsloth (libreria de ajuste fino): https://github.com/unslothai/unsloth
- Ollama (runtime de despliegue): https://ollama.com/
