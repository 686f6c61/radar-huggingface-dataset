# tencent/WeMM-Ecom-9B-GGUF

## Resumen

WeMM-Ecom-9B-GGUF es la edición cuantizada en formato GGUF del modelo multimodal WeMM-Ecom-9B, desarrollado por WeChat Vision (Tencent) para la comprensión de contenido multimodal en el contexto del comercio electrónico de WeChat. El modelo parte de una arquitectura densa de aproximadamente 8.953 millones de parámetros y está diseñado para tareas de comprensión imagen-texto orientadas a catálogo de producto, moderación de contenido, OCR, recuperación y razonamiento sobre imágenes comerciales.

Esta edición GGUF combina los pesos del modelo de lenguaje en cuantización Q4_K_M con un proyector multimodal en F16, lo que permite su despliegue con llama.cpp tanto en modo CLI como mediante un servidor local compatible con la API de OpenAI. Mantiene la ventana de contexto de 262.144 tokens del checkpoint original y soporta modo de razonamiento híbrido (thinking e instruct).

La relevancia actual del modelo radica en que traslada a un formato ligero y desplegable en hardware modesto un modelo especializado en comercio electrónico que, según la model card, supera a Qwen3.5-9B en 5,19 puntos y a Valley3-8B en 10,28 puntos en la media de sus benchmarks de e-commerce, manteniendo además capacidades generales competitivas. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Qwen3.5), con proyector multimodal |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) + F16 (proyector multimodal); el modelo base ofrece BF16, FP8 y GPTQ |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 9B parámetros construido sobre la familia Qwen3.5, adaptado al dominio del comercio electrónico mediante un proyector multimodal que conecta la entrada visual con el modelo de lenguaje. La edición GGUF conserva el proyector en precisión F16 y cuantiza el modelo de lenguaje a Q4_K_M, lo que reduce el espacio en disco y los requisitos de memoria para inferencia local.

Según la model card, el entrenamiento del checkpoint BF16 original se evalúa sobre 28 benchmarks de comercio electrónico repartidos en ocho escenarios (atributos de producto, moderación, OCR, recuperación, grounding, razonamiento, benchmarks públicos de e-commerce y conocimiento de producto) y sobre 64 benchmarks generales en ocho categorías. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo soporta razonamiento híbrido, con modos instruct y thinking.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text) orientada a contenido comercial.
- Reconocimiento de atributos de producto a partir de imágenes.
- OCR y extracción de texto presente en imágenes de producto.
- Moderación de contenido visual y textual en contextos de e-commerce.
- Recuperación y grounding visual (localización de elementos en la imagen).
- Razonamiento multimodal multi-paso, con modo thinking híbrido.
- Comprensión de documentos, gráficos y tareas STEM (según los benchmarks generales reportados).
- Comprensión multi-imagen y seguimiento de instrucciones.
- Capacidades multilingües limitadas a chino e inglés.
- Despliegue con llama.cpp: CLI y servidor local compatible con la API de OpenAI.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Catalogación automática de producto: el modelo analiza imágenes de artículos y extrae atributos (color, material, categoría) para poblar fichas de catálogo, aprovechando su especialización en benchmarks de atributos de producto.
- Moderación de listados en marketplaces: clasifica imágenes y texto de anuncios para detectar contenido no permitido, apoyándose en los benchmarks de moderación del dominio e-commerce.
- Extracción de texto en imágenes (OCR): procesa etiquetas, embalajes y capturas para digitalizar información, con contexto de 262.144 tokens que permite procesar lotes grandes en una sola sesión.
- Búsqueda visual y recuperación: genera representaciones y descripciones de imágenes para motores de búsqueda de producto, usando las capacidades de grounding y recuperación evaluadas en el modelo.
- Asistencia conversacional al comprador: gestiona conversaciones multi-turno con contexto largo sobre productos, combinando comprensión de imagen y texto en un servidor local compatible con OpenAI.
- Respuesta a preguntas sobre documentos comerciales: interpreta facturas, albaranes o gráficos de ventas gracias a sus capacidades de document y chart understanding.
- Despliegue en entornos con hardware limitado: al estar en GGUF Q4_K_M, permite inferencia local en estaciones de trabajo sin GPU de gran memoria, útil para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

Según la model card, el checkpoint BF16 de WeMM-Ecom-9B obtiene las siguientes ventajas medias frente a modelos comparables (escala 0-100). No se proporcionan los valores absolutos por benchmark en la información disponible.

| Comparación | Diferencia media en benchmarks de e-commerce | Diferencia media en benchmarks generales |
|---|---|---|
| WeMM-Ecom-9B vs Qwen3.5-9B | +5,19 puntos | +0,83 puntos |
| WeMM-Ecom-9B vs Valley3-8B | +10,28 puntos | +13,02 puntos |

Los resultados detallados por benchmark (28 de e-commerce y 64 generales) se presentan en el informe técnico y en las tablas de la model card, pero sus valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,6 GB; con Q4_K_M del modelo de lenguaje y proyector F16, la inferencia completa requiere del orden de 6-8 GB de memoria, dependiendo del contexto y del backend.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en GPUs consumer con 8 GB o más (por ejemplo, RTX 3060 Ti/4060 en adelante) y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 8 GB o más de VRAM; también permite inferencia solo en CPU con `-ngl 0` y `--no-mmproj-offload`.
- Opciones de despliegue: llama.cpp (compilación con CUDA, CPU, Metal, Vulkan u otros backends), con `llama-cli` y `llama-server` (API compatible con OpenAI). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Ecom-9B-GGUF | ~9B denso | 262.144 | Referencia (supera a Qwen3.5-9B y Valley3-8B en media) | Apache 2.0 | GGUF (Q4_K_M + proyector F16) |
| Qwen3.5-9B | ~9B | no disponible | Inferior en 5,19 pts (e-commerce) y 0,83 pts (general) según la model card | no disponible | no disponible |
| Valley3-8B | ~8B | no disponible | Inferior en 10,28 pts (e-commerce) y 13,02 pts (general) según la model card | no disponible | no disponible |

Los datos de Qwen3.5-9B y Valley3-8B provienen exclusivamente de las comparaciones publicadas en la model card de WeMM-Ecom; no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre datos de comercio electrónico de WeChat, puede reflejar sesgos del dominio y de la plataforma.
- Alucinación: como todo modelo generativo multimodal, puede producir descripciones o atributos incorrectos, especialmente en imágenes ambiguas o de baja calidad.
- Contexto: aunque la ventana es de 262.144 tokens, el rendimiento real con contextos muy largos no está documentado en la información disponible.
- Cuantización: la edición GGUF Q4_K_M puede presentar una ligera degradación de calidad frente al checkpoint BF16; los benchmarks reportados corresponden al BF16.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base.
- Dependencia de versión: la model card fija una revisión concreta de llama.cpp (commit a8f8294c45076538f4509754e4c79fc51a1a486b); otras versiones pueden no ser compatibles.
- Tool calling y soporte de agentes: no confirmados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-9B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-9B
- Versión FP8: https://huggingface.co/tencent/WeMM-Ecom-9B-FP8
- Versión GPTQ: https://huggingface.co/tencent/WeMM-Ecom-9B-GPTQ
- Colección WeMM-Ecom en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30662
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Variantes GGUF de la familia: [0.8B](https://huggingface.co/tencent/WeMM-Ecom-0.8B-GGUF) · [2B](https://huggingface.co/tencent/WeMM-Ecom-2B-GGUF) · [4B](https://huggingface.co/tencent/WeMM-Ecom-4B-GGUF) · [35B-A3B](https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GGUF)
