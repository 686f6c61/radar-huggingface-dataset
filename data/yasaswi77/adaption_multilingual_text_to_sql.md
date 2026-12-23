# Yasaswi77/adaption_multilingual_text_to_sql

## Resumen

El modelo `Yasaswi77/adaption_multilingual_text_to_sql` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-4B-Base` que convierte preguntas en inglés, hindi, tamil y telugu en una única consulta SQLite de solo lectura de tipo `SELECT`. Lo desarrolla Yasaswi77 en el marco de la Adaptive Intelligence Challenge de Adaption Labs (HackCulture), empleando la herramienta AutoScientist de Adaption para el entrenamiento supervisado y Expand para la traducción de las preguntas del conjunto de datos.

El problema que resuelve es concreto: los modelos base tienden a copiar palabras traducidas al SQL (por ejemplo, valores escritos en escritura devanagari, tamil o telugu dentro de una cláusula `WHERE`), mientras que las bases de datos reales almacenan los valores en inglés. El adaptador corrige ese comportamiento y mejora la precisión de ejecución en las cuatro lenguas.

Con 4.000 millones de parámetros en el modelo base, una ventana de contexto no especificada en la información disponible y licencia Apache 2.0, el adaptador es relevante porque demuestra que un ajuste LoRA de bajo coste (rango 64, 5 épocas) puede añadir 25,6 puntos porcentuales de precisión de ejecución agregada sin tocar los pesos del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parámetros totales | 4.000 millones (modelo base Qwen3-4B-Base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; el base admite las cuantizaciones habituales de Qwen3, no documentadas aquí) |
| Idiomas soportados | inglés, hindi, tamil, telugu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), tamaño del repo 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128, con dropout 0, aplicado sobre las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down` del modelo base `Qwen/Qwen3-4B-Base`. El entrenamiento se realizó con Adaption AutoScientist (Tiny) mediante ajuste supervisado en formato de chat, calculando la pérdida únicamente sobre el SQL generado y no sobre el prompt. La configuración incluye 5 épocas, tasa de aprendizaje 1e-5, planificador coseno, 5 % de warmup, decaimiento de pesos 0,01 y recorte de gradiente 1,0.

El conjunto de datos de entrenamiento es `Yasaswi77/indic-text2sql-4lang`, con 3.960 filas en el split de entrenamiento (1.000 en inglés, 979 en hindi, 986 en tamil y 995 en telugu). Las preguntas se tradujeron con Adaption Expand. Un detalle técnico relevante: el modelo base nunca aprendió el token de fin de turno de Qwen3 y, como LoRA no entrena la capa de salida, el adaptador emite un token espurio tras el SQL; el evaluador corta la consulta en el primer carácter no ASCII fuera de comillas. Una primera ejecución con rango 32, alpha 64 y 3 épocas alcanzó el 42,2 % global, frente al 35,8 % del base; la ejecución publicada, con rango 64 y 5 épocas, llega al 61,5 %.

## Capacidades

- Generación de consultas SQLite `SELECT` de solo lectura a partir de un esquema y una pregunta.
- Comprensión de preguntas en inglés, hindi, tamil y telugu, manteniendo los nombres de tablas y columnas en inglés.
- Generación de SQL válido en el 96,9 % de los casos evaluados (98,0 % en inglés, 95,4 % en hindi, 95,9 % en tamil, 98,5 % en telugu).
- Modo de razonamiento desactivado (`enable_thinking=False`) en el formato de chat de Qwen3.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades especiales.

## Casos de uso

