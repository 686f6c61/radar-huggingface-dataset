# Parranasian-Parrapeero/pitwall-sql-qwen2.5-coder-1.5b-qlora

## Resumen

`pitwall-sql-qwen2.5-coder-1.5b-qlora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct` que convierte preguntas en lenguaje natural sobre Fórmula 1 en una única consulta SQL de solo lectura (dialecto PostgreSQL) sobre el esquema de la base de datos Pit Wall, construida con datos de OpenF1. Lo publica el usuario `Parranasian-Parrapeero` dentro del proyecto `pitwall-sql`, y la ficha del repositorio lo identifica como versión v1 (PW-24 en la comparativa de test).

El modelo no es un modelo generalista: es un especialista estrecho, de 1.500 millones de parámetros de base con un adaptador LoRA de rango 16, pensado para un único esquema y un estilo de preguntas concreto. Su relevancia está en la eficiencia: con 520 pasos de entrenamiento (1 época), unos 8.312 ejemplos y 193 minutos en una única Tesla T4, consigue un 99,8 % de exactitud de ejecución en el conjunto de validación de 977 preguntas y un 94,2 % en el split de test de 2.016 preguntas, frente al 1,5 % del mismo modelo base sin adaptador y al 31,0 % de un modelo prompteado de 7B.

