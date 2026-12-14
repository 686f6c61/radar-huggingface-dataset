# ruwwww/celeba-flow-dit-f16-lab

## Resumen

CelebA-HQ f16 Flow Matching DiT Lab es una colección de artefactos de investigación publicada por el usuario ruwwww en Hugging Face. No se trata de un modelo de lenguaje, sino de un banco de pruebas de generación de imágenes faciales compuesto por dos componentes: un autoencoder variacional (VAE) convolucional de 32 canales latentes y un Diffusion Transformer (DiT) de 176,9 millones de parámetros entrenado con flow matching de transporte óptimo sobre el espacio latente de 16×16×32 que produce el VAE.

El objetivo del autor es explorar técnicas concretas de entrenamiento: normalización esférica RMS sobre el latente, enmascarado de canales de sufijo, alineación con DINOv2 mediante Pool-Align y equilibrado adaptativo de la norma de gradiente al estilo VQGAN en el VAE; y condicionamiento por clusters semánticos DINOv2 con modulación adaLN-Zero y classifier-free guidance en el DiT. El conjunto se distribuye bajo licencia MIT con pesos en formato safetensors y un tamaño de repositorio de 1,3 GB.

Es relevante como material de referencia para quien investigue alternativas a los VAEs estándar de Stable Diffusion en dominios acotados (caras de CelebA-HQ) y quiera reproducir un pipeline completo de flow matching latente con código disponible en GitHub. No obstante, se trata de un artefacto de laboratorio con cero descargas y cero likes en el momento de la consulta, sin model card de uso, sin benchmarks publicados y sin pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con flow matching de transporte óptimo sobre latente VAE; VAE convolucional ConvNeXt/ResNet |
| Parametros totales | 176,9 M (DiT); VAE no disponible en recuento, checkpoint de ~12 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); latente de 16×16×32 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/FP8 publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin condicionamiento textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (`celeba_vae_f16c32.safetensors`, `celeba_flow_dit_177m.safetensors`) |

## Arquitectura y entrenamiento

El DiT es un transformer de profundidad 12, dimensión oculta D=896 y 14 cabezas de atención, con modulación adaLN-Zero, que opera directamente sobre el latente 16×16×32 del VAE. El entrenamiento emplea flow matching de transporte óptimo (optimal-transport flow matching) con classifier-free guidance, y el condicionamiento se realiza mediante 64 clusters semánticos extraídos de DINOv2. El checkpoint publicado corresponde a la época 120, tras 105.000 pasos de entrenamiento, y las muestras incluidas se generaron con un solver ODE de Euler a 50 pasos y escala CFG de 3,0.

El VAE es un autoencoder convolucional con arquitectura ConvNeXt/ResNet que incorpora normalización esférica RMS (z dividido por su norma RMS), enmascarado de canales de sufijo (suffix channel masking), alineación con DINOv2 mediante Pool-Align y equilibrado adaptativo de la norma de gradiente al estilo VQGAN. El checkpoint publicado es de la época 35 y reporta PSNR de 30,56 dB y SSIM de 0,9099 en el conjunto de validación. El autor incluye una ablación visual comparando la reconstrucción con 32 canales frente a 16 canales. No se especifica en la información disponible el número de imágenes de entrenamiento, la composición exacta del dataset más allá de CelebA-HQ, ni si se aplicó algún tipo de refinamiento posterior.

## Capacidades

- Generación de imágenes faciales sintéticas de 16×16×32 en espacio latente, decodificables a resolución CelebA-HQ mediante el VAE incluido.
- Reconstrucción de imágenes de entrada a través del VAE (PSNR 30,56 dB, SSIM 0,9099 en validación).
- Condicionamiento por clusters semánticos DINOv2 (64 clusters) en lugar de texto, lo que permite controlar la generación por clase semántica aprendida.
- Muestreo con classifier-free guidance configurable (las muestras publicadas usan escala 3,0) y solver ODE de Euler a 50 pasos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen.
- No soporta capacidades multilingües ni condicionamiento por prompt textual.
- No dispone de modo thinking, visión de entrada (más allá del encoder DINOv2 usado en entrenamiento) ni audio.

## Casos de uso

