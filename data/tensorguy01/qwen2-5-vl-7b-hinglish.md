# TensorGuy01/Qwen2.5-VL-7B-Hinglish

## Resumen

Qwen2.5-VL-7B-Hinglish es un modelo multimodal de tipo imagen-a-texto publicado por el usuario TensorGuy01 en Hugging Face. Se trata de un ajuste fino del modelo Qwen2.5-VL-7B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba, orientado a tareas de conversacion con entrada de imagen y texto. El modelo base resuelve el problema del razonamiento visual: reconocimiento de objetos, analisis de documentos, graficos, iconos, layouts y videos largos, ademas de actuar como agente visual capaz de operar interfaces de usuario.

La arquitectura combina un codificador visual ViT optimizado con atencion por ventanas, SwiGLU y RMSNorm, acoplado a un modelo de lenguaje Qwen2.5 de 7B parametros. El total de parametros registrado en los pesos safetensors es de 8.292.166.656, lo que incluye el codificador visual y el LLM. El modelo soporta contexto largo en video (mas de una hora) y salidas estructuradas en JSON, capacidades que lo hacen relevante para automatizacion documental y agentes de escritorio.

El nombre del repositorio sugiere una especializacion en hinglish (mezcla de hindi e ingles), aunque la model card no documenta el proceso de ajuste fino, los datos utilizados ni los resultados especificos de esa variante. El modelo hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT + LLM Qwen2.5), vision encoder con window attention, SwiGLU y RMSNorm |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; soporta videos de mas de 1 hora con muestreo dinamico de FPS |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles, segun la model card); el nombre indica posible soporte de hinglish, no documentado |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2.5-VL, que empareja un codificador visual ViT con un LLM Qwen2.5. El ViT incorpora atencion por ventanas para reducir coste computacional en entrenamiento e inferencia, y adopta SwiGLU y RMSNorm para alinear su estructura con la del LLM. La innovacion principal del modelo base es el entrenamiento con resolucion dinamica y tasa de frames dinamica para comprension de video: se extiende la resolucion dinamica a la dimension temporal mediante muestreo dinamico de FPS, y se actualiza el mRoPE en la dimension temporal con IDs y alineamiento absoluto de tiempo, lo que permite al modelo localizar momentos concretos dentro de un video.

No se dispone de informacion sobre el dataset de ajuste fino especifico de esta variante Hinglish, el numero de tokens de entrenamiento, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La model card corresponde practicamente en su totalidad al modelo base Qwen2.5-VL-7B-Instruct, sin documentar las modificaciones introducidas por el autor del repositorio.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto.
- Comprension visual de objetos, textos, graficos, iconos y layouts dentro de imagenes.
- Analisis de documentos: facturas, formularios, tablas y escaneos con salida estructurada en JSON.
- Localizacion visual: generacion de bounding boxes y puntos con coordenadas estables en JSON.
- Comprension de video de mas de una hora y localizacion de eventos por segmento temporal.
- Capacidad agentica: uso de ordenador y telefono, razonamiento multi-paso y direccion dinamica de herramientas.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingues limitadas al ingles segun la model card; el ajuste Hinglish no esta documentado.
- Generacion de texto general y conversacion multi-turno.

## Casos de uso

- Digitalizacion de facturas y formularios: el modelo extrae contenido estructurado en JSON de escaneos, lo que permite integrarlo en pipelines de contabilidad y ERP sin post-procesado complejo.
- Analisis de documentos financieros: interpreta tablas, graficos y layouts de informes, adecuado para extraccion de metricas y resumenes automaticos.
- Agentes de automatizacion de escritorio: con sus capacidades de computer use y localizacion de elementos en pantalla (ScreenSpot 84.7), puede pilotar interfaces para tareas repetitivas de RPA.
- Moderacion y analisis de contenido visual: clasifica y describe imagenes con razonamiento sobre texto incrustado, util en plataformas que reciben gran volumen de imagenes.
- Asistencia en atencion al cliente multimodal: gestiona conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, con contexto suficiente para varios turnos.
- Analisis de video para vigilancia o deporte: localiza eventos concretos en grabaciones de mas de una hora mediante muestreo dinamico de FPS, reduciendo el coste frente a procesar cada frame.
- Generacion de descripciones accesibles: produce texto alternativo detallado para imagenes en aplicaciones de accesibilidad.

## Benchmarks y rendimiento

Resultados del modelo base Qwen2.5-VL-7B-Instruct publicados en la model card (no se especifican resultados de la variante Hinglish):

