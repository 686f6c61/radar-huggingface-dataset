# pocis/MiniMax-H3-Video-PixelHead

## Resumen

MiniMax-H3-Video-PixelHead es un decodificador de píxeles experimental ("pixel head") publicado por el usuario pocis para el modelo de generación de vídeo MiniMax-H3 de Comfy-Org. Su función no es generar vídeo por sí mismo, sino sustituir al VAE ViT3D estándar de MiniMax-H3 (2,68 GB) por un cabezal ligero de 45,7 MiB en BF16 (23,96 M de parámetros en FP32) que lee directamente las características internas del DiT y produce fotogramas RGB(A) sin pasar por el espacio latente.

El interés actual del proyecto es la reducción de coste: según los datos del autor, el decodificador es 8,5 veces más rápido (29,59 ms frente a 251,3 ms en una NVIDIA L4) y ocupa aproximadamente 58 veces menos memoria que el VAE original, lo que abre la puerta a inferencia de vídeo en GPU de gama baja. Sin embargo, el propio autor lo marca explícitamente como vista previa experimental no apta para producción: la versión v0.2.0 suaviza en exceso texturas naturales finas y bordes de oclusión rápida.

El repositorio es pequeño (0,1 GB), se distribuye bajo licencia MIT e incluye pesos en safetensors y flujos de trabajo de ComfyUI en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de decodificación de píxeles basado en ConvNeXt sin skip connections con lectura PixelShuffle 1x/2x, acoplado a las características del DiT de MiniMax-H3 (decodificación directa a píxel, sin VAE) |
| Parametros totales | 23,96 M (checkpoint FP32 completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es un decodificador de vídeo, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se ofrecen BF16 (tronco BF16 + proyección de salida FP32) y FP32 completo |
| Idiomas soportados | en, zh (etiquetas de la model card; el modelo no procesa texto directamente) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 y FP32), más flujos de trabajo JSON para ComfyUI |

## Arquitectura y entrenamiento

El componente es un pixel head que se engancha a las activaciones del DiT de MiniMax-H3 mediante un "feature tap" pre-lineal exacto respecto a CFG, seguido de fusión de parches latentes. El tronco es un ConvNeXt sin conexiones skip con etapas de lectura PixelShuffle 1x y 2x, y una salida RGBA. El entrenamiento emplea destilación de un solo paso con teacher forcing sobre un ReplayBuffer contra VAE(x̂0), refinamiento adversarial con wavelet de Haar 2D y rama LL separada (detached). La formulación de lectura directa a píxel procede de FastFrames (arXiv:2611.23226, Apple y Cornell, 2026), y buena parte del pipeline de entrenamiento y del nodo de ComfyUI deriva del trabajo de Seunghyun Ji (sorryhyun) en anima_pixel_decoder y ComfyUI-Anima-PixelDecoder.

El autor documenta tres causas de la blandura actual de la salida: cada token del DiT de MiniMax-H3 cubre 4 × 32 × 32 = 4.096 píxeles (16 veces más que un token de imagen 2D de 16 × 16), frente a un decodificador ViT3D de 36 capas y dimensión 2048 con atención global; la pérdida de entrenamiento es MSE de píxel con sigma_last = 0,6316, sin pérdidas perceptuales LPIPS ni de frecuencia; y la rejilla latente x0_hat_vid se pliega en la capa de entrada de 32 px en lugar de inyectarse directamente en la etapa de 16 px. El alineamiento de fotogramas no uniforme (1, 4, 4, 4, 4) con 17k + 5 se decodifica correctamente.

## Capacidades

- Decodificación directa de características del DiT de MiniMax-H3 a fotogramas RGB/RGBA sin VAE intermedio.
- Compatibilidad con el pipeline text-to-video de MiniMax-H3 dentro de ComfyUI mediante un nodo específico.
- Alineamiento de secuencias de fotogramas no uniformes (1, 4, 4, 4, 4) y de 17k + 5 fotogramas.
- Reproducción correcta de color global, dirección de movimiento y gráficos 2D planos con texto en movimiento.
- Salida RGBA (canal alfa disponible).
- Funciona como vista previa de bajo consumo de VRAM para prototipado rápido.
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales propias: es exclusivamente un decodificador de vídeo.

## Casos de uso

- Prototipado rápido de prompts de vídeo en ComfyUI: permite iterar sobre prompts y semillas con una decodificación 8,5 veces más rápida antes de lanzar el render final con el VAE ViT3D completo.
- Inferencia en GPU de gama baja o con VRAM limitada: al sustituir un VAE de 2,68 GB por 45,7 MiB, el pipeline completo puede caber en tarjetas consumer donde el VAE original no entra.
- Previsualización en notebooks y entornos de investigación: el peso de 45,7 MiB se carga y descarga en segundos, lo que facilita experimentos reproducibles en Colab o entornos efímeros.
- Evaluación de calidad de movimiento y color en pipelines de generación de vídeo: los subconjuntos de gráficos planos y texto en movimiento alcanzan 36,73 dB de PSNR, suficiente para validar composición y trayectoria de cámara.
- Herramientas de edición o composición con canal alfa: la salida RGBA permite integrar fotogramas generados sobre fondos arbitrarios en postproducción.
- Docencia y demostraciones de decodificación directa a píxel: el repositorio incluye flujos de trabajo en inglés y chino y código de entrenamiento de referencia para explicar la técnica FastFrames sin necesidad de un VAE completo.
- Base para investigación en pérdidas perceptuales: el autor documenta las causas del suavizado, lo que convierte este checkpoint en un punto de partida para experimentar con pérdidas LPIPS o de frecuencia.

