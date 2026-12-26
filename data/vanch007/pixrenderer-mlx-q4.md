# vanch007/PixRenderer-MLX-Q4

## Resumen

PixRenderer-MLX-Q4 es una conversión cuantizada a 4 bits del modelo de generación de vídeo PixRenderer (Enderfga/PixRenderer, arXiv:2612.41443), publicada por el usuario vanch007. Se trata de pesos pre-cuantizados en formato nativo de MLX, diseñados para inferencia en Apple Silicon sin dependencias de PyTorch, CUDA, FlashAttention, Triton ni VAE 3D en tiempo de ejecución. El pipeline declarado es video-to-video, orientado a renderizado en streaming con control de estructura y primer fotograma.

La cuantización es selectiva: solo las capas Linear de los 30 bloques transformer (`blocks.*`, aproximadamente el 97,5 % de los parámetros del DiT) se convierten a 4 bits con `group_size=64`; el resto de componentes (patch embedding, embeddings, normas, codificadores de estructura y apariencia, y readout) permanecen en bfloat16. El repositorio ocupa 3,2 GB y las mediciones del autor indican un peso del DiT de 3,06 GiB y un pico de memoria de 14,45 GiB en modo rápido sobre un M3 Max de 128 GB.

Su relevancia actual es acotada pero concreta: demuestra que un modelo de generación de vídeo DiT de gran tamaño puede ejecutarse en Macs de gama alta con memoria unificada moderada (se recomienda un tier de 24 GB), usando un stack puro de MLX y un text encoder UMT5-XXL compartido con Wan2.2-TI2V-5B. No se ha publicado información sobre idiomas soportados ni sobre el número de parámetros totales o activos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con 30 bloques, patch embedding Conv3d, codificadores de estructura y apariencia, y `IntervalHead`; port puro de MLX de PixRenderer (Enderfga/PixRenderer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit con `group_size=64` en las capas Linear de `blocks.*` (97,5 % de los parámetros del DiT); resto de módulos en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (pesos pre-transpuestos a layouts `NTHWC`/`NHWC` para Conv3d); tamaño del repo: 3,2 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización del PixRenderer original, que a su vez se apoya en el backbone Wan2.2-TI2V-5B (licencia Apache-2.0). La arquitectura es un diffusion transformer con 30 bloques, patch embedding y codificadores separados de estructura y apariencia, pensado para generación de vídeo condicionada por una estructura (un vídeo de control) y un primer fotograma. La cuantización selectiva preserva en bfloat16 los módulos sensibles a la precisión (`IntervalHead.basis_proj`, embeddings, normas, `structure_encoder`, `appearance_encoder` y `readout`) y solo cuantifica las capas Lineales de los bloques.

El autor publica dos configuraciones de muestreo: `4+4, r=9` (por defecto) y `fast 4+3, r=4`. Con la configuración rápida se mide un PSNR de 26,56 dB (similitud coseno 0,99733) frente a la referencia BF16 sobre un clip de 69 fotogramas. El text encoder no está incluido en este repositorio: se debe emparejar con `vanch007/WearAct-480p-MLX` (`t5.safetensors` + `tokenizer/`, UMT5-XXL compartido con Wan2.2-TI2V-5B), que codifica en 0,51–0,67 s en M3 Max y se descarga de memoria antes del render. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación y renderizado de vídeo en modo video-to-video: toma un vídeo de estructura y un primer fotograma y produce un clip condicionado por un prompt de texto.
- Renderizado en streaming con el stack MLX nativo (sin PyTorch, CUDA, FlashAttention, Triton ni VAE 3D).
- Condicionamiento por prompt de texto mediante el text encoder UMT5-XXL de Wan2.2-TI2V-5B (repositorio externo).
- Carga instantánea gracias a pesos pre-transpuestos a layouts `NTHWC`/`NHWC`.
- Dos modos de inferencia: completo (`4+4, r=9`) y rápido (`4+3, r=4`), con menor huella de memoria y mayor velocidad a cambio de PSNR.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, ni de audio o visión adicionales.

## Casos de uso

- Renderizado de vídeo en Mac con memoria unificada moderada: en un Mac de 24 GB la configuración `q4_fast` cabe con un pico de 14,45 GiB, lo que permite generar clips de 12 fotogramas a 1280×704 sin recurrir a GPU NVIDIA.
- Prototipado de video-to-video con control de estructura: el codificador de estructura procesa un vídeo de control (`--structure`) y un primer fotograma (`--first-frame`), útil para reestilizar clips con guía geométrica.
- Experimentación académica con modelos de difusión en MLX: el port Apache-2.0 de código abierto permite estudiar el comportamiento de la cuantización selectiva (4-bit en bloques transformer, BF16 en módulos sensibles) y medir degradación con PSNR/cos.
- Integración en pipelines locales de efectos de vídeo: al encodificar el prompt en 0,51–0,67 s y liberar el encoder antes del DiT, un mismo Mac puede servir el encoder y el renderizador de forma secuencial sin overcommit de memoria.
- Evaluación de requisitos de despliegue para modelos de vídeo: las mediciones de footprint (3,06 GiB de pesos DiT, 16,32 GiB en modo completo) sirven para dimensionar memoria unificada antes de desplegar en producción.
- Demostraciones offline y flujos de trabajo sin GPU dedicada: al no requerir CUDA ni Triton, se puede ejecutar en entornos macOS aislados con el comando `mlx-pixrenderer` del repositorio de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, VBench u otros) en la información disponible. Las únicas métricas publicadas son las del autor en M3 Max 128 GB a 1280×704 y 24 fps:

