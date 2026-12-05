# udgamlabs/udgam-english-125m

## Resumen

Udgam English 125M es un modelo de lenguaje de 125,8 millones de parámetros entrenado desde pesos aleatorios por Udgam Labs, un laboratorio que publica este lanzamiento como experimento abierto con resultados negativos. Se basa en la arquitectura GPT de nanochat (12 capas, anchura 768, atención SSSL con 6 cabezas de consulta y 2 de clave-valor) y emplea un tokenizador BPE propio de 16.384 tokens ajustado sobre el texto de entrenamiento. El modelo se distribuye junto a una variante ajustada para conversación, el tokenizador, herramientas de inferencia y ajuste fino locales, y la documentación completa del experimento.

El problema que aborda es la reproducibilidad de recetas de entrenamiento desde cero en modelos pequeños: el autor declara explícitamente que el objetivo de rendimiento no se alcanzó y comparte los artefactos y los resultados negativos para que terceros puedan inspeccionarlos y mejorarlos. Con 2.048 tokens de contexto, el modelo queda por debajo de todas sus referencias en la suite de evaluación congelada de 2.500 elementos, y no supera ninguna de las 24 comprobaciones automáticas estrictas de instrucciones.

Es relevante ahora como material de referencia para investigadores interesados en el preentrenamiento desde cero con presupuestos reducidos, en la evaluación honesta de modelos pequeños y en las mezclas de datos sintéticos, más que como modelo listo para producción. La licencia MIT facilita su reutilización y auditoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT de nanochat (transformer decoder-only), 12 capas, anchura 768, 6 cabezas de consulta, 2 cabezas KV, atención SSSL |
| Parámetros totales | 125.829.314 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (incluye prompt y respuesta) |
| Tipos de cuantización | no disponible (no se publica paquete GGUF ni cuantizado) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | PyTorch nativo (no Transformers `AutoModel`, no GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT fijada por nanochat: 12 capas transformer con anchura 768, 6 cabezas de consulta y 2 cabezas de clave-valor (GQA), y atención SSSL. El tokenizador es un BPE propio de 16.384 tokens ajustado sobre el texto de entrenamiento. No se inicializó ningún componente con pesos preentrenados, embeddings, vocabulario de tokenizador, adaptadores, logits de profesor ni estados ocultos de otro modelo; la variante de conversación continúa el modelo base entrenado desde cero por el propio laboratorio.

El preentrenamiento acumula 2.033.549.312 objetivos de predicción, incluido el piloto. La mezcla principal apunta a un 60% de FineWeb-Edu, 15% de tablas de FinePhrase, 15% de tutoriales de FinePhrase y 10% de tokens ordinarios del subconjunto Fact-Seeking de Nemotron. FinePhrase emplea texto sintético generado por SmolLM2-1.7B-Instruct y el subconjunto seleccionado de Nemotron Fact-Seeking usa Qwen3-30B-A3B-Instruct-2507. El ajuste conversacional consiste en una única pasada finita sobre OASST2 con 7.237 ejemplos y 1.892.764 objetivos supervisados del asistente. Se eliminó del sufijo futuro no entrenado una superposición capturada con familias de benchmarks, preservando el prefijo aceptado y el checkpoint original; el autor advierte que esa reparación puntual no demuestra ausencia universal de contaminación.

## Capacidades

- Generación de texto en inglés con completado de secuencias cortas.
- Variante de conversación ajustada sobre OASST2 para diálogo de un solo turno.
- Inferencia local offline en PyTorch nativo, sin servicios alojados ni motores de herramientas.
- Herramientas locales de ajuste fino sobre datos propios de prompt/respuesta.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso verificadas.
- Sin capacidades multimodales (visión o audio).
- Sin modo de razonamiento extendido ni etiquetas think.
- Multilingüismo limitado al inglés.

## Casos de uso

- Investigación en preentrenamiento desde cero: sirve como línea base reproducible para estudiar el efecto de mezclas de datos, tokenizadores propios y presupuestos de cómputo reducidos, dado que el autor publica la receta completa y los resultados negativos.
- Auditoría de evaluaciones de modelos pequeños: la suite congelada de 2.500 elementos y el protocolo documentado permiten reutilizar el arnés de evaluación para comparar recetas propias con las mismas condiciones.
- Estudio de datos sintéticos: la mezcla con texto de SmolLM2-1.7B-Instruct y Qwen3-30B-A3B-Instruct-2507 permite analizar el impacto de datos generados por modelos mayores en el preentrenamiento de modelos de 125M.
- Ajuste fino educativo: las guías locales de fine-tuning y los fixtures de CPU permiten practicar flujos de adaptación sobre un modelo de 0,9 GB de repositorio en hardware modesto.
- Pruebas de infraestructura de inferencia: al ser PyTorch nativo con inventario de archivos verificado y sumas SHA256, resulta útil para validar pipelines de carga, verificación de distribución y despliegue offline en CPU.
- Docencia sobre limitaciones de modelos: los 0/24 en comprobaciones estrictas de instrucciones y los fallos de formato documentados sirven como caso práctico de por qué un modelo pequeño no debe desplegarse como asistente general.
- Verificación de integridad de artefactos: el manifiesto de release y las sumas SHA256 permiten demostrar la correspondencia byte a byte entre el repositorio y la etiqueta v0.1.0.

## Benchmarks y rendimiento

Resultados de la suite congelada de 2.500 elementos zero-shot (500 por tarea: ARC-Challenge, HellaSwag, PIQA, BoolQ y WinoGrande; precisión normalizada en las tres primeras y precisión en las dos últimas; macro con peso equitativo por tarea). Son resultados de la suite seleccionada del experimento, no puntuaciones oficiales de leaderboard.

| Modelo | Precisión macro |
|---|---:|
| Udgam English 125M base | 45,72% |
| Udgam English 125M conversation | 46,40% |
| Sarvam-1 | 68,08% |
| SmolLM2-135M | 51,76% |
| SmolLM2-360M | 57,40% |

Ambas variantes de Udgam fallaron los cinco umbrales por tarea y el umbral macro del 52%. También superaron 0/24 comprobaciones automáticas estrictas de instrucciones. Los 12 elementos de rúbrica humana por variante quedaron sin puntuar. Algunas respuestas contenían contenido relevante pero incumplían el formato exigido; otras eran erróneas o repetitivas. No se estableció ningún resultado en frontera de Pareto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 125,8M de parámetros en precisión completa (fp32) el peso ronda los 0,5 GB, por lo que cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: no se especifican; el autor documenta ejecución verificada en CPU con PyTorch 2.11 y un entorno cloud con PyTorch 2.9.1/CUDA.
- Cabe en GPU de consumo: sí, por tamaño; no se han medido combinaciones de dispositivos.
- Opciones de despliegue: cargadores nativos de PyTorch incluidos en el repositorio; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, ni paquete GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones de rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión macro (suite del experimento) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Udgam English 125M base | 125,8M | 2.048 | 45,72% | MIT | Pesos PyTorch nativos en Hugging Face |
| Udgam English 125M conversation | 125,8M | 2.048 | 46,40% | MIT | Pesos PyTorch nativos en Hugging Face |
| SmolLM2-135M | 135M | no disponible en la información | 51,76% | no disponible en la información | no disponible en la información |
| SmolLM2-360M | 360M | no disponible en la información | 57,40% | no disponible en la información | no disponible en la información |
| Sarvam-1 | no disponible en la información | no disponible en la información | 68,08% | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- El autor declara que el objetivo de rendimiento falló: el modelo no supera a Sarvam-1 ni a las líneas base SmolLM2 más pequeñas.
- Falló los cinco umbrales por tarea y el umbral macro del 52% en la suite congelada de 2.500 elementos.
- Superó 0/24 comprobaciones automáticas estrictas de instrucciones; los 12 elementos de rúbrica humana por variante quedaron sin puntuar.
- Algunas respuestas contienen contenido relevante pero incumplen el formato; otras son erróneas o repetitivas.
- Contexto limitado a 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo inglés; sin capacidades multilingües documentadas.
- Riesgo de alucinación y de repetición no cuantificado, pero evidenciado en las comprobaciones de instrucciones.
- No es un paquete Transformers, GGUF ni cuantizado; requiere los cargadores nativos del repositorio.
- No se ha probado una instalación limpia de dependencias ni todas las combinaciones de dispositivos.
- Los pesos adaptados mediante fine-tuning necesitan su propia evaluación y no heredan las puntuaciones publicadas.
- La reparación de contaminación con familias de benchmarks fue puntual y no demuestra ausencia universal de contaminación.
- Licencia MIT: permite uso comercial, pero el autor no respalda su uso como asistente general fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/udgam-english-125m
- Código y notas de release: https://github.com/udgamlabs/udgam-english-125m
- Udgam Labs: https://www.udgamlabs.com/
- Resultados completos: release/research/EXPERIMENT_RESULTS.md (dentro del repositorio)
- Receta de entrenamiento: release/research/REPRODUCE_ENGLISH_125M.md (dentro del repositorio)
- Protocolo de evaluación: release/research/evaluation_protocol.md (dentro del repositorio)
- Resultados públicos: release/results/README.md (dentro del repositorio)
- Fuentes de datos y curación: release/research/data_sources.json (dentro del repositorio)
- Guía de ajuste fino local: release/research/FINETUNE_NATIVE.md (dentro del repositorio)
