# techietech22/ducktalk-qwen3-4b-GGUF

## Resumen

DuckTalk es un ajuste fino mediante LoRA del modelo Qwen3-4B de Alibaba, desarrollado por el usuario techietech22, especializado en la traducción de preguntas de negocio en inglés o roman urdu a consultas SQL para DuckDB. El modelo resuelve un problema concreto: permitir que pequenos comercios y distribuidores consulten sus propios datos de ventas (CSV o SQLite) de forma totalmente offline, sin exponer las filas de datos al modelo, que solo ve el esquema de las tablas.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parámetros totales, y se distribuye en formato GGUF con cuantizaciones Q8_0, Q6_K y Q4_K_M. La versión Q6_K, de 3,31 GB, es la recomendada por el autor al ofrecer la misma precisión que fp16 en sus pruebas. El contexto operativo indicado en los ejemplos de despliegue es de 4096 tokens.

Su relevancia radica en la combinación de un caso de uso muy específico (text-to-SQL para retail pakistaní) con un despliegue ligero en CPU, lo que lo hace viable en hardware modesto. La licencia Apache-2.0, heredada del modelo base, facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B), ajuste fino LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los comandos de despliegue del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | ingles, roman urdu |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base y el adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (r=16, alpha=32) aplicado sobre todas las proyecciones de atención y MLP de Qwen3-4B, con una época de entrenamiento, learning rate de 1e-4 y la librería Unsloth. La pérdida se calcula únicamente sobre los tokens de SQL y el modo de razonamiento (thinking) está desactivado durante el entrenamiento. Posteriormente el adaptador se fusiona con el modelo base y se convierte a GGUF mediante llama.cpp.

Los datos de entrenamiento combinan aproximadamente 1.300 preguntas sintéticas de retail y distribución pakistaní (esquemas de bienes de consumo, farmacia y electrónica, en inglés y roman urdu con variantes ortográficas) con 1.200 pares validados en DuckDB procedentes del dataset `b-mc2/sql-create-context` (Spider/WikiSQL). La base de datos de test (mayorista textil) y cuatro tipos de pregunta nunca se vieron durante el entrenamiento. El entrenamiento se realizó en una única GPU Tesla T4 de 16 GB en Kaggle; las pruebas de rendimiento de los GGUF se ejecutaron solo en CPU.

## Capacidades

- Generación de consultas SQL para DuckDB a partir de preguntas de negocio en inglés o roman urdu.
- Comprensión de esquemas de tablas (CREATE TABLE) y de un glosario opcional de términos de negocio (por ejemplo, "outstanding balance (udhaar)").
- Generación de SQL con CTEs y lógica de negocio compleja, como ratios de recuperación.
- Salida restringida a una única consulta SQL, sin explicaciones, según el formato de prompt definido.
- Soporte multilingüe limitado a inglés y roman urdu (urdu escrito con alfabeto latino).
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información disponible.
- Modo thinking desactivado de forma explícita (`enable_thinking=False`).

## Casos de uso

- Consulta de ventas en pequeños comercios: el tendero formula preguntas en roman urdu o inglés sobre sus CSV de ventas y el modelo genera la consulta DuckDB que se ejecuta localmente, sin enviar datos a ningún servidor.
- Análisis de ratios financieros para distribuidores: preguntas como el ratio de recuperación por minorista se traducen a SQL con CTEs, adecuado por el entrenamiento específico en esquemas de distribución FMCG y farmacia.
- Automatización de informes periódicos: integración del modelo en un script que recibe preguntas predefinidas y ejecuta las consultas generadas contra una base DuckDB para producir informes recurrentes.
- Asistente offline en entornos sin conectividad: al ejecutarse en CPU con llama.cpp u Ollama, puede desplegarse en equipos sin GPU ni acceso a internet, útil en comercios con infraestructura limitada.
- Generación de SQL asistida para analistas: el modelo sirve como borrador de consultas DuckDB que el analista revisa antes de ejecutar, gracias a su entrenamiento en esquemas de tipo ventas, pagos, clientes y productos.
- Prototipado de interfaces de consulta en lenguaje natural: desarrolladores pueden usar la versión Q6_K para construir demos de chat-to-SQL sobre DuckDB con latencia aceptable en CPU (6,1 tokens/s de generación en 4 hilos).

