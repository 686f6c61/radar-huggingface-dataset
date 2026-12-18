# SUSSYEATING/SD-2.0-768-ConvRot

## Resumen

SD-2.0-768-ConvRot es un conjunto de checkpoints cuantizados de Stable Diffusion 2.0 768 (`768-v-ema`, con predicción v) publicados por el usuario SUSSYEATING. Se trata de una cuantización post-entrenamiento en tres niveles (INT8, INT6 y INT4) del modelo base `sd2-community/stable-diffusion-2`, empaquetada en ficheros `.safetensors` individuales listos para cargar en ComfyUI mediante el nodo nativo `Load Checkpoint` (a partir de ComfyUI v0.45.0). La cuantización se aplica con el método ConvRot a las capas Conv2d, mientras que el codificador de texto OpenCLIP ViT-H/14 y el VAE se mantienen en FP16.

El objetivo es reducir el peso en disco y la huella de memoria de un modelo de difusión de 768 px sin requerir nodos adicionales ni flujos de trabajo especiales. Los tres ficheros ocupan entre 2,18 GB y 2,31 GB, frente a los 2,61 GB de la versión FP16 y los 5,21 GB de la FP32, lo que facilita su uso en GPU de consumo con 8-12 GB de VRAM. El modelo resuelve generación de imagen texto-a-imagen (T2I) y también imagen-a-imagen (I2I), según las pruebas publicadas por el autor.

La relevancia actual radica en que permite ejecutar un modelo de difusión de resolución nativa 768×768 en hardware modesto manteniendo una fidelidad alta en el nivel INT8 (SSIM medio 0,9288, LPIPS 0,0398) y aceptable en INT6, con una degradación notable en INT4. Es un ejemplo de cuantización especializada para pesos de difusión con kernels nativos, no de un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (Stable Diffusion 2.0 768, predicción v), UNet + OpenCLIP ViT-H/14 + VAE |
| Parametros totales | No disponible (el modelo base SD 2.0 768 ronda los 865 M en UNet; el dato exacto no se detalla en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje; ventana de prompt limitada por el codificador CLIP, no se indica longitud) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), todos con ConvRot en Conv2d; CLIP y VAE en FP16 |
| Idiomas soportados | No disponibles (prompts en inglés por el codificador CLIP; no se documenta cobertura multilingüe) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | Safetensors de archivo único (`diffusion-single-file`), 2,18-2,31 GB por nivel |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint `768-v-ema` de Stable Diffusion 2.0, publicado en `sd2-community/stable-diffusion-2`. La arquitectura es la clásica de difusión latente: un UNet con atención, un codificador de texto OpenCLIP ViT-H/14 y un VAE, con predicción v (v-prediction) en lugar de predicción de ruido ε. El autor aplica ConvRot a las capas convolucionales del UNet, dejando CLIP y VAE en FP16 para preservar la calidad del condicionamiento textual y la reconstrucción del latente.

No se ha entrenado ningún modelo nuevo: los pesos provienen de los FP32 originales de SD 2.0 768 y se cuantizan a tres anchos de bit distintos. Cada tier es estrictamente de un solo ancho de bit, sin capas de respaldo en INT8 mezcladas, según indica la model card. La inferencia usa los kernels nativos `comfy-kitchen` de ComfyUI, con detección automática de v-prediction. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, porque no aplican a un proceso de cuantización.

## Capacidades

- Generación de imagen texto-a-imagen (T2I) a resolución nativa 768×768 y relaciones de aspecto compatibles (960×640, 640×960).
- Imagen-a-imagen (I2I) con imágenes de entrada, según las pruebas del autor (2 casos I2I en la evaluación).
- Predicción v, detectada automáticamente por ComfyUI al cargar el checkpoint.
- Ejecución nativa en ComfyUI con el nodo `Load Checkpoint` estándar, sin nodos extra.
- Tres perfiles de cuantización intercambiables según el compromiso calidad/memoria: INT8 (mayor fidelidad), INT6 (equilibrio) e INT4 (menor huella).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje, por ser un modelo de difusión.
- Capacidades multilingües no documentadas; el condicionamiento depende del codificador CLIP en inglés.

## Casos de uso

- Generación de ilustraciones y arte conceptual en estaciones de trabajo con GPU de consumo: el tier INT8 (2,31 GB) se carga directamente en ComfyUI y permite generar a 768×768 en menos de 3 segundos por imagen en una RTX 5070 de 12 GB, según las mediciones del autor.
- Prototipado rápido de pipelines de difusión en entornos con VRAM limitada: el tier INT4 (2,18 GB) reduce la huella para GPUs de 8 GB, aceptando la pérdida de fidelidad (LPIPS 0,2214) en fases exploratorias.
- Edición imagen-a-imagen en flujos de ComfyUI: el modelo admite I2I con resolución nativa 768 px, útil para retoques y variaciones sobre una imagen de entrada sin cambiar de pipeline.
- Evaluación comparativa de métodos de cuantización: los tres tiers y sus métricas publicadas (coseno, SSIM, PSNR, LPIPS) permiten reproducir y comparar el impacto de ConvRot frente a FP16/BF16 en un caso controlado.
- Despliegue en entornos de demostración o notebooks con presupuesto de disco ajustado: al ser ficheros únicos de ~2,2 GB, se distribuyen y cargan con menos fricción que checkpoints FP32 de 5,21 GB.
- Generación de fondos y assets para aplicaciones creativas en local: la resolución 768×768 y las relaciones 960×640/640×960 cubren banners, retratos y formatos verticales sin reescalado posterior.
- Investigación sobre cuantización de capas convolucionales en modelos de difusión: el repositorio incluye informes JSON de métricas por tier, útil como referencia reproducible en estudios de compresión.