La utilidad práctica es acotada pero clara: permite desplegar un asistente text-to-SQL específico de F1 con requisitos de hardware mínimos (cabe en una GPU de consumo e incluso en CPU con una cuantización Q4_K_M, donde mide un 86,7 % de exactitud en una muestra estratificada de 150 preguntas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA; QLoRA en entrenamiento (base en 4-bit NF4) |
| Parametros totales | 1,5B en el modelo base; el adaptador es LoRA de rango 16 sobre 7 tipos de proyección (tamaño del repo: 0,7 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento se hizo con longitud máxima de 3.072 tokens |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4; el autor reporta resultados con adaptador en Q4_K_M GGUF sobre llama.cpp |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (el proyecto declara además uso educativo, de investigación y fan no comercial por los datos de OpenF1) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el autor menciona también exportación a GGUF Q4_K_M |

Datos de entrenamiento proporcionados por el autor:

| Hiperparametro | Valor |
|---|---|
| Modelo base (commit) | `Qwen/Qwen2.5-Coder-1.5B-Instruct` en `e3b23484d3a9a85090a66068cd8396cc015c3637` |
| Metodo | QLoRA + TRL SFT, pérdida solo sobre el SQL generado |
| LoRA | r=16, alpha=32, dropout=0.05, 7 tipos de proyección |
| Ejemplos | 8.312 de entrenamiento, 977 de validación |
| Pasos | 520 (1,0 época) |
| Batch efectivo | 16 |
| Learning rate | 0,0002, cosine, warmup del 5 % |
| Longitud maxima | 3.072 tokens |
| Hardware | 1 × Tesla T4 (CUDA 13.0), fp16 |
| Duracion | 193 minutos |
| Loss | train 0,0163; validación de 0,0057 (paso 100) a 0,0001 (paso 520) |
| Librerias | torch 2.11.0+cu130, transformers 5.27.1, peft 0.22.0, trl 1.20.0, accelerate 1.16.0, bitsandbytes 0.51.0, datasets 5.2.0 |
| Semilla | 42 |
| Reproducibilidad | `pitwall-sql 0.2.1`, commit `39549ab33762be663736cd4a0edf88f579e7ea15`; `manifest.json` en el repo |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1,5B parámetros (familia Qwen2.5-Coder, sesgada a código y con soporte de plantilla de chat tipo instruct). Sobre él se aplica un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05 sobre 7 tipos de proyección, entrenado con QLoRA (base cuantizada a 4-bit NF4 con bitsandbytes) mediante TRL SFT. La pérdida se calcula únicamente sobre la respuesta SQL, de modo que el adaptador se especializa en el mapeo pregunta-esquema-consulta y no en la parte instruccional, que ya viene resuelta por el modelo base instruct.

El conjunto de datos, denominado PW-23 en el proyecto, contiene 8.312 ejemplos de entrenamiento y 977 de validación generados a partir del esquema Pit Wall (datos de OpenF1 de las temporadas 2023 a 2026) y de plantillas de preguntas. El entrenamiento se ejecutó durante 520 pasos (una época) con batch efectivo 16, longitud máxima de 3.072 tokens y optimización cosine con warmup del 5 %. No se menciona RLHF ni DPO. El adaptador depende de un prompt muy concreto (versión 1): un mensaje de sistema con instrucciones y el esquema completo, seguido de la pregunta; el paquete `pitwall_sql.prompt` contiene la función `messages(question)` que lo construye y `extract_sql` para aislar la consulta generada.

## Capacidades

- Traducción de preguntas en inglés sobre Fórmula 1 a una consulta SQL de solo lectura en dialecto PostgreSQL sobre el esquema Pit Wall.
- Cobertura verificada de nueve categorías de consulta: banderas (`flags`), parrilla (`grid`), neutralizaciones (`neutralisations`), ritmo de carrera (`pace`), paradas (`pit_stops`), resultados (`results`), temporada (`season`), neumáticos (`tyres`) y meteorología (`weather`).
- Generación de consultas seguras: el 100 % de las 977 salidas de validación resultaron SQL válido y seguro según la evaluación del autor.
- Integración con la librería de seguridad `pitwall_sql.safety.check`, que debe ejecutarse antes de cualquier consulta.
- Funcionamiento en formato conversacional (pipeline `text-generation`, template instruct del modelo base).
- No dispone de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento extendido; no es un agente autónomo.
- Multilingüe limitado: entrenado y evaluado únicamente en inglés.

## Casos de uso

- Consulta de resultados históricos: un cuadro de mando que responde "¿Quién ganó el Gran Premio de Mónaco de 2026?" traduciendo la pregunta a SQL sobre la tabla de resultados; la exactitud de ejecución del 99,1 % en la categoría `results` (224 preguntas) respalda este uso siempre que la pregunta separe cerca de la plantilla de entrenamiento.
- Análisis de ritmo de carrera: generar consultas que agreguen tiempos por vuelta y piloto (categoría `pace`, 238 preguntas, 100 % de exactitud) para alimentar gráficos o informes de ingeniería.
- Estadísticas de paradas en boxes: responder cuántas paradas hubo, duraciones medias o estrategias por equipo a partir de la categoría `pit_stops` (118 preguntas, 100 %), útil para contenido editorial y análisis tácticos.
- Informes meteorológicos por sesión: consultas sobre condiciones de pista y tiempo a partir de la categoría `weather` (48 preguntas, 100 %), integrables en un pipeline de resúmenes previos a la carrera.
- Asistente conversacional para fanáticos: bot de chat que recibe preguntas en lenguaje natural y devuelve la respuesta ejecutando la consulta generada con un rol de base de datos de solo lectura, con la verificación `pitwall_sql.safety.check` como paso obligatorio previo.
- Despliegue al borde o en equipos modestos: con la versión GGUF Q4_K_M en llama.cpp sobre CPU consigue un 86,7 % de exactitud en la muestra de 150 preguntas, por lo que es viable en portátiles o servidores pequeños para demos y prototipos.
- Punto de partida para nuevos esquemas: el autor indica que sobre otro esquema haría falta reentrenar; el flujo de QLoRA documentado (1 época, 193 minutos en T4, 8.312 ejemplos) sirve como receta reproducible para adaptar el modelo a dominios similares.

## Benchmarks y rendimiento

El autor publica dos bloques de evaluación: validación (997 preguntas del mismo dominio de plantillas) y un split de test retenido de 2.016 preguntas con carreras y tres plantillas no vistas en entrenamiento.

Validación (977 preguntas, 4-bit en T4, decodificación greedy):

| Metrica | Valor |
|---|---|
| SQL válido y seguro | 100,0 % |
| Exact match | 99,8 % |
| Exactitud de ejecución | 99,8 % |

Exactitud de ejecución por categoría en validación:

| Categoria | Exactitud |
|---|---|
| flags | 100,0 % de 62 |
| grid | 100,0 % de 80 |
| neutralisations | 100,0 % de 46 |
| pace | 100,0 % de 238 |
| pit_stops | 100,0 % de 118 |
| results | 99,1 % de 224 |
| season | 100,0 % de 43 |
| tyres | 100,0 % de 118 |
| weather | 100,0 % de 48 |

Comparativa en el split de test (2.016 preguntas retenidas; intervalos de Wilson al 95 %):

| Sistema | Preguntas | Exactitud de ejecución | En la muestra de 150 |
|---|---|---|---|
| Qwen2.5-Coder-1.5B + adaptador QLoRA (PW-24) | 2.016 | 94,2 % (93,1 % a 95,1 %) | 94,0 % (89,0 % a 96,8 %) |
| Qwen2.5-Coder-1.5B con prompt, sin adaptador | 2.016 | 1,5 % (1,1 % a 2,2 %) | 2,0 % (0,7 % a 5,7 %) |
| Qwen2.5-Coder-7B con prompt y 3 ejemplos | 2.016 | 31,0 % (29,0 % a 33,1 %) | 34,0 % (26,9 % a 41,9 %) |
| 1.5B afinado, GGUF Q4_K_M en llama.cpp sobre CPU | 150 | — | 86,7 % (80,3 % a 91,2 %) |

Los datos de latencia, coste y análisis de errores se remiten al repositorio GitHub del proyecto; no se incluyen cifras concretas en la información disponible.

## Requisitos de hardware

- Inferencia con el adaptador PEFT sin cuantizar (sobre base fp16): aproximadamente 3 GB de VRAM más el overhead de contexto; no hay cifra oficial publicada por el autor en la ficha, la estimación se deriva de los 1,5B parámetros.
- Con la base cuantizada en 4-bit NF4 (formato usado en entrenamiento y evaluación del autor): en torno a 1-1,5 GB de VRAM, según el mismo tipo de estimación.
- GGUF Q4_K_M reportado por el autor: ejecutable en CPU con llama.cpp; no se especifican requisitos concretos de RAM ni de procesador.
- GPU recomendadas por el autor: una única Tesla T4 (16 GB) bastó para entrenar en 193 minutos con fp16. Para inferencia, cualquier GPU de inferencia con ≥ 4-6 GB de VRAM es suficiente; una RTX 4090 (24 GB) o A100/H100 quedan ampliamente sobredimensionadas para este tamaño.
- Cabe en GPU de consumo (RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090) y, con cuantización Q4_K_M, incluso en CPU; el autor reporta 86,7 % de exactitud en esa configuración sobre una muestra de 150 preguntas.
- Opciones de despliegue: PEFT + transformers (código de ejemplo en la model card), llama.cpp con el GGUF Q4_K_M, y por transparencia del modelo base cualquier servidor compatible con modelos de 1,5B tipo vLLM u Ollama, aunque el autor solo ha documentado transformers y llama.cpp.
- Latencia y throughput: no disponibles. La evaluaciÃ³n se hizo con decodificación greedy y `max_new_tokens=320`, sin cifras de velocidad publicadas en la información disponible.

## Comparativa con modelos similares

La comparativa más directa es la publicada por el autor en el split de test:

| Modelo / configuracion | Parametros | Contexto | Exactitud de ejecucion (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pitwall-sql-qwen2.5-coder-1.5b-qlora (este modelo) | 1,5B base + adaptador LoRA r=16 | no disponible (entrenado a 3.072) | 94,2 % (2.016 preguntas) | Apache-2.0 | Hugging Face, adaptador PEFT safetensors |
| Qwen2.5-Coder-1.5B-Instruct con prompt, sin adaptador | 1,5B | no disponible | 1,5 % (2.016 preguntas) | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B con prompt y 3 ejemplos | 7B | no disponible | 31,0 % (2.016 preguntas) | Apache-2.0 | Hugging Face |
| 1.5B afinado, GGUF Q4_K_M en llama.cpp sobre CPU | 1,5B | no disponible | 86,7 % (muestra de 150) | Apache-2.0 | GGUF |

No se dispone de comparación con otros sistemas text-to-SQL generalistas (como modelos de la familia T5-SQL, CodeLlama o variantes de 7B afinadas) porque la información proporcionada no incluye esos datos.

## Limitaciones y advertencias

- Conoce una única base de datos: el esquema Pit Wall (datos de OpenF1, temporadas 2023 a 2026) en dialecto PostgreSQL. Sobre cualquier otro esquema habría que reentrenar.
- Solo funciona con el prompt exacto (versión 1) con el que se entrenó: mensaje de sistema con instrucciones y esquema, seguido de la pregunta. Cualquier variante del prompt degrada el resultado.
- Está entrenado sobre plantillas de preguntas; formulaciones alejadas de esas plantillas son menos fiables. El autor advierte explícitamente de que el split de test proviene de las mismas plantillas, de modo que la cifra del 94,2 % es in-domain.
- Sesgos concretos: no se documentan sesgos demográficos ni sociales en la ficha; sí un sesgo de dominio (preguntas de F1 con marcos de plantilla) y un sesgo de idioma (inglés únicamente).
- Riesgo de alucinación: la ficha no lo analiza en detalle, pero al ser un generador de SQL, una consulta sintácticamente válida puede devolver filas incorrectas; el autor recomienda verificar las respuestas antes de confiar en ellas.
- Restricciones de licencia: el adaptador es Apache-2.0, pero se construye sobre datos de OpenF1, que la propia documentación describe como destinados a uso educativo, de investigación y fan no comercial. El proyecto es no oficial y no está asociado con la Fórmula 1 ni con la FIA; F1 y FORMULA 1 son marcas registradas de Formula One Licensing B.V.
- Seguridad: el autor exige pasar cada consulta generada por `pitwall_sql.safety.check` y ejecutarla con un rol de base de datos de solo lectura; no debe conectarse a una base de datos de producción sin ese filtro.
- En producción hay que tener en cuenta que las métricas se midieron con 4-bit NF4 en T4, decodificación greedy y un prompt fijo; desviarse de esa configuración puede alterar el rendimiento sin datos publicados de sensibilidad.
- El repo tiene 0 descargas y 1 me gusta en el momento de la consulta, y la última actualización es del 30 de diciembre de 2026: es un proyecto joven, sin validación de terceros en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Parranasian-Parrapeero/pitwall-sql-qwen2.5-coder-1.5b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio del proyecto (`pitwall-sql`): https://github.com/Dawoodikram482/pitwall-sql
- Resultados del split de test: https://github.com/Dawoodikram482/pitwall-sql/blob/main/results/test/README.md
- Repositorio de datos/servidor histórico citado en la ficha (`agent-avenger`): https://github.com/Dawoodikram482/agent-avenger
- Datos de OpenF1: https://openf1.org
