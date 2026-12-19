# XformAI-india/Qwen2.5-1.5B-Instruct-xrt

## Resumen

Qwen2.5-1.5B-Instruct-xrt es una conversión del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen al formato `.xrt`, el formato de paquetes de inferencia on-device desarrollado por XformAI (repositorio XformAI-india). No se trata de un modelo reentrenado: los pesos son los publicados originalmente y únicamente cambia el número de bits retenidos por peso en cada fichero. Cada paquete `.xrt` es un único fichero que incluye el modelo completo, el tokenizador y la plantilla de chat.

El interés de esta ficha radica en la distribución de cuantizaciones disponibles (de 16 a 3 bits por peso) y en las métricas de velocidad medidas en un dispositivo móvil concreto, un MediaTek Dimensity 1200, donde el paquete de 4 bits alcanza 23,3 tokens/s en CPU. El modelo base Qwen2.5-1.5B-Instruct es un transformer denso de 1.500 millones de parámetros con 32.768 tokens de contexto, orientado a instrucciones y conversación.

El proyecto está pensado para despliegue en dispositivos con recursos limitados (móviles, portátiles sin GPU dedicada) mediante el runtime XRT de XformAI, con licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (formato `.xrt`) |
| Idiomas soportados | no disponibles en la model card (el modelo base Qwen2.5 soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (paquete de inferencia de XRT con tokenizador y plantilla de chat embebidos) |

Tamanos y rendimiento por cuantizacion (datos de la model card):

| Fichero | Bits por peso | Tamano | Velocidad en movil (Dimensity 1200, CPU, 4 hilos) |
|---|---|---|---|
| `Qwen2.5-1.5B-Instruct-q16.xrt` | 16 | 3091 MB | 4,9 tokens/s |
| `Qwen2.5-1.5B-Instruct-q8.xrt` | 8 | 1551 MB | 17,6 tokens/s |
| `Qwen2.5-1.5B-Instruct-q6.xrt` | 6 | 1355 MB | 17,8 tokens/s |
| `Qwen2.5-1.5B-Instruct-q5.xrt` | 5 | 1162 MB | 17,8 tokens/s |
| `Qwen2.5-1.5B-Instruct-q4.xrt` | 4 | 969 MB | 23,3 tokens/s |
| `Qwen2.5-1.5B-Instruct-q3.xrt` | 3 | 805 MB | 23,3 tokens/s |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-1.5B-Instruct de Alibaba Qwen: un transformer denso de 1.500 millones de parámetros con atención causal estándar, contexto de 32.768 tokens y ajuste por instrucciones. XformAI no ha reentrenado el modelo; la conversión toma directamente el checkpoint publicado y lo empaqueta en el formato `.xrt`.

La única transformación aplicada es la cuantización a distintos anchos de bit (16, 8, 6, 5, 4 y 3 bits por peso). Según la model card, el fichero de 3 bits se redondea con calibración. La validación reportada por el autor consiste en comparar el paquete de 16 bits con la librería `transformers` sobre los pesos publicados: el paquete elige el mismo token en 70 de 70 posiciones (diferencia máxima en el primer score de 0,0001), y el tokenizador y la plantilla de chat producen los mismos tokens en 40 de 40 textos de prueba. No se documentan detalles sobre la composición del dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto en modo chat e instrucciones, con plantilla de chat embebida en cada paquete `.xrt`.
- Razonamiento general y respuesta a preguntas (el modelo base Qwen2.5-Instruct está ajustado para seguir instrucciones).
- Generación de código y matemáticas básicas, capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Capacidades multilingües heredadas del modelo base (la model card de la conversión no detalla la lista de idiomas).
- Inferencia on-device en CPU y, opcionalmente, en GPU móvil (Mali-G77) o integrada (Intel Iris Xe) mediante la variable de entorno `XRT_GPU_CHAT_MOST=2000`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible de esta conversión.

## Casos de uso

- Asistente conversacional offline en móvil: el paquete de 4 bits (969 MB) permite ejecutar un chatbot de instrucciones en un teléfono de gama media con 23,3 tokens/s en CPU, sin conexión a red ni servidores externos.
- Generación de texto en portátiles sin GPU dedicada: los paquetes q4 y q3 (969 MB y 805 MB) caben en memoria RAM de equipos modestos y responden correctamente a consultas simples, como demuestra la prueba "The capital of France is Paris." en procesador de portátil.
- Prototipado de aplicaciones de IA en el borde: al ser un único fichero con tokenizador y plantilla de chat, simplifica el empaquetado y despliegue en aplicaciones móviles o embebidas que usen el runtime XRT.
- Tareas de resumen y reescritura de texto en local: con 32.768 tokens de contexto heredados, el modelo puede procesar documentos moderados en dispositivos con memoria suficiente para el paquete elegido.
- Filtrado y clasificación de texto en pipelines on-device: el paquete q8 (1551 MB, 17,6 tokens/s) ofrece un equilibrio entre fidelidad y velocidad para tareas de etiquetado o extracción de información en local.
- Evaluación comparativa de cuantizaciones: los seis anchos de bit permiten medir el compromiso entre tamaño, velocidad y calidad en un mismo dispositivo, útil para decidir qué paquete desplegar en producción.
- Inferencia acelerada en GPU móvil o integrada: con `XRT_GPU_CHAT_MOST=2000` el modelo puede ejecutarse en Mali-G77 o Intel Iris Xe, útil en aplicaciones que ya aprovechan la GPU para otras tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la conversión (70/70 tokens idénticos frente a `transformers` en el paquete de 16 bits; 40/40 textos con tokenizador y plantilla idénticos) y velocidades de generación en un MediaTek Dimensity 1200 (tabla de especificaciones).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 805 MB (q3) y 3091 MB (q16) según el paquete elegido, más el overhead del runtime XRT y del contexto.
- GPU recomendadas: no se especifican GPU de servidor; el proyecto está orientado a dispositivos. Se mencionan Mali-G77 (GPU móvil) e Intel Iris Xe (GPU integrada) como aceleradores opcionales con `XRT_GPU_CHAT_MOST=2000`.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 4 GB de VRAM puede alojar los paquetes q4 o q3, aunque el runtime XRT está pensado para CPU y GPU integrada/móvil.
- Opciones de despliegue: runtime XRT de XformAI (formato `.xrt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 4,9 tokens/s (q16), 17,6 tokens/s (q8), 17,8 tokens/s (q6 y q5) y 23,3 tokens/s (q4 y q3) en CPU de MediaTek Dimensity 1200 con 4 hilos. En portátil con procesador y en GPU móvil/integrada se confirma que responde correctamente, sin cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-xrt (este) | 1.5B | 32.768 | `.xrt` (16 a 3 bits) | Apache 2.0 | Hugging Face, runtime XRT |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 | safetensors (16 bits) | Apache 2.0 | Hugging Face, transformers |
| Otros modelos de ~1.5B cuantizados en GGUF | ~1.5B | variable | GGUF (2 a 8 bits) | variable | llama.cpp, Ollama |

La comparativa se limita a la relación con el modelo base, ya que no se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría. Frente al modelo base, esta conversión reduce el tamaño de 3 GB (16 bits) a 805 MB (3 bits) a costa de una pérdida de fidelidad no cuantificada en benchmarks de calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinación: presente, como en cualquier modelo de 1.5B parámetros; la cuantización a 3 bits con calibración puede incrementarlo, aunque no se reportan métricas de calidad por ancho de bit.
- Limitaciones de contexto o idioma: el contexto de 32.768 tokens es el del modelo base; la lista de idiomas soportados no está detallada en la model card de la conversión.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones estándar de atribución y aviso de licencia.
- Caveats para producción: el formato `.xrt` es propietario de XformAI y requiere su runtime, lo que limita la portabilidad frente a GGUF o safetensors. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin pipeline declarado, lo que indica un proyecto poco validado por la comunidad. La validación de fidelidad se limita a 70 posiciones y 40 textos de prueba. La cuantización de 3 bits "redondeada con calibración" no detalla el método ni la pérdida de calidad asociada.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/Qwen2.5-1.5B-Instruct-xrt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
