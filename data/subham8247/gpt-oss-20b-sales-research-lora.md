# subham8247/gpt-oss-20b-sales-research-lora

## Resumen

`subham8247/gpt-oss-20b-sales-research-lora` es un adaptador LoRA de tipo experto nativo sobre el modelo base `unsloth/gpt-oss-20b-BF16` (copia en BF16 de `openai/gpt-oss-20b`), publicado por el usuario subham8247. El adaptador se ha post-entrenado con refuerzo (GRPO asíncrono con pérdida `dapo`) en un entorno de investigación comercial denominado `gtm_research`, en el que el agente responde preguntas de un vendedor sobre financiación, contratación, tecnología y adquisiciones de empresas mediante búsqueda web y lectura de portales de empleo y noticias.

El modelo resuelve un problema muy concreto: convertir preguntas de prospección comercial (GTM) en un objeto JSON con elementos respaldados por enlaces, usando tres herramientas (`web_search`, `fetch_page`, `search_job_board`). Es relevante porque demuestra un caso de post-entrenamiento agéntico con tool calling y recompensas verificables sobre un modelo MoE de 20B, y porque documenta el proceso completo (recetas, datasets, evaluación) de forma reproducible.

El adaptador se entrenó en tres etapas sobre 5 GPU B300 en Modal (~1.280 minutos de pared) y mejora la puntuación media del evaluador de 0,361 (base) a 0,447 en 223 tareas de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base `gpt-oss-20b`) |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 16; el modelo base no declara el total en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (ventana usada en entrenamiento y configuración de servicio) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors BF16; el merge se hace sobre el base BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (LoRA), `adapter_config.json`, `chat_template.jinja`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de experto nativo que afecta a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`, y a las proyecciones de puerta, subida y bajada de cada experto (`gate_up_proj` y `down_proj`). Su `adapter_config.json` declara el tipo PEFT `LORA_WITH_EP_EXPERT_LORA`, que el PEFT estándar no reconoce y que vLLM 0.32.0 no puede cargar como adaptador; es necesario fusionarlo con el script `scripts/after_training/merge_peft_adapters.py` de Halo antes de servirlo. El LoRA usa rango 16, alpha 32 y dropout 0,05. `training_provenance.json` registra que los attention sinks se entrenaron en vivo.

El entrenamiento se realizó con GRPO asíncrono en Halo 1.3.0 con pérdida `dapo`, sin etapa SFT previa, en tres fases: la etapa 1 (150 pasos, 20 turnos por episodio) entrenó tareas de tecnología de equipos y financiación; la etapa 2 (45 pasos, 30 turnos) entrenó cinco familias de tareas sin M&A; y la etapa 3 (80 pasos) entrenó las seis familias sobre 392 tareas de entrenamiento, 60 de ellas de M&A. El lote fue de 8 tareas × 8 muestras por paso (64 episodios), con tasa de aprendizaje 1e-5 constante tras 3 pasos de calentamiento, temperatura 1,0 y top_p 1,0. La búsqueda usó Linkup Pause, un índice web congelado. La recompensa de la etapa 3 añade términos ausentes en evaluación: financiación, M&A y open stack pagan la mitad por la proporción de elementos oro nombrados en una página descargada; las llamadas repetidas a herramientas cuestan 0,03 cada una, las redescargas sin nuevos elementos oro 0,02, y los elementos de lista no respaldados 0,05 en open stack y 0,02 en financiación y M&A, con topes.

## Capacidades

- Generación de texto con modo de razonamiento mediante etiquetas think y parser de razonamiento de gpt-oss.
- Tool calling con tres herramientas entrenadas: `web_search` (búsqueda web), `fetch_page` (descarga de página en texto plano) y `search_job_board` (lectura de portal de empleo público de una empresa).
- Razonamiento agéntico multi-paso: hasta 20 turnos por episodio en la etapa 1 y 30 en las etapas 2 y 3.
- Respuesta estructurada: devuelve un único objeto JSON cuyos elementos llevan enlaces.
- Seis familias de tareas: qué equipos de una empresa usan una tecnología, qué empresa de cinco contrata más para una función, qué startups de un país levantaron ronda en una ventana de fechas, qué empresas adquirió un comprador en una ventana de fechas, qué productos de una categoría usa una empresa y si una empresa usa un producto concreto.
- Capacidad multilingüe limitada: solo inglés.
- No se declaran capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Prospección comercial automatizada: el agente responde preguntas de un vendedor sobre financiación, contratación o adquisiciones de una empresa devolviendo JSON con enlaces verificables, gracias a su entrenamiento específico en el entorno `gtm_research` y a sus tres herramientas.
- Enriquecimiento de CRM: integrar el adaptador en un pipeline que, dada una lista de empresas, ejecute `web_search` y `fetch_page` para rellenar campos de ronda de financiación y comprador/adquirida en una ventana de fechas, con la ventana de 65.536 tokens para acumular contexto de varias páginas.
- Inteligencia de contratación: usar `search_job_board` para determinar qué empresa de un conjunto contrata más para una función concreta, aprovechando la familia de tareas entrenada para comparación entre cinco empresas.
- Detección de stack tecnológico: consultar qué productos de una categoría usa una empresa o si usa un producto concreto, con recompensa entrenada para penalizar elementos de lista no respaldados por una página descargada.
- Agente de investigación reproducible en evaluación: servir el adaptador fusionado con `vllm serve` y la plantilla harmony para reproducir la evaluación sobre las 223 tareas de test del config `discovery_v1`, útil como referencia en investigación de RL con recompensas verificables.
- Generación de informes de cuenta con citas: el formato de salida JSON con enlaces por elemento permite construir fichas de cuenta citadas para revisión humana antes de enviarlas a un comercial.
- Estudio de post-entrenamiento agéntico: el adaptador y sus recetas sirven como ejemplo documentado de GRPO asíncrono con LoRA de experto sobre un MoE, incluida la necesidad de fusionar el adaptador antes de servir con vLLM.

## Benchmarks y rendimiento

Evaluación sobre las 223 tareas de test del config `discovery_v1`, una muestra por tarea y semilla, media de las semillas 0, 1 y 2:

| Modelo | Puntuación media | Semillas 0 / 1 / 2 |
|---|---|---|
| Base, `unsloth/gpt-oss-20b-BF16` | 0,361 | 0,364 / 0,367 / 0,354 |
| Este adaptador, etapa 3 paso 80 | 0,447 | 0,449 / 0,447 / 0,444 |

La evidencia estadística es una medición emparejada mediante el lanzador de entrenamiento sobre las mismas 223 tareas con 3 muestras por tarea: 0,376 para el base y 0,448 para el adaptador. El autor indica que estas cifras no tienen intervalo de confianza. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; el adaptador se sirve fusionado sobre el modelo base `gpt-oss-20b` en BF16, por lo que la VRAM vendrá determinada por el tamaño del base y la cuantización elegida.
- GPU recomendadas: no disponible. El entrenamiento usó 5 GPU B300 en Modal (una para el servidor de rollout vLLM y cuatro para el entrenador).
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (con la línea `vllm serve` de `competition/SUBMISSION.md` del repositorio de código, que fija la plantilla harmony, los parsers de herramientas y razonamiento de gpt-oss y la ventana de 65.536 tokens). vLLM 0.32.0 no puede cargar el adaptador directamente; hay que fusionarlo antes con `scripts/after_training/merge_peft_adapters.py`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Puntuación en `discovery_v1` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `subham8247/gpt-oss-20b-sales-research-lora` | LoRA de experto sobre MoE | No disponible | 65.536 | 0,447 | Apache 2.0 | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` (base) | Modelo completo MoE | No disponible | No disponible | 0,361 | Apache 2.0 (según la información) | Hugging Face |
| `openai/gpt-oss-20b` | Modelo completo MoE | No disponible | No disponible | No disponible | No disponible | Referenciado como origen del base |

