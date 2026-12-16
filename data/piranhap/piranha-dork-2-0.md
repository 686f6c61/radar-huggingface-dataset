# piranhap/piranha-dork-2.0

## Resumen

Piranha Dork 2.0 es un ajuste fino (fine-tuning) de Qwen3-1.7B en su variante cuantizada a 4 bits para MLX, desarrollado por el usuario piranhap. El modelo está especializado en generar Google dorks al estilo de la Google Hacking Database (GHDB): dada una consulta de reconocimiento (por ejemplo, "encontrar portales de login" o "repositorios git expuestos"), devuelve dorks listos para copiar y pegar junto con una justificación de una línea.

El ajuste se realizó con LoRA sobre aproximadamente 3.000 ejemplos de dorking extraídos de 14 categorías de GHDB, y el adaptador se fusionó en los pesos base. Por su tamaño (1.7B parámetros en el modelo base, cuantizado a 4 bits) y su formato MLX, está pensado para ejecutarse en hardware Apple Silicon con Metal, con un pico de memoria de entrenamiento de 4,93 GB.

Su relevancia es acotada pero clara: cubre una tarea muy específica dentro de la seguridad ofensiva (reconocimiento pasivo mediante motores de búsqueda) con un modelo pequeño que puede correr localmente en un portátil Mac, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base Qwen3-1.7B) |
| Parametros totales | 1.7B (modelo base); adaptador LoRA de 4,98M parámetros entrenables (0,29 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (base: mlx-community/Qwen3-1.7B-4bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-1.7B-4bit`, una versión cuantizada a 4 bits de Qwen3-1.7B en formato MLX. Sobre esa base se aplicó un ajuste fino con LoRA de 4,98M parámetros entrenables (0,29 % del total), entrenado durante 1.200 iteraciones con un pico de memoria de 4,93 GB en Metal. El mejor checkpoint se alcanzó en la iteración 600 (val loss 0,823), pero el adaptador fusionado en los pesos finales proviene de la ejecución de 1.200 iteraciones.

Los datos de entrenamiento consisten en 2.967 ejemplos en formato ShareGPT distribuidos en 14 categorías de la Google Hacking Database (GHDB). El formato de salida esperado son dorks de Google acompañados de una justificación de una línea, replicando el estilo de GHDB. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de Google dorks a partir de objetivos de reconocimiento expresados en lenguaje natural.
- Salida estructurada: dork listo para usar más una justificación de una línea al estilo GHDB.
- Cobertura de 14 categorías de GHDB según los datos de entrenamiento.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reconocimiento pasivo en auditorías de seguridad: el modelo genera dorks para localizar portales de login, repositorios git expuestos o documentos en sitios gubernamentales, acelerando la fase inicial de un pentest sin tráfico activo contra el objetivo.
- Automatización de flujos de bug bounty: integrado en un script local que recibe el alcance del programa y produce una lista de dorks para lanzar contra buscadores, reduciendo el trabajo manual de consulta a GHDB.
- Formación y concienciación en seguridad: permite generar ejemplos de dorks explicados con su justificación para talleres de OSINT y seguridad ofensiva.
- Asistente local de OSINT en Apple Silicon: al ejecutarse con MLX en un Mac, permite consultar dorks sin enviar información sensible a APIs externas.
- Enriquecimiento de pipelines de threat intelligence: generar consultas de búsqueda para detectar exposiciones de una organización (archivos PDF, paneles de administración) de forma reproducible.
- Prototipado rápido de herramientas de seguridad: gracias a su tamaño reducido (1.7B en 4 bits) y a la licencia Apache 2.0, se puede embeber en herramientas internas sin coste de licencia ni infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la pérdida de validación del ajuste (val loss 0,823 en la iteración 600).

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio ocupa 1,0 GB; el entrenamiento alcanzó un pico de 4,93 GB en Metal, por lo que la inferencia en 4 bits debería situarse muy por debajo de esa cifra.
- Hardware recomendado: Apple Silicon con Metal (el modelo usa la librería MLX); no está pensado para GPUs NVIDIA en su formato actual.
- Cabe en hardware de consumo: sí, en equipos Mac con memoria unificada suficiente para cargar el repositorio de 1,0 GB más el contexto.
- Opciones de despliegue: `mlx_lm.generate` (librería MLX); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Piranha Dork 2.0 | 1.7B (base) | No disponible | Google dorks / GHDB | Apache 2.0 | MLX safetensors 4-bit |
| Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | Generacion general | Apache 2.0 | Multiples |
| mlx-community/Qwen3-1.7B-4bit | 1.7B | No disponible en esta ficha | Generacion general cuantizada | Apache 2.0 | MLX safetensors 4-bit |

No se conocen otros modelos especializados en generación de Google dorks en el ecosistema open source para una comparación directa; el resto de alternativas serían modelos generalistas de tamaño similar.

## Limitaciones y advertencias

- Especialización muy estrecha: fuera de la generación de dorks, el rendimiento será el del modelo base cuantizado a 4 bits, con la pérdida de calidad asociada a la cuantización.
- Riesgo de alucinación: puede generar dorks sintácticamente válidos pero poco efectivos o inexactos; conviene validarlos antes de usarlos.
- Sesgo hacia el estilo y las categorías de GHDB presentes en los 2.967 ejemplos de entrenamiento; categorías no cubiertas pueden producir resultados pobres.
- Idiomas soportados no documentados; el entrenamiento parece orientado a inglés.
- Uso dual: los dorks pueden emplearse para reconocimiento legítimo o para actividades no autorizadas; el usuario debe respetar la legalidad aplicable.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 tiene su propia licencia (enlazada en la model card) que conviene revisar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni pruebas independientes publicadas.
- No se documenta longitud de contexto; el prompt de ejemplo usa el formato de chat de Qwen (`<|user|> ... <|end_of_turn|> <|assistant|>`).

## Enlaces

- Hugging Face: https://huggingface.co/piranhap/piranha-dork-2.0
- Modelo base: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Licencia Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
