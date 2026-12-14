# rohitbedse/smollm2-135m-text2sql

## Resumen

smollm2-135m-text2sql es un ajuste fino del modelo SmolLM2-135M-Instruct de HuggingFaceTB, especializado en la traduccion de preguntas en ingles y listas de columnas de tabla a consultas SQLite. Lo desarrolla el usuario rohitbedse y se distribuye bajo licencia Apache 2.0. El modelo resuelve el problema de la generacion de SQL en entornos con recursos muy limitados: al partir de una base de solo 135 millones de parametros, puede ejecutarse en CPU o en GPUs de gama baja sin necesidad de infraestructura dedicada.

La relevancia de este modelo reside en su tamano reducido y su especializacion concreta. Frente a soluciones de text-to-SQL basadas en modelos de decenas de miles de millones de parametros, esta propuesta demuestra que un ajuste fino con LoRA sobre un modelo pequeno puede obtener resultados funcionales (42% de exactitud de ejecucion en una prueba preliminar) en tareas de una sola tabla. Es util como componente ligero en pipelines de automatizacion, prototipado rapido o entornos embebidos donde el coste computacional es critico.

El modelo emplea una arquitectura transformer decoder-only, con los pesos del adaptador LoRA fusionados en los pesos base. Esta entrenado exclusivamente con el dataset WikiSQL (2.000 ejemplos, 1 epoca) y solo soporta ingles. Las cifras de rendimiento publicadas por el autor son preliminares y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parametros totales | 135 millones (modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. Sobre esta base se aplico un ajuste fino supervisado con LoRA (r=16, alpha=32, dropout=0.05) utilizando el dataset Salesforce/wikisql. El entrenamiento consistio en 2.000 ejemplos, 1 epoca, batch size de 16 y tasa de aprendizaje de 5e-4, ejecutado en una GPU T4 de Google Colab. Posteriormente, el adaptador LoRA se fusiono en los pesos del modelo base, de modo que el repositorio contiene un unico conjunto de pesos safetensors listo para inferencia directa con transformers.

No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. El prompt de entrenamiento sigue una plantilla con secciones Instruction, Question y Response, e indica explicitamente que la tabla generada siempre se denomina `"table"`. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal; se trata de un ajuste fino convencional orientado a una tarea concreta.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en ingles y una lista de columnas de tabla.
- Soporte de consultas de una sola tabla (sin JOIN, GROUP BY, ORDER BY ni subconsultas).
- Generacion de texto condicionada por plantilla de prompt (Instruction / Question / Response).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad de agentes ni modos de razonamiento extendido (thinking mode).
- Capacidad multilingue limitada al ingles.
- No dispone de vision ni audio.

## Casos de uso

- Prototipado rapido de interfaces de consulta en lenguaje natural: el modelo puede convertir preguntas de usuario en SQL sobre una unica tabla, lo que permite validar la experiencia de usuario de un asistente de datos antes de invertir en modelos mayores.
- Automatizacion de informes internos: para consultas sencillas sobre tablas de una sola entidad (por ejemplo, listados de empleados o productos), el modelo genera el SQL necesario y reduce el trabajo manual de redaccion de consultas repetitivas.
- Educacion y formacion en SQL: sirve como generador de ejemplos de consultas a partir de enunciados en ingles, util en entornos docentes donde se necesita un modelo ligero que funcione en hardware modesto.
- Integracion en herramientas de BI ligeras: al caber en CPU y tener un consumo minimo, puede desplegarse como microservicio que traduzca preguntas de analistas a consultas SQLite en dashboards de bajo coste.
- Pruebas de regresion de pipelines text-to-SQL: su tamano reducido permite ejecutarlo en CI/CD para validar plantillas de prompt, formateo de salida y manejo de errores sin coste de GPU.
- Filtrado y preprocesado de datos: en tareas donde se requiere generar una consulta simple para extraer un subconjunto de una tabla, el modelo puede actuar como primer paso de un pipeline mayor, con verificacion humana posterior.
- Demostraciones y espacios de Hugging Face: el propio autor publica una demo en Spaces, lo que confirma su viabilidad para despliegues interactivos de bajo coste.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 50 preguntas de test de WikiSQL. El autor advierte que es una prueba preliminar y que las cifras son aproximadas.

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Exact match | 0,0% | 32,0% |
| Exactitud de ejecucion | 0,0% | 42,0% |

Definiciones segun el autor: exact match compara el texto de la consulta ignorando mayusculas y espacios extra; la exactitud de ejecucion comprueba que la consulta devuelve el mismo resultado que la referencia sobre la tabla. El modelo base se evaluo con el mismo formato de prompt, para el que no fue entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision float32 (135 millones de parametros); el repo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el autor entreno en una T4, pero la inferencia cabe en GPUs integradas y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (probado por el autor), text-generation-inference (etiqueta presente en el repo), llama.cpp y Ollama si se convierte a GGUF (no confirmado en la informacion disponible), y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU y de decenas a cientos de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-135m-text2sql | 135 M | no disponible | Text-to-SQL (WikiSQL) | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135 M | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. basados en Llama o CodeLlama) | miles de millones | variable | Text-to-SQL general | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada. La comparacion con SmolLM2-135M-Instruct es directa porque es su modelo base: el ajuste mejora el exact match del 0% al 32% en WikiSQL, a costa de perder capacidades generales de instruccion.

## Limitaciones y advertencias

- Solo genera consultas de una sola tabla: no soporta JOIN, GROUP BY, ORDER BY ni subconsultas.
- Las preguntas deben formularse en ingles; no hay soporte multilingue.
- El propio autor advierte que el modelo falla con frecuencia: la exactitud de ejecucion es del 42% en una prueba de 50 preguntas.
- Riesgo de alucinacion en la generacion de SQL: puede producir columnas o sintaxis inexistentes; debe validarse la consulta antes de ejecutarla.
- No debe ejecutarse con permisos de escritura sobre una base de datos real; el autor lo desaconseja explicitamente.
- Los resultados de benchmarks son preliminares y con una muestra pequena (50 preguntas), por lo que no son concluyentes.
- La tabla generada siempre se denomina `"table"`, lo que limita su integracion en esquemas con nombres de tabla reales sin postprocesado.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse solo con WikiSQL, el modelo hereda los sesgos y la distribucion de ese dataset.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de SmolLM2 conviene revisar las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohitbedse/smollm2-135m-text2sql
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset WikiSQL: https://huggingface.co/datasets/Salesforce/wikisql
- Demo en Spaces: https://huggingface.co/spaces/Harshb11/text2sql-demo
