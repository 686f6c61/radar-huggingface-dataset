# tencent/WeMM-Ecom-0.8B-GGUF

## Resumen

WeMM-Ecom-0.8B-GGUF es la edición cuantizada en formato GGUF del modelo multimodal WeMM-Ecom-0.8B, desarrollado por WeChat Vision (Tencent). Se trata de un modelo denso de aproximadamente 752 millones de parámetros orientado a la comprensión de contenido multimodal en el ámbito del comercio electrónico, con capacidad de procesar texto e imágenes (pipeline image-text-to-text). Su propósito es resolver tareas específicas del dominio del e-commerce (atributos de producto, moderación, OCR, retrieval, grounding, razonamiento y conocimiento de producto) sin sacrificar capacidades generales.

La relevancia de esta edición GGUF radica en que empaqueta los pesos del modelo de lenguaje en cuantización Q4_K_M junto con un proyector multimodal en F16, permitiendo su despliegue con llama.cpp tanto en línea de comandos como mediante un servidor local compatible con la API de OpenAI. Esto reduce drásticamente los requisitos de hardware frente al checkpoint BF16 original, manteniendo una ventana de contexto declarada de 262.144 tokens.

El modelo forma parte de una familia (0.8B, 2B, 4B, 9B y 35B-A3B) que, según la model card, ofrece rendimiento líder en e-commerce; la variante 35B-A3B supera a modelos abiertos de cientos de miles de millones de parámetros. La licencia es Apache 2.0 y los idiomas declarados son chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Qwen3.5 |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) + F16 (proyector multimodal); el modelo base ofrece BF16, FP8 y GPTQ |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (WeMM-Ecom-0.8B-GGUF.gguf, mmproj-F16.gguf) |

## Arquitectura y entrenamiento

WeMM-Ecom-0.8B es un modelo denso de 0,8B parámetros con arquitectura multimodal de tipo image-text-to-text, construido sobre la base Qwen3.5 según las etiquetas del repositorio. El sistema combina un modelo de lenguaje con un proyector multimodal que traduce las representaciones visuales al espacio del modelo de lenguaje. La edición GGUF mantiene el proyector en F16 mientras cuantiza el modelo de lenguaje a Q4_K_M, una configuración habitual para preservar la calidad de la señal visual.

La model card indica que el modelo soporta "hybrid thinking", es decir, modos de instrucción (instruct) y de razonamiento (thinking), y que las evaluaciones se presentan por separado para ambos modos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El informe técnico asociado (arXiv:2611.30662) es la referencia para esos detalles. La familia se entrenó con foco en 28 benchmarks de e-commerce en ocho escenarios y 64 benchmarks generales en ocho categorías.

## Capacidades

- Comprensión multimodal de imagen y texto (image-text-to-text) con soporte de imágenes y vídeo en las instrucciones de uso.
- Comprensión de e-commerce: atributos de producto, moderación de contenido, OCR, retrieval, grounding, razonamiento y conocimiento de producto.
- Capacidades generales de visión: VQA general, comprensión de documentos y gráficos, razonamiento STEM, comprensión espacial, grounding y conteo, comprensión multi-imagen e instrucciones.
- Modo dual de razonamiento: instruct mode y thinking mode (híbrido).
- Conversación multi-turno con contexto largo (hasta 262.144 tokens).
- Despliegue con llama.cpp: inferencia por línea de comandos y servidor local compatible con la API de OpenAI.
- Capacidades multilingües limitadas a chino e inglés según los metadatos del modelo.
- No se especifica en la información disponible soporte explícito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Catalogación automática de productos: el modelo puede extraer atributos de producto a partir de imágenes y descripciones, aprovechando sus benchmarks específicos de atributos de producto y su ventana de contexto para procesar fichas completas.
- Moderación de contenido en marketplaces: clasificación de imágenes y textos de listados para detectar contenido no permitido, apoyándose en las capacidades de moderación evaluadas en la familia.
- OCR de etiquetas y empaquetados: extracción de texto de imágenes de producto (etiquetas, ingredientes, especificaciones) en flujos de enriquecimiento de catálogo.
- Búsqueda y retrieval multimodal: generación de representaciones o descripciones para búsqueda de productos por imagen, usando las capacidades de retrieval y grounding del modelo.
- Asistencia conversacional al comprador: atención multi-turno en chino o inglés con contexto largo, desplegada mediante el servidor compatible con OpenAI de llama.cpp.
- Verificación de listados y control de calidad: comparación entre imágenes de producto y descripciones para detectar discrepancias, apoyándose en la comprensión multi-imagen y el razonamiento.
- Despliegue en entornos con recursos limitados: al ser un modelo de 0,8B en Q4_K_M, puede ejecutarse en hardware modesto para prototipos y pruebas de concepto de e-commerce.

