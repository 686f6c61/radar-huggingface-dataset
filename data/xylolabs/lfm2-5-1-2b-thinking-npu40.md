# Xylolabs/LFM2.5-1.2B-Thinking-NPU40

## Resumen

LFM2.5-1.2B-Thinking-NPU40 es una compilación del decodificador de texto del modelo de razonamiento LiquidAI/LFM2.5-1.2B-Thinking, empaquetada en formato propietario `.n40pack` para una tarjeta NPU PCIe mediante el compilador xylo-npu-compiler de Xylolabs. El modelo base es un transformer híbrido de 1,17B parámetros con 16 capas (10 bloques de convolución doblemente compuerta y 6 bloques GQA) desarrollado por Liquid AI para despliegue en dispositivo, con una ventana de contexto de 32.768 tokens y soporte para ocho idiomas.

El paquete proporcionado corresponde a una única cuantización W8A16 con agrupación Global8 y pesos y salidas en 16 bits, con un tamaño de archivo de 1,46 GB. La relevancia de esta ficha reside en que no se trata de un modelo nuevo, sino de una redistribución con licencia propietaria y un formato de contenedor específico para NPU: los archivos todavía emplean el layout de contenedor anterior, de modo que npu40-rt solo puede cargarlos después de que copias convertidas sustituyan a las actuales en el repositorio.

