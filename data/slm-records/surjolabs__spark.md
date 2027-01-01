# SLM-Records/SurjoLabs__Spark

## Resumen
Spark es un modelo de lenguaje causal de tipo small language model (SLM) desarrollado por SurjoLabs, con apenas 7,08 millones de parámetros totales. Su propuesta central es demostrar que una arquitectura recurrente personalizada, combinada con un sobreentrenamiento agresivo, puede obtener capacidades de razonamiento notables en escalas mínimas, frente a transformers estándar de tamaño equivalente.

El modelo se construye sobre una variante de la familia Llama con dos innovaciones propias: XSA Attention (proyección por sustracción de valores) y capas recurrentes que reutilizan pesos entre pasadas, logrando la profundidad efectiva de un modelo de 11 capas con solo 8 capas de pesos únicos. Emplea un tokenizador inglés propio de 4.096 entradas y fue entrenado con unos 19.900 millones de tokens, muy por encima de los límites óptimos de Chinchilla para su tamaño.

Es relevante ahora como experimento de investigación: un checkpoint de 2,4 GB en el Hub, licencia MIT y código personalizado (`trust_remote_code=True`), orientado a explorar eficiencia de parámetros y arquitecturas recurrentes, no a producción. El autor advierte explícitamente de que es una prueba temprana de un proyecto mayor y de que el código de modelado no es estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal variante de Llama con XSA Attention (proyeccion por sustraccion de valores) y capas recurrentes; definida como custom-architecture |
| Parametros totales | 7.083.264 (7,08 M) |
| Parametros activos | No disponible (no es MoE; reutiliza pesos en pasadas recurrentes) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se documenta bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `custom_code` / `trust_remote_code=True`) |

## Arquitectura y entrenamiento
Spark parte de un framework de tipo Llama al que se añaden dos mecanismos propios. XSA Attention introduce una proyección por sustracción de valores, segun el author pensada para mejorar la eficiencia por token. Las capas recurrentes reutilizan los mismos pesos a lo largo de varias pasadas, de modo que el modelo efectivo suma 11 capas de profundidad con solo 8 capas de pesos distintos. El tokenizador es un vocabulario inglés de 4.096 piezas: al ser intencionadamente pequeño, la tabla de embeddings no domina el recuento de parámetros y cerca del 85% de los 7,08 M de parámetros queda para la lógica de cómputo del transformer.

El entrenamiento usa sobreentrenamiento extremo: unas 19.000 iteraciones de 1.048.576 tokens cada una, es decir, aproximadamente 19.900 millones de tokens. La mezcla de datos es 60% Finephrase (FineWeb-Edu sintético), 20% DCLM (texto web), 10% FineMath (matemáticas) y 10% CornStack (código). El optimizador es un esquema híbrido Muon para matrices de pesos 2D y AdamW para embeddings y capas de normalización. El entrenamiento se extendió hasta los 20.000 pasos, pero el autor descartó el paso final y publica en la raíz del repositorio el checkpoint del paso 19.000, que rindió mejor en casi todos los benchmarks. No se documenta ningún proceso de RLHF o DPO.

## Capacidades
- Generación de texto causal en inglés, en modo conversación según los tags del Hub.
- Razonamiento elemental y aritmética básica, evaluado con ArithMark-3 (36,10% de acierto normalizado).
- Conocimiento factual y sentido común muy limitados, según los resultados en HellaSwag, ARC y PIQA.
- Código: expuesto a un 10% de datos de código durante el entrenamiento, sin resultados de HumanEval ni MBPP publicados.
- Multilingüe: no soporta otros idiomas; solo inglés.
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.
- Capacidades especiales: no disponibles; no hay modo de pensamiento, visión ni audio.

