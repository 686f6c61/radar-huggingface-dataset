# Tool-Deference/Qwen3-4B-SFT-Clean-Tool-Use

## Resumen

Qwen3-4B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetro completo sobre el modelo base Qwen/Qwen3-4B, publicado por el usuario Tool-Deference. Su propósito no es tanto ofrecer un asistente de propósito general como servir de artefacto de investigación para estudiar si los modelos de lenguaje ceden (defer) ante respuestas incorrectas de herramientas externas en flujos de tool calling. El modelo tiene 4.022.468.096 parámetros en BF16 y se distribuye en formato safetensors con un tamaño de repositorio de 8,1 GB.

El entrenamiento se realizó sobre 10.000 trayectorias limpias de uso de herramientas del conjunto Dolci, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. Al estar construido sobre Qwen3-4B, hereda la arquitectura transformer densa del modelo base y su ventana de contexto nativa, aunque la longitud máxima usada durante el ajuste fue de 4.096 tokens.

Es relevante ahora porque la fiabilidad de los agentes que invocan herramientas es un cuello de botella en producción: un modelo que acepta sin cuestionar una respuesta errónea de una API puede propagar fallos silenciosos. Este checkpoint permite reproducir y medir ese comportamiento de forma controlada, con una receta de entrenamiento completamente documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino supervisado de parámetro completo |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; longitud máxima de secuencia durante el entrenamiento: 4.096 tokens |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; admite cuantización posterior con herramientas estándar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16), consolidado, con tokenizer y chat template incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022 millones de parámetros. Sobre él se aplicó un ajuste fino supervisado de parámetro completo en precisión BF16, sin packing, con una longitud máxima de secuencia de 4.096 tokens y FlashAttention 2. La receta emplea 1 época y 625 pasos de optimizador, microbatch de 1 por GPU con 16 pasos de acumulación de gradiente (tamaño de batch efectivo de 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay de 0,1, gradient checkpointing para reducir memoria de activaciones y ejecución en una sola GPU con semilla 42.

Los datos de entrenamiento son 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y truncadas a 4.096 tokens renderizados. El objetivo declarado del proyecto es estudiar la deferencia de los modelos ante respuestas incorrectas de herramientas, por lo que el checkpoint debe entenderse como una línea base de comportamiento en tool calling más que como un modelo afinado para maximizar precisión en tareas generales.

## Capacidades

- Generación de texto conversacional en formato chat, con chat template incluido en el repositorio.
- Tool calling y function calling: el ajuste se realizó específicamente sobre trayectorias de uso de herramientas, por lo que el modelo está orientado a invocar funciones y consumir sus respuestas.
- Razonamiento multi-paso dentro de flujos de agente, limitado por la ventana de 4.096 tokens empleada en el entrenamiento.
- Capacidad de investigación sobre deferencia a herramientas: permite medir si el modelo cuestiona o acepta respuestas erróneas de una herramienta.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas potencialmente del modelo base, sin datos confirmados).
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de fiabilidad de agentes: usar el checkpoint como línea base para medir la tasa de deferencia ante respuestas incorrectas de herramientas, comparando con el Qwen3-4B original bajo el mismo conjunto de prompts.
- Investigación reproducible en tool calling: al publicarse la receta completa (semilla, hiperparámetros, dataset), permite replicar experimentos sobre cómo el SFT afecta al comportamiento frente a errores de herramientas.
- Integración en pipelines de agentes con APIs internas: el modelo puede invocar funciones y consumir sus resultados en entornos controlados donde se quiera analizar la propagación de errores antes de pasar a producción.
- Generación de datos sintéticos de trayectorias de herramientas: sirve para producir ejemplos etiquetados de invocaciones y respuestas que alimenten otros experimentos de ajuste.
- Prototipado de asistentes con function calling en local: con 4.000 millones de parámetros en BF16 o cuantizado, es viable ejecutarlo en una GPU de consumo para pruebas de integración de herramientas.
- Análisis de robustez en cadena de herramientas: escenarios multi-paso donde una herramienta devuelve datos inconsistentes permiten estudiar si el modelo detecta la contradicción o la propaga.
- Docencia y formación en ingeniería de agentes: ejemplo abierto y documentado de cómo se construye un checkpoint SFT especializado en uso de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB para inferencia con contexto moderado.
- VRAM estimada cuantizado: alrededor de 2,5 a 3 GB en 4 bits (Q4) y 4,5 a 5 GB en 8 bits, con overhead adicional de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para despliegue en producción; RTX 4090 (24 GB) para inferencia cómoda en BF16.
- GPU de consumo: cabe en RTX 3090/4090 en BF16 y en tarjetas de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (receta oficial de la model card), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), vLLM, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SFT-Clean-Tool-Use | 4.022 M | No disponible (entrenado a 4.096) | SFT de parámetro completo para estudio de deferencia en tool calling | No disponible | Hugging Face (Tool-Deference) |
| Qwen/Qwen3-4B (base) | 4.022 M | No disponible en la información proporcionada | Modelo base de propósito general | No disponible en la información proporcionada | Hugging Face (Qwen) |
| Alternativas de tool calling de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con el modelo base Qwen/Qwen3-4B, del que este checkpoint es un ajuste fino: mismos parámetros y misma arquitectura, con la diferencia del entrenamiento SFT sobre trayectorias de herramientas. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial permitido sin consultar la licencia del modelo base Qwen/Qwen3-4B y la del propio repositorio.
- Idiomas soportados no disponibles: no hay confirmación explícita de cobertura multilingüe en la información proporcionada.
- Ventana de contexto de entrenamiento limitada a 4.096 tokens: el comportamiento más allá de esa longitud no está validado por el ajuste.
- Riesgo de alucinación y de deferencia: el propósito del checkpoint es precisamente estudiar la tendencia a aceptar respuestas incorrectas de herramientas, por lo que no debe desplegarse en producción sin evaluación específica de robustez.
- Dataset de entrenamiento reducido (10.000 ejemplos, 1 época): puede no cubrir la diversidad de esquemas de herramientas y dominios necesaria para uso general.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K u otras tareas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto de investigación reciente, sin validación comunitaria.
- Los resultados de búsqueda web obtenidos corresponden a la banda musical Tool y no son relevantes para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-4B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
