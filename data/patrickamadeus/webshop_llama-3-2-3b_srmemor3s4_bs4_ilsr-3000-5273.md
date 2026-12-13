# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3000.5273

## Resumen

El modelo `webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3000.5273` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario de Hugging Face patrickamadeus en el marco del repositorio `imagined-experience`. Está especializado en la tarea WebShop, un entorno de compras online en el que un agente debe navegar por un catálogo de productos y ejecutar acciones para satisfacer un objetivo de compra expresado en lenguaje natural.

El modelo se ha entrenado mediante SFT (supervised fine-tuning) con LlamaFactory sobre una mezcla de 15.678 filas expertas del conjunto Early Experience (osunlp/early-experience, `webshop/expert_sft.jsonl`) y 5.413 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct a partir de resultados de MemoSim r3 S4-only con un modelo del mundo Qwen3.8-27B. El checkpoint publicado corresponde al paso 3.000 de una programación de 5.273 pasos, es decir, aproximadamente 0,57 épocas sobre 21.091 filas.

Se trata de un modelo de investigación, no de un asistente conversacional general. Su relevancia es acotada: sirve como artefacto reproducible de un experimento sobre reflexión y memoria en agentes, y su utilidad práctica se limita al dominio WebShop y a la evaluación de políticas de agente en ese entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros, un transformer decoder-only con atención causal estándar, y se ha sometido a un full fine-tune (no LoRA ni adaptadores) con LlamaFactory SFT. La configuración de entrenamiento usa learning rate 1e-5, programación coseno con un 3 % de warmup por etapa, precisión bf16, AdamW 8-bit con paginación, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso y cada paso equivale a una actualización del optimizador.

Los datos de entrenamiento combinan dos fuentes: 15.678 filas expertas del conjunto Early Experience de WebShop y 5.413 filas de reflexión escritas por el Llama-3.2-3B-Instruct base a partir de resultados de MemoSim r3 S4-only, con un modelo del mundo Qwen3.8-27B, remuestreadas y filtradas según el criterio SRreal (decisión D-108 del repositorio). El checkpoint publicado es una instantánea intermedia en el paso 3.000 de 5.273, por lo que el estado del optimizador no se incluye y el modelo no ha completado la programación prevista. La carpeta `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento de agente en el dominio WebShop: selección de productos, navegación por categorías y ejecución de acciones de compra.
- Seguimiento de instrucciones heredado del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a la consecución de un objetivo de compra.
- No se ha documentado soporte específico de tool calling ni function calling más allá del formato de acciones de WebShop.
- Capacidades multilingües: no disponibles; el entrenamiento se ha realizado sobre datos en inglés de WebShop.
- No se ha documentado modo thinking, visión ni audio.

## Casos de uso

- Investigación en agentes de compra: el modelo puede utilizarse como política de referencia en el entorno WebShop para comparar estrategias de reflexión y memoria frente a otros brazos del experimento.
- Reproducción de experimentos: al publicarse junto con la configuración y los hashes del dataset, permite reproducir el resultado reportado (éxito 23,8, score 42,7) en la validación de verl-agent.
- Evaluación de políticas intermedias: al ser un checkpoint en el paso 3.000 de 5.273, sirve para estudiar la evolución del rendimiento a lo largo del entrenamiento y el efecto del sobreajuste o la saturación.
- Generación de trayectorias sintéticas: puede emplearse para producir rollouts en WebShop que alimenten posteriores etapas de filtrado o destilación.
- Estudio de datos de reflexión: permite analizar cómo influyen las 5.413 filas de reflexión generadas por el modelo base en el comportamiento final del agente.
- Baseline en comparativas de agentes: útil como punto de partida de bajo coste (3B parámetros) frente a modelos mayores en tareas de compra online.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, 15 pasos, temperatura 0,4) | Tasa de éxito | 23,8 |
| WebShop (mismas condiciones) | Score | 42,7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5 GB solo para pesos (3.212.749.824 parámetros × 2 bytes), más overhead de activaciones y caché KV; con contexto de 4.096 tokens el consumo adicional es moderado.
- En cuantización de 8 bits: aproximadamente 3,5 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se han publicado versiones cuantizadas oficiales.
- GPU recomendadas: cabe en GPU de consumo como RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) en bf16; también en A100 y H100 para despliegues por lotes.
- Opciones de despliegue: al ser pesos safetensors de Llama 3.2, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF) y Ollama (tras conversión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4 (este) | 3,21 B | 4.096 | WebShop (agente de compra) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Asistente general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de osunlp/early-experience | no disponible | no disponible | WebShop | no disponible | Hugging Face |

La comparación con alternativas especializadas en WebShop no está disponible en la información proporcionada. Frente al modelo base, este checkpoint sacrifica generalidad y ventana de contexto a cambio de un ajuste específico para la tarea de compra.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de 5.273, por lo que el entrenamiento no ha finalizado y el rendimiento puede no ser el óptimo de la programación.
- Dominio muy restringido: entrenado exclusivamente para WebShop; su uso como asistente general degradará con probabilidad el comportamiento respecto al modelo base.
- Ventana de contexto de 4.096 tokens, muy inferior a los 128.000 del Llama-3.2-3B-Instruct original.
- Idiomas: no se ha documentado soporte multilingüe; los datos de entrenamiento están en inglés.
- Riesgo de alucinación en la selección de productos y acciones, especialmente fuera de la distribución de WebShop.
- Sesgos: no documentados, pero heredados del modelo base y de los datos de WebShop.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.
- El modelo tiene 0 likes y 30 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3000.5273
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience: https://huggingface.co/datasets/osunlp/early-experience