| Metrica | Valor |
|---|---|
| Huella de pesos DiT | 3,06 GiB |
| Pico de memoria MLX (`4+4, r=9`) | 16,32 GiB |
| Pico de memoria MLX (`fast 4+3, r=4`) | 14,45 GiB |
| PSNR frente a BF16 (`fast 4+3, r=4`, 69 fotogramas) | 26,56 dB |
| Similitud coseno frente a BF16 | 0,99733 |
| Rendimiento (modo por defecto) | 0,228 FPS (52,58 s por 12 fotogramas) |
| Rendimiento (modo rápido) | 0,376 FPS (31,91 s por 12 fotogramas) |
| Codificación del prompt (text encoder) | 0,51–0,67 s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 16,32 GiB en configuración completa (`4+4, r=9`) y 14,45 GiB en modo rápido (`4+3, r=4`), con 3,06 GiB de pesos DiT.
- GPU recomendadas: Apple Silicon Apple M-series; las mediciones proceden de un M3 Max con 128 GB.
- Tamaño de Mac recomendado por el autor: tier de 24 GB con la configuración `q4_fast`. Los Macs de 16 GB hacen swap con 14,45 GiB de pico salvo cuantización de la caché KV.
- GPU NVIDIA: no aplicable a este repositorio; los pesos están en formato MLX, no en safetensors estándar compatibles con CUDA.
- Opciones de despliegue: librería MLX y la herramienta `mlx-pixrenderer` del repositorio `vanch007/mlx-pixrenderer` (`pip install -e .`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,58 s por 12 fotogramas en modo por defecto y 31,91 s por 12 fotogramas en modo rápido (0,228 y 0,376 FPS respectivamente) sobre M3 Max.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixRenderer-MLX-Q4 (este) | DiT video-to-video cuantizado 4-bit en MLX | no disponible (repo 3,2 GB) | 1280×704 a 24 fps en pruebas; contexto no disponible | Apache-2.0 | Hugging Face, librería MLX |
| PixRenderer original (Enderfga/PixRenderer) | DiT de referencia en BF16 | no disponible | no disponible | Apache-2.0 | Hugging Face y GitHub |
| Wan2.2-TI2V-5B (Wan-AI) | Backbone text-to-video/image-to-video | 5B en el backbone (el número total de PixRenderer no está publicado) | no disponible en la información | Apache-2.0 | Hugging Face |

La comparación cuantitativa de calidad y velocidad entre PixRenderer-MLX-Q4 y el PixRenderer original en BF16 solo está parcialmente documentada: el autor reporta 26,56 dB de PSNR (cos 0,99733) con la configuración rápida frente a BF16, pero no se publican cifras absolutas del original ni benchmarks comunes con Wan2.2.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado información sobre sesgos del modelo base ni sobre la procedencia del dataset de entrenamiento.
- Riesgo de alucinación y artefactos: la cuantización a 4 bits introduce una pérdida medible de calidad (26,56 dB de PSNR frente a BF16 en modo rápido); no hay datos de PSNR para el modo completo.
- Memoria: los Macs de 16 GB hacen swap con la configuración rápida salvo que se cuantice la caché KV; el tier recomendado por el autor es de 24 GB.
- Dependencia externa: el repositorio no incluye el text encoder; requiere descargar por separado `vanch007/WearAct-480p-MLX` (`t5.safetensors` y `tokenizer/`).
- Plataforma: los pesos están en formato MLX con layouts pre-transpuestos para Apple Silicon y no son directamente utilizables en GPU NVIDIA ni en herramientas basadas en safetensors/GGUF.
- Idiomas: no se ha documentado qué idiomas soporta el prompt de texto.
- Repositorio recién creado (26-12-2026) con 0 descargas y 0 likes: no hay validación independiente de las mediciones publicadas por el autor.
- Licencia: Apache-2.0, lo que permite uso comercial; el código del port también es Apache-2.0, y el backbone Wan2.2-TI2V-5B es asimismo Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/PixRenderer-MLX-Q4
- Repositorio del port MLX: https://github.com/vanch007/mlx-pixrenderer
- Modelo base: https://huggingface.co/Enderfga/PixRenderer
- Repositorio del modelo base: https://github.com/Enderfga/PixRenderer
- Paper: arXiv:2612.41443
- Text encoder emparejado: https://huggingface.co/vanch007/WearAct-480p-MLX
- Backbone: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
