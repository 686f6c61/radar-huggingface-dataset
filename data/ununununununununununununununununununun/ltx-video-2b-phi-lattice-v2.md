# ununununununununununununununununununun/ltx-video-2b-phi-lattice-v2

## Resumen

ltx-video-2b-phi-lattice-v2 es un pack de cuantizacion a 4 bits del transformador de difusion `LTXVideoTransformer3DModel` perteneciente al modelo de generacion de video `Lightricks/LTX-Video`, publicado por el usuario anonimo `ununununununununununununununununununun` en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una derivacion cuantizada de los pesos originales en FP32 del transformador de 2B parametros de LTX-Video, orientada a reducir el consumo de VRAM en inferencia de generacion de video imagen-a-video (i2v) y texto-a-video (t2v).

El pack aplica una tecnica propietaria denominada `phi-lattice v2` sobre las 287 capas `nn.Linear` del transformador, manteniendo en BF16 las normas, la `scale_shift_table`, las biases y determinadas proyecciones criticas. El resultado ocupa 976,67 MiB en disco frente a los 7.337,13 MiB de los shards FP32 originales, lo que supone una reduccion de 7,51x. Ademas, se distribuye un checkpoint alternativo de 2.352,80 MiB en el que solo las 56 matrices feed-forward se cuantizan a 4 bits, dejando atencion, timestep MLP, proyeccion de caption y `proj_in`/`proj_out` en BF16.