No se dispone de otros modelos comparables de la misma categoría (adaptadores GTM con tool calling) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El adaptador depende estrictamente del prompt de sistema, los esquemas de herramientas y los formatos de respuesta de `halo/environments/tasks/gtm_research/`; si se usan otros, el comportamiento puede degradarse.
- La familia de tareas de adquisiciones (M&A) entró en entrenamiento solo en la última etapa, con 60 de las 392 tareas, por lo que su cobertura puede ser menor.
- La evaluación se hizo con un índice web congelado (Linkup Pause); el rendimiento con búsqueda web en vivo no está medido.
- Riesgo de alucinación mitigado parcialmente por recompensas que penalizan elementos no respaldados por páginas descargadas, pero no eliminado; conviene validar las citas antes de uso comercial.
- El adaptador no es cargable por PEFT estándar ni por vLLM 0.32.0 como adaptador; requiere fusión previa, lo que añade un paso operativo en producción.
- El entrenamiento no fijó semilla: el autor advierte de que repetir las recetas produce un adaptador distinto, con puntuación esperada similar pero no comprobada.
- Las cifras de evaluación no incluyen intervalo de confianza.
- Licencia Apache 2.0 para el adaptador; las condiciones del modelo base deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/subham8247/gpt-oss-20b-sales-research-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
- Código (rama `work`): https://github.com/subhamde8247/halo
- Halo: https://github.com/whitecircle/halo
- Write-up: https://huggingface.co/spaces/subham8247/sales-research-gpt-oss-20b
- Dataset de tareas: https://huggingface.co/datasets/subham8247/gtm-research-rl
- Portales de empleo congelados: https://huggingface.co/datasets/subham8247/gtm-research-frozen-boards
