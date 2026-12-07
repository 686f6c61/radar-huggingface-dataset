# recoilme/ra5

## Resumen

ra5 es un modelo de generación de imágenes texto-a-imagen de pequeño tamaño (398,3 millones de parámetros) desarrollado por el usuario recoilme y publicado en Hugging Face bajo licencia MIT. Se trata de un proyecto de investigación independiente que implementa una arquitectura UDiT (U-Net con bloques Transformer) sobre el espacio latente del VAE de FLUX.2, con 32 canales y latentes de 32×32 que decodifican a imágenes de 512 px. No utiliza el pipeline estándar de diffusers: requiere código propio incluido en el repositorio.

La innovación principal es el uso de un transformer con bucles (looped transformer): el núcleo central de cada nivel de la pirámide se ejecuta tres veces con pesos compartidos, propagando el estado mediante compuertas `tanh` de bajo rango. Según las mediciones del autor, este mecanismo aporta la mayor parte de la mejora en niveles altos de ruido, donde se decide la composición de la imagen. La arquitectura dispone de atención completa en los tres niveles (sin convoluciones ni ventanas locales), con anchos de 448, 896 y 1792 y 30 bloques únicos que se ejecutan como 66 pasadas por forward.

El modelo es un checkpoint intermedio de un entrenamiento de un millón de pasos (publicado en el paso 640.000) y presenta limitaciones reconocidas por el autor: condicionamiento textual débil, duplicación de objetos en prompts cortos y comprensión deficiente de descripciones breves frente a las descripciones de 100 palabras con las que fue entrenado. Es relevante como experimento reproducible sobre transformers con bucles aplicados a difusión, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UDiT (U-Net de transformers) con looped transformer; atención completa en tres niveles piramidales |
| Parámetros totales | 398.266.470 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 248 tokens de texto (CLIP-L/14 con `<\|startoftext\|>`) |
| Tipos de cuantización | No disponible (solo pesos safetensors en bf16 según el entrenamiento) |
| Idiomas soportados | No disponible (el condicionamiento textual usa CLIP-L/14, predominantemente inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere código propio en `code/`) |

## Arquitectura y entrenamiento

La arquitectura es una pirámide de tres niveles con atención completa en todos ellos: L0 con 1024 tokens y ancho 448 (7 cabezas), L1 con 896 y ancho 896 (5 cabezas) y L2 con 1792 y ancho 1792 (3 cabezas). Hay 30 bloques únicos que se ejecutan como 66 pasadas por forward, con 143,7 GFLOP por entrada de 256 px. Los saltos encoder-decoder están desactivados. El condicionamiento temporal se aplica mediante `t` → sin/cos (64) → MLP (256) → FiLM (`Linear 256→4c`) en cada bloque. El texto proviene de un CLIP-L/14 congelado (`hidden_states[-2]` más `final_layer_norm`, 768 dimensiones, 248 tokens) proyectado con un `Linear(768→2c)` propio, sin adaptador ni pooling.

El mecanismo de bucle ejecuta el núcleo central de cada pila tres veces con pesos compartidos; cada pasada parte del estado previo al bucle y la salida anterior se inyecta como mensaje mediante compuertas `tanh` de bajo rango (receta de `thinkingmachines/Inkling-2-Mini`, con `loop_gate_rank=64`). La mezcla final es `x = first + loop_out·(last − first)`. El entrenamiento usó 2.390.823 latentes (2.020.135 de FLUX-Reason-6M y 370.688 de Midjourney v6), pérdida MSE sobre `x0` sin ponderación `1/(1−t)²`, `t` logit-normal con recorte a 0,95, truncación de pies de foto (`p=0,6`, 5-30 palabras) y drop-text del 10 %. Se entrenó con batch 48, autocast bf16, `torch.compile` y tasa de aprendizaje 1e-4 con decaimiento coseno hasta 0,1·lr.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución de 512 px a partir de latentes de 32×32×32.
- Condicionamiento textual mediante CLIP-L/14 congelado, sin adaptadores específicos.
- Transformer con bucles que mejora la composición en niveles altos de ruido (medido como reducción de MSE del 72,5 % a `t=0,85` frente a una sola pasada).
- Atención completa en todos los niveles, lo que permite modelar dependencias globales en cada escala.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de difusión para imágenes.
- No dispone de modo thinking, visión, audio ni capacidades multimodales más allá del texto de entrada.
- Capacidades multilingües no documentadas; el codificador CLIP-L/14 está orientado a inglés.

## Casos de uso