## Benchmarks y rendimiento

Evaluación del autor a 384×256×22 fotogramas en NVIDIA L4:

| Subconjunto | Clips | PSNR (↑ dB) | LPIPS-VGG (↓) | Notas |
|---|---:|---:|---:|---|
| kinetic_cel_typo | 7 | 36,73 | 0,0547 | Formas 2D planas y texto en movimiento. |
| camera_pan_zoom | 4 | 30,13 | 0,2923 | El movimiento coincide; pinceladas finas y detalles faciales suavizados. |
| static_lockoff | 3 | 29,17 | 0,3059 | Temporalmente estable; grano fino suavizado. |
| parallax_occlusion | 6 | 25,91 | 0,3677 | Desenfoque en bordes de oclusión rápida. |
| Media global | 20 | 31,03 | 0,2338 | 29,59 ms frente a 251,3 ms (8,5×); 45,7 MiB frente a 2.680,8 MiB. |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un decodificador de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 45,7 MiB en BF16 y 91,4 MiB en FP32; el consumo dominante proviene del DiT de MiniMax-H3 y de las activaciones de vídeo, no del pixel head.
- GPU recomendadas: el autor reporta mediciones en NVIDIA L4; por tamaño de pesos, cualquier GPU con suficiente VRAM para el DiT base es candidata.
- Cabe en GPU consumer: sí, el decodificador en sí es trivial en memoria; la viabilidad depende del modelo MiniMax-H3 completo.
- Opciones de despliegue: ComfyUI mediante el nodo ComfyUI-MiniMaxH3-PixelHead (disponible también en Comfy Registry); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,59 ms por decodificación frente a 251,3 ms del VAE ViT3D en L4 a 384×256×22f, es decir, 8,5 veces más rápido.

## Comparativa con modelos similares

| Modelo | Estado | Peso | Latencia | Calidad | Licencia |
|---|---|---|---|---|---|
| MiniMax-H3-Video-PixelHead (este) | Vista previa | 45,7 MiB BF16 | 29,59 ms (8,5×) | 31,03 dB PSNR, LPIPS 0,2338 | MIT |
| Qwen-Image-2.1-PixelHead v0.3 Wavelet | Listo | 79,3 MiB | 37,5 ms | 33,81 dB, LPIPS 0,0736 | MIT |
| Qwen-Image-2.1-PixelHead v0.1 | Listo | 48,8 MiB | 7,8 ms | no disponible en la información | MIT |
| Krea-2-PixelHead | Listo | 52,6 MiB BF16 | 59,55 ms (24,7×) | 33,33 dB | MIT |
| VAE ViT3D estándar de MiniMax-H3 | Producción | 2.680,8 MiB | 251,3 ms | Referencia | según MiniMax-H3 |

Los tres pixel heads comparados pertenecen al mismo autor y comparten enfoque; los de imagen (Qwen-Image 2.1 y Krea-2) presentan mejor LPIPS que la versión de vídeo, coherente con la mayor densidad de píxeles por token en vídeo.

## Limitaciones y advertencias

- El autor desaconseja explícitamente su uso en producción: es una vista previa experimental v0.2.0.
- Suavizado notable en texturas naturales finas (detalles faciales, pinceladas de óleo, grano de superficie) y en oclusiones rápidas de primer plano (25,91 dB, LPIPS 0,29–0,37).
- Cada token del DiT cubre 4.096 píxeles, 16 veces más que un token de imagen 2D, lo que limita la recuperación de detalle.
- Entrenamiento con pérdida MSE de píxel en sigma_last = 0,6316 y sin pérdidas perceptuales ni de frecuencia, lo que favorece el suavizado.
- La rejilla latente se inyecta en la capa de 32 px en lugar de la de 16 px, lo que degrada el detalle.
- Riesgo de alucinación de texturas: el modelo puede reconstruir detalles plausibles pero incorrectos en zonas de alta incertidumbre.
- Etiquetas de idioma limitadas a en y zh en la model card; no hay evaluación multilingüe.
- Licencia MIT permisiva, incluido uso comercial, pero la advertencia del autor sobre calidad sigue aplicando.
- Dependencia del ecosistema ComfyUI y del modelo base Comfy-Org/MiniMax-H3; no se documentan otros backends.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/pocis/MiniMax-H3-Video-PixelHead
- Nodo ComfyUI: https://github.com/Wither033/ComfyUI-MiniMaxH3-PixelHead
- Comfy Registry: https://registry.comfy.org/publishers/wither033/nodes/comfyui-minimaxh3-pixelhead
- Paper FastFrames: https://arxiv.org/abs/2611.23226
- Repositorio de entrenamiento: https://github.com/Wither033/FastFrames-PixelHead-Trainer
- Colección HF: https://huggingface.co/collections/pocis/fastframes-zero-vae-direct-pixelheads-comfyui-6b031df8e9212f8bae294154
- Trabajo original de Seunghyun Ji: https://huggingface.co/sorryhyun/anima-pixel-decoder y https://github.com/sorryhyun/ComfyUI-Anima-PixelDecoder
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
