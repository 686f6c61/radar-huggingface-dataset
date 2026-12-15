# stefanoppp/TuneQL

## Resumen

TuneQL es un adaptador LoRA publicado por el usuario stefanoppp sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, orientado a la tarea de text-to-SQL: traducir preguntas en ingles a consultas SQLite a partir de un esquema de base de datos proporcionado en el prompt. El adaptador se ha entrenado mediante supervisión fina (SFT) con TRL sobre un subconjunto filtrado del dataset sintetico gretelai/synthetic_text_to_sql, restringido a consultas de solo lectura ejecutables en SQLite, con 66.870 ejemplos de entrenamiento.

El propio autor lo describe como un "walking-skeleton model": un modelo de validacion de pipeline MLOps, entrenado sobre una muestra pequena y explicitamente no destinado a produccion. Su relevancia es metodologica mas que de rendimiento: demuestra un flujo completo y reproducible (versionado de modelo base, dataset, codigo, prompt y run de MLflow) para afinar un modelo de 0,5B parametros en una tarea concreta de generacion de SQL.

Al tratarse de un adaptador PEFT de rango 16 sobre un modelo de 0,5B parametros con ventana de contexto de 32K en el base, el coste de inferencia es muy bajo y puede ejecutarse en GPU de consumo, lo que lo hace util como banco de pruebas para evaluar tecnicas de fine-tuning y evaluacion por execution accuracy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 0,5B; el adaptador LoRA no reporta numero de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens; el entrenamiento se hizo con max_seq_length de 512) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; puede combinarse con cuantizaciones del modelo base como 4-bit/8-bit via bitsandbytes, no documentado por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-0.5B-Instruct (revision `7ae557604adf67be50417f59c2c2f167def9a775`), un transformer decoder-only de 0,5B parametros. El fine-tuning se realizo con TRL `SFTTrainer` en modalidad LoRA con rango 16, alpha 32 y dropout 0,05, aplicado a todas las capas lineales. Se entreno durante 1 epoca con batch size 16, learning rate pico de 0,0002 con warmup lineal del 5% y decaimiento coseno, y longitud maxima de secuencia de 512 tokens. La perdida se calcula unicamente sobre la respuesta SQL, no sobre el prompt.

Los datos provienen de gretelai/synthetic_text_to_sql (Apache-2.0, revision `740ab236e64503fba51be1101df7a1be83bf455d`), filtrado a consultas de solo lectura que se ejecutan correctamente en SQLite, resultando en 66.870 ejemplos de entrenamiento. El prompt utilizado (version `v1`, definido en `text2sql_v1.yaml`) consta de un mensaje de sistema y un mensaje de usuario con el formato `Schema: ... Question: ...`; el modelo responde unicamente con SQL. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en ingles y un esquema de base de datos incluido en el prompt.
- Generacion de texto general heredada del modelo base Qwen2.5-0.5B-Instruct.
- Respuesta restringida a SQL (sin explicaciones ni texto adicional) segun el formato de prompt entrenado.
- Capacidad multilingue limitada al ingles en la tarea afinada.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en el adaptador.
- Razonamiento multi-paso y agentes: no documentado; el entrenamiento se limita a preguntas de un solo turno con respuesta SQL.

## Casos de uso

- Validacion de pipelines MLOps: el modelo sirve como caso de prueba reproducible para verificar flujos de entrenamiento, versionado (modelo base, dataset, codigo, prompt, run de MLflow) y evaluacion por execution accuracy antes de escalar a modelos mayores.
- Prototipado de asistentes de consulta sobre bases SQLite: en un entorno de desarrollo, el adaptador puede convertir preguntas en ingles en consultas de solo lectura sobre un esquema dado, con validacion previa obligatoria antes de ejecutar.
- Generacion de SQL en herramientas internas de analitica: para consultas sencillas sobre tablas conocidas, el modelo produce SQL ejecutable en el 98,0% de los casos del conjunto de test, lo que reduce el tiempo de escritura manual en tareas repetitivas.
- Benchmark de tecnicas de fine-tuning: al ser un adaptador LoRA de rango 16 sobre un modelo de 0,5B, permite comparar hiperparametros, prompts y estrategias de evaluacion con coste computacional minimo.
- Educacion y demostraciones: util para ilustrar en talleres o articulos como un modelo pequeno mejora en una tarea especifica (de 40,1% a 61,8% de execution accuracy) tras SFT con LoRA.
- Generacion de consultas de solo lectura en entornos de solo lectura: el filtrado del dataset a consultas read-only y ejecutables en SQLite lo hace adecuado para escenarios donde no se permiten operaciones de escritura, siempre con validacion adicional.
- Base para experimentos de destilacion o comparacion: puede servir como punto de partida para evaluar si un adaptador mayor o un modelo base mas grande mejora la execution accuracy en la misma tarea.

## Benchmarks y rendimiento

Evaluacion sobre 3.071 ejemplos de test reservados, con decodificacion greedy. La execution accuracy ejecuta el SQL generado y el SQL de referencia sobre la base SQLite del ejemplo y compara las filas resultantes.

| Metrica | Modelo base | Adaptador TuneQL |
|---|---|---|
| Execution accuracy | 40,1% | 61,8% |
| SQL ejecuta sin error | 81,8% | 98,0% |
| Exact match | 18,7% | 34,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp16 para el modelo base de 0,5B mas el adaptador LoRA; aproximadamente 0,5-1 GB en cuantizacion 4-bit (estimacion basada en el tamano del modelo base, no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, y tambien en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); el adaptador puede fusionarse con el modelo base para usarse con vLLM, llama.cpp, Ollama o TGI, aunque el autor no documenta estas rutas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TuneQL (este adaptador) | 0,5B base + LoRA | No disponible (base: 32K) | Text-to-SQL sobre SQLite, solo lectura | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32K | Generacion de texto general | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | 32K | Generacion de codigo y SQL general | Apache-2.0 | Hugging Face |

No se dispone de comparativas publicadas con otros adaptadores text-to-SQL de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos y solo en ingles; las preguntas reales de usuarios son mas ruidosas y variadas.
- Debil en funciones de ventana (window functions), multiples joins y subconsultas.
- El SQL generado debe validarse antes de ejecutarse: aplicar politica de solo lectura y timeouts.
- Modelo "walking-skeleton" segun el autor: entrenado sobre una muestra pequena para validar el pipeline MLOps, no destinado a produccion.
- Riesgo de alucinacion en nombres de tablas, columnas o sintaxis SQL no presentes en el esquema.
- Limitacion de idioma: solo ingles en la tarea afinada.
- Restricciones de licencia: Apache-2.0, permite uso comercial, pero el autor advierte explicitamente contra su uso en produccion.
- El adaptador requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct en la revision especificada y el prompt `v1`; usar otro prompt o revision puede degradar el rendimiento.
- No se documentan metricas de latencia, throughput ni comportamiento con contextos superiores a 512 tokens.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/stefanoppp/TuneQL)
- [Modelo base Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- [Dataset gretelai/synthetic_text_to_sql](https://huggingface.co/datasets/gretelai/synthetic_text_to_sql)
