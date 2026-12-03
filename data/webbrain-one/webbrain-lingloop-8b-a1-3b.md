# webbrain-one/WebBrain-LingLoop-8B-A1.3B

## Resumen

WebBrain-LingLoop-8B-A1.3B es un ajuste fino del modelo base inclusionAI/Ling-3.0-tiny, desarrollado por webbrain-one, que introduce un esquema de profundidad en bucle (looped depth) inspirado en Inkling-2-Mini. El modelo parte de una arquitectura híbrida MoE de 24 capas con bloques `[3 KDA + 1 MLA]`, con aproximadamente 8 mil millones de parámetros totales y unos 1,3 mil millones activos por token. La innovación principal es que las capas centrales `4..19` se ejecutan dos veces, intercambiando estado a través de un adaptador de 12,63 millones de parámetros, mientras los pesos del modelo base permanecen congelados.

El objetivo declarado es mejorar el rendimiento en tool calling (llamada a funciones) sin reentrenar el modelo completo. Según la model card, el modelo alcanza un 61,25 % de media en dos suites de BFCL, lo que supone una mejora de 10,63 puntos porcentuales respecto a Ling-3.0-tiny y le sitúa por encima de Qwen3.6-35B-A3B, Inkling-2-Mini y SenseNova-Loop-9B en esa evaluación concreta. El modelo se distribuye en formato safetensors y GGUF (BF16, Q6_K y Q4_K_M), e incluye soporte para la arquitectura `bailingmoe3_loop` en llama.cpp.

Es relevante ahora porque propone una vía de bajo coste computacional (entrenar solo 12,63 M de parámetros adicionales) para mejorar capacidades agénticas en modelos MoE pequeños, y porque su versión cuantizada Q4_K_M (5,3 GB) compite en tool calling con modelos notablemente más grandes en la evaluación realizada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con profundidad en bucle; 24 capas físicas en 6 bloques `[3 KDA + 1 MLA]`; capas `4..19` ejecutadas dos veces con slots virtuales `24..39` |
| Parametros totales | 7.906.024.864 (~7,9 B) |
| Parametros activos | ~1,3 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q6_K, Q4_K_M (GGUF); safetensors en el repo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |
| Parametros entrenados | 12,63 M (adaptador cross-pass: lectores de depth-attention y puertas rank-64 con inicialización a cero) |
| Modelo base | inclusionAI/Ling-3.0-tiny |
| Tamano del repo | 15,9 GB |
| Arquitectura GGUF | `bailingmoe3_loop` |

## Arquitectura y entrenamiento

El modelo hereda de Ling-3.0-tiny una arquitectura híbrida MoE de 24 capas organizadas en 6 bloques que alternan atención lineal KDA (Kimi Delta Attention) y MLA (Multi-head Latent Attention). Sobre esta base se aplica un esquema de profundidad en bucle: las capas prelude `0..3` se ejecutan una vez, las capas core `4..19` se ejecutan dos veces y las capas coda `20..23` una vez. La primera pasada utiliza los slots físicos `4..19` y la segunda slots virtuales aislados `24..39`. Entre pasadas se aplica una actualización de estado de la forma `h' = h - tanh(W_f · r(h, m)) · h + tanh(W_g · r(h, m)) · m`, donde `r` es un lector de depth-attention.

El entrenamiento congela por completo los pesos del modelo base y solo entrena un adaptador de 12,63 M de parámetros compuesto por lectores de depth-attention y puertas rank-64 inicializadas a cero. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que tanto la build BF16 como las cuantizadas son experimentales y recomienda evaluación independiente.

## Capacidades

- Generación de texto conversacional, con plantilla de chat heredada de Ling-3.0-tiny.
- Tool calling y function calling, con mejora medida en BFCL de una y múltiples turnos.
- Razonamiento multi-turno en escenarios de simulador de herramientas (BFCL multi-turn).
- Cumplimiento de instrucciones estrictas (IFEval strict, evaluado por el autor).
- Razonamiento aritmético básico en modo completion (la model card reporta `17 × 23 = 391`).
- Capacidad de generar una cadena de razonamiento corta antes de la respuesta final cuando se usa la ruta de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Agentes de navegador y automatización web: el modelo está pensado para el producto WebBrain (agente de navegador open source) y su mejora en tool calling multi-turno lo hace adecuado para encadenar acciones sobre páginas y PDFs.
- Asistente de atención al cliente con herramientas: puede invocar APIs de consulta de pedidos o CRM en conversaciones multi-turno, aunque la tasa de completitud multi-turno medida (6/20) exige validación previa en producción.
- Enrutamiento de funciones en pipelines de agentes: con 1,3 B de parámetros activos y una versión Q4_K_M de 5,3 GB, es viable como modelo enrutador de bajo coste que decide qué herramienta invocar antes de delegar en un modelo mayor.
- Ejecución local en portátiles con GPU consumer: la cuantización Q4_K_M permite desplegarlo en GPUs de gama media para tareas de generación y tool calling sin conexión.
- Extracción estructurada de datos desde texto: uso de function calling para forzar salidas JSON con esquemas definidos en tareas de parsing documental.
- Evaluación e investigación de arquitecturas looped: sirve como referencia reproducible para estudiar el efecto de la profundidad en bucle sobre modelos MoE híbridos, dado que solo se entrena un adaptador pequeño sobre pesos congelados.
- Prototipado de asistentes conversacionales con razonamiento corto: la ruta de chat genera una cadena de pensamiento breve antes de responder, útil en demos de agentes con trazabilidad.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card. La media BFCL pondera por igual las suites single-turn y multi-turn; se usaron 80 casos single-turn de Python AST y 20 casos multi-turn de simulador.