## Benchmarks y rendimiento

Evaluación publicada por el autor en una RTX 5070 de 12 GB sobre 10 casos nativos a 768 px (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotográficos), comparando contra FP16 sin cuantizar:

| Tier | Coseno medio / mín. | SSIM medio / mín. | PSNR medio / mín. | LPIPS medio | Tiempo cálido/imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 3,11 s |
| BF16 (referencia) | 0,99740 / 0,99048 | 0,94853 / 0,81448 | 32,27 / 20,16 dB | 0,0314 | 3,09 s |
| INT8 ConvRot | 0,99715 / 0,99441 | 0,92883 / 0,86643 | 29,60 / 18,86 dB | 0,0398 | 2,94 s |
| INT6 ConvRot | 0,98818 / 0,97360 | 0,85442 / 0,70953 | 25,07 / 17,81 dB | 0,0912 | 4,60 s |
| INT4 ConvRot | 0,96400 / 0,91462 | 0,69940 / 0,53449 | 19,72 / 12,96 dB | 0,2214 | 4,52 s |

El tier INT8 es el único que iguala o mejora ligeramente el tiempo de la referencia FP16 (2,94 s frente a 3,11 s) manteniendo una fidelidad alta. INT6 e INT4 son más lentos que FP16 en esta medición (4,60 s y 4,52 s), probablemente por la sobrecarga de los kernels de descompresión. No se han publicado resultados de benchmarks estándar (FID, CLIP score) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explícita; los ficheros pesan 2,18-2,31 GB, por lo que con el overhead de activaciones y el VAE/CLIP en FP16 el consumo realista se sitúa en el rango de 6-10 GB para 768×768, aunque este dato no está confirmado en la ficha.
- GPU recomendadas: el autor mide en una RTX 5070 de 12 GB; no se documentan pruebas en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, según la evaluación en RTX 5070 de 12 GB; no se confirma compatibilidad con GPUs de 8 GB.
- Requisito de ejecución: ComfyUI >= v0.45.0 con GPU CUDA y kernels `comfy-kitchen`; no se menciona soporte para CPU ni para otras librerías (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusión).
- Latencia y throughput: 2,94 s/imagen (INT8), 4,60 s/imagen (INT6) y 4,52 s/imagen (INT4) en RTX 5070 a 768×768, 30 pasos, sampler `euler`/`normal`, en tiempo cálido.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución nativa | Peso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-2.0-768-ConvRot (este) | Cuantizado INT8/INT6/INT4 | 768×768 | 2,18-2,31 GB | OpenRAIL++ | Hugging Face, ComfyUI nativo |
| sd2-community/stable-diffusion-2 (FP16) | Original sin cuantizar | 768×768 | 2,61 GB | OpenRAIL++ | Hugging Face |
| Stable Diffusion 2.0 768 (FP32 original) | Original sin cuantizar | 768×768 | 5,21 GB | OpenRAIL++ | Hugging Face |
| SUSSYEATING/SD-2.0-Base-ConvRot | Cuantizado, variante base ε-prediction | 512×512 | No disponible | OpenRAIL++ | Hugging Face |
| SUSSYEATING/SD-2.1-768-ConvRot | Cuantizado, SD 2.1 | 768×768 | No disponible | OpenRAIL++ | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación se limita a tamaño, resolución y licencia.

## Limitaciones y advertencias

- El tier INT4 presenta una degradación considerable: SSIM medio de 0,6994 y LPIPS de 0,2214 frente a la referencia FP16, lo que puede producir artefactos visibles; no es recomendable para producción con requisitos de calidad.
- El tier INT6 también pierde fidelidad de forma apreciable (SSIM 0,8544, LPIPS 0,0912) y es más lento que FP16 en la medición del autor.
- Requiere ComfyUI >= v0.45.0, GPU CUDA y los kernels `comfy-kitchen`; no funciona en otros entornos de inferencia sin adaptación.
- La licencia CreativeML Open RAIL++-M impone restricciones de uso basadas en el uso (Use-Based Restrictions) y obliga a propagar la licencia y el NOTICE en redistribuciones; el uso comercial está permitido pero sujeto a esas restricciones.
- El condicionamiento textual depende de OpenCLIP ViT-H/14 en inglés; no se documenta soporte multilingüe.
- Al ser una cuantización post-entrenamiento, hereda los sesgos y limitaciones del modelo base SD 2.0 768, incluida la tendencia a alucinaciones visuales y sesgos de representación propios del dataset de entrenamiento original.
- Los datos de rendimiento provienen de una única GPU (RTX 5070) y de 10 casos de prueba; no hay validación en otras arquitecturas ni con benchmarks estándar como FID.
- No se especifica el consumo de VRAM real ni la compatibilidad con GPUs de 8 GB, por lo que el despliegue en hardware más ajustado requiere prueba previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2
- Checkpoint relacionado SD 2.0 Base ConvRot: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
- Checkpoint relacionado SD 2.1 Base ConvRot: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot
- Checkpoint relacionado SD 2.1 768 ConvRot: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot/blob/main/LICENSE.md
- Aviso de atribución: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot/blob/main/NOTICE
