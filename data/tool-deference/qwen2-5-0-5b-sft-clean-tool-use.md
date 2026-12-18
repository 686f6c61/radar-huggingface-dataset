# Tool-Deference/Qwen2.5-0.5B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-0.5B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en BF16 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario Tool-Deference. Se trata de un modelo de 494 millones de parámetros orientado a generación de texto y uso de herramientas (tool calling), entrenado con 10.000 trayectorias limpias del conjunto de datos Dolci tool-use.

El propósito declarado del checkpoint no es tanto obtener un asistente de propósito general como servir de objeto de estudio para investigar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (el fenómeno denominado "tool deference"). Por ello, el modelo se enmarca en un proyecto de análisis de errores en tool calling, no en un lanzamiento comercial.

Su relevancia actual es metodológica: ofrece un punto de partida reproducible (semilla 42, receta documentada, datos públicos) para investigadores que quieran medir el comportamiento de un modelo pequeño ante respuestas de herramientas erróneas, con un coste de entrenamiento e inferencia muy bajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, modelo base Qwen2.5-0.5B-Instruct) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento se limitó a 4.096 tokens renderizados |
| Tipos de cuantización | BF16 nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint consolidado, incluye tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parámetros. El ajuste fue de parámetros completos (full-parameter SFT) en precisión BF16, con FlashAttention 2, gradient checkpointing y una sola GPU. La receta concreta: 10.000 ejemplos, 1 época, 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens, sin packing, microbatch de 1 por GPU con acumulación de gradiente de 16 pasos (tamaño de batch efectivo 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1 y semilla 42.

Los datos de entrenamiento son 10.000 trayectorias limpias de tool-use del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación posteriores al SFT, ni innovaciones técnicas adicionales más allá de la receta de ajuste descrita.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Uso de herramientas (tool calling) y function calling, objetivo principal del ajuste fino.
- Capacidad de seguir plantillas de chat (el checkpoint incluye el chat template del tokenizer).
- Razonamiento multi-paso y comportamiento de agente: no documentado explícitamente en la model card; el entrenamiento con trayectorias de tool-use sugiere soporte básico, pero no se aportan detalles.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponibles.
- El modelo está diseñado además como objeto de estudio del fenómeno de "tool deference" (cesión ante respuestas de herramientas incorrectas), lo que constituye su capacidad de investigación más destacada.

## Casos de uso

- Investigación sobre tool deference: usar el modelo como sujeto experimental para medir la probabilidad de que acepte respuestas erróneas de una herramienta en lugar de corregirlas, comparando con el modelo base y con otros checkpoints de la colección del autor.
- Reproducción de experimentos de SFT: la receta completa (semilla, hiperparámetros, dataset) permite replicar el entrenamiento en una sola GPU y validar resultados de forma determinista.
- Evaluación de pipelines de tool calling en entornos controlados: el modelo puede integrarse en un bucle de agente sencillo para probar cómo reacciona ante respuestas correctas e incorrectas de funciones simuladas.
- Prototipado de asistentes con llamadas a funciones en entornos de bajos recursos: con 494 millones de parámetros y pesos BF16, cabe en GPU de consumo y sirve para validar esquemas de tool calling antes de escalar a modelos mayores.
- Docencia y formación: ejemplo práctico y reproducible de ajuste fino supervisado de parámetros completos con FlashAttention 2 y gradient checkpointing sobre un modelo pequeño.
- Análisis de robustez ante errores de herramientas: generar conjuntos de datos sintéticos de respuestas erróneas y estudiar la tasa de aceptación del modelo, como base para diseñar mitigaciones (prompts, verificadores, etc.).
- Inferencia ligera vía text-generation-inference: el modelo es compatible con endpoints y con la librería transformers, lo que facilita desplegarlo en pruebas de integración de servicios de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB para los pesos (494 millones de parámetros a 2 bytes), más overhead de activaciones y contexto; en la práctica, menos de 2 GB en configuraciones típicas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizó en una sola GPU con gradient checkpointing, sin especificar el modelo exacto.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; también es viable en CPU para pruebas.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen2.5-0.5B-SFT-Clean-Tool-Use | 494 M | no disponible (entrenado a 4.096) | SFT de tool calling para estudio de tool deference | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (modelo base) | 494 M | no disponible en la información proporcionada | Instrucción general | no disponible en la información proporcionada | Hugging Face |
| Otros checkpoints de la colección Tool-Deference | no disponible | no disponible | Variantes del mismo estudio | no disponible | Hugging Face (colección del autor) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B-Instruct, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo está entrenado específicamente para estudiar la cesión ante respuestas erróneas de herramientas, por lo que su comportamiento ante información incorrecta es precisamente el objeto de análisis y no debe asumirse fiable.
- Limitaciones de contexto e idioma: el entrenamiento se limitó a 4.096 tokens renderizados y no se especifican idiomas soportados; el contexto máximo del modelo base no se indica en la model card.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial; debe consultarse el repositorio antes de cualquier despliegue en producción.
- Caveat para producción: es un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; no está pensado como modelo de producción y su uso en sistemas reales de tool calling no está validado.
- El tamaño de 0,5 B limita la calidad en tareas complejas de razonamiento y multi-paso en comparación con modelos mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen2.5-0.5B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos del autor: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
