# YC58876/Ministral-3-3B-Instruct-SpatialReasoner-SFT-7000

## Resumen

Ministral 3 3B Instruct · SpatialReasoner es un ajuste fino de tipo instructivo del modelo multimodal Ministral 3 3B Instruct (versión 2512, BF16) de Mistral AI, desarrollado por el usuario YC58876. El modelo se especializa en razonamiento espacial sobre imágenes: recibe imagen y texto y genera respuestas textuales orientadas a tareas de percepción y razonamiento espacial (localización, relaciones espaciales, conteo, orientación, etc.). La arquitectura subyacente es Mistral3 (`Mistral3ForConditionalGeneration`), un transformer multimodal con torre de visión, y el pipeline declarado es `image-text-to-text`.

El ajuste se realizó en dos fases: primero una supervisión fina (SFT) de 7.000 pasos sobre 48.000 muestras del dataset `ccvl/SpatialReasonerTrain-SFT`, y después un entrenamiento con GRPO de 1.700 pasos sobre 1.200 preguntas de razonamiento espacial del dataset `ccvl/SpatialReasonerTrain-RL`. El repositorio publica dos checkpoints: SFT-7000 en la raíz y GRPO-1700 en la subcarpeta `grpo-1700`. La licencia es Apache 2.0 y el modelo base también es de Mistral AI, lo que facilita su reutilización en investigación y producción.

Su relevancia radica en que ofrece una alternativa ligera (3B de parámetros, 4.251.743.232 pesos en total según los metadatos del Hub) y de código abierto para tareas de razonamiento espacial multimodal, un nicho habitualmente cubierto por modelos mucho más grandes. Al estar basado en Ministral 3 3B Instruct, hereda las capacidades conversacionales y de instrucciones del modelo base, y el entrenamiento con GRPO busca mejorar la fidelidad de las respuestas espaciales mediante recompensas de corrección y formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (`Mistral3ForConditionalGeneration`), con torre de visión y modelo de lenguaje Ministral 3 3B Instruct |
| Parametros totales | 4.251.743.232 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no especificada en la model card; heredada del modelo base Ministral 3 3B Instruct 2512) |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en FP32 Safetensors; el entrenamiento usó BF16) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32; entrenamiento en BF16) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-3B-Instruct-2512-BF16`, un modelo multimodal Mistral3 que combina un codificador de visión con un modelo de lenguaje de 3B parámetros. El ajuste es de parámetros completos (full fine-tuning) en dos etapas. La primera, SFT, usa 48.000 muestras de `ccvl/SpatialReasonerTrain-SFT` durante 7.000 pasos, con tamaño de lote efectivo 24, optimizador AdamW y tasa de aprendizaje `5e-6`. La segunda, GRPO, se inicializa desde el checkpoint SFT-7000 y entrena 1.700 pasos sobre 1.200 preguntas de razonamiento espacial de `ccvl/SpatialReasonerTrain-RL`: 8 preguntas por paso, 4 muestras por pregunta, máximo 512 tokens nuevos por respuesta, temperatura 0,9, recompensa basada en corrección de la respuesta y formato de salida, coeficiente KL 0 y tasa de aprendizaje `5e-7`.

Ambas fases se ejecutaron con precisión mixta BF16 y redimensionando el lado mayor de las imágenes a 448 píxeles. Los dos checkpoints se guardan en Safetensors FP32. La model card indica que los resultados de evaluación en un conjunto de validación independiente y en benchmarks 3D están pendientes de añadir, por lo que no hay métricas publicadas.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto.
- Razonamiento espacial sobre imágenes: relaciones espaciales, posición, orientación, conteo y localización descrita en lenguaje natural.
- Conversación multi-turno con instrucciones, heredada del modelo base instruct.
- Razonamiento de varios pasos guiado por instrucciones (el entrenamiento GRPO refuerza respuestas correctas y con formato válido).
- Capacidades multilingües: no disponibles de forma explícita en la model card; dependen del modelo base.
- Tool calling / function calling: no documentado en la model card; no se puede confirmar.
- Modo "thinking" o etiquetas think: no documentado en la model card.
- Soporte de visión: sí, es la modalidad principal del pipeline `image-text-to-text`.

## Casos de uso

- Análisis de escenas para robótica o agentes embebidos: el modelo puede describir relaciones espaciales entre objetos de una imagen (por ejemplo, "la taza está a la izquierda del plato") para alimentar planificadores de manipulación o navegación con un modelo de 3B parámetros ejecutable en hardware modesto.
- Asistencia a personas con discapacidad visual: integrado en una aplicación que captura una foto y pregunta por la posición de objetos o la orientación de una escena; el ajuste específico en razonamiento espacial mejora respuestas sobre "dónde está" y "hacia dónde".
- Etiquetado y control de calidad en visión por computador: usar el modelo como anotador automático de relaciones espaciales en datasets de imágenes para preetiquetar y luego revisar con humanos, aprovechando que el checkpoint GRPO-1700 está optimizado para respuestas correctas y con formato.
- Verificación de instrucciones visuales en entornos industriales: comprobar si un operario ha colocado piezas en la orientación o posición correcta a partir de una imagen de la línea de montaje, con latencia baja al ser un modelo 3B.
- Evaluación comparativa de razonamiento espacial: servir como baseline ligero en investigación sobre razonamiento multimodal, comparando SFT-7000 frente a GRPO-1700 para medir el efecto del refuerzo con GRPO en tareas de percepción espacial.
- Educación y tutoría visual: responder preguntas de geometría o interpretación de diagramas y figuras, explicando posiciones relativas y orientaciones en lenguaje natural.
- Generación de descripciones accesibles para catálogos de producto: redactar descripciones que incluyan disposición espacial de los elementos de una fotografía (por ejemplo, "el producto principal está centrado y a la derecha aparece el accesorio").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados en el conjunto de validación independiente y en benchmarks 3D están pendientes de añadir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño (4.251.743.232 parámetros), en BF16 serían aproximadamente 8,5 GB de pesos más la torre de visión y el overhead de activaciones; en FP32, alrededor de 17 GB solo de pesos.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en GPUs de 24 GB (RTX 4090, A10G, L4) en BF16 y en GPUs de 16 GB con cuantización (no se publican checkpoints cuantizados).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 (24 GB) en BF16; en GPUs de 12-16 GB requeriría cuantización no publicada.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoProcessor` y `Mistral3ForConditionalGeneration`) y `device_map="auto"`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 3B Instruct · SpatialReasoner (SFT-7000 / GRPO-1700) | 4,25B (total) | No disponible | Multimodal, razonamiento espacial | Apache 2.0 | Hugging Face, 35 descargas |
| Ministral 3 3B Instruct 2512 BF16 (modelo base) | ~3B (según nombre) | No disponible | Multimodal instructivo general | Apache 2.0 (según modelo base) | Hugging Face (Mistral AI) |
| Otros modelos de razonamiento espacial de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación cuantitativa con alternativas no es posible con la información disponible: no hay benchmarks publicados ni se han identificado en la información proporcionada otros modelos comparables de razonamiento espacial del mismo tamaño.