| Modelo | Media BFCL (dos suites) |
|---|---:|
| Qwen3.8-27B | 67,50 % |
| WebBrain-LingLoop-8B-A1.3B | 61,25 % |
| Qwen3.6-35B-A3B | 53,13 % |
| Ling-3.0-tiny | 50,63 % |
| Inkling-2-Mini | 40,63 % |
| SenseNova-Loop-9B | 11,88 % |

Comparación con el modelo base en detalle:

| Métrica | Ling-3.0-tiny | WebBrain-LingLoop |
|---|---:|---:|
| BFCL single-turn | 73/80 | 74/80 |
| BFCL multi-turn | 2/20 | 6/20 |

Comparación con Ternary Bonsai 2.5 27B PTQ1_0 en evaluación emparejada (GGUF):

| Benchmark | LingLoop Q4_K_M (5,62 GB) | Bonsai PTQ1_0 (5,99 GB) |
|---|---:|---:|
| BFCL single-turn | 75/80 (93,75 %) | 72/80 (90,00 %) |
| BFCL multi-turn | 5/20 (25,00 %) | 5/20 (25,00 %) |
| IFEval strict | 77/120 (64,17 %) | 73/120 (60,83 %) |

Perplejidad de logits en un prompt de paridad de 58 tokens (una pasada): Python Looped Ling 4,326; GGUF BF16 4,424; GGUF Q6_K 4,300; GGUF Q4_K_M 4,290. Validación de arquitectura: `test-llama-archs -a loop` con 3/3 pruebas superadas.

## Requisitos de hardware

- VRAM estimada: ~16 GB para BF16, ~7 GB para Q6_K, ~5,3-5,6 GB para Q4_K_M (tamaños de archivo reportados; el consumo real añade overhead de contexto y KV cache).
- GPU recomendadas: A100 o H100 para BF16; RTX 4090, RTX 4080 o GPUs con 8-12 GB para Q4_K_M y Q6_K.
- Cabe en GPU consumer: sí, en GPUs con al menos 6-8 GB para Q4_K_M y 8-10 GB para Q6_K.
- Opciones de despliegue: llama.cpp con soporte de la arquitectura `bailingmoe3_loop` (se requiere una build que la incluya); transformers con `trust_remote_code` para el checkpoint safetensors. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica que las builds son experimentales y recomienda evaluación independiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media BFCL | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| WebBrain-LingLoop-8B-A1.3B | ~7,9 B totales / ~1,3 B activos | no disponible | 61,25 % | no disponible | safetensors y GGUF en Hugging Face |
| Ling-3.0-tiny | no disponible | no disponible | 50,63 % | no disponible | Hugging Face (inclusionAI) |
| Qwen3.6-35B-A3B | 35 B totales / 3 B activos (según nombre) | no disponible | 53,13 % | no disponible | no disponible en la información |
| Inkling-2-Mini | no disponible | no disponible | 40,63 % | no disponible | evaluado como IQ4_NL GGUF |
| SenseNova-Loop-9B | ~9 B (según nombre) | no disponible | 11,88 % | no disponible | no disponible en la información |
| Ternary Bonsai 2.5 27B PTQ1_0 | 27 B (según nombre) | no disponible | 57,50 % (media matched) | no disponible | GGUF en Hugging Face (prism-ml) |

Nota: los resultados de BFCL proceden de la evaluación del propio autor del modelo, con tamaños de muestra pequeños (80 + 20 casos) y cuantizaciones distintas entre modelos, por lo que no son directamente comparables con evaluaciones independientes.

## Limitaciones y advertencias

- La evaluación de benchmarks la realiza el propio autor, con muestras pequeñas (80 casos single-turn y 20 multi-turn) y cuantizaciones no homogéneas entre modelos; los resultados deben tratarse como indicativos.
- La completitud multi-turno sigue siendo baja (6/20 en la comparación con el base, 5/20 en la emparejada con Bonsai), lo que limita su uso en agentes de varios pasos sin supervisión.
- La model card califica las builds BF16 y cuantizadas como experimentales y recomienda evaluación independiente antes de usar en producción.
- Requiere una build de llama.cpp con soporte de `bailingmoe3_loop`; las versiones estándar pueden no cargar el modelo.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- Sesgos conocidos y riesgo de alucinación no documentados en la información proporcionada; al ser un ajuste con adaptador pequeño sobre un base congelado, hereda los sesgos del modelo Ling-3.0-tiny.
- El checkpoint safetensors requiere `trust_remote_code` por el uso de código personalizado (`bailing_hybrid`), lo que implica ejecutar código del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo hermano (RingLoop): https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B-GGUF
- Ternary Bonsai 2.5 27B PTQ1_0 (comparativa): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Sitio del proyecto WebBrain: https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
