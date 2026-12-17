# rleo/SoulX-FlashHead-Lite-GGUF

## Resumen

SoulX-FlashHead Lite es un modelo de generación de vídeo de cabezas parlantes (talking-head) a partir de una única fotografía de retrato y una grabación de audio, desarrollado por Soul AI Lab (arXiv:2602.07449). La versión aquí presentada es una conversión a GGUF creada por el usuario rleo para el runtime en Rust `flashhead-rs`, que empaqueta en un único archivo las tres redes necesarias: un transformer de 1,3 mil millones de parámetros con cross-attention de audio, el VAE de LTX-Video 0.9 y el codificador de audio wav2vec2-base-960h.

El modelo produce vídeo de 512×512 a 25 fps con sincronización labial, de duración arbitraria y con capacidad de streaming, generando en bloques de 24 fotogramas nuevos (0,96 s) con 4 pasos de denoising por bloque. Su relevancia radica en que ofrece una alternativa ligera y ejecutable en hardware de consumo (RTX 4090 a 0,86× tiempo real) frente a modelos de mayor tamaño, a costa de renunciar a movimiento corporal y a resolución superior.

La licencia es mixta y restrictiva: el VAE de LTX-Video 0.9 está bajo RAIL-M (solo investigación, sin comercialización), mientras que el transformer y wav2vec2 son Apache-2.0. El archivo GGUF en su conjunto hereda la restricción RAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (layout Wan 2.1 1.3B, 30 bloques, ancho 1536, cross-attention de audio) + VAE LTX-Video 0.9 + codificador de audio wav2vec2-base-960h |
| Parametros totales | 2.031.775.153 (transformer 1.518 M, VAE 419 M, wav2vec2 94 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | F32, F16, Q8_0 (archivos GGUF separados) |
| Idiomas soportados | No disponible (modelo de audio/video, no de texto) |
| Licencia | LTX-Video 0.9 RAIL-M + Apache-2.0 (archivo completo bajo RAIL-M) |
| Formato de pesos | GGUF (arquitectura `flashhead`, prefijos `dit.`, `vae.`, `w2v.`) |

## Arquitectura y entrenamiento

El modelo combina tres componentes en un único archivo GGUF. El transformer principal sigue el layout de Wan 2.1 1.3B con 30 bloques y ancho 1536, e incorpora cross-attention para condicionar la generación con las características de audio extraídas por wav2vec2-base-960h (que utiliza sus 12 capas). El VAE de LTX-Video 0.9 comprime el espacio temporal 8× y el espacial 32×, con 128 canales latentes. La generación se realiza en bloques de 24 fotogramas nuevos (0,96 s), cada uno continuando los últimos 9 fotogramas del bloque anterior, con 4 pasos de denoising por bloque mediante flow matching destilado y sin guidance; el color se ajusta a la fotografía de entrada.

El proceso de conversión a GGUF reorganiza los tensores con sus nombres originales, pliega los kernels de convolución 3D sobre el tiempo a 4 dimensiones, y mantiene las capas lineales en el tipo del archivo mientras que normas, sesgos y modulación se guardan en F32 (en el archivo Q8_0, las convoluciones y wav2vec2 van en F16). No se dispone de información sobre el número de tokens o la composición del dataset de entrenamiento original, ni sobre si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo de cabezas parlantes a partir de una única fotografía de retrato y un audio de voz.
- Sincronización labial (lip-sync) guiada por audio, con cross-attention sobre las características de wav2vec2.
- Generación de duración arbitraria mediante bloques de 24 fotogramas con solapamiento de 9 fotogramas.
- Streaming de vídeo: la salida en streaming comienza tras aproximadamente 80 ms.
- Resolución fija de 512×512 a 25 fps, con recorte centrado de la fotografía de entrada.
- Ajuste de color al retrato original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto (es un modelo de audio/video, no de lenguaje).

## Casos de uso

- Creación de avatares para vídeo corporativo: a partir de una foto del presentador y una locución grabada, se genera un vídeo sincronizado de 512×512 para comunicación interna o formación, siempre que el uso encaje en la licencia de investigación.
- Prototipado de asistentes virtuales con cara: el modelo puede servir para experimentar con interfaces de avatar en tiempo casi real (0,86× tiempo real en RTX 4090) antes de invertir en modelos de mayor calidad.
- Investigación en sincronización labial: el modelo permite reproducir experimentos de la publicación original y comparar variantes de cuantización (F32, F16, Q8_0) con métricas de PSNR frente a la implementación de referencia.
- Generación de vídeo educativo o divulgativo con presupuesto de hardware limitado: con ~6,5–7 GB de VRAM en pico (Q8_0) puede ejecutarse en una GPU de consumo, lo que facilita la producción de clips de una duración de minutos sin infraestructura de servidor.
- Integración en pipelines de streaming mediante la API HTTP de `flashhead-rs` (`flashhead serve`), que expone un endpoint `/v1/videos/avatar` con modo `stream=true` para servir vídeo en directo a un reproductor.
- Evaluación de cuantizaciones GGUF para modelos de difusión: el archivo Q8_0 (2,6 GB) mantiene 47–49 dB PSNR frente a F32 y la misma velocidad que F16, lo que lo convierte en un caso de estudio práctico para medir el impacto de la cuantización en vídeo generativo.
- Pruebas de paridad numérica: el archivo F32 (8,1 GB) sirve para tests de paridad en CPU frente al código PyTorch original (104 dB PSNR en CPU F32, 122 dB en CUDA F32).

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad (RTX 4090, flashhead-rs 0.1.0) | 0,86× tiempo real (66 s de vídeo en 77 s) | F16, CUDA |
| Latencia de inicio en streaming | ~80 ms | RTX 4090 |
| Velocidad en CPU | ~90 s por segundo de vídeo | F32 |
| VRAM en reposo | ~2,9 GB | Q8_0, RTX 4090 |
| VRAM en pico | ~6,5–7 GB | Q8_0, RTX 4090 |
| Consumo energetico | ~320 W generando, ≈0,11 Wh por segundo de vídeo | RTX 4090 |
| PSNR vs PyTorch (CPU F32) | 104 dB | mismo ruido |
| PSNR vs PyTorch (CUDA F32) | 122 dB | mismo ruido |
| PSNR vs PyTorch (CUDA BF16, por defecto) | 31–35 dB | mismo ruido |
| PSNR vs PyTorch (archivo Q8_0) | 47–49 dB | mismo ruido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: ~2,9 GB en reposo y ~6,5–7 GB en pico con el archivo Q8_0 en RTX 4090; el archivo F16 (4,1 GB) es el recomendado para GPU; el F32 (8,1 GB) está pensado para CPU y tests de paridad.
- GPU recomendadas: RTX 4090 (datos medidos); cualquier GPU con al menos ~8 GB de VRAM debería poder ejecutar el archivo Q8_0, aunque no se han publicado medidas en otras tarjetas.
- Cabe en GPU de consumo: sí, al menos en RTX 4090 con Q8_0 (~7 GB en pico); no se dispone de datos para tarjetas de gama inferior.
- Opciones de despliegue: `flashhead-rs` (binarios Linux x86_64, CPU o CUDA 12, con `ffmpeg` en el PATH), en modo CLI (`flashhead generate`) o servidor HTTP (`flashhead serve`, puerto 8130, endpoint `/v1/videos/avatar` con soporte de streaming). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,86× tiempo real en RTX 4090 (66 s de vídeo en 77 s), inicio de streaming tras ~80 ms, ~90 s por segundo de vídeo en CPU F32.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| SoulX-FlashHead Lite (esta ficha) | 2.031 M totales (transformer 1.518 M) | 512×512, 25 fps, duracion arbitraria | RAIL-M + Apache-2.0 (archivo bajo RAIL-M) | GGUF en Hugging Face, runtime `flashhead-rs` |
| SoulX-FlashHead Pro (upstream) | No disponible | Mas nitido, requiere Wan VAE | No disponible en esta informacion | No incluido en estos archivos |
| LTX-Video 0.9 (VAE componente) | 419 M (solo VAE) | No aplica (es un VAE) | RAIL-M | Usado como componente |

No se dispone de datos de otros modelos comparables de talking-head en la información proporcionada; la comparativa se limita a la variante Pro del mismo proyecto y al componente VAE.

## Limitaciones y advertencias

- Resolución fija de 512×512; la fotografía de entrada se recorta por el centro.
- La cabeza permanece aproximadamente en su sitio: no hay movimiento de cuerpo ni de manos.
- Funciona mejor con caras frontales que llenan el encuadre.
- El modelo Lite prioriza velocidad sobre calidad; la variante Pro del proyecto original es más nítida pero requiere el Wan VAE y no está incluida en estos archivos.
- Licencia restrictiva: el archivo GGUF completo está bajo LTX-Video 0.9 RAIL-M, que limita el uso a fines académicos o de investigación y prohíbe la comercialización.
- Usos prohibidos explícitos: deepfakes de personas sin su consentimiento y publicación de contenido generado sin indicar que es generado por máquina.
- Riesgo de alucinación visual y de artefactos de sincronización labial no cuantificado en la información disponible.
- El rendimiento medido (0,86× tiempo real, PSNR) corresponde a RTX 4090 con `flashhead-rs` 0.1.0; no hay datos de otras GPU ni de otros runtimes.
- La cuantización Q8_0 reduce la fidelidad frente a F32 (47–49 dB PSNR) y el modo CUDA BF16 por defecto ya introduce una degradación notable (31–35 dB PSNR) respecto a F32.

## Enlaces

- Hugging Face: https://huggingface.co/rleo/SoulX-FlashHead-Lite-GGUF
- Repositorio del runtime: https://github.com/rzafiamy/flashhead-rs
- Pipeline detallado: https://github.com/rzafiamy/flashhead-rs#pipeline
- Releases del runtime: https://github.com/rzafiamy/flashhead-rs/releases
- Proyecto original SoulX-FlashHead: https://github.com/Soul-AILab/SoulX-FlashHead
- Paper: https://arxiv.org/abs/2602.07449
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-FlashHead-1_3B
- Codificador de audio base: https://huggingface.co/facebook/wav2vec2-base-960h
- Licencia RAIL-M: https://huggingface.co/rleo/SoulX-FlashHead-Lite-GGUF/blob/main/LICENSE-LTX-Video-0.9-RAIL-M.txt
- Licencia Apache-2.0: https://huggingface.co/rleo/SoulX-FlashHead-Lite-GGUF/blob/main/LICENSE-Apache-2.0.txt
