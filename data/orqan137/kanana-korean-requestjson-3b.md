# orqan137/Kanana-Korean-RequestJSON-3B

## Resumen

Kanana-Korean-RequestJSON-3B es un modelo generativo de 3.180.636.672 parámetros (aproximadamente 3,18 mil millones) especializado en una única tarea: convertir una petición en coreano en una estructura JSON con intención y slots, siguiendo la ontología del conjunto de datos MASSIVE (60 intenciones y 55 tipos de slot). Lo publica el usuario independiente orqan137 bajo la licencia Kanana Open License, y parte del modelo base kakaocorp/kanana-2-3b-instruct de Kakao Corp. No es un modelo de propósito general: es un ajuste fino con LoRA sobre una base Qwen3, orientado a la extracción de marcos semánticos para asistentes conversacionales en coreano.

El modelo entrena 54.001.664 parámetros LoRA en las 32 capas del transformer y luego fusiona los adaptadores en pesos BF16 autónomos, de modo que se carga con `AutoModelForCausalLM` estándar sin código de modelo personalizado ni adaptador separado. Su relevancia actual reside en la producción de salidas estructuradas verificables: el repositorio incluye un validador (`output_guard.py`) que rechaza claves duplicadas, etiquetas desconocidas, tipos incorrectos y texto generado que no sea un fragmento literal de la entrada, lo que encaja con pipelines de agentes donde la salida del modelo debe validarse antes de ejecutar acciones.

La arquitectura subyacente es un transformer denso de la familia Qwen3, con presupuesto de secuencia de entrenamiento de 2.048 tokens (incluyendo prompt y respuesta) y generación codiciosa con un máximo de 192 tokens nuevos en la evaluación reportada. El modelo solo soporta coreano y su ámbito está deliberadamente limitado a la ontología fija de MASSIVE; no normaliza fechas ni ejecuta acciones, y el propio autor advierte que un JSON válido no constituye consentimiento del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, `Qwen3ForCausalLM`) con adaptadores LoRA fusionados |
| Parametros totales | 3.180.636.672 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Presupuesto de entrenamiento de 2.048 tokens (prompt + respuesta); calidad en contexto largo no evaluada |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Kanana Open License (license: other) |
| Formato de pesos | Safetensors (BF16), tokenizer y código de inferencia en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-3b-instruct, un transformer denso de la familia Qwen3, y aplica un ajuste fino con LoRA sobre las 32 capas del transformer, entrenando 54.001.664 parámetros de adaptador. Posteriormente, los adaptadores se fusionan en pesos BF16 independientes, por lo que la inferencia no requiere cargar un adaptador por separado ni código de modelo personalizado: los pesos son compatibles con `Qwen3ForCausalLM` estándar. La plantilla de chat utilizada es la original sin modo de razonamiento (no-think), y el prompt de evaluación está documentado en `tasks.py`.

El entrenamiento se orienta a una tarea de generación estructurada sobre el conjunto de datos AmazonScience/massive (MASSIVE 1.1, split oficial de test en coreano), con una ontología fija de 60 intenciones y 55 tipos de slot. El presupuesto de secuencia de entrenamiento es de 2.048 tokens incluyendo prompt y respuesta, y la evaluación reportada usa decodificación codiciosa con un máximo de 192 tokens nuevos. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset más allá de MASSIVE, ni si hubo etapas de RLHF o DPO adicionales sobre el ajuste LoRA. El repositorio incluye código de entrenamiento y evaluación, ejemplos grabados y definiciones de tareas.

## Capacidades

- Generación de JSON estructurado a partir de una petición en coreano, con el formato `{"intent": "...", "slots": [{"name": "...", "value": "..."}]}`.
- Clasificación de intención dentro de una ontología fija de 60 intenciones de MASSIVE.
- Extracción de slots dentro de 55 tipos de slot, preservando el texto literal de la petición (sin normalización de fechas).
- Salida validable: el repositorio incluye `output_guard.py`, que rechaza claves JSON duplicadas, campos o etiquetas desconocidos, tipos incorrectos, salidas sobredimensionadas y texto generado que no sea un fragmento literal de la fuente.
- Integración como herramienta (tool) en agentes y aplicaciones web mediante el paquete `or137` (`Client`, `Tool`, `tool.invoke`, `tool.ainvoke`), exponiendo solo las tareas necesarias.
- Inferencia local sin endpoint alojado ni clave de API, con CLI incluida (`run.py`) que imprime `raw_output` y `parsed_output`.
- No soporta visión, audio, tool calling genérico ni razonamiento multi-paso fuera de la tarea de extracción de marcos semánticos.

## Casos de uso

