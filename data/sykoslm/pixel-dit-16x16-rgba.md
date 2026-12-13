# SykoSLM/pixel-dit-16x16-rgba

## Resumen

pixel-dit-16x16-rgba es un modelo de difusion de tipo Diffusion Transformer (DiT) disenado especificamente para generar sprites de pixel art de 16x16 pixeles con canal alfa (RGBA) a partir de prompts de texto. Lo desarrolla el usuario SykoSLM y se publica bajo licencia MIT. Su particularidad principal es que opera directamente en espacio de pixeles RGBA, sin VAE intermedio, lo que evita los artefactos de desenfoque tipicos de los modelos latentes y preserva contornos nitidos de un pixel y transparencia binaria limpia.

La arquitectura es un MMDiT (SD3Transformer2DModel) de aproximadamente 93,4 millones de parametros, con 10 capas, dimension oculta de 512 y patch size de 1, lo que produce 256 tokens visuales por imagen. Usa un encoder de texto CLIP ViT-B/32 congelado y un objetivo de Rectified Flow con scheduler FlowMatchEulerDiscrete. El modelo se entrena desde cero sobre el dataset Angais/pixel-art-atlas-1.4m, con 1,4 millones de pares sprite-caption.

Es relevante para el nicho de generacion de assets para videojuegos: ofrece sprites nativos con transparencia real, listos para integrarse en pipelines de game dev, con un coste computacional minimo (entrenado en una sola GPU L4 en unas 4 horas) y un peso de repositorio de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (SD3Transformer2DModel), DiT en espacio de pixeles sin VAE |
| Parametros totales | 93.351.428 (~93,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (texto limitado a max_length=24 tokens en CLIP) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (prompts en ingles segun ejemplos de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El backbone es un SD3Transformer2DModel (Joint-Attention MMDiT) con 10 capas, hidden dimension de 512 (8 cabezas de 64 dimensiones), normalizacion de atencion rms_norm y patch_size=1 sobre entradas de 16x16x4 canales RGBA. Al no usar VAE, cada pixel se convierte en un token visual (256 tokens por imagen), lo que permite al modelo modelar directamente la estructura de pixel art sin perdida por compresion. El texto se codifica con CLIP ViT-B/32 congelado con max_length=24.

El entrenamiento usa Rectified Flow con FlowMatchEulerDiscreteScheduler, sobre 1.405.308 pares sprite-caption del dataset Angais/pixel-art-atlas-1.4m. Se realizaron 4 epocas (~5,62 M muestras vistas, 21.956 actualizaciones del optimizador) con batch size 256, AdamW (lr=4e-4), decaimiento coseno y 300 pasos de warmup, en una NVIDIA L4 de 24 GB en bfloat16 con TF32 y torch.compile (~4 horas). Tecnicas destacadas: muestreo de timesteps Logit-Normal, enmascaramiento binario de alfa (los pixeles con alpha <= 127 tienen sus canales RGB puestos a cero para evitar ruido de color oculto), dropout de CFG del 10% y EMA con decay=0,999 en los pesos finales.

## Capacidades

- Generacion text-to-image de sprites de pixel art nativos de 16x16 con transparencia RGBA.
- Preservacion de contornos nitidos de un pixel y fronteras de color duras gracias a la operacion en espacio de pixeles.
- Transparencia binaria limpia (canal alfa) sin artefactos de mezcla.
- Generacion de assets de tipo objeto/icono: armas, pociones, coronas, cabezas de robot, calaveras, etc.
- Respuesta a prompts cortos y descriptivos (2-6 palabras) con atributos de color y material.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.
- Capacidades multilingues: no disponibles; los ejemplos de la model card estan en ingles.

## Casos de uso

- Generacion de iconos de inventario para videojuegos: el modelo produce sprites de 16x16 con alfa listos para insertar en hojas de sprites, adecuado por su resolucion nativa y transparencia limpia.
- Prototipado rapido de assets en game jams: con ~25 pasos de inferencia y un modelo de 93 M de parametros, se pueden generar decenas de variantes de un objeto en segundos en una GPU consumer.
- Creacion de sets de items tematicos: a partir de prompts cortos como "red health potion" o "golden crown" se generan variantes consistentes de una misma familia de objetos.
- Generacion de iconos de UI y HUD: sprites pequenos con transparencia para botones, monedas, corazones de vida o indicadores.
- Aumento de datasets de pixel art: el modelo puede servir para generar candidatos que luego se filtran y curan manualmente para ampliar catalogos de assets.
- Integracion en pipelines de contenido procedural: al ser un modelo pequeno y con licencia MIT, puede ejecutarse en local dentro de herramientas de autoria o scripts de generacion por lotes.
- Educacion e investigacion: como ejemplo compacto de DiT sin VAE en espacio de pixeles para experimentos de flow matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 93,4 M de parametros en bfloat16 los pesos ocupan ~0,19 GB, por lo que la inferencia cabe holgadamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA y bfloat16; el autor entreno en una NVIDIA L4 de 24 GB, pero la inferencia es viable en GPUs consumer.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares; tambien es posible ejecucion en CPU en float32 segun el ejemplo de la model card.
- Opciones de despliegue: diffusers con DiffusionPipeline y trust_remote_code=True (pipeline custom en pipeline.py). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles de forma oficial; con 25 pasos Euler y 256 tokens visuales se espera una latencia muy baja en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Transparencia | Licencia | Enfoque |
|---|---|---|---|---|---|
| SykoSLM/pixel-dit-16x16-rgba | ~93,4 M | 16x16 RGBA | Si (alfa nativo) | MIT | DiT sin VAE en espacio de pixeles |
| Stable Diffusion (SD 1.5 / SDXL) | 860 M / 2,6 B | 512x512 / 1024x1024 | No nativa (requiere post-proceso) | CreativeML / OpenRAIL | Difusion latente con VAE |
| Modelos especializados de pixel art basados en SD | ~860 M en adelante | variable | Variable | variable | Fine-tuning de modelos latentes |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con alternativas; la comparativa se limita a caracteristicas estructurales. Los modelos de difusion latente de proposito general no generan transparencia nativa ni garantizan contornos de un pixel, lo que hace a este modelo distinto en su nicho.

## Limitaciones y advertencias

- Resolucion nativa fija de 16x16 pixeles; para visualizar hay que reescalar con interpolacion nearest-neighbor (Image.NEAREST). No genera resoluciones mayores de forma nativa.
- Prompts cortos recomendados (2-6 palabras); frases largas o complejas pueden producir composiciones inconsistentes.
- Sesgos conocidos: no documentados; al entrenarse sobre un dataset especifico de pixel art, el estilo y la distribucion de objetos estaran sesgados hacia ese corpus.
- Riesgo de alucinacion: como modelo generativo, puede producir sprites incoherentes o con estructura incorrecta para prompts fuera de distribucion.
- Limitaciones de idioma: los ejemplos y captions estan en ingles; el comportamiento con prompts en castellano no esta documentado.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia del dataset de entrenamiento (Angais/pixel-art-atlas-1.4m) por posibles restricciones adicionales.
- Requiere trust_remote_code=True por el pipeline custom (pipeline.py), lo que implica ejecutar codigo del repositorio; conviene auditar dicho codigo antes de usarlo en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/SykoSLM/pixel-dit-16x16-rgba
- Dataset de entrenamiento: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Text encoder: https://huggingface.co/openai/clip-vit-base-patch32
