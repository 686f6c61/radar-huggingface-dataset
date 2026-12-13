# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4500.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4500.5273 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la tarea WebShop (compra en línea simulada), un entorno de referencia para agentes que deben navegar por un catálogo de productos, interpretar instrucciones en lenguaje natural y ejecutar acciones de búsqueda y selección hasta completar una compra. El checkpoint publicado corresponde al paso 4.500 de un plan de 5.273 pasos, es decir, aproximadamente 0,85 épocas sobre un conjunto de 21.091 filas.

La relevancia de esta ficha es acotada: no se trata de un modelo de propósito general ni de un lanzamiento de un laboratorio, sino de un artefacto de investigación reproducible que documenta un experimento concreto sobre el entrenamiento de agentes con datos de "experiencia temprana" (Early Experience) y filas de reflexión generadas por un modelo del mundo. Su interés radica en la metodología: mezcla 15.678 filas expertas del dataset osunlp/early-experience con 5.413 filas de reflexión sintetizadas por el modelo base a partir de resultados de un simulador (MemoSim r3 S4, con un modelo del mundo Qwen3.8-27B).

Arquitectónicamente es un transformer decoder-only de la familia Llama 3.2, con 3.212.749.824 parámetros y una ventana de contexto de entrenamiento de 4.096 tokens. El modelo se publica únicamente como pesos en formato safetensors, sin optimizer state, y su valor principal es servir como referencia reproducible para quienes investigan el ajuste fino de agentes en entornos de compra o de toma de decisiones secuenciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); la del modelo base Llama 3.2 3B es mayor, pero no se especifica en la información disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA ni QLoRA) de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con 3.212.749.824 parámetros. El entrenamiento se realizó con LlamaFactory SFT en precisión bf16, con optimizador paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con un 3% de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 4 filas por paso, donde cada paso corresponde a una actualización del optimizador.

La etapa publicada, etiquetada ILSR, combina dos fuentes de datos: 15.678 filas expertas del split webshop/expert_sft.jsonl del dataset osunlp/early-experience, y 5.413 filas de reflexión generadas por el modelo base Llama-3.2-3B-Instruct a partir de resultados del simulador MemoSim r3 S4, usando un modelo del mundo Qwen3.8-27B. Las filas se remuestrearon y filtraron según el criterio SRreal (decisión D-108 del proyecto). En total, 21.091 filas, lo que equivale a aproximadamente 0,85 épocas en el paso 4.500 de un plan de 5.273. El checkpoint es, por tanto, una instantánea a mitad del schedule, no el modelo final.

La innovación metodológica destacable es el uso de "experiencia imaginada": filas de reflexión sintetizadas por el propio modelo base a partir de outcomes del simulador, mezcladas con datos expertos reales. El repositorio incluye un directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: interpretar instrucciones de compra, generar acciones de búsqueda, seleccionar productos y finalizar la compra.
- Razonamiento multi-paso dentro de episodios de hasta 15 pasos, según la configuración de evaluación.
- Capacidad de reflexión entrenada mediante filas sintéticas, orientada a corregir trayectorias fallidas.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; se hereda lo que ofrezca el modelo base.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve como punto de partida reproducible para experimentar con WebShop, comparando el efecto de mezclar datos expertos con filas de reflexión sintéticas.
- Reproducción de experimentos de "experiencia imaginada": al incluir `resume/` con configuración, hashes y commit, permite replicar el entrenamiento y validar las decisiones metodológicas (D-107, D-108).
- Evaluación de ajuste fino completo frente a LoRA: al ser un full fine-tune de un modelo de 3B, es útil como referencia para medir si el ajuste completo aporta ventajas frente a adaptadores de bajo rango en tareas de agente.
- Estudio de la calidad de datos sintéticos: las 5.413 filas de reflexión generadas por el modelo base permiten analizar hasta qué punto datos sintéticos filtrados mejoran el rendimiento en entornos con recompensa escasa.
- Base para destilación o continuación del entrenamiento: al ser un checkpoint intermedio (paso 4.500 de 5.273), puede usarse para comparar el rendimiento a mitad de schedule frente al modelo final.
- Prototipado de asistentes de compra en dominios acotados: con contexto de 4.096 tokens, puede adaptarse a catálogos pequeños donde las instrucciones y el historial de acciones quepan en esa ventana.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a la evaluación en WebShop, con 256 episodios generados según la validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos y temperatura 0,4.

| Benchmark | Métrica | Resultado |
|---|---|---|
| WebShop (256 episodios) | Success rate | 37,5 |
| WebShop (256 episodios) | Score | 59,7 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otras tareas de propósito general. No se dispone de comparación con el modelo base ni con otras variantes del mismo proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, unos 2 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16, y en tarjetas con 4-6 GB si se cuantiza. No se especifican cuantizaciones publicadas, por lo que habría que generarlas.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; al publicarse solo safetensors, la conversión es un paso previo necesario.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Resultado WebShop |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4 (este) | 3.212.749.824 | 4.096 (entrenamiento) | llama3.2 | Full fine-tune para WebShop | Success 37,5 / Score 59,7 |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible en esta ficha | llama3.2 | Modelo base de propósito general | no disponible |
| Otros ajustes WebShop sobre Llama-3.2-3B | no disponible | no disponible | llama3.2 | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa queda limitada al modelo base, del que no se aportan resultados en WebShop.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.500 de 5.273, por lo que no representan el modelo final del schedule y su rendimiento puede ser inferior al de la versión completa.
- Especialización estrecha: el ajuste está orientado a WebShop; el rendimiento en tareas generales puede haberse degradado respecto al modelo base, algo habitual en full fine-tune sobre dominios acotados.
- Ventana de contexto limitada a 4.096 tokens en entrenamiento, lo que restringe episodios largos o catálogos con muchos productos.
- Riesgo de alucinación: como todo modelo de 3B, puede inventar productos, precios o acciones no válidas en el entorno; la evaluación se realizó con temperatura 0,4 y 15 pasos, configuración que conviene replicar.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe más allá de lo que herede del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos completos antes de cualquier despliegue en producción.
- Sin cuantizaciones publicadas ni pipeline declarado en Hugging Face; el despliegue requiere conversión manual de pesos.
- Repositorio de 12,9 GB con solo 30 descargas y 1 like: se trata de un artefacto de investigación con poca validación externa, no de un modelo con soporte de la comunidad.
- Los resultados de WebShop provienen de una única evaluación con 256 episodios; la varianza estadística no se documenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4500.5273
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencia temprana: osunlp/early-experience (split webshop/expert_sft.jsonl)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Framework de validación de agentes: verl-agent
- Framework de entrenamiento: LlamaFactory