## Benchmarks y rendimiento

Exactitud de ejecución (EX, %) medida ejecutando el SQL generado y el SQL de referencia en DuckDB y comparando las filas devueltas:

| Modelo | Escritas a mano (38) | Escritas a mano, roman urdu | Base de datos no vista | Tipos de pregunta no vistos |
|---|---|---|---|---|
| Qwen3-4B (base, fp16) | 63,2 | 45,0 | 43,3 | 25,0 |
| DuckTalk v2 (fp16) | 73,7 | 60,0 | 80,6 | 30,0 |

Rendimiento de las cuantizaciones GGUF en CPU (llama.cpp `llama-bench`, 4 hilos, sin GPU):

| GGUF | Tamano | EX escritas a mano | Tokens/s de prompt en CPU | Tokens/s de generación en CPU |
|---|---|---|---|---|
| Q8_0 | 4,28 GB | 71,1 | 12,7 | 4,9 |
| Q6_K (recomendada) | 3,31 GB | 73,7 | 18,6 | 6,1 |
| Q4_K_M | 2,50 GB | 63,2 | 24,9 | 7,0 |

La diferencia entre Q8_0 y Q6_K corresponde a una sola pregunta de 38, según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; las pruebas del autor se hicieron solo en CPU. En GPU, la huella de pesos es de 2,50 GB (Q4_K_M), 3,31 GB (Q6_K) o 4,28 GB (Q8_0), más el espacio para el contexto.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos 8 GB de VRAM puede alojar las cuantizaciones indicadas.
- Cabe en GPU de consumo: sí, las tres cuantizaciones caben en tarjetas consumer con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server -hf techietech22/ducktalk-qwen3-4b-GGUF:Q6_K --jinja -c 4096 --temp 0`) y Ollama (`ollama run hf.co/techietech22/ducktalk-qwen3-4b-GGUF:Q6_K`).
- Latencia y throughput: en CPU con 4 hilos, entre 4,9 y 7,0 tokens/s de generación y entre 12,7 y 24,9 tokens/s de procesamiento de prompt según cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuckTalk (Qwen3-4B LoRA) | 4,02 B | 4096 tokens (en despliegue) | Text-to-SQL DuckDB, ingles y roman urdu | apache-2.0 | GGUF en Hugging Face |
| Qwen3-4B (base) | 4,02 B | no disponible en la informacion | Modelo generalista | apache-2.0 | Hugging Face |
| `b-mc2/sql-create-context` (dataset) | no aplica | no aplica | Datos de entrenamiento text-to-SQL (Spider/WikiSQL) | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos de otros modelos ajustados para text-to-SQL comparables en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Entrenado con esquemas sintéticos de retail; funciona mejor con tablas de tipo ventas, pagos, clientes y productos y es más débil en tipos de pregunta alejados del entrenamiento (30 % de EX en tipos no vistos).
- El autor recomienda revisar siempre el SQL generado antes de actuar sobre los resultados.
- El alcance lingüístico se limita a inglés y roman urdu; no se documenta soporte de castellano ni de otros idiomas.
- El modelo solo ve el esquema de las tablas, nunca las filas, lo que es una garantía de privacidad pero limita la calidad si el esquema es ambiguo o pobre.
- Riesgo de alucinación en nombres de tablas o columnas no presentes en el esquema, no cuantificado en la información disponible.
- No se documentan sesgos específicos más allá de los heredados del modelo base y del dominio de entrenamiento (retail pakistaní).
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B.
- El contexto de despliegue indicado es de 4096 tokens; esquemas muy extensos pueden superar esa ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/techietech22/ducktalk-qwen3-4b-GGUF
- Adaptador LoRA: https://huggingface.co/techietech22/ducktalk-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de código, generador de datos y demo: https://github.com/aunraza19/ducktalk
- Dataset de entrenamiento text-to-SQL: https://huggingface.co/datasets/b-mc2/sql-create-context