## Limitaciones y advertencias

- No hay evaluación publicada: la model card declara pendientes los resultados en validación y benchmarks 3D, por lo que no se puede verificar la mejora frente al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje multimodal, puede describir objetos o relaciones espaciales inexistentes; el entrenamiento GRPO con recompensa de corrección y formato mitiga parcialmente este riesgo, pero no lo elimina.
- Idiomas: no se declaran idiomas soportados; el comportamiento fuera del inglés (o del idioma predominante en los datasets de entrenamiento) no está garantizado.
- Contexto: la longitud de contexto no está documentada en la model card; conviene verificar la del modelo base antes de usarlo en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Mistral AI y conviene revisar los términos del modelo base y de los datasets `ccvl/SpatialReasonerTrain-SFT` y `ccvl/SpatialReasonerTrain-RL` para uso comercial.
- Tamaño del repositorio: 81,8 GB, lo que incluye dos checkpoints en FP32; la descarga completa es costosa y puede requerir seleccionar solo la subcarpeta deseada.
- Adopción muy baja: 35 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de robustez en producción.
- Preprocesado específico: el entrenamiento usó imágenes redimensionadas a 448 píxeles en el lado mayor; imágenes de mayor resolución pueden degradar el rendimiento si no se preprocesan de forma coherente.

## Enlaces

- Hugging Face (repositorio principal, checkpoint SFT-7000): https://huggingface.co/YC58876/Ministral-3-3B-Instruct-SpatialReasoner-SFT-7000
- Checkpoint GRPO-1700: https://huggingface.co/YC58876/Ministral-3-3B-Instruct-SpatialReasoner-SFT-7000/tree/main/grpo-1700
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset SFT: https://huggingface.co/datasets/ccvl/SpatialReasonerTrain-SFT
- Dataset RL: https://huggingface.co/datasets/ccvl/SpatialReasonerTrain-RL