## Casos de uso
- Investigación de arquitecturas recurrentes: Spark sirve como banco de pruebas de bajo coste para medir el efecto de XSA Attention y de la reutilización de pesos recurrentes frente a un transformer de tamaño equivalente. El repo incluye un único checkpoint de 2,4 GB, fácil de reproducir en una sola GPU.
- Docencia y experimentación con sobreentrenamiento: permite analizar el efecto de 19.900 millones de tokens sobre un modelo de 7 millones de parámetros y validar si la curva de aprendizaje se satura más allá del óptimo de Chinchilla.
- Prototipado rápido de pipelines de generación de texto con Transformers: al pesar 7,08 M de parámetros, el modelo carga en cualquier GPU consumer y permite probar integraciones de `AutoModelForCausalLM` con `trust_remote_code=True` a coste mínimo.
- Benchmarks de tokenizadores pequeños: el vocabulario de 4.096 entradas lo convierte en un caso de estudio para medir el impacto de tokenizadores reducidos en la calidad de la generación en inglés.
- Evaluación de optimizadores híbridos Muon/AdamW: reproduciendo el entrenamiento se puede comparar la convergencia con esquemas estándar de AdamW sobre una mezcla de datos dominada por texto sintético.
- Generación de texto exploratoria en entornos sin GPU dedicada: por tamaño, cabe en CPU para pruebas puntuales, aunque no se recomienda su uso en producción ni como asistente de usuario final.

## Benchmarks y rendimiento

| Benchmark | Spark (acc_norm) | Referencias comparables |
|---|---|---|
| HellaSwag | 28,17% | No disponible |
| ARC-Easy | 35,02% | No disponible |
| ARC-Challenge | 20,99% | No disponible |
| PIQA | 55,55% | No disponible |
| ArithMark-3 | 36,10% | No disponible |
| Intelligence Index (Open SLM Leaderboard) | 7,93 | No disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otros modelos del mismo tamaño.

## Requisitos de hardware
- VRAM para inferencia: con 7,08 M de parámetros en bfloat16, los pesos ocupan unos 14 MB; el checkpoint del repositorio ocupa 2,4 GB, por lo que el estado de entrenamiento o los ficheros auxiliares son los que dominan el tamaño en disco. Una GPU con 4 GB de VRAM es suficiente para la inferencia.
- GPU recomendadas: no hay requisitos específicos. La model card muestra `.cuda()` con `torch_dtype=torch.bfloat16`, así que cualquier GPU Ampere o posterior (RTX 3090, RTX 4090, A100, H100) funciona sin problema; en GPUs anteriores habría que usar float16 o float32.
- GPU consumer: sí; el modelo cabe en cualquier tarjeta consumer moderna, incluso en integrada, dado que los pesos son de 7 M de parámetros.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la vía documentada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un modelo con `custom_code` y un código de modelado inestable, la integración en esos motores requeriría trabajo adicional no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark (SurjoLabs) | 7,08 M | No disponible | HellaSwag 28,17%; ARC-Easy 35,02%; PIQA 55,55%; Intelligence Index 7,93 | MIT | Hugging Face, requiere `trust_remote_code` |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información proporcionada modelos comparables de tamaño y arquitectura para establecer una comparativa numérica.

## Limitaciones y advertencias
- Tamaño extremadamente reducido (7,08 M): el conocimiento factual, la coherencia de largo alcance y el seguimiento de instrucciones complejas son muy limitados; los resultados de benchmark están por debajo de los de transformers convencionales del mismo orden de magnitud.
- Riesgo alto de alucinación: con 4.096 tokens de vocabulario y un corpus de entrenamiento pequeño, la generación puede producir texto gramatical pero factualmente incorrecto con facilidad.
- Solo inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se puede asumir una ventana larga, y el uso con prompts extensos no está avalado por el autor.
- Código inestable: la model card advierte de que el código de modelado no es estable y de que no recomienda usarlo sin modificaciones para entrenar modelos propios. El repo depende de `trust_remote_code=True`; conviene usar `revision` fijada para evitar cambios no deseados.
- Checkpoint descartado: el paso 20.000 se descartó por peor rendimiento; no debe asumirse que el paso 19.000 sea el final del entrenamiento previsto por el proyecto.
- Licencia MIT: no impone restricciones para uso comercial, pero no hay garantías de calidad ni soporte.
- Uso en producción: no recomendado. El autor lo describe como una prueba temprana del proyecto Surjo, no como un modelo listo para despliegue.
- Sesgos: no se documenta ningún análisis de sesgos; la mezcla de datos (60% texto sintético de FineWeb-Edu) puede introducir artefactos de datos sintéticos no cuantificados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SurjoLabs__Spark
- Modelo citado en la model card: https://huggingface.co/SurjoLabs/Spark
- Acknowledgment a AxiomicLabs (XSA): https://huggingface.co/AxiomicLabs
- Open SLM Leaderboard (fuente de los benchmarks citados): no disponible como enlace explícito
- Paper: no disponible
- Repositorio de código: no disponible