## Benchmarks y rendimiento

Según la model card, el checkpoint BF16 de WeMM-Ecom-0.8B supera a Qwen3.5-0.8B en 16,43 puntos y a MiniCPM-V-4.7-1B en 13,03 puntos en la media de benchmarks de e-commerce. En capacidades generales, supera a Qwen3.5-0.8B en 6,93 puntos y a MiniCPM-V-4.7-1B en 1,09 puntos. Las puntuaciones usan escala 0-100 sobre 28 benchmarks de e-commerce y 64 benchmarks generales. Los resultados detallados por benchmark se presentan en las tablas del repositorio (instruct y thinking mode), pero no están disponibles como cifras individuales en la información proporcionada.

| Comparativa (media, escala 0-100) | Diferencia frente a WeMM-Ecom-0.8B |
|---|---|
| Qwen3.5-0.8B (e-commerce) | -16,43 puntos |
| MiniCPM-V-4.7-1B (e-commerce) | -13,03 puntos |
| Qwen3.5-0.8B (general) | -6,93 puntos |
| MiniCPM-V-4.7-1B (general) | -1,09 puntos |

No se han publicado en la información disponible cifras individuales de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0,7 GB; con Q4_K_M para el modelo de lenguaje y F16 para el proyector, la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM, dependiendo de la longitud de contexto y del número de imágenes.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para compilación de llama.cpp; también se documentan backends Metal y Vulkan, además de CPU.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (0,8B en Q4_K_M).
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), con compilación CUDA, Metal, Vulkan o CPU; el servidor es compatible con la API de OpenAI.
- Para inferencia solo en CPU se indica usar `-ngl 0` y `--no-mmproj-offload` al cargar el proyector.
- Se requiere una revisión concreta de llama.cpp (commit a8f8294c45076538f4509754e4c79fc51a1a486b) según la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-0.8B | 0,8B (752M) | 262.144 tokens | Referencia (supera a Qwen3.5-0.8B y MiniCPM-V-4.7-1B en media) | Apache 2.0 | GGUF, BF16, FP8, GPTQ |
| Qwen3.5-0.8B | 0,8B | No disponible | -16,43 pts en e-commerce y -6,93 pts en general frente a WeMM-Ecom-0.8B | No disponible | No disponible |
| MiniCPM-V-4.7-1B | 1B | No disponible | -13,03 pts en e-commerce y -1,09 pts en general frente a WeMM-Ecom-0.8B | No disponible | No disponible |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada; solo se dispone de las diferencias de puntuación publicadas por el autor.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Dominio: el modelo está optimizado para e-commerce; su comportamiento fuera de ese dominio puede ser inferior al de modelos generalistas del mismo tamaño.
- Riesgo de alucinación: como todo modelo generativo, puede producir atributos de producto, textos OCR o descripciones inexactas; conviene validar en producción.
- Sesgos: no se documentan en la información disponible análisis de sesgos; al entrenarse sobre datos de e-commerce de WeChat, puede heredar sesgos del dominio y de la plataforma.
- Cuantización: la edición GGUF usa Q4_K_M, lo que puede introducir una ligera degradación frente al checkpoint BF16; los benchmarks publicados corresponden al BF16, no a esta cuantización.
- Dependencia de versión: requiere una revisión concreta de llama.cpp, lo que puede complicar el mantenimiento a largo plazo.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y verificarse las condiciones del modelo base y de los datos de entrenamiento.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos complejos sin trabajo adicional.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tencent/WeMM-Ecom-0.8B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Variante FP8: https://huggingface.co/tencent/WeMM-Ecom-0.8B-FP8
- Variante GPTQ: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GPTQ
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GGUF/blob/main/LICENSE
- Familia GGUF 2B: https://huggingface.co/tencent/WeMM-Ecom-2B-GGUF
- Familia GGUF 4B: https://huggingface.co/tencent/WeMM-Ecom-4B-GGUF
- Familia GGUF 9B: https://huggingface.co/tencent/WeMM-Ecom-9B-GGUF
- Familia GGUF 35B-A3B: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GGUF