- Investigación en VAEs de latente comprimido: el checkpoint de 32 canales y la ablación a 16 canales permiten estudiar el compromiso entre tasa de compresión y calidad de reconstrucción (PSNR/SSIM) en dominios acotados como caras.
- Reproducción de pipelines de flow matching latente: el código en GitHub (`celeba-dit-lab`) y los pesos permiten replicar el entrenamiento con transporte óptimo y comparar con difusión estándar en el mismo latente.
- Estudio de condicionamiento semántico sin texto: los 64 clusters DINOv2 ofrecen un mecanismo de control alternativo al prompt, útil para experimentos de condicionamiento por atributos visuales.
- Benchmark de normalización esférica RMS: el VAE implementa esta variante y permite medir su impacto en estabilidad de entrenamiento y calidad de reconstrucción frente a normalizaciones convencionales.
- Docencia y experimentación con DiT a escala reducida: con 176,9 M de parámetros y pesos de ~675 MB, el DiT es entrenable e inferible en hardware de gama alta de consumo, lo que facilita prácticas de laboratorio sobre transformers de difusión.
- Generación de caras sintéticas para aumento de datos en tareas de detección facial: el pipeline VAE + DiT puede producir muestras diversas condicionadas por cluster, siempre que se validen sesgos y calidad antes de usarlas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de reconstrucción del VAE (PSNR 30,56 dB, SSIM 0,9099 en validación, época 35) y parámetros de muestreo del DiT (época 120, 105.000 pasos, Euler ODE 50 pasos, CFG 3,0), sin comparaciones frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el DiT de 176,9 M parámetros en FP16 ocupa aproximadamente 350 MB de pesos; con el VAE (~12 MB) y los buffers de activación, la inferencia completa cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para reentrenamiento del DiT se recomienda RTX 3090/4090 (24 GB) o A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes.
- Opciones de despliegue: el autor publica código en GitHub (`celeba-vae-lab` y `celeba-dit-lab`) basado en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen de este tipo). Diffusers no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles; el muestreo publicado usa 50 pasos de Euler ODE, lo que en una RTX 4090 debería completarse en el orden de décimas de segundo por muestra, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/latente | Licencia | Disponibilidad |
|---|---|---|---|---|
| CelebA-HQ f16 Flow Matching DiT Lab | 176,9 M (DiT) + VAE | Latente 16×16×32 | MIT | Hugging Face, 0 descargas |
| DiT original (Peebles & Xie, 2022) | 33 M a 675 M según variante | Latente 32×32×4 (SD VAE) | MIT (código) | GitHub, pesos no siempre publicados |
| Stable Diffusion 1.5 (VAE + UNet) | ~860 M UNet + ~34 M VAE | Latente 64×64×4 | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |
| SiT (Scalable Interpolant Transformers) | 33 M a 675 M | Latente 32×32×4 | MIT (código) | GitHub |

La comparación con el DiT original y SiT es la más directa por compartir familia arquitectónica y paradigma de flow matching, si bien este artefacto usa un latente de 32 canales y condicionamiento por clusters DINOv2 en lugar de clases o texto. Frente a Stable Diffusion 1.5, el modelo es mucho más pequeño y está especializado en caras, pero carece de condicionamiento textual.

## Limitaciones y advertencias

- Artefacto de laboratorio: cero descargas y cero likes en el momento de la consulta, sin model card de uso ni pipeline declarado en Hugging Face.
- Dominio muy restringido: entrenado sobre CelebA-HQ, por lo que la generalización fuera de caras alineadas es muy limitada.
- Sin condicionamiento textual: no acepta prompts; el control se realiza mediante clusters DINOv2, lo que reduce su aplicabilidad en flujos de trabajo convencionales.
- Sesgos conocidos: CelebA-HQ presenta desequilibrios demográficos documentados en la literatura; el modelo puede reproducir y amplificar esos sesgos en las caras generadas.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir artefactos anatómicos o identidades inexistentes; no debe usarse para verificación de identidad.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías ni documentación sobre procedencia y consentimiento de los datos de entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de generación (FID, IS) frente a alternativas, solo métricas de reconstrucción del VAE.
- Sin variantes cuantizadas ni integración confirmada con Diffusers, lo que dificulta su adopción en producción sin trabajo de adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruwwww/celeba-flow-dit-f16-lab
- Código de entrenamiento del VAE: https://github.com/ruwwww/celeba-vae-lab
- Código de flow matching del DiT: https://github.com/ruwwww/celeba-dit-lab
