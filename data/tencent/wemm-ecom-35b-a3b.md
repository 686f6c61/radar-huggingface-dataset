# tencent/WeMM-Ecom-35B-A3B

## Resumen

WeMM-Ecom-35B-A3B es un modelo multimodal de tipo mixtura de expertos (MoE) desarrollado por WeChat Vision, la división de visión por computador de Tencent. Forma parte de la familia WeMM-Ecom, que incluye variantes de 0,8B, 2B, 4B, 9B y 35B-A3B, y está especializado en la comprensión de contenido de comercio electrónico dentro del ecosistema de WeChat, manteniendo al mismo tiempo capacidades generales de visión-lenguaje y razonamiento. El modelo se construye como un fine-tuning del modelo base Qwen/Qwen3.5-35B-A3B.

La arquitectura es un transformer MoE con 35.107.181.936 parámetros totales y aproximadamente 3B parámetros activos por token, lo que permite un despliegue relativamente económico en comparación con modelos densos del mismo tamaño. Soporta una ventana de contexto de 262.144 tokens y acepta entradas de texto, imagen, multi-imagen y vídeo. Incorpora un modo de razonamiento híbrido (*hybrid thinking*), que permite alternar entre respuestas directas (instruct) y cadenas de razonamiento explícitas (thinking).

El modelo es relevante porque aborda una tarea vertical concreta —atributos de producto, moderación de contenido, OCR, recuperación, grounding y razonamiento sobre productos— con un rendimiento que, según el autor, supera a modelos abiertos de cientos de miles de millones de parámetros en dicha tarea. Se distribuye bajo licencia Apache 2.0, con pesos en BF16 safetensors y cuantizaciones FP8, GPTQ y GGUF, lo que facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), basado en Qwen3.5-35B-A3B |
| Parametros totales | 35.107.181.936 |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, FP8, GPTQ, GGUF |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); FP8, GPTQ y GGUF en repositorios derivados |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-35B-A3B |
| Tamaño del repositorio | 70,2 GB |
| Modalidades de entrada | Texto, imagen, multi-imagen, vídeo |
| Descargas | 3.741 |
| Likes | 27 |

## Arquitectura y entrenamiento

WeMM-Ecom-35B-A3B es un transformer con arquitectura de mixtura de expertos (MoE) construido sobre Qwen3.5-35B-A3B. Con 35.107.181.936 parámetros totales y aproximadamente 3B activos por token, el modelo activa solo una fracción de sus pesos en cada paso de inferencia, lo que reduce el coste computacional frente a un modelo denso de tamaño equivalente. El modelo es multimodal: integra un codificador visual que procesa imágenes, múltiples imágenes y vídeo, y los proyecta al espacio de representación del modelo de lenguaje para la generación de texto condicionada por contenido visual.

El entrenamiento parte del checkpoint Qwen3.5-35B-A3B y se especializa mediante fine-tuning en datos de comercio electrónico de WeChat, cubriendo atributos de producto, moderación, OCR, recuperación, grounding, razonamiento y conocimiento de producto. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona un modo de razonamiento híbrido (*hybrid thinking*) que permite alternar entre respuestas directas y cadenas de razonamiento explícitas, con perfiles de muestreo recomendados según el modo y la tarea.

## Capacidades

- Generación de texto y razonamiento multimodal (VQA, razonamiento STEM, comprensión de documentos y gráficos).
- Comprensión de imágenes, multi-imagen y vídeo como entrada.
- OCR y extracción de texto en imágenes, orientado a contenido de comercio electrónico.
- Grounding visual y conteo de objetos.
- Recuperación y moderación de contenido de producto.
- Razonamiento sobre atributos de producto y conocimiento de producto.
- Modo de razonamiento híbrido: instruct (respuesta directa) y thinking (cadena de razonamiento explícita).
- Seguimiento de instrucciones y tareas centradas en texto.
- Capacidades multilingües limitadas a chino e inglés.
- No se especifica en la información disponible soporte explícito de tool calling o function calling.
- No se especifica en la información disponible soporte explícito de agentes multi-paso.

## Casos de uso