- Asistentes de voz o chat en coreano: el modelo transforma una petición como «내일 부산 날씨 알려 줘» en un marco semántico con intención `weather_query` y slots `date`/`place_name`, que la aplicación usa para enrutar la consulta a un servicio meteorológico tras validar la salida.
- Enrutamiento de intenciones en atención al cliente: con 60 intenciones predefinidas, el modelo clasifica la petición entrante y extrae los parámetros necesarios para derivar el ticket al departamento o flujo correcto.
- Automatización de domótica y alarmas: peticiones como «모레 오전 일곱 시에 알람을 맞춰 줘» se convierten en slots de fecha y hora que el sistema anfitrión valida y ejecuta, manteniendo la decisión de ejecución fuera del modelo.
- Extracción de parámetros para APIs internas: el JSON de intención y slots se mapea a llamadas de función concretas, con `output_guard.py` como capa de validación previa a la invocación.
- Integración en agentes mediante el SDK `or137`: se registra el modelo como herramienta (`Tool`) y se expone `tool.schema`/`tool.invoke` en el agente, limitando las tareas disponibles a las que la aplicación necesita.
- Evaluación y reproducción de investigación: el repositorio incluye código de entrenamiento y evaluación, ejemplos grabados y el stack de reproducción del benchmark, útil para comparar extracción de marcos semánticos en coreano sobre MASSIVE.
- Preprocesado de corpus conversacionales: procesamiento por lotes de transcripciones en coreano para etiquetar intención y slots antes de análisis posteriores, siempre con validación de la salida.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| Request JSON | MASSIVE 1.1 Korean official test (split test) | Exact intent-and-slot frame match (exact_match) | 70,1076 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,4 GB solo para pesos (3,18 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2 GB de pesos; en 4 bits, alrededor de 1,6 GB de pesos (no se publican variantes cuantizadas oficiales; requeriría conversión propia).
- GPU recomendadas: A100 o H100 para despliegue de producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16 (por ejemplo RTX 3060 Ti de 8 GB con secuencias cortas, RTX 4060 Ti de 16 GB, RTX 4070 en adelante); en cuantización de 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte nativo del repositorio), CLI `run.py`, Text Generation Inference (el modelo está etiquetado como compatible con endpoints), y potencialmente llama.cpp/Ollama/vLLM previa conversión de pesos, que no se documenta en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación reportada usa decodificación codiciosa con un máximo de 192 tokens nuevos, lo que acota la longitud de salida típica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-RequestJSON-3B | 3,18 mil millones | 2.048 tokens (entrenamiento) | Extracción de intención y slots en coreano (MASSIVE) | Kanana Open License | Hugging Face (orqan137) |
| kakaocorp/kanana-2-3b-instruct | 3 mil millones (aproximado) | No disponible | Instrucciones generales en coreano | Kanana Open License | Hugging Face (Kakao Corp) |
| Qwen3 (variantes de 4B) | 4 mil millones (aproximado) | No disponible | Propósito general, multilingüe | Apache 2.0 (según variante) | Hugging Face (Qwen) |

La comparativa con alternativas específicas de extracción de marcos semánticos en coreano no está disponible en la información proporcionada; el modelo base y la familia Qwen3 son los referentes más directos por linaje arquitectónico.

## Limitaciones y advertencias

- Ámbito restringido: solo cubre las 60 intenciones y 55 tipos de slot de MASSIVE; cualquier petición fuera de esa ontología queda fuera de su contrato.
- Solo coreano: no soporta otros idiomas, y no se documenta calidad en contextos multilingües.
- Sin normalización: los valores de los slots se copian literalmente de la petición; las fechas no se normalizan, lo que traslada esa responsabilidad a la aplicación.
- Contexto limitado: el presupuesto de entrenamiento es de 2.048 tokens y la calidad en contexto largo no ha sido evaluada.
- Riesgo de alucinación: aunque el validador rechaza texto generado que no sea un fragmento literal de la fuente, la salida puede contener etiquetas o valores plausibles pero incorrectos; la validación sintáctica no garantiza corrección semántica.
- Seguridad: el propio autor advierte que un JSON válido no constituye consentimiento del usuario; la aplicación debe validar etiquetas, valores y autorización antes de ejecutar cualquier acción, y el modelo nunca ejecuta acciones por sí mismo.
- Dependencias del stack de reproducción: `requirements.txt` tiene avisos de seguridad conocidos en dependencias upstream y no es una base de despliegue endurecida; se recomienda aislar la reproducción y no cargar repositorios, código Python, pickle o artefactos PT2 no confiables.
- Licencia: Kanana Open License (license: other); es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Sesgos: no se documentan evaluaciones de sesgo en la información proporcionada.
- Resultados de benchmark no verificados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/README_KO.md
- Guía de integración del SDK: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B/blob/main/sdk/README.md
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Otros modelos del autor: https://huggingface.co/orqan137
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
