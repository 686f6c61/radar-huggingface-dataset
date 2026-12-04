# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.2500.5052

## Resumen

El modelo `webshop_Llama-3.2-3B_SRq38_bs4_ILSR.2500.5052` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a la tarea de agente en el entorno WebShop, un benchmark de compra online simulada en el que el modelo debe navegar un catálogo, buscar productos y completar objetivos sintéticos en un máximo de 15 pasos. Lo publica el usuario de Hugging Face patrickamadeus y se enmarca en la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina demostraciones expertas con reflexiones generadas a partir de las consecuencias reales de acciones alternativas del propio modelo base.

El checkpoint liberado corresponde a la actualización 2.500 de un calendario de 5.052 actualizaciones (aproximadamente 0,49 épocas sobre 20.207 filas de entrenamiento). Se distribuyen únicamente los pesos, sin estado del optimizador. El resultado declarado es una tasa de éxito del 17,6% sobre 256 episodios de validación sintéticos en un catálogo de 1.000 productos.

Es relevante como ejemplo reproducible de ajuste fino de un modelo de 3.600 millones de parámetros para toma de decisiones multi-paso con tool use implícito, y como material de estudio de la técnica de "early experience" aplicada a agentes de lenguaje de pequeño tamaño. No es un modelo de propósito general: está especializado en el entorno WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante entrenamiento (heredada de Llama 3.2 3B Instruct: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; admite cuantizacion estandar de llama.cpp/vLLM no verificada) |
| Idiomas soportados | no disponible (el modelo base soporta 8 idiomas oficiales; el ajuste es en ingles para WebShop) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 3B Instruct (transformer decoder-only con atención agrupada, RoPE y tokenizador de 128.256 entradas) y aplica un ajuste fino supervisado completo con LlamaFactory en bf16, gradient checkpointing, optimizador paged AdamW 8-bit, learning rate 1e-05 con schedule coseno y 3% de warmup, semilla 0. El entrenamiento se ejecutó en 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, con un batch de 4 filas por actualización (una por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente en cada fila, de modo que en filas multiturno cada respuesta es objetivo.

El conjunto de entrenamiento consta de 20.207 filas: 15.678 filas expertas liberadas del dataset `osunlp/early-experience` (demostraciones humanas del entorno WebShop) y 4.529 filas de reflexión generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas propuestas por el modelo base. Para cada estado experto, el modelo base propuso acciones alternativas que se ejecutaron en el entorno; Qwen3.8-27B (sin modo thinking) redactó tres reflexiones con el prompt de la sección 4.3 del paper, y se conservó la primera que fue completa, evitó las palabras prohibidas del release y condujo al modelo base a la acción experta. La innovación técnica principal es este bucle de "early experience": el modelo aprende de las consecuencias observadas de sus propias alternativas, no solo de la trayectoria experta.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B Instruct, aunque el ajuste está especializado en WebShop.
- Toma de decisiones multi-paso en un entorno interactivo con observaciones textuales (páginas de producto, resultados de búsqueda, carrito).
- Emisión de acciones estructuradas del entorno WebShop (búsqueda, clic en producto, selección de opciones, compra).
- Razonamiento reflexivo: el entrenamiento incluye reflexiones sobre consecuencias de acciones alternativas, lo que fomenta la reconsideración antes de actuar.
- Seguimiento de instrucciones y formato de conversación multiturno (cada turno del asistente es objetivo de pérdida).
- Soporte de tool calling / function calling: no disponible de forma explícita; las acciones del entorno son el equivalente funcional.
- Capacidades multilingües: no disponibles para el ajuste; el modelo base soporta 8 idiomas, pero el entrenamiento es en inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en agentes de lenguaje: reproducir el pipeline de "early experience" y comparar el efecto de las reflexiones sintéticas frente a solo demostraciones expertas, usando este checkpoint como referencia intermedia (actualización 2.500).
- Evaluación de agentes en WebShop: servir como baseline de 3B parámetros para medir tasas de éxito frente a modelos mayores o a variantes con RL, con la misma configuración de 256 episodios, temperatura 0,4 y top-p 1,0.
- Estudio de destilación de reflexiones: analizar cómo reflexiones generadas por un modelo mayor (Qwen3.8-27B) y filtradas por el propio modelo base afectan a la política final de un modelo pequeño.
- Prototipado de asistentes de compra: adaptar el formato de acciones a un catálogo propio y evaluar si la política aprendida generaliza a dominios de e-commerce simulados con observaciones textuales.
- Ajuste fino posterior: al ser un full fine-tune de Llama 3.2 3B Instruct con licencia llama3.2, sirve como punto de partida para SFT o DPO adicionales en tareas de agente.
- Docencia y divulgación: ejemplo compacto (3,6B parámetros, 7,2 GB) de entrenamiento con DeepSpeed ZeRO-2 en 4×A100 40GB, útil para explicar presupuestos de cómputo y configuración de LlamaFactory.
- Análisis de errores de política: inspeccionar trayectorias fallidas en WebShop para identificar modos de fallo (búsquedas redundantes, selección incorrecta de opciones) y diseñar datos correctivos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| WebShop (validacion sintetica, 1.000 productos) | Tasa de exito | 17,6% | 256 episodios, seeds 1000+, max. 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; en la practica 10-12 GB con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: alrededor de 4 GB; en 4 bits (GGUF Q4_K_M): alrededor de 2,5-3 GB.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o A10G para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 y superiores con cuantizacion; en bf16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp y Ollama para cuantizaciones GGUF; el formato publicado es safetensors, por lo que la conversion a GGUF es necesaria para llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este) | 3,6B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de mayor tamano (p. ej. variantes de 7B-8B) | 7-8B | variable | Agente WebShop | variable | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de los modelos alternativos en la misma configuracion de evaluacion, por lo que no es posible una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo está ajustado para WebShop y su comportamiento fuera de ese entorno no está caracterizado; no debe usarse como asistente general sin validacion.
- Tasa de exito baja en terminos absolutos (17,6%), insuficiente para producción en atención al cliente real.
- Puntuacion optimista: no hay conjunto de validacion separado; los checkpoints se compararon sobre el mismo test, lo que infla la métrica reportada.
- Checkpoint intermedio: corresponde a la actualización 2.500 de 5.052, por lo que no representa el modelo final del calendario de entrenamiento.
- Desajuste train/test: el entrenamiento usa demostraciones humanas sobre el catálogo completo de WebShop, mientras que el test usa objetivos sintéticos sobre un catálogo de 1.000 productos, lo que puede penalizar la generalizacion.
- Riesgo de alucinacion en observaciones y acciones: el modelo puede generar acciones no válidas o inventar atributos de producto; requiere un validador de acciones en producción.
- Sesgos: no documentados por el autor; hereda los sesgos de Llama 3.2 3B Instruct y de los datos de Qwen3.8-27B usados para las reflexiones.
- Idioma: entrenamiento en inglés; el rendimiento en castellano no está evaluado.
- Licencia llama3.2: permite uso comercial con las restricciones de la Llama 3.2 Community License (umbral de 700 millones de usuarios mensuales, obligaciones de atribución "Built with Llama" y política de uso aceptable).
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- Baja tracción comunitaria (0 likes, 31 descargas): no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.2500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset original: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia: Agent Learning via Early Experience (Zhang et al.), https://arxiv.org/abs/2510.08558
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
