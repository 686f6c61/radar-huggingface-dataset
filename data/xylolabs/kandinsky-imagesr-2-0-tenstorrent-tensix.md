# Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix

## Resumen

Kandinsky-ImageSR-2.0-Tenstorrent-Tensix es una compilación cuantizada del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent mediante la librería TT-NN. El modelo original lo desarrolla KandinskyLab y está empaquetado como bundle de Diffusers para mejora a resolución nativa (×1) y escalado ×2 y ×4. Esta variante concreta ofrece pesos en formatos `bfloat8_b` y `bfloat4_b` optimizados para el diseño de tiles de los chips Blackhole y Wormhole.

El interés de esta ficha reside en que no se trata de un modelo nuevo, sino de una compilación de despliegue orientada a hardware alternativo a las GPU convencionales. Xylolabs aplica cuantización tipo OBS/GPTQ sobre el transformer original en BF16 y garantiza idempotencia completa respecto a la rejilla de tiles del acelerador, un requisito técnico para que las capas de atención y convolución funcionen sin artefactos en TT-NN. El repositorio incluye además un VAE `AutoencoderKL` de FLUX.1 empaquetado.

El modelo resuelve el problema de ejecutar superresolución de imágenes de alta calidad fuera del ecosistema CUDA, sobre silicio Tenstorrent. Es relevante para equipos que ya trabajan con Blackhole o Wormhole y necesitan un pipeline de mejora de imagen reproducible, con métricas de fidelidad publicadas por el autor y pesos listos para cargar en `TILE_LAYOUT`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para superresolucion, bundle Diffusers `KandinskyImageSRPipeline` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) sobre TT-NN |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors en `TILE_LAYOUT` para TT-NN (`bfp8/diffusion_pytorch_model.safetensors`, `bfp4/diffusion_pytorch_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión (DiT) para superresolución, empaquetado como `KandinskyImageSRPipeline` de Diffusers. El transformer en BF16 ocupa 7,39 GiB en disco e incorpora acondicionamiento de texto cero precalculado y modulación visual para 26 pasos de timestep, lo que elimina la necesidad de un codificador de texto en tiempo de inferencia. El bundle incluye un VAE `AutoencoderKL` de FLUX.1 para codificar y decodificar latentes.

Sobre esta base, Xylolabs aplica cuantización OBS/GPTQ para producir los formatos `bfloat8_b` y `bfloat4_b` nativos de Tenstorrent. La compilación garantiza idempotencia del 100 % respecto a la rejilla de tiles, condición necesaria para que las operaciones matriciales y de atención se ejecuten correctamente en TT-NN sobre Blackhole y Wormhole. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que se trata de un modelo de imagen y no de lenguaje.

## Capacidades

- Superresolución de imágenes con mejora a resolución nativa (×1) y escalado ×2 y ×4.
- Pipeline image-to-image basado en difusión con 26 pasos de timestep precalculados.
- Acondicionamiento de texto cero integrado: no requiere prompt textual en inferencia.
- Ejecución sobre aceleradores Tenstorrent Blackhole y Wormhole mediante TT-NN.
- Dos niveles de precisión: `bfloat8_b` (mayor fidelidad) y `bfloat4_b` (menor huella).
- VAE FLUX.1 `AutoencoderKL` incluido para el espacio latente.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües no aplicables.

## Casos de uso

- Restauración de imágenes históricas o de archivo: el modelo permite mejorar resolución nativa (×1) y escalar ×2 o ×4 preservando detalle fino, adecuado para digitalizaciones con ruido o baja resolución.
- Mejora de capturas en pipelines de visión por computador: antes de alimentar un detector o clasificador, se puede aplicar ×2 sobre imágenes de baja resolución para aumentar la señal disponible, ejecutando sobre Tenstorrent si el resto del stack ya está en ese hardware.
- Superresolución en producción editorial: escalado ×4 de material gráfico para impresión o web, con métricas de PSNR cercanas a 45 dB en la variante bfp8, suficiente para flujos de publicación.
- Procesamiento de imágenes médicas o satelitales: el escalado ×2 permite aumentar la resolución efectiva de capturas de sensores con limitaciones físicas, siempre que se valide la fidelidad en el dominio concreto.
- Restauración de vídeo fotograma a fotograma: al ser image-to-image, se puede aplicar por frame en pipelines de postproducción, con la ventaja de ejecutarse en aceleradores de bajo consumo frente a GPU.
- Despliegue en entornos con hardware Tenstorrent: equipos que ya operan Blackhole o Wormhole pueden incorporar superresolución sin añadir GPU NVIDIA al stack, usando los pesos bfp8 o bfp4 según el presupuesto de memoria.
- Investigación en cuantización para difusión: la tabla comparativa publicada por el autor (bfp8, bfp4, GGUF, MLX, NVFP4) sirve como referencia para estudiar el impacto de la precisión en métricas de fidelidad de imagen.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card para las variantes de este repositorio y comparativas de la familia Xylolabs:

| Build | Formato | Tamano (GB) | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|
| Tensix-bfp8 | Tenstorrent-Tensix | 4,260 | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| Tensix-bfp4 | Tenstorrent-Tensix | 2,293 | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |
| Q8_0 (referencia) | GGUF | 4,244 | 0,001071 | 0,999790 | 45,41 | 0,99787 | 0,00072 |
| Q4_K_M (referencia) | GGUF | 2,283 | 0,020458 | 0,996404 | 33,41 | 0,97082 | 0,00973 |

La variante bfp8 mantiene una fidelidad prácticamente idéntica a Q8_0 (diferencia de 0,22 dB en PSNR), mientras que bfp4 queda por debajo de Q4_K_M en PSNR (30,94 frente a 33,41 dB) y duplica el LPIPS, lo que sugiere una pérdida de detalle perceptible a esa precisión. El autor referencia comparaciones completas contra checkpoints de `kandinskylab`, `Abiray`, `realrebelai`, `vanch007` y `typealias` en `BENCHMARKS.md` y `accuracy-by-size.csv`.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo está pensado para memoria de aceleradores Tenstorrent. El transformer BF16 original ocupa 7,39 GiB; la build bfp8 ocupa 4,260 GB y la bfp4 2,293 GB en disco.
- GPU recomendadas: no aplica; el destino son aceleradores Tenstorrent Blackhole y Wormhole.
- Cabe en GPU de consumo: no es el objetivo de esta build; para GPU convencionales existen las variantes GGUF, MLX y NVFP4 del mismo autor.
- Opciones de despliegue: TT-NN con pesos en `TILE_LAYOUT` y dtypes `ttnn.bfloat8_b` o `ttnn.bfloat4_b`, cargados vía `huggingface_hub.snapshot_download`. No compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamano (GB) | PSNR (dB) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix (bfp8) | Tenstorrent-Tensix | 4,260 | 45,19 | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF (Q8_0) | GGUF | 4,244 | 45,41 | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-MLX-8bit | MLX | 4,244 | 45,35 | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-NVFP4-W4A16 | NVFP4 | 2,278 | 32,41 | MIT | Hugging Face |

Todas las alternativas son compilaciones del mismo modelo base `kandinskylab/Kandinsky-ImageSR-2.0`; la diferencia está en el backend de ejecución. La build Tenstorrent es la única orientada a hardware Blackhole/Wormhole, mientras que GGUF, MLX y NVFP4 cubren CPU, Apple Silicon y GPU NVIDIA respectivamente.

## Limitaciones y advertencias

- Modelo de imagen: no procesa lenguaje, por lo que no admite prompts, tool calling ni razonamiento textual.
- La variante bfp4 pierde fidelidad de forma notable (PSNR 30,94 dB, LPIPS 0,01575), con artefactos perceptibles frente a bfp8; no recomendada para producción de alta calidad.
- La cuantización bfp8/bfp4 está calibrada para la rejilla de tiles de Tenstorrent; no es portable a GPU convencionales sin reconversión.
- No se especifican sesgos conocidos ni tasas de alucinación en la información disponible; al ser superresolución, el riesgo principal es la invención de detalle (alucinación visual) en zonas de baja información.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base y del VAE FLUX.1 empaquetado, cuyos términos pueden diferir.
- El repositorio pesa 16 GB e incluye ambas builds (bfp8 y bfp4); descargar solo la carpeta necesaria para ahorrar espacio.
- No hay datos publicados de latencia ni throughput en la información disponible; el rendimiento dependerá del modelo concreto de acelerador Tenstorrent.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Repositorio de herramientas Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub de Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GGUF oficial del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-Co
