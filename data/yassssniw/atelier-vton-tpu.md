# yassssniw/atelier-vton-tpu

## Resumen

ATELIER es una aplicación web completa de probador virtual (virtual try-on) construida sobre el modelo FASHN VTON v1.5 de FASHN AI, empaquetada y optimizada para ejecutarse de forma nativa en Cloud TPU mediante PyTorch/XLA. El repositorio, publicado por el usuario yassssniw, no contiene un modelo entrenado desde cero, sino una integración de producción del modelo base de FASHN AI junto con un frontend React + TypeScript + Tailwind CSS orientado a móvil, un backend FastAPI y un despliegue mediante Cloudflare Tunnel.

El problema que resuelve es la puesta en producción de un sistema de prueba virtual de ropa: el usuario sube o captura una foto y el sistema superpone una prenda sobre su cuerpo generando una imagen realista. La contribución técnica del repositorio reside en las optimizaciones para TPU (ejecución en bfloat16, bucle de muestreo de formas estáticas para evitar recompilaciones del grafo XLA, caché de RoPE en float32, hook opcional de flash attention Pallas) y en la separación de los componentes de preprocesado (DWPose y FashnHumanParser) a CPU para evitar recompilaciones por variaciones de relación de aspecto.

El modelo subyacente, FASHN VTON v1.5, se describe en la model card como un sistema de prueba virtual sin máscaras (maskless) en espacio de píxeles, según la cita bibliográfica incluida (Bochman y Bochman, 2026). El tamaño del repositorio es de 2,3 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; el modelo base FASHN VTON v1.5 se describe como maskless virtual try-on en espacio de píxeles, con componentes FLUX.1 y un módulo MMDiT (tryon_mmdit.py) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; se mencionan ejecución en bfloat16 (TPU/Ampere+), float16 (GPU pre-Ampere) y CPU |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (tags del repositorio) |
| Tamano del repositorio | 2,3 GB |
| Modelo base | fashn-ai/fashn-vton-1.5 |
| Aceleradores soportados | Cloud TPU (v5e-1, v3-8, v2-8), CUDA (float16/bfloat16), CPU |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base, sino su integración. FASHN VTON v1.5 se presenta como un sistema de prueba virtual sin máscaras que opera en espacio de píxeles, lo que evita el paso intermedio de segmentación y warping típico de los pipelines clásicos de try-on. La arquitectura incluye un módulo MMDiT (tryon_mmdit.py) y componentes derivados de FLUX.1, ambos bajo licencia Apache-2.0 según la atribución del autor. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La aportación técnica del repositorio ATELIER es la adaptación a TPU: ejecución nativa en bfloat16 con fallback automático a CUDA o CPU, sustitución de la aritmética RoPE en float64 por float32 con caché de tensores en dispositivo, bucle de muestreo con formas estáticas (timesteps indexados de uno en uno, ruido inicial sembrado en CPU, sincronización XLA explícita por paso y warmup de arranque para los grafos CFG con batch=1 y batch=2) para evitar recompilaciones del grafo XLA, y un hook opcional de flash attention Pallas con fallback a SDPA. El preprocesado (DWPose vía ONNX Runtime en CPU y FashnHumanParser) se ejecuta en CPU cuando el destino es TPU/XLA, de modo que las relaciones de aspecto variables de las fotos de cliente no disparen recompilaciones, y se complementa con preanálisis de prendas en segundo plano y caché LRU de clientes.

## Capacidades

- Generación de imágenes de prueba virtual de ropa: superpone una prenda sobre la foto de una persona.
- Categorías de prenda soportadas: tops, bottoms y one-pieces.
- Tipos de foto de prenda: model (sobre modelo) y flat-lay (prenda plana).
- Captura móvil en vivo con cámara frontal/trasera, guía de encuadre y temporizador de 3 segundos.
- Subida de foto con auto-orientación por EXIF.
- Comparación antes/después con control deslizante táctil y descarga en HD / Web Share.
- Streaming de progreso mediante SSE (Server-Sent Events).
- Estudio para tienda: carga por lotes de varios productos, etiquetado por categoría y tipo de foto, preindexación en segundo plano y generación de códigos QR para tienda física.
- Telemetría en vivo de TPU/GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o texto generativo.

## Casos de uso

