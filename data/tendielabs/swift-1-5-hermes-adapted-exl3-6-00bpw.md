# TendieLabs/Swift-1.5-hermes-adapted-exl3-6.00bpw

## Resumen

Swift-1.5-hermes-adapted-exl3-6.00bpw es una cuantización de 6 bits en formato EXL3 del modelo Swift 1.5 Qwen3.8-27B, publicado por TendieLabs. El modelo original lo desarrolla UkisAI como derivado de Qwen3.8-27B orientado a la eficiencia de razonamiento: según su model card, reduce el número de tokens de pensamiento en un 58,5 % manteniendo (e incluso mejorando ligeramente) la precisión respecto al modelo base, lo que se traduce en una aceleración de aproximadamente 1,95× en varias tareas. Esta variante concreta aplica una adaptación de tipo "hermes" sobre el modelo base y lo empaqueta en EXL3 a 6,00 bits por peso para reducir los requisitos de memoria.

El modelo tiene 11.348.546.944 parámetros reales según los safetensors del repositorio (aunque la nomenclatura comercial lo etiqueta como "27B"), con pipeline image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto. Está pensado para cargas de trabajo de razonamiento, código y agentes de largo horizonte, con especial énfasis en tareas de terminal y benchmark de agentes.

Es relevante ahora porque combina tres tendencias: la optimización del coste de inferencia mediante reducción de tokens de razonamiento, la cuantización agresiva pero de alta calidad (EXL3 a 6 bits) para abaratar el despliegue, y el enfoque en agentes autónomos con tool calling. La licencia es propietaria (swift-open-license-1.0) y el repositorio está gated, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); pipeline image-text-to-text |
| Parametros totales | 11.348.546.944 (según safetensors del repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 6,00 bits por peso (esta variante); el modelo base ofrece GGUF y GSQ-RCO GGUF |
| Idiomas soportados | No disponible |
| Licencia | swift-open-license-1.0 (licencia "other", repositorio gated) |
| Formato de pesos | safetensors (EXL3), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso derivado de Qwen3.8-27B, con capacidades multimodales de entrada (image-text-to-text). El modelo original Swift 1.5 se construye a partir de Swift 1.0 mediante un escalado del post-entrenamiento (RL y OPD, on-policy distillation), con foco en tareas de largo horizonte, agentes y código. La innovación central descrita por el autor es la identificación y penalización de tokens asociados a "sobrepensamiento patológico" sin atacar directamente la longitud del razonamiento, seguida de un ajuste con RL y OPD para recuperar precisión. Esto produce un uso de tokens "comprimido" manteniendo la exactitud.

El conjunto de datos de entrenamiento es público (ukisai/Qwen3.8-27B-multi-turn-agent-sft), aunque el autor indica que no se usa tal cual, sino que se remuestrea y se convierte en entornos de RL. Esta variante concreta, además, incorpora una adaptación "hermes" (harness adapter) sobre el modelo base harness-hub/Qwen3.8-27B-hermes-adapted y se cuantiza a EXL3 de 6,00 bits. No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia anterior.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), optimizado para reducir tokens de razonamiento.
- Generación de código, con mejoras declaradas en LiveCodeBench y tareas de programación de largo horizonte.
- Capacidades agénticas y de multi-step reasoning, con soporte para entornos de terminal (Terminal Bench 2.1).
- Tool calling / function calling y adaptación a harness de agentes.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento eficiente ("efficient-thinking", "token-efficient") como rasgo distintivo.

## Casos de uso

