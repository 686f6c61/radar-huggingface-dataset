# qualcomm/Qwen3.5-2B

## Resumen

Qwen3.5-2B es la version compacta de 2.000 millones de parametros de la serie Qwen3.5 de Alibaba Cloud, una familia de modelos de lenguaje multilingues con mejoras en razonamiento y seguimiento de instrucciones respecto a Qwen3. Este repositorio concreto, publicado por Qualcomm, no contiene los pesos originales sin modificar, sino artefactos pre-exportados y optimizados para su despliegue en dispositivos con chipsets Qualcomm (Snapdragon y Dragonwing) mediante el runtime GenieX y la libreria Qualcomm AI Hub Models.

El modelo emplea una arquitectura transformer densa con Grouped Query Attention (GQA) y activacion SwiGLU, y esta etiquetado tanto como LLM como VLM (modelo de vision-lenguaje) en los metadatos del repositorio. Su relevancia actual reside en la inferencia en el dispositivo (on-device): con cuantizacion q4_0 y el runtime GENIEX_LLAMACPP, alcanza entre 28 y 69 tokens por segundo en chipsets moviles de gama alta y entre 5 y 46 tokens por segundo en plataformas Dragonwing IQ, lo que permite ejecutar un modelo de 2B completamente local sin conexion a la nube.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos. El contexto medido en las tablas de rendimiento publicadas llega a 4096 tokens, aunque el modelo base de Qwen podria soportar ventanas mayores; en esta ficha se documenta unicamente lo verificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con Grouped Query Attention (GQA) y activacion SwiGLU |
| Parametros totales | 2B (aproximadamente 2.000 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (verificado en las metricas de rendimiento publicadas) |
| Tipos de cuantizacion | q4_0 (pre-exportado para GENIEX_LLAMACPP); otras configuraciones mediante exportacion personalizada |
| Idiomas soportados | 100+ idiomas y dialectos (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio base); GGUF Q4_0 para despliegue en GenieX/llama.cpp |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con Grouped Query Attention, que reduce el coste de memoria de la cache KV al compartir cabezas de clave y valor entre varios grupos de cabezas de consulta, y activacion SwiGLU en las capas feed-forward. Esta combinacion es habitual en modelos de 2B orientados a eficiencia, ya que permite mantener calidad de representacion con un presupuesto de computo reducido. Los metadatos del repositorio incluyen tambien la etiqueta `vlm`, lo que sugiere capacidades de vision-lenguaje, aunque la model card no detalla la arquitectura del componente visual ni el proceso de entrenamiento multimodal.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otro tipo de ajuste por preferencias. La model card solo indica que Qwen3.5 mejora el razonamiento y el seguimiento de instrucciones respecto a Qwen3. El repositorio de Qualcomm no entrena el modelo: toma la implementacion de Qwen3.5-2B publicada por Qwen y genera artefactos compilados y perfilados con Qualcomm AI Hub Workbench para distintos chipsets y precisiones.

## Capacidades

- Generacion de texto en mas de 100 idiomas y dialectos, segun la model card.
- Razonamiento y seguimiento de instrucciones mejorados respecto a la generacion Qwen3.
- Capacidades de vision-lenguaje declaradas mediante la etiqueta `vlm` en los metadatos del repositorio (sin detalle de tareas concretas en la informacion disponible).
- Generacion de codigo y matematicas: no se documenta de forma explicita en la model card; se asume por la familia Qwen, pero no esta verificado en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Inferencia on-device en chipsets Qualcomm mediante GenieX y llama.cpp (runtime GENIEX_LLAMACPP).

## Casos de uso

- Asistentes integrados en movil sin conexion: el modelo se despliega con cuantizacion q4_0 en Snapdragon 8 Elite y X Elite, generando entre 28 y 69 tokens por segundo con contexto de 512 a 4096 tokens, lo que permite respuestas conversacionales fluidas sin enviar datos a la nube.
- Traduccion y procesamiento multilingue en el dispositivo: con soporte declarado de mas de 100 idiomas, encaja en aplicaciones de traduccion offline, resumen de mensajes o clasificacion de texto en varios idiomas dentro de apps moviles.
- Automatizacion de flujos en portatiles con Snapdragon X Elite: el rendimiento de 50 a 69 tokens por segundo a contexto 4096 permite resumir documentos, redactar correos o generar borradores localmente en un portatil Windows on ARM.
- Procesamiento de documentos con componente visual: la etiqueta `vlm` sugiere uso en tareas de descripcion de imagenes o extraccion de informacion de capturas, aunque la model card no detalla el pipeline multimodal; conviene validarlo antes de produccion.
- Prototipado de aplicaciones de IA en el borde (edge): la exportacion personalizada con Qualcomm AI Hub Models permite recompilar el modelo con pesos ajustados o formas de entrada propias para integrarlo en firmware o apps Android.
- Evaluacion comparativa de runtimes: el repositorio incluye metricas de tasa de respuesta por chipset y longitud de contexto, util para decidir entre Snapdragon 8 Elite, X Elite o Dragonwing IQ-8275 segun el presupuesto de latencia del producto.
- Generacion de texto en dispositivos industriales con Dragonwing IQ-8275 o IQ-9075: aunque el throughput baja a 5-46 tokens por segundo, sigue siendo viable para asistentes de campo con respuestas cortas y contexto de 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye metricas de rendimiento de inferencia (tasa de respuesta en tokens por segundo) por chipset y longitud de contexto con runtime GENIEX_LLAMACPP y precision q4_0:

| Chipset | Contexto | Tasa de respuesta (tokens/s) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | 512 | 36,1 - 48,3 |
| Snapdragon 8 Elite Gen 5 For Galaxy | 4096 | 33,3 - 45,9 |
| Snapdragon 8 Elite For Galaxy | 512 | 35,6 - 44,0 |
| Snapdragon 8 Elite For Galaxy | 4096 | 31,7 - 41,9 |
| Snapdragon X2 Elite | 512 | 53,3 - 68,9 |
| Snapdragon X2 Elite | 4096 | 50,5 - 65,8 |
| Snapdragon X Elite | 512 | 28,1 - 60,1 |
| Snapdragon X Elite | 4096 | 33,7 - 49,4 |
| Dragonwing IQ-8275 | 512 | 5,6 - 30,3 |
| Dragonwing IQ-8275 | 4096 | 5,1 - 28,7 |
| Dragonwing IQ-9075 | 512 | 13,4 - 45,9 |
| Dragonwing IQ-X7181 | 512 | 60,1 |

Los rangos reflejan las distintas ejecuciones publicadas para cada chipset y contexto; la model card no detalla la causa de la variacion entre ejecuciones.

## Requisitos de hardware

- VRAM/RAM estimada: un modelo de 2B en q4_0 ocupa aproximadamente 1,2-1,5 GB de pesos; con cache KV para 4096 tokens el consumo total se situa en torno a 2 GB, aunque la informacion proporcionada no incluye cifras oficiales de memoria.
- Chipsets Qualcomm verificados: Snapdragon 8 Elite Gen 5 For Galaxy, Snapdragon 8 Elite For Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Dragonwing IQ-8275, IQ-9075 e IQ-X7181.
- GPU de escritorio: no se proporcionan datos de rendimiento para A100, H100 ni RTX 4090; al ser un modelo de 2B, cabe con holgura en cualquier GPU consumer con 4 GB o mas de VRAM, pero no hay metricas publicadas en esta ficha.
- Opciones de despliegue: GenieX con runtime GENIEX_LLAMACPP (pre-exportado en q4_0), exportacion personalizada mediante la libreria Qualcomm AI Hub Models (v0.70.0) y, para el modelo base, llama.cpp/vLLM/Ollama con los pesos originales de Qwen.
- Latencia y throughput: 28-69 tokens/s en Snapdragon X Elite y X2 Elite, 32-48 tokens/s en Snapdragon 8 Elite Gen 5, y 5-46 tokens/s en Dragonwing IQ-8275/IQ-9075 segun contexto y ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B (Qualcomm) | 2B | 4096 (verificado) | Apache 2.0 | Hugging Face, GenieX, AI Hub | Artefactos optimizados para chipsets Qualcomm |
| Qwen3.5-2B (Qwen) | 2B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Pesos base sin optimizar; referencia del modelo original |
| Qwen3.5-2B-GGUF (unsloth) | 2B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Cuantizaciones GGUF para llama.cpp; enlazado desde la model card |
| Otros modelos de 2B de la familia Qwen3 | ~2B | No disponible | Apache 2.0 | Hugging Face | Generacion anterior; Qwen3.5 declara mejoras en razonamiento e instrucciones |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para contrastar el rendimiento de calidad frente a alternativas como Gemma 2B, Llama 3.2 1B/3B o Phi-3-mini.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse con datos web multilingues, es previsible que herede sesgos de esos corpus, pero no hay evidencia especifica en la informacion disponible.
- Riesgo de alucinacion: inherente a un modelo de 2B; su capacidad de razonamiento y verificacion factual es limitada en comparacion con modelos de mayor tamano.
- Limitaciones de contexto: las metricas publicadas solo cubren 512 y 4096 tokens; no se confirma en esta ficha si el modelo soporta ventanas mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar los terminos de Qwen para los pesos base y de Qualcomm para los artefactos compilados.
- Caveat de produccion: este repositorio contiene artefactos optimizados para chipsets Qualcomm; no es un sustituto directo de los pesos originales en GPU de escritorio. La etiqueta `vlm` sugiere capacidades de vision, pero la model card no detalla el pipeline multimodal, por lo que debe validarse antes de usarlo en tareas de imagen.
- Las cifras de throughput varian notablemente entre ejecuciones para el mismo chipset y contexto; la model card no explica la causa, por lo que las estimaciones de latencia deben medirse en el dispositivo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Qwen3.5-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF Q4_0 (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/qwen3_5_2b
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/qwen3_5_2b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- GenieX quickstart: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