| Benchmark | InternVL2.5-8B | MiniCPM-o 2.6 | GPT-4o-mini | Qwen2-VL-7B | Qwen2.5-VL-7B |
|---|---|---|---|---|---|
| MMMU val | 56 | 50.4 | 60 | 54.1 | 58.6 |
| MMMU-Pro val | 34.3 | - | 37.6 | 30.5 | 41.0 |
| DocVQA test | 93 | 93 | - | 94.5 | 95.7 |
| InfoVQA test | 77.6 | - | - | 76.5 | 82.6 |
| ChartQA test | 84.8 | - | - | 83.0 | 87.3 |
| TextVQA val | 79.1 | 80.1 | - | 84.3 | 84.9 |
| OCRBench | 822 | 852 | 785 | 845 | 864 |
| CC_OCR | 57.7 | - | - | 61.6 | 77.8 |
| MMStar | 62.8 | - | - | 60.7 | 63.9 |
| MMBench-V1.1-En test | 79.4 | 78.0 | 76.0 | 80.7 | 82.6 |
| MMVet GPT-4-Turbo | 54.2 | 60.0 | 66.9 | 62.0 | 67.1 |
| HallBench avg | 45.2 | 48.1 | 46.1 | 50.6 | 52.9 |
| MathVista testmini | 58.3 | 60.6 | 52.4 | 58.2 | 68.2 |
| MathVision | - | - | - | 16.3 | 25.07 |

| Benchmark de video | Qwen2-VL-7B | Qwen2.5-VL-7B |
|---|---|---|
| MVBench | 67.0 | 69.6 |
| PerceptionTest test | 66.9 | 70.5 |
| Video-MME (sin/con subtitulos) | 63.3 / 69.0 | 65.1 / 71.6 |
| LVBench | - | 45.3 |
| LongVideoBench | - | 54.7 |
| MMBench-Video | 1.44 | 1.79 |
| TempCompass | - | 71.7 |
| MLVU | - | 70.2 |
| CharadesSTA mIoU | - | 43.6 |

| Benchmark de agente | Qwen2.5-VL-7B |
|---|---|
| ScreenSpot | 84.7 |
| ScreenSpot Pro | 29.0 |
| AITZ_EM | 81.9 |
| Android Control High_EM | 60.1 |
| Android Control Low_EM | 93.7 |
| AndroidWorld_SR | 25.5 |
| MobileMiniWob++_SR | 91.4 |

No se han publicado resultados de benchmarks especificos de la variante Hinglish en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): en torno a 16,6 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de VRAM; a 4 bits: aproximadamente 5-6 GB, aunque la cuantizacion de modelos multimodales puede degradar el codificador visual.
- GPU recomendadas: A100 40/80 GB o H100 para produccion con lotes grandes; RTX 4090 (24 GB) para bf16 en lote 1; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer de 24 GB en bf16 con lote pequeno; en 16 GB requiere cuantizacion.
- Opciones de despliegue: transformers (recomendado instalar desde el repositorio principal), text-generation-inference (TGI), vLLM y llama.cpp/Ollama para variantes cuantizadas en GGUF (no se confirma la disponibilidad de GGUF en el repo).
- Libreria auxiliar: qwen-vl-utils[decord] para carga eficiente de imagenes y video.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMMU val | DocVQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-VL-7B (este ajuste) | 8,29 B | no disponible | 58.6 | 95.7 | Apache 2.0 | Hugging Face |
| Qwen2-VL-7B | 8,29 B aprox. | no disponible | 54.1 | 94.5 | Apache 2.0 | Hugging Face |
| InternVL2.5-8B | 8 B aprox. | no disponible | 56 | 93 | no disponible | Hugging Face |
| MiniCPM-o 2.6 | no disponible | no disponible | 50.4 | 93 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta el proceso de ajuste fino Hinglish: se desconoce el dataset, el volumen de entrenamiento y si el modelo realmente mejora en hindi-ingles respecto al base.
- El campo de idiomas oficial declara unicamente ingles; el soporte real de hinglish no esta verificado.
- Riesgo de alucinacion en tareas de OCR y extraccion de tablas, especialmente con documentos de baja calidad o layouts complejos.
- El rendimiento en agentes es desigual: ScreenSpot Pro cae a 29.0 y AndroidWorld_SR a 25.5, por lo que no es fiable para automatizacion de interfaces complejas sin supervision.
- Licencia Apache 2.0 permite uso comercial, pero el autor del ajuste no ofrece garantias ni documentacion sobre los datos de entrenamiento adicionales.
- Requiere instalar transformers desde el repositorio principal para evitar el error KeyError: 'qwen2_5_vl'.
- El modelo tiene solo 19 descargas y 0 likes, sin validacion comunitaria; conviene evaluarlo antes de usarlo en produccion.
- No se dispone de informacion sobre cuantizaciones oficiales ni pesos GGUF en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/TensorGuy01/Qwen2.5-VL-7B-Hinglish
- Blog del modelo base: https://qwenlm.github.io/blog/qwen2.5-vl/
- Repositorio GitHub del modelo base: https://github.com/QwenLM/Qwen2.5-VL
- Chat oficial de Qwen: https://chat.qwenlm.ai/
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
- Paper Qwen technical report (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