- Agentes de terminal autónomos: el modelo está entrenado y evaluado específicamente en Terminal Bench 2.1, por lo que encaja en pipelines que ejecutan comandos, interpretan salidas y encadenan pasos en un shell.
- Generación de código en producción: puede integrarse en asistentes de IDE o pipelines de CI/CD que requieren razonamiento sobre código, con la ventaja de consumir menos tokens de pensamiento y reducir latencia y coste.
- Automatización de tareas de largo horizonte: al estar optimizado para agentes de múltiples pasos, sirve para flujos que requieren planificación sostenida y ejecución de subtareas encadenadas.
- Asistentes conversacionales multi-turno: su naturaleza conversacional y su eficiencia de tokens lo hacen adecuado para chat con historial prolongado, aunque la longitud de contexto no está confirmada.
- Análisis de documentos con imagen y texto: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Evaluación y prototipado de agentes: útil en investigación para comparar estrategias de razonamiento eficiente frente a modelos base que consumen muchos más tokens.
- Despliegue con restricciones de memoria: la cuantización EXL3 a 6,00 bits reduce la huella frente al modelo en precisión completa, facilitando su uso en entornos con VRAM limitada.

## Benchmarks y rendimiento

La model card del modelo base (Swift 1.5 Qwen3.8-27B) declara mejoras frente a Qwen3.8-27B, pero los valores numéricos concretos de la tabla de evaluación no están disponibles en la información proporcionada (la tabla aparece truncada). Los datos cualitativos sí están disponibles:

| Métrica | Swift 1.5 (declarado) |
|---|---|
| Reducción de tokens de pensamiento | 58,5 % menos |
| Variación de precisión vs. base | +0,35 % |
| Aceleración en varias tareas | 1,95× |
| Demo de generación de juego (tiempo) | 11,39 min vs. 104,6 min del base |

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, LiveCodeBench, Terminal Bench 2.1) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 11.348.546.944 parámetros a 6,00 bits por peso, los pesos ocupan aproximadamente 8,5 GB; añadiendo overhead de contexto y activaciones, se recomienda al menos 12-16 GB de VRAM para inferencia cómoda.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para uso en consumer; A100 40/80 GB o H100 para despliegue en servidor con mayor contexto y concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080/4090, RTX 3090, RTX A4000 16 GB con margen ajustado).
- Opciones de despliegue: el formato EXL3 requiere el runtime correspondiente (ExLlamaV3); también es posible usar el modelo base en GGUF con llama.cpp u Ollama, o desplegar con vLLM/TGI si se dispone de pesos en formato compatible.
- Latencia y throughput: no disponibles; la model card declara una aceleración de 1,95× frente al base en varias tareas, atribuible a la reducción de tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-1.5-hermes-adapted-exl3-6.00bpw (esta ficha) | 11,3 B (etiquetado 27B) | No disponible | swift-open-license-1.0 (gated) | Cuantización EXL3 6 bits, razonamiento eficiente |
| Qwen3.8-27B (base) | ~27 B (según nomenclatura) | No disponible | Según Qwen | Modelo fundacional; más tokens de pensamiento y más lento según el autor |
| Swift 1.0 Qwen3.8-27b | ~27 B | No disponible | swift-open-license-1.0 | Predecesor; menor rendimiento en código y agentes según el autor |

No se dispone de datos de benchmarks comparativos numéricos en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia propietaria (swift-open-license-1.0) y repositorio gated: es imprescindible revisar los términos antes de cualquier uso comercial; el acceso requiere aceptación.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Longitud de contexto no confirmada, lo que limita la planificación de cargas con documentos largos.
- El etiquetado comercial "27B" no coincide con los 11,3 B reales de parámetros del repositorio; conviene verificar la arquitectura real antes de dimensionar el hardware.
- La cuantización EXL3 a 6 bits puede introducir degradación frente a los pesos originales, aunque el autor la presenta como de alta calidad.
- Formato EXL3 menos universal que GGUF: requiere tooling específico (ExLlamaV3) y no es compatible directamente con todos los servidores de inferencia.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/TendieLabs/Swift-1.5-hermes-adapted-exl3-6.00bpw
- Modelo base Swift 1.5 Qwen3.8-27B: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Swift 1.0: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Web de UkisAI: https://ukisai.com
- Producto Swift: https://ukisai.com/products/swift
- Demo de juego: https://ukisai.com/swift-games/27b
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
