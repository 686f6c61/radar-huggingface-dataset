# rabindra-dahal/research-vision-qwen2.5-3b-gguf

## Resumen

research-vision-qwen2.5-3b-gguf es un modelo vision-lenguaje cuantizado en formato GGUF (Q4_K_M) desarrollado por Rabindra Dahal mediante ajuste fino de Qwen/Qwen2.5-VL-3B-Instruct con Unsloth. Resuelve un problema concreto: la revision de literatura cientifica en dos etapas completamente offline, ejecutable en portatiles de bajos recursos (CPU y 16 GB de RAM) dentro de LM Studio. La primera etapa filtra manuscritos por relevancia respecto a una pregunta de investigacion con salida JSON estricta; la segunda analiza graficos, tablas y diagramas cientificos para sintetizar hallazgos y direcciones de investigacion.

El modelo tiene 3.085.938.688 parametros (aproximadamente 3B) y se distribuye en dos ficheros: el modelo cuantizado Q4_K_M (1,93 GB) y un proyector multimodal mmproj en fp16 (1,34 GB), con un tamano total de repositorio de 3,3 GB. La longitud de contexto recomendada en la documentacion es de 8192 tokens, con temperatura de 0,2. Se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que demuestra que un ajuste fino de dominio sobre un modelo de 3B con vision, cuantizado a 4 bits, puede ejecutarse en CPU con un consumo de RAM de 4,0 a 4,5 GB, ofreciendo una alternativa local y reproducible frente a APIs de modelos multimodales de mayor tamano para tareas de triaje documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen2.5-VL-3B-Instruct (transformer con encoder de vision congelado y proyector multimodal) |
| Parametros totales | 3.085.938.688 (aproximadamente 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; proyector multimodal en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo Q4_K_M de 1,93 GB y mmproj f16 de 1,34 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-3B-Instruct, un transformer vision-lenguaje con un encoder de vision y un proyector multimodal que alimenta al modelo de lenguaje. Durante el ajuste fino en fp16 sobre una GPU NVIDIA T4 en Kaggle, las capas del Vision Transformer se mantuvieron congeladas (`finetune_vision_layers=False`) por estabilidad numerica, de modo que la comprension visual de simbolos especificos fuera de graficos cientificos estandar depende de las capacidades preentrenadas del modelo base. El ajuste se realizo con Unsloth y la cuantizacion final con llama.cpp.

El conjunto de entrenamiento consta de 3662 muestras con cuatro componentes: katebor/SciVQA (preguntas y respuestas sobre figuras cientificas, incluyendo ejemplos de rechazo de preguntas no respondibles), google/spiqa (razonamiento sobre figuras y tablas de articulos cientificos completos), allenai/qasper (filtrado de relevancia a nivel de articulo solo con texto) y pares destilados de asesor de investigacion con salidas academicas estructuradas. Esta ultima parte se genero mediante destilacion sintetica con Google Gemini (gemini-3.5-flash-lite). No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las fuentes citadas.

## Capacidades

- Generacion de texto y razonamiento sobre documentos cientificos, con salida estructurada en JSON para filtrado de relevancia.
- Comprension de imagen y texto (image-text-to-text): lectura de graficos, plots, tablas y diagramas cientificos rasterizados o vectoriales.
- Preguntas y respuestas sobre figuras cientificas (scientific VQA), incluyendo deteccion de preguntas no respondibles.
- Analisis de tablas y graficos para extraccion de hallazgos relevantes.
- Sintesis de direcciones de investigacion a partir de patrones aprendidos en el dataset de destilacion.
- Conversacion multiturno (pipeline `conversational`).
- Compatibilidad con endpoints estilo OpenAI (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje de literatura cientifica: el modelo evalua en una primera etapa si un manuscrito aborda directamente una pregunta de investigacion y devuelve un JSON estricto, lo que permite filtrar lotes de PDF antes de un analisis mas profundo y ahorrar coste computacional.
- Revision sistematica offline en portatiles: con 4,0 a 4,5 GB de RAM en CPU, un investigador puede procesar articulos sin conexion a internet ni GPU, algo adecuado para entornos con restricciones de privacidad o conectividad.
- Analisis de graficos y figuras: en la segunda etapa el modelo interpreta plots y tablas extraidos de articulos (hasta 4 figuras recortadas por articulo en el pipeline incluido) y genera secciones de hallazgos relevantes y analisis de graficos.
- Generacion de ideas de investigacion: el modelo produce direcciones de investigacion concretas a partir de los hallazgos extraidos, utiles como punto de partida para un investigador que revisa un area nueva.
- Integracion en pipelines de automatizacion documental: al exponer un servidor local compatible con la API de chat completions de OpenAI (`http://localhost:1234/v1/chat/completions`), puede conectarse a scripts de procesamiento por lotes de PDF.
- Asistencia educativa en lectura de articulos: estudiantes pueden adjuntar figuras y preguntar por su interpretacion, con respuestas en formato estructurado.
- Prototipado rapido de asistentes de investigacion: la combinacion de licencia Apache 2.0 y ejecucion local facilita experimentar en entornos academicos sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 4,0 a 4,5 GB de RAM en modo solo CPU con cuantizacion Q4_K_M y contexto de 8192 tokens.
- GPU recomendadas: no se especifican en la informacion; el ajuste fino se realizo en una NVIDIA T4, pero no hay datos de inferencia en GPU.
- Cabe en GPU de consumo: no disponible (no se documenta; por tamano, un modelo de 3B en Q4_K_M de 1,93 GB mas el proyector de 1,34 GB cabe en GPUs de consumo con 6-8 GB de VRAM, aunque esto no esta confirmado en la model card).
- Opciones de despliegue: LM Studio (con carga automatica del mmproj y soporte de vision), Ollama (mediante Modelfile con `FROM` para el modelo y el mmproj), llama.cpp (formato GGUF) y servidor local compatible con la API de OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| research-vision-qwen2.5-3b-gguf | 3,09B | 8192 (recomendado) | Si (mmproj f16) | Apache 2.0 | GGUF Q4_K_M | Hugging Face, LM Studio, Ollama |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible en esta ficha | Si | Apache 2.0 | safetensors y GGUF | Hugging Face |
| Modelos VLM de 3B similares | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. La diferencia principal respecto al base es el ajuste fino de dominio para revision de literatura cientifica y la distribucion en dos GGUF listos para LM Studio y Ollama.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M de un modelo de 3B puede introducir perdida de precision al leer tablas numericas densas de varias columnas o etiquetas de ejes muy pequenas.
- El pipeline asociado limita el texto del articulo a unos 18.000 caracteres y procesa como maximo 4 figuras o tablas recortadas por articulo; manuscritos o apendices mas largos no se evaluan en una sola pasada.
- El encoder de vision se mantuvo congelado durante el ajuste fino, por lo que simbolos visuales especificos fuera de graficos cientificos estandar dependen de las capacidades preentrenadas del modelo base.
- Las recomendaciones de direccion de investigacion son patrones sintetizados de datasets de QA cientifico y deben tratarse como ayuda de brainstorming, no como garantias experimentales.
- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo puede inventar valores, malinterpretar graficos complejos o clasificar mal articulos limite; hay que verificar cifras y conclusiones contra el PDF original.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el ajuste fino se realizo sobre datasets en ingles, por lo que el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso previsto es triaje de literatura academica, uso educativo y asistencia a la investigacion.
- Caveat de produccion: no se han publicado benchmarks ni datos de latencia, por lo que la evaluacion en un entorno real requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/rabindra-dahal/research-vision-qwen2.5-3b-gguf
- Repositorio GitHub del pipeline: https://github.com/rabindra-dahal/research-vision-assistant
- Perfil GitHub del autor: https://github.com/rabindra-dahal
- Perfil Hugging Face del autor: https://huggingface.co/rabindra-dahal
- DOI Zenodo: https://doi.org/10.5281/zenodo.25294737
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset SciVQA: https://huggingface.co/datasets/katebor/SciVQA
- Dataset SPIQA: https://huggingface.co/datasets/google/spiqa
- Dataset QASPER: https://huggingface.co/datasets/allenai/qasper