La relevancia de esta ficha radica en que permite ejecutar un pipeline de generacion de video de 2B parametros en GPUs de consumo con VRAM limitada, manteniendo una calidad visual razonable segun las metricas PSNR y SSIM reportadas por el autor. El modelo base LTX-Video es un transformer de difusion para video con atencion 3D, y este pack facilita su despliegue en entornos con menos de 13 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion 3D (LTXVideoTransformer3DModel), 28 bloques, hidden size 2048 |
| Parametros totales | 1.922.039.808 pesos lineales en el transformador (2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits phi-lattice v2 (pack completo de 287 lineales) y variante mixta FF4/attn BF16 |
| Idiomas soportados | No disponible (modelo de video; el texto de condicionamiento depende del encoder UMT5-XXL del pipeline) |
| Licencia | other (LTX-Video Open Weights License 0.X y ltx-video-2b-v0.9.5.license.txt) |
| Formato de pesos | PyTorch `.pt` (torch.load con weights_only=True), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es el transformador de difusion de LTX-Video, compuesto por 28 bloques con hidden size 2048 y un total de 1.922.039.808 pesos en capas lineales. La arquitectura procesa latentes de video con atencion espacio-temporal y se integra en el pipeline `LTXPipeline` de diffusers. El pack cuantizado no introduce entrenamiento adicional: es una compresion post-entrenamiento de los pesos FP32 originales mediante la tecnica `phi-lattice v2`, que empaqueta las 287 capas `nn.Linear` en 4 bits con `K % 64 == 0` en todas ellas, incluyendo `proj_in` (K=128) y el MLP de timestep.

La cuantizacion conserva las biases en BF16 dentro de cada entrada de `quantized_layers`, y mantiene normas y `scale_shift_table` en BF16 dentro de `protected_tensors`. El pack completo alcanza un SQNR de 19,15 dB frente a los pesos FP32 originales, con un 14,51% de ceros exactos (278.876.464 valores). La similitud coseno de los pesos dequantizados es 0,9939, y las biases conservan coseno 0,9999987 con error absoluto maximo de 0,00387. La capa `proj_out.weight` es el valor atipico bajo con 15,27 dB, mientras que el resto de lineales se situan entre 16,78 y 19,44 dB. La variante mixta FF4/attn BF16 mantiene en 4 bits solo las 56 matrices feed-forward (939.524.096 pesos, SQNR 19,11 dB).

## Capacidades

- Generacion de video imagen-a-video (i2v): el pipeline acepta una imagen de entrada y genera una secuencia de video condicionada por un prompt textual.
- Generacion de video texto-a-video (t2v): soporta generacion desde cero a partir de una descripcion textual.
- Control de duracion y resolucion: el harness de verificacion usa 768x512, 65 frames (2,71 s a 24 fps) en t2v y 97 frames en i2v.
- Control de pasos de muestreo y guidance: los benchmarks usan 50 pasos con guidance 3.0.
- Integracion con diffusers: se carga mediante `LTXPipeline` y el modelo `LTXVideoTransformer3DModel`.
- Compatibilidad con el encoder de texto UMT5-XXL del pipeline original.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de video, no un LLM.
- Capacidades multilingues: no documentadas; dependen del encoder UMT5-XXL del pipeline base.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de video a partir de una imagen fija en estaciones de trabajo con GPU de consumo: el pack de 976,67 MiB permite cargar el transformador en GPUs con 12-16 GB de VRAM, generando clips de 2,71 s a 24 fps con resolucion 768x512, util para prototipado rapido de animaciones.
- Previsualizacion de storyboards en produccion audiovisual: dado un frame clave y un prompt, el modelo genera una animacion de 97 frames que sirve como referencia visual antes de renderizar con modelos de mayor calidad.
- Creacion de contenido para redes sociales: clips cortos de 2-3 segundos generados desde una foto con prompt de estilo, adecuado por el bajo coste de inferencia del pack cuantizado.
- Investigacion en cuantizacion de modelos de difusion: el pack incluye metricas detalladas (SQNR, coseno, PSNR, SSIM) que permiten evaluar el impacto de la cuantizacion 4-bit en generacion de video.
- Despliegue en entornos con VRAM restringida: la variante FF4/attn BF16 reduce el pipeline completo a 12.235,5 MiB frente a 13.551,5 MiB del pipeline BF16 upstream, permitiendo ejecutar en GPUs de 16 GB.
- Prototipado de pipelines i2v en diffusers: al ser compatible con `LTXPipeline`, se puede integrar en flujos de experimentacion con `DiffusionPipeline` y sustituir el transformador original por el pack cuantizado.
- Benchmarking de tecnicas de compresion: sirve como referencia reproducible para comparar metodos de cuantizacion post-entrenamiento en modelos de video.

## Benchmarks y rendimiento

El autor reporta comparaciones end-to-end entre el pipeline upstream BF16 y el pack phi-lattice v2, usando el harness ZeroGPU `phi-verification-lab` Tab 6 con protocolo fijado: 768x512, 65 frames (2,71 s a 24 fps), 50 pasos, guidance 3.0, seeds identicos y latentes iniciales muestreados en CPU identicos en ambos lados.

| Escena (seed) | PSNR | SSIM | Pixel MAE | Consistencia temporal | Veredicto vs umbral (PSNR >= 13,5 / SSIM >= 0,72) |
|---|---:|---:|---:|---:|---|
| i2v photo (309) | 38,00 dB | 0,9830 | 1,76 | 0,8493 | PASS / PASS |
| neon alley (77) | 22,42 dB | 0,9240 | 7,29 | 0,4585 | PASS / PASS |
| Tokyo neon walk (202) | 20,13 dB | 0,8032 | 17,02 | 0,7296 | PASS / PASS |
| snow leopard (309) | 15,81 dB | 0,5866 | 26,41 | 0,3062 | PASS / FAIL |

Comparacion de un paso del transformador (latente 1x2x4, seed 0, timestep 250) con el estado UMT5-XXL FP32 original del mismo caption, pack BF16 frente al transformador FP32 original:

| Caption | Coseno de muestra | max abs(delta) |
|---|---:|---:|
| a neon alley in the rain | 0,9659 | 1,066 |
| Tokyo neon walk | 0,9588 | 1,314 |
| Snow leopard | 0,9589 | 1,095 |
| Sea turtle over coral | 0,9618 | 1,158 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack completo de 976,67 MiB en disco y 976,35 MiB residente en `low_vram_4bit`; la variante FF4/attn BF16 ocupa 2.352,80 MiB. El pipeline completo con el pack FF4/attn BF16 consume 12.235,5 MiB residentes frente a 13.551,5 MiB del pipeline BF16 upstream.
- GPU recomendadas: el pipeline completo cabe en GPUs de 16 GB (RTX 4080, RTX 4090, RTX A4000, A5000). En GPUs de 24 GB (RTX 3090, RTX 4090, A10G) hay margen adicional. Para el pipeline BF16 upstream se recomienda 16 GB o mas.
- Cabe en GPU de consumo: si, en RTX 4080/4090 de 16/24 GB con la variante FF4/attn BF16; el pack completo de 4 bits reduce aun mas el consumo del transformador.
- Opciones de despliegue: diffusers (`LTXPipeline`), con carga via `torch.load(..., weights_only=True)` para el pack `.pt`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ltx-video-2b-phi-lattice-v2 | 1.922.039.808 pesos lineales | 65 frames t2v / 97 frames i2v a 768x512 | `.pt` (4-bit phi-lattice v2) | other (LTX-Video Open Weights) | Hugging Face, 47 descargas |
| Lightricks/LTX-Video (transformador 2B, FP32/BF16) | 1.922.039.808 pesos lineales | Mismo pipeline | safetensors FP32/BF16 | LTX-Video Open Weights License | Hugging Face, modelo base |
| Lightricks/LTX-Video 13B | No disponible | No disponible | safetensors | LTX-Video Open Weights License | Hugging Face (no incluido en este pack) |

No se dispone de datos de benchmarks comparativos con otros modelos de generacion de video (p. ej. Stable Video Diffusion, CogVideoX) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: SQNR de 19,15 dB frente a FP32, coseno 0,9939 en pesos dequantizados y degradacion notable en escenas complejas (nieve, leopard: PSNR 15,81 dB, SSIM 0,5866, fallo del umbral SSIM).
- La escena "snow leopard" no supera el umbral de SSIM (0,72) fijado por el autor, lo que indica que la cuantizacion puede degradar la fidelidad visual en escenas con texturas finas o movimiento complejo.
- El pack solo contiene el transformador de 2B; los checkpoints de 13B del repositorio base no estan incluidos.
- Licencia "other": el uso comercial queda sujeto a los terminos de LTX-Video Open Weights License 0.X y ltx-video-2b-v0.9.5.license.txt, que deben revisarse antes de cualquier despliegue productivo.
- Riesgo de alucinacion visual: como modelo generativo de video, puede producir artefactos, incoherencias temporales o contenido no fiel al prompt, especialmente en escenas con movimiento rapido o multiples sujetos.
- Limitaciones de contexto: no se documenta la longitud maxima de prompt ni el numero maximo de frames soportado mas alla de los 97 frames usados en los benchmarks.
- Idiomas no documentados: el rendimiento multilingue depende del encoder UMT5-XXL del pipeline base y no se ha evaluado en este pack.
- El autor es un usuario anonimo con 0 likes y 47 descargas; no hay garantias de mantenimiento, soporte ni reproducibilidad mas alla de los hashes SHA256 publicados.
- El formato `.pt` requiere `torch.load(..., weights_only=True)` y no es compatible directamente con safetensors, GGUF ni otras herramientas de despliegue estandar.
- La licencia "other" y la naturaleza derivada del pack pueden imponer restricciones adicionales sobre la redistribucion del modelo cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ununununununununununununununununununun/ltx-video-2b-phi-lattice-v2
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Imagen de entrada i2v (CC0): https://www.rawpixel.com/image/6024493/red-fox-snow-free-public-domain-cc0-image
- Video comparativo i2v: https://huggingface.co/ununununununununununununununununununun/ltx-video-2b-phi-lattice-v2/resolve/main/assets/ltx_comparison_i2v_photo.mp4
- Video comparativo neon alley: https://huggingface.co/ununununununununununununununununununun/ltx-video-2b-phi-lattice-v2/resolve/main/assets/ltx_comparison_neon_alley.mp4
- Video comparativo Tokyo neon walk: https://huggingface.co/ununununununununununununununununununun/ltx-video-2b-phi-lattice-v2/resolve/main/assets/ltx_comparison_tokyo_neon_walk.mp4
- Video comparativo snow leopard: https://huggingface.co/ununununununununununununununununununun/ltx-video-2b-phi-lattice-v2/resolve/main/assets/ltx_comparison_snow_leopard.mp4