- Probador virtual en tienda online: el cliente sube su foto y ve la prenda superpuesta antes de comprar, reduciendo devoluciones por talla o expectativa visual. El pipeline en bfloat16 sobre TPU permite atender peticiones concurrentes con latencia controlada.
- Cabina de probador en tienda física: el generador de códigos QR del Shop Studio enlaza cada producto a su ficha de prueba virtual, de modo que el cliente escanea y prueba desde su móvil.
- Catálogo de e-commerce a escala: el estudio permite cargar por lotes todas las prendas de una colección, etiquetarlas por categoría y tipo de foto, y preindexarlas para que las pruebas posteriores sean rápidas.
- Aplicación móvil de estilismo: la captura con cámara en vivo, la guía de encuadre y el temporizador de 3 segundos permiten al usuario probarse ropa sin subir archivos desde la galería.
- Demo o validación de investigación en TPU: el notebook de Colab/Kaggle con TPU v5e-1 o v3-8 permite reproducir el pipeline completo sin infraestructura propia.
- Integración en un backend FastAPI existente: el motor (backend/engine.py) puede reutilizarse como servicio interno de generación de imágenes de try-on dentro de un flujo de comercio electrónico.
- Comparación visual para equipos de diseño de moda: el control deslizante antes/después y la descarga en HD facilitan la revisión de cómo sienta una prenda en distintos cuerpos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 2,3 GB, por lo que los pesos en bfloat16/float16 requieren al menos ese orden de magnitud, más memoria para activaciones y el pipeline de difusión.
- GPU recomendadas: se menciona ejecución en CUDA con float16 en GPU pre-Ampere y bfloat16 en Ampere o superior; no se enumeran modelos concretos.
- TPU: Cloud TPU v5e-1 (recomendado en Colab), v3-8 (Kaggle) y v2-8.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño del repositorio (2,3 GB) sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no se aportan cifras de VRAM ni pruebas en RTX 4090 u otras.
- Opciones de despliegue: PyTorch/XLA con PJRT_DEVICE=TPU, FastAPI como backend, Cloudflare Tunnel para exposición, notebook de Colab/Kaggle, y ejecución local con `pip install -e .` y `python3 run_app.py`.
- Latencia y throughput: no disponibles. El diseño incluye warmup de arranque para batch=1 y batch=2 y sincronización XLA por paso, lo que sugiere que el coste de compilación inicial es relevante.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATELIER (este repo) | Aplicación de try-on sobre FASHN VTON v1.5, optimizada para TPU | No disponible | No aplica | Apache-2.0 | Hugging Face, 0 descargas |
| fashn-ai/fashn-vton-1.5 | Modelo base de try-on | No disponible | No aplica | Apache-2.0 | Hugging Face |
| OOTDiffusion | Try-on basado en difusión | No disponible en la informacion | No aplica | No disponible en la informacion | No disponible en la informacion |
| IDM-VTON | Try-on basado en difusión | No disponible en la informacion | No aplica | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye una model card con evaluación de sesgos; no hay información sobre sesgos demográficos, de tipo de cuerpo o de tono de piel en la generación de imágenes.
- Riesgo de artefactos y alucinaciones visuales inherente a los modelos generativos de imagen: la prenda puede deformarse o integrarse de forma poco realista en determinadas posturas o iluminaciones.
- El preprocesado (DWPose, FashnHumanParser) se ejecuta en CPU cuando el destino es TPU, lo que puede convertirse en cuello de botella en despliegues con alta concurrencia.
- El bucle de muestreo está diseñado con formas estáticas y warmup para batch=1 y batch=2; otros tamaños de lote o resoluciones no documentadas podrían provocar recompilaciones XLA y degradar la latencia.
- La licencia Apache-2.0 del repositorio y del modelo base permite uso comercial, pero los componentes de terceros (DWPose, YOLOX, fashn-human-parser, FLUX.1) tienen sus propias licencias que deben verificarse por separado.
- El modelo es específico de try-on de ropa; no es un modelo de lenguaje ni soporta texto, tool calling ni agentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni evidencia de uso en producción.
- No se documentan límites de resolución de entrada, número máximo de prendas por sesión ni política de retención de fotos de clientes, aspectos relevantes para RGPD en un despliegue real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yassssniw/atelier-vton-tpu
- Modelo base en Hugging Face: https://huggingface.co/fashn-ai/fashn-vton-1.5
- Repositorio GitHub del modelo base: https://github.com/fashn-AI/fashn-vton-1.5
- Sitio de FASHN AI: https://fashn.ai
- DWPose: https://github.com/IDEA-Research/DWPose
- YOLOX: https://github.com/Megvii-BaseDetection/YOLOX
- fashn-human-parser: https://github.com/fashn-AI/fashn-human-parser
- FLUX.1: https://github.com/black-forest-labs/flux