- Catalogación automática de productos: el modelo puede extraer atributos de producto (categoría, color, material, talla) a partir de imágenes y descripciones, aprovechando su especialización en atributos de producto y su ventana de 262.144 tokens para procesar fichas extensas.
- Moderación de contenido en marketplaces: análisis de imágenes y texto de listados para detectar contenido prohibido o de riesgo, apoyándose en los benchmarks de moderación del autor.
- OCR en fichas y etiquetas de producto: extracción de texto de imágenes de envases, etiquetas y documentación, con capacidades de OCR evaluadas en el conjunto de benchmarks de comercio electrónico.
- Búsqueda y recuperación multimodal: generación de representaciones y respuestas para búsqueda de productos por imagen o texto, usando las capacidades de recuperación y grounding del modelo.
- Asistencia al vendedor: conversaciones multi-turno para redactar descripciones de producto, responder preguntas de compradores y sugerir mejoras de listado, con contexto largo para historiales extensos.
- Análisis de vídeo de producto: comprensión de vídeos demostrativos o de unboxing para extraer características y generar resúmenes, gracias al soporte de entrada de vídeo.
- Razonamiento sobre documentación comercial: comprensión de gráficos, tablas y documentos (facturas, especificaciones) para tareas de extracción y verificación.

## Benchmarks y rendimiento

El autor publica resultados en 28 benchmarks de comercio electrónico agrupados en ocho escenarios y en 64 benchmarks generales agrupados en ocho categorías, con puntuaciones en escala 0–100. Los resultados completos se presentan en imágenes dentro de la model card y no están disponibles como cifras textuales en la información proporcionada. Las comparaciones agregadas que sí se indican son:

| Comparación | Diferencia en media (e-commerce) | Diferencia en media (general) |
|---|---|---|
| Frente a Qwen3.5-35B-A3B | +3,92 puntos | +0,17 puntos |
| Frente a Qwen3.6-35B-A3B | +3,36 puntos | no disponible |
| Frente a MiniCPM-V-4.7-35B-A3B | +8,22 puntos | +5,60 puntos |
| Frente a Valley3-32B | no disponible | +9,13 puntos |

No se han publicado en la información disponible los valores absolutos por benchmark (MMLU, HumanEval, GSM8K u otros); solo se dispone de las diferencias agregadas anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint completo ocupa 70,2 GB, por lo que se requiere al menos ~70 GB de VRAM o descarga en CPU/offload para los pesos en BF16.
- VRAM estimada en FP8: aproximadamente la mitad del peso BF16 (~35 GB), apta para GPU de 40–48 GB.
- VRAM estimada en GPTQ/GGUF (4 bits): aproximadamente 18–22 GB, lo que permite su ejecución en GPU de consumo de 24 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB, L40S o RTX 6000 Ada para FP8; RTX 4090 (24 GB) para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización GPTQ o GGUF de 4 bits.
- Opciones de despliegue: Transformers (>= 5.2.0), así como opciones de serving compatibles con OpenAI indicadas por el autor; también se distribuyen formatos GGUF para llama.cpp/Ollama y GPTQ.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| WeMM-Ecom-35B-A3B | 35,1B | ~3B | 262.144 | Apache 2.0 | Especializado en e-commerce; +3,92 pts frente a Qwen3.5-35B-A3B |
| Qwen3.5-35B-A3B | 35B | ~3B | no disponible | no disponible | Modelo base; referencia de comparación del autor |
| Qwen3.6-35B-A3B | 35B | ~3B | no disponible | no disponible | +3,36 pts a favor de WeMM-Ecom en e-commerce |
| MiniCPM-V-4.7-35B-A3B | 35B | ~3B | no disponible | no disponible | +8,22 pts (e-commerce) y +5,60 pts (general) a favor de WeMM-Ecom |
| Valley3-32B | 32B | denso | no disponible | no disponible | +9,13 pts (general) a favor de WeMM-Ecom |

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- Sesgos: no se documentan en la información disponible; al estar entrenado con datos de comercio electrónico de WeChat, puede heredar sesgos de dicho dominio y de la distribución de productos china.
- Alucinación: no se cuantifica en la información disponible; como modelo generativo multimodal, existe riesgo de descripciones o atributos inventados, especialmente en productos poco representados.
- Contexto: aunque la ventana es de 262.144 tokens, no se documenta el rendimiento en contextos largos ni la degradación con entradas de vídeo extensas.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias del modelo base Qwen3.5-35B-A3B y de los componentes visuales.
- Producción: el autor recomienda perfiles de muestreo específicos según modo (instruct/thinking) y tarea; usar la configuración incorrecta puede degradar la calidad.
- Tool calling y agentes: no se documenta soporte explícito, por lo que no debe asumirse en pipelines de agentes sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Colección WeMM-Ecom en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Versión FP8: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-FP8
- Versión GPTQ: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GPTQ
- Versión GGUF: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GGUF
- Variante 0.8B: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Variante 2B: https://huggingface.co/tencent/WeMM-Ecom-2B
- Variante 4B: https://huggingface.co/tencent/WeMM-Ecom-4B
- Variante 9B: https://huggingface.co/tencent/WeMM-Ecom-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B/blob/main/LICENSE