- Asistentes de consulta sobre bases de datos SQLite para usuarios no técnicos: el adaptador traduce una pregunta en hindi, tamil o telugu directamente a SQL ejecutable contra un esquema dado, sin que el usuario escriba SQL.
- Aplicaciones de business intelligence multilingües: integrado en un panel que recibe preguntas en las cuatro lenguas y devuelve resultados de una base de datos con nombres de columna en inglés.
- Automatización de informes internos en organizaciones con equipos que trabajan en lenguas índicas: el modelo genera la consulta y un ejecutor la lanza contra la base de datos.
- Evaluación y monitorización de calidad de datos: el adaptador permite generar consultas de agregación a partir de preguntas en lenguaje natural para comprobar métricas de tablas concretas.
- Prototipado de interfaces conversacionales sobre bases de datos heredadas: al ser un adaptador LoRA sobre un base de 4B, se puede servir en hardware modesto y ajustar el esquema en el prompt.
- Investigación en text-to-SQL multilingüe: el adaptador y su conjunto de datos sirven como línea base reproducible para comparar estrategias de ajuste en lenguas índicas.

## Benchmarks y rendimiento

Evaluación sobre 784 preguntas reservadas (196 preguntas formuladas en cada una de las cuatro lenguas), decodificación greedy. Una consulta se considera correcta si devuelve las mismas filas que el SQL de referencia en tres bases de datos SQLite aleatorias construidas a partir del esquema.

| Lengua | Base: precisión de ejecución | Ajustado: precisión de ejecución | Cambio | Ajustado: SQL válido |
|---|---|---|---|---|
| Inglés | 51,0 % | 74,5 % | +23,5 pts | 98,0 % |
| Hindi | 35,2 % | 56,1 % | +20,9 pts | 95,4 % |
| Tamil | 28,1 % | 54,1 % | +26,0 pts | 95,9 % |
| Telugu | 29,1 % | 61,2 % | +32,1 pts | 98,5 % |
| Todas las lenguas | 35,8 % | 61,5 % | +25,6 pts | 96,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con el modelo base de 4B en float16 se sitúa en torno a 8-10 GB, y el adaptador añade un tamaño de repo de 0,8 GB.
- GPU recomendadas: no especificadas en la información disponible; por tamaño del base, caben en GPU de consumo de gama alta (RTX 4090, RTX 3090) y en GPU de datacenter (A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 12 GB o más en float16, y con menos VRAM si se cuantiza el base.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `peft` y `merge_and_unload()`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yasaswi77/adaption_multilingual_text_to_sql (adaptador sobre Qwen3-4B-Base) | 4B (base) + LoRA r64 | no disponible | 61,5 % precisión de ejecución en 4 lenguas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B | no disponible | 35,8 % precisión de ejecución en el mismo conjunto | Apache 2.0 | Hugging Face |
| Otros modelos text-to-SQL multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo genera consultas `SELECT` de solo lectura sobre SQLite; no cubre `INSERT`, `UPDATE`, `DELETE`, DDL ni dialectos distintos de SQLite.
- Los nombres de tablas y columnas deben estar en inglés; solo la pregunta cambia de lengua.
- El modelo emite un token espurio tras el SQL (emoji, carácter CJK o símbolo raro) porque el base no aprendió el token de fin de turno de Qwen3 y LoRA no entrena la capa de salida; es necesario aplicar una regla de extracción que corte en el primer carácter no ASCII fuera de comillas.
- Riesgo de alucinación de columnas o valores no presentes en el esquema; no se documenta ningún mecanismo de verificación automática.
- Precisión de ejecución del 61,5 % global: más de un tercio de las consultas no devuelven las filas correctas, lo que exige supervisión humana o validación adicional en producción.
- Sesgos conocidos: no documentados en la información disponible.
- La model card no detalla el proceso de limpieza de datos (la sección queda truncada en la información proporcionada).
- El modelo se publica con 59 descargas y 0 likes; no hay evidencia de validación por terceros fuera del conjunto de evaluación del autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B-Base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yasaswi77/adaption_multilingual_text_to_sql
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Yasaswi77/indic-text2sql-4lang
- Conjunto de datos auxiliar: https://huggingface.co/datasets/b-mc2/sql-create-context
- Repositorio GitHub con código de evaluación: https://github.com/TimerCosmos/multilingual-text2sql
- Notebook de Kaggle: https://www.kaggle.com/code/yasaswikanchibhotla/multilingual-text-to-sql