La ficha documenta el modelo base (arquitectura, entrenamiento, capacidades y benchmarks del upstream) junto con las características del paquete compilado, sirviendo como referencia de evaluación tanto para quien vaya a integrarlo en hardware NPU como para quien necesite compararlo con el checkpoint original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (10 bloques de convolución doblemente compuerta con shortconv + 6 bloques GQA) |
| Parametros totales | 1,17B (modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | W8A16 (Global8), pesos 8 bits y activaciones/salidas 16 bits |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, japonés, coreano y español |
| Licencia | Xylolabs Proprietary License 1.0 (los archivos compilados); LFM Open License v1.0 (modelo original) |
| Formato de pesos | `.n40pack` (contenedor de Xylolabs para NPU PCIe); 1,46 GB |
| Tamano de vocabulario | 65.536 |
| Corte de conocimiento | Mediados de 2024 |
| Parametros de generacion | temperature 0.05, top_k 50, repetition_penalty 1.05 |
| Revision base | fa4681e33c27d2861d1eacc9d29ccb68840344a0 |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Thinking emplea una arquitectura híbrida de 16 capas que alterna bloques de convolución doblemente compuerta (etiquetados como shortconv) con bloques de atención de consultas agrupadas (GQA), una combinación diseñada por Liquid AI para reducir el coste de inferencia en dispositivo manteniendo calidad de razonamiento. El entrenamiento se escaló de 10T a 28T tokens de preentrenamiento, seguido de un proceso de refuerzo (RL) a gran escala en múltiples etapas, lo que da lugar a la variante Thinking con modo de razonamiento explícito mediante etiquetas think. El tamaño de vocabulario es de 65.536 tokens y el corte de conocimiento se sitúa a mediados de 2024.

La contribución de Xylolabs no modifica la arquitectura, sino que cuantiza el checkpoint BF16 original a W8A16/O16 y lo empaqueta en `.n40pack` para su ejecución en una tarjeta NPU PCIe. No se proporcionan detalles sobre el esquema de calibración, el número de grupos por capa más allá del indicador Global8 ni la pérdida de calidad medida frente al modelo original; cualquier evaluación de degradación por cuantización queda fuera de los datos disponibles.

## Capacidades

- Generación de texto en modo razonamiento: el modelo produce cadenas de razonamiento (etiquetas think) antes de la respuesta final, lo que lo hace apto para problemas de varios pasos.
- Razonamiento general y resolución de problemas lógicos y de sentido común orientados a tareas de dispositivo.
- Capacidades multilingües en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Generación de texto conversacional con ventana de 32.768 tokens, suficiente para documentos medianos y conversaciones multi-turno extensas.
- Modo text-only: esta variante no incluye capacidades de visión ni de audio (existen modelos separados en la familia, como LFM2.5-VL-1.6B y LFM2.5-Audio-1.5B).
- Ejecución optimizada para hardware NPU PCIe mediante el formato `.n40pack` y el entorno de ejecución npu40-rt.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento en dispositivo sobre tarjeta NPU: el paquete `.n40pack` está pensado para cargarse en una NPU PCIe mediante npu40-rt; se usaría en estaciones o servidores de borde con ese hardware para ejecutar razonamiento local sin depender de una GPU, siempre que el repositorio contenga la copia convertida al nuevo layout de contenedor.
- Asistentes de razonamiento multilingües en español: con soporte nativo de español y una ventana de 32.768 tokens, el modelo puede atender consultas analíticas o explicativas con contexto documental moderado, recurriendo a las etiquetas think para descomponer preguntas complejas.
- Procesamiento de documentos ligeros en el borde: con 1,46 GB de pesos W8A16, es viable extraer resúmenes, clasificaciones y respuestas razonadas sobre informes de varias páginas en equipos con recursos limitados.
- Evaluación de hardware NPU para desarrollo: equipos que trabajen con el compilador xylo-npu-compiler pueden usar este paquete como referencia para medir comportamiento de inferencia, latencia y compatibilidad del runtime con una red híbrida convolucional-transformer.
- Sistemas de soporte interno con razonamiento paso a paso: para preguntas técnicas que requieren justificar la respuesta, el modo Thinking ofrece la cadena de razonamiento intermedia, útil en entornos donde se audita cómo llega el modelo a la conclusión.
- Integración en entornos aislados con memoria ajustada: al operar con pesos de 8 bits y menos de 2 GB de huella, encaja en despliegues edge sin GPU, aunque la licencia impone revisión previa si la organización supera los 10 millones de dólares de ingresos anuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card original enlaza una imagen de benchmarks de LFM2.5-1.2B, pero los valores numéricos no están incluidos en la información proporcionada y no deben inferirse. Como dato de rendimiento publicado por el upstream, se citan 239 tok/s de decodificación en CPU AMD y 82 tok/s en NPU móvil para el modelo original, sin que existan mediciones específicas para este paquete `.n40pack` en tarjeta NPU PCIe.

## Requisitos de hardware

- Tamaño del paquete: 1,46 GB en un único archivo `.n40pack`, lo que da una huella de pesos aproximada de 1,5 GB en memoria; el modelo original funciona con menos de 1 GB de memoria según Liquid AI.
- VRAM estimada: no disponible para el paquete NPU; en el modelo original BF16 serían necesarios aproximadamente 2,3 GB solo para pesos, y en formatos cuantizados de 4 bits se reduce por debajo de 1 GB.
- GPU recomendadas: no aplica directamente, ya que el paquete está compilado para una tarjeta NPU PCIe; para el modelo original, cabría en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 para cargas concurrentes.
- Cabe en GPU de consumo: sí, la familia LFM2.5-1.2B cabe en cualquier GPU de consumo con más de 2 GB de VRAM usando el modelo original; el paquete `.n40pack` requiere hardware NPU compatible.
- Opciones de despliegue: npu40-rt para el paquete compilado; el modelo original tiene soporte en llama.cpp (GGUF), MLX (Apple Silicon), ONNX Runtime y vLLM.
- Latencia y throughput: 239 tok/s de decodificación en CPU AMD y 82 tok/s en NPU móvil según el upstream; no disponible para esta compilación NPU40.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-NPU40 | 1,17B | 32.768 | No disponible; 239 tok/s en CPU AMD (modelo base) | Xylolabs Proprietary 1.0 | Hugging Face, formato `.n40pack` |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,17B | 32.768 | 239 tok/s en CPU AMD, 82 tok/s en NPU móvil | LFM Open License v1.0 | Hugging Face, nativo (safetensors), GGUF, ONNX, MLX |
| LFM2.5-1.2B-Instruct | 1,17B | 32.768 | Misma arquitectura, sin modo razonamiento | LFM Open License v1.0 | Hugging Face |
| LFM2.5-VL-1.6B | 1,6B | No disponible | Modelo multimodal de la misma familia | LFM Open License v1.0 | Hugging Face |
| LFM2.5-Audio-1.5B | 1,5B | No disponible | Modelo de audio y texto de la misma familia | LFM Open License v1.0 | Hugging Face |

La diferencia fundamental frente al checkpoint original no es de calidad ni de arquitectura, sino de formato y licencia: esta variante solo es ejecutable en NPU PCIe con npu40-rt y sus archivos compilados pasan a licencia propietaria, mientras que el original está disponible en formatos estándar con licencia abierta sujeta a umbral de ingresos. No se dispone de comparaciones con modelos de otras familias del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad de contenedor: la model card advierte de que los archivos usan el layout anterior de contenedor, por lo que npu40-rt solo podrá cargarlos cuando copias convertidas sustituyan a las actuales en el repositorio. Un usuario que descargue hoy puede encontrar archivos no cargables.
- Licencia restrictiva en dos niveles: los archivos compilados están bajo Xylolabs Proprietary License 1.0 y el modelo original bajo LFM Open License v1.0. El uso comercial por entidades con 10 millones de dólares o más de ingresos anuales exige una licencia separada de Liquid AI, Inc.
- Repositorio sin actividad: el modelo registra 0 descargas y 0 likes en el momento de la consulta, lo que no permite evaluar su nivel de validación por parte de la comunidad.
- Sin benchmarks propios: no hay datos publicados de calidad tras la cuantización W8A16/O16 ni comparativa con el checkpoint BF16.
- Hardware muy específico: depende de una NPU PCIe y del runtime npu40-rt, lo que impide su uso en GPU estándar o CPU sin volver al modelo original.
- Alucinación: al ser un modelo de razonamiento de 1,17B con corte de conocimiento en 2024, es esperable un riesgo de confabulación relevante en preguntas factuales recientes o especializadas; no hay evaluación publicada al respecto en esta compilación.
- Sesgos: no se documentan estudios de sesgo en la información disponible; el entrenamiento cubre ocho idiomas con volúmenes presumiblemente desiguales, por lo que la calidad en idiomas menos representados puede degradarse.
- Limitación de contexto e idioma: la ventana de 32.768 tokens es adecuada para documentos medianos, pero insuficiente para corpus extensos; el modelo es text-only y no procesa imagen ni audio.
- Modo de razonamiento y parámetros de muestreo: la model card recomienda temperature 0.05, top_k 50 y repetition_penalty 1.05; desviarse de estos valores puede degradar la coherencia del razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-NPU40
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Modelo base (revisión concreta): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio del tooling de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb
- Playground de LFM: https://playground.liquid.ai/
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Variante GGUF: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking-GGUF
- Variante ONNX: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking-ONNX
- Variante MLX: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking-MLX-8bit
- Variante Base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Variante Instruct: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante japonesa: https://huggingface.co/LiquidAI/LFM2.5-1.2B-JP
- Variante visión-lenguaje: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Variante audio-lenguaje: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B
- Artículo arXiv asociado (2511.23404): https://arxiv.org/abs/2511.23404