- Investigación sobre transformers con bucles en difusión: el modelo permite reproducir y medir el efecto del bucle comparando `loop_passes` 3 frente a 1 con los mismos pesos, tal como documenta el autor.
- Experimentación con el espacio latente de FLUX.2: sirve para estudiar la decodificación de latentes de 32 canales con el VAE de FLUX.2 y validar adaptadores propios (`vae_adapter.py`).
- Generación de imágenes de baja resolución para prototipado rápido: con 398 M de parámetros y 143,7 GFLOP por forward, es viable en GPUs de consumo para pruebas de concepto.
- Estudio de condicionamiento textual débil: útil para analizar por qué el `gain` de la sustitución de pies de foto se mantiene en el 0,8-2 % y diseñar mejoras en la proyección de texto.
- Benchmark de recetas de bucle: la comparación con `thinkingmachines/Inkling-2-Mini` permite evaluar variantes de compuertas `tanh` de bajo rango en modelos de difusión pequeños.
- Docencia y divulgación: su tamaño reducido y su código autocontenido en `code/` lo hacen adecuado para explicar arquitecturas UDiT y difusión latente en cursos o talleres.
- Reproducción de experimentos de datos: los latentes de FLUX-Reason-6M y Midjourney v6 están documentados, lo que facilita replicar el pipeline de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor reporta métricas de entrenamiento propias:

| Métrica | Valor |
|---|---|
| MSE global (paso 640k) | 0,2153 |
| MSE en bucket `t<0,3` | 0,4637 |
| MSE en bucket `t>0,7` | 0,0443 |
| Ganancia del bucle a `t=0,2` (3 vs 1 pasada) | +14,1 % |
| Ganancia del bucle a `t=0,5` (3 vs 1 pasada) | +29,4 % |
| Ganancia del bucle a `t=0,85` (3 vs 1 pasada) | +72,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,2 GB en bf16 solo para los pesos (398 M de parámetros), más el VAE de FLUX.2 y CLIP-L/14, que elevan el total a varios GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100 o H100 no son necesarias por el tamaño del modelo, pero aceleran el entrenamiento y las pruebas por lotes.
- Cabe en GPUs de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que se carguen también el VAE y el codificador de texto.
- Opciones de despliegue: no hay soporte estándar de diffusers, vLLM, llama.cpp, Ollama ni TGI; requiere el código propio del repositorio (`model.py`, `transformer.py`, `vae_adapter.py`, `text.py`, `sample.py`) con PyTorch.
- Latencia y throughput: no disponibles; el autor no publica mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| ra5 | 398 M | 248 tokens de texto; 512 px | MIT | Hugging Face, código propio |
| FLUX.2 (referencia del espacio latente) | No disponible en la información | No disponible | No disponible | No disponible |
| Stable Diffusion 1.5 | ~860 M | 77 tokens de texto; 512 px | CreativeML OpenRAIL-M | diffusers, ecosistema amplio |
| Stable Diffusion 3.5 Medium | ~2,5 B | 77 tokens de texto; hasta 1024 px | Stability AI Community | diffusers |

La comparación con FLUX.2 no puede completarse porque la información proporcionada no incluye sus especificaciones. Frente a SD 1.5 y SD 3.5 Medium, ra5 es mucho más pequeño y usa un pipeline no estándar, pero carece de benchmarks de calidad de imagen publicados.

## Limitaciones y advertencias

- Condicionamiento textual débil: el `gain` por sustitución de pie de foto se mantuvo en el 0,8-2 % durante 330.000 pasos, sin crecimiento.
- Peor rendimiento con prompts cortos: el 99,95 % de los pies de foto de FLUX-Reason tienen 100 palabras, por lo que las descripciones breves se comprenden peor.
- Duplicación de objetos en prompts cortos, atribuida por el autor a los datos (46 % de los pies de foto contienen «two/pair/several») y al condicionamiento textual débil.
- Checkpoint intermedio: entrenado hasta el paso 640.000 de 1.000.000, por lo que no está finalizado.
- Sin pipeline estándar de diffusers: requiere código propio y el VAE de FLUX.2, lo que complica la integración en producción.
- Licencia MIT para el modelo, pero las condiciones de los datasets de origen (FLUX-Reason-6M y Midjourney v6) quedan bajo sus autores y pueden afectar al uso comercial.
- Riesgo de alucinación visual y de composiciones incorrectas en escenas complejas, derivado del condicionamiento textual limitado.
- Idiomas no documentados; el codificador CLIP-L/14 favorece el inglés.
- No apto para tareas de texto, código, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/recoilme/ra5
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Receta de bucle de referencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- VAE de FLUX.2: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
