# royleecn/MiniMax-H3-CrispVAE

## Resumen

MiniMax-H3-CrispVAE es un decodificador de vídeo VAE (variational autoencoder) de alto rendimiento diseñado para los latentes del modelo de generación de vídeo MiniMax-H3. Lo publica el usuario royleecn en Hugging Face y se construye a partir del VAE de 24 capas de NVIDIA (Sol-H3-VAE), añadiendo un ancla de contenido a nivel de clip y una pequeña cabeza de detalle entrenada frente al VAE de 36 capas de H3. Su tarea es convertir latentes normalizados `[B, 24, T, H, W]` en fotogramas de vídeo `[B, F, 16H, 16W, 3]`.

El problema que resuelve es el cuello de botella de decodificación en pipelines de generación de vídeo: el VAE estándar de H3 (36 capas) tarda unos 15 s en INT8 y unos 29 s en FP16 para decodificar 15 s de vídeo a 1280×736, mientras que CrispVAE reduce ese tiempo a 6,02 s en INT8. Incluye un modo de cuantización INT8 con operadores ConvRot-256 nativos en ComfyUI (sin dependencias extra como Triton, FlashAttention-4 o QuACK) y archivos todo-en-uno que agrupan codificador H3 y decodificador CrispVAE.

Es relevante ahora porque permite acelerar significativamente la fase final de pipelines image-to-video y text-to-video en ComfyUI con una integración de nodo propia, manteniendo una fidelidad de 55,4-56,6 dB PSNR frente a la decodificación BF16 en PyTorch puro, y con un tamaño de descarga de 2,23 GiB en INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE convolucional de video (base Sol-H3-VAE de 24 capas + ancla de contenido + cabeza de detalle) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de decodificacion de latentes de video) |
| Tipos de cuantizacion | INT8 (ConvRot-256) y BF16 |
| Idiomas soportados | no disponibles (modelo de vision/video, no linguistico) |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CrispVAE parte del VAE de 24 capas de NVIDIA, Sol-H3-VAE, disponible en `Efficient-Large-Model/Sol-H3-VAE`, y le añade dos componentes: un ancla de contenido a nivel de clip y una pequeña cabeza de detalle. El modelo se entrena (fine-tuning) contra el VAE de 36 capas de H3, de modo que acepta los mismos latentes normalizados que el VAE de vídeo de H3 y devuelve el mismo diseño de fotogramas (`[B, F, 16H, 16W, 3]` en float32 en `[0, 1]`). El VAE de audio de H3 no se modifica.

La innovación clave es la eficiencia en decodificación: el decodificador procesa el vídeo en streaming bloque a bloque (por lo que las opciones de decodificación por mosaicos se ignoran) y emplea operadores INT8 ConvRot-256 nativos de `comfy_kitchen` dentro de ComfyUI. En Python independiente, los pesos INT8 se expanden a BF16 al cargar. El codificador es el codificador H3 original de ComfyUI: los latentes coinciden exactamente con el nodo "Load VAE" estándar (diferencia máxima 0.0 en un fotograma de 1280×736 y en secuencias de 17 y 22 fotogramas, con y sin VRAM dinámica). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Decodificación rápida de latentes de vídeo de MiniMax-H3 a fotogramas RGB.
- Codificación de vídeo a latentes mediante el codificador H3 incluido en los archivos `enc` (para flujos I2V, FL2V y Ref2V).
- Cuantización INT8 con operadores ConvRot-256 nativos en ComfyUI, sin Triton, FlashAttention-4 ni QuACK.
- Añade microdetalle extra sobre latentes de difusión en bruto: poros de piel, grano, cabello.
- Integración como nodo de ComfyUI ("Load MiniMax-H3 CrispVAE") que sustituye al cargador de VAE estándar para decodificación.
- API de Python independiente (`load_crispvae`, `decode_latent`) para uso fuera de ComfyUI.
- Coincidencia de latentes con el codificador H3 estándar (compatibilidad directa de pipelines).
- No se han documentado capacidades de generación de texto, razonamiento, tool calling ni multilingües (no aplica a un VAE de vídeo).

## Casos de uso

- Aceleración de pipelines image-to-video en ComfyUI: sustituir el nodo estándar "Load VAE" por "Load MiniMax-H3 CrispVAE" y conectar su salida VAE a los nodos de imagen, primer/último fotograma y referencia de MiniMax-H3, reduciendo el tiempo de decodificación de 15 s a 6 s en clips de 15 s a 1280×736.
- Generación de vídeo en tiempo casi real a resoluciones medias: en clips de 5 s a 1280×736, la decodificación baja a 2,08 s en una RTX 5090, lo que permite iterar con mayor frecuencia en flujos de revisión de prompt y semilla.
- Integración en flujos de trabajo con nodos ComfyUI propietarios: el nodo "MiniMax-H3 CrispVAE Decode" permite decodificar latentes ya generados sin pasar por el decodificador estándar, útil para post-procesado y comparación de VAEs.
- Evaluación de calidad perceptual de modelos de difusión de vídeo: al añadir microdetalle (poros, grano, cabello) sobre latentes en bruto, sirve para inspeccionar la fidelidad de los latentes generados antes de codificar a H.264.
- Despliegue en entornos con VRAM limitada: el decodificador INT8 (1,56 GiB) permite decodificar en GPUs de consumo sin cargar el VAE de 36 capas completo.
- Experimentación e investigación con VAE de vídeo: la API Python `decode_latent` facilita decodificar latentes `[B, 24, T, H, W]` en scripts propios para análisis de distribuciones latentes o depuración de pipelines de difusión.
- Reemplazo de cuellos de botella en servidores de inferencia ComfyUI: al no requerir dependencias adicionales (Triton, FlashAttention-4, QuACK), simplifica el despliegue en contenedores y reduce el tiempo total de generación cuando la decodificación supone una fracción significativa del cómputo.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card son mediciones de velocidad y fidelidad, no benchmarks académicos:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion 5 s a 1280x736 (INT8) | 2,08 s | RTX 5090, ComfyUI, INT8 nativo |
| Decodificacion 15 s a 1280x736 (INT8) | 6,02 s | RTX 5090, ComfyUI, INT8 nativo |
| Decodificacion 15 s, VAE H3 de 36 capas (INT8) | 15,03 s | RTX 5090, ComfyUI |
| Decodificacion 15 s, VAE H3 de 36 capas (FP16) | ~29 s | RTX 5090, ComfyUI |
| PSNR v0.3.0 INT8 vs PyTorch BF16 | 55,4-56,6 dB | ComfyUI |
| Diferencia de latentes vs codificador H3 estandar | 0,0 (maximo) | 1280x736, 1, 17 y 22 fotogramas |

La card indica que el tiempo ahorrado depende de la resolución y la duración: en tamaños pequeños (en torno a 0,2 MP) la decodificación supone una parte pequeña de la generación total, por lo que la mejora en tiempo total puede ser nula o escasa. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Decodificador INT8: 1,56 GiB de pesos (archivo `minimax_h3_crispvae_int8_convrot.safetensors`).
- Todo-en-uno INT8 (codificador + decodificador): 2,23 GiB (archivo `minimax_h3_crispvae_enc_int8_convrot.safetensors`, recomendado).
- Todo-en-uno BF16: 3,73 GiB (archivo `minimax_h3_crispvae_enc_bf16.safetensors`).
- Decodificador BF16: 3,05 GiB (archivo `minimax_h3_crispvae_bf16.safetensors`).
- Tamaño total del repositorio: 11,5 GB.
- GPU de referencia documentada: RTX 5090 (mediciones de 2,08 s y 6,02 s).
- Cabe en GPU de consumo: sí, los pesos son de 1,56 a 3,73 GiB, aunque no se especifica VRAM total necesaria con activaciones y búferes de streaming.
- Despliegue: nodo de ComfyUI (`ComfyUI-H3-CrispVAE`, instalable vía ComfyUI-Manager o git) y Python independiente mediante `crispvae.load_crispvae` / `decode_latent`.
- No requiere Triton, FlashAttention-4 ni QuACK en ComfyUI.
- Los ajustes de decodificación por mosaicos (tiled decode) se ignoran porque el decodificador procesa en streaming por bloques.
- Latencia y throughput fuera de los escenarios documentados: no disponible.

## Comparativa con modelos similares

| Modelo | Rol | Parametros / tamano | Velocidad decodificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-CrispVAE (este) | Decodificador VAE optimizado | 1,56-3,73 GiB segun cuantizacion | 2,08 s (5 s) / 6,02 s (15 s) a 1280x736 en RTX 5090 | minimax-h3-community-license-agreement | Hugging Face (royleecn/MiniMax-H3-CrispVAE) |
| VAE H3 de 36 capas (stock) | Decodificador VAE original | no disponible | 15,03 s (INT8) / ~29 s (FP16) para 15 s | no disponible | Integrado en MiniMax-H3 / ComfyUI |
| Sol-H3-VAE (NVIDIA, 24 capas) | VAE base | no disponible | 5,0 s para 5 s (768p, medicion NVIDIA) | no disponible | Efficient-Large-Model/Sol-H3-VAE |

La comparativa con otros VAE de vídeo fuera del ecosistema H3 está disponible en cuanto a datos concretos de velocidad y licencia. La model card cita los tiempos de Sol (5,0 s) y del VAE de 36 capas FP16 (12,5 s) medidos por NVIDIA a 768p.

## Limitaciones y advertencias

- El nodo "Load VAE" estándar de ComfyUI abre los archivos `enc` y codifica correctamente, pero decodifica silenciosamente sin las cabezas de ancla y detalle: el resultado no es CrispVAE. Es obligatorio usar el nodo "Load MiniMax-H3 CrispVAE".
- Los archivos solo-decodificador no pueden codificar y el cargador estándar no puede cargarlos.
- Los ajustes de decodificación por mosaicos se ignoran.
- En Python independiente, los pesos INT8 se expanden a BF16 al cargar, lo que aumenta el consumo de memoria respecto a ComfyUI.
- La salida "crisp" añade microdetalle respecto al VAE estándar; la propia card advierte de que no debe asumirse que sea equivalente al VAE original.
- La mejora de tiempo en resoluciones pequeñas (en torno a 0,2 MP) puede ser nula o marginal en el tiempo total de generación.
- Los clips de comparación están codificados en H.264 sin audio, por lo que el detalle fino es más suave que en la decodificación en bruto.
- Licencia "minimax-h3-community-license-agreement": es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial y de redistribución.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica a un VAE) ni idiomas (modelo no lingüístico).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado el 2026-12-26) sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/royleecn/MiniMax-H3-CrispVAE
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Sol-H3-VAE: https://huggingface.co/Efficient-Large-Model/Sol-H3-VAE
- Nodo ComfyUI: https://github.com/dheeai/ComfyUI-H3-CrispVAE
- Archivo todo-en-uno INT8 (recomendado): https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/resolve/main/minimax_h3_crispvae_enc_int8_convrot.safetensors
- Archivo todo-en-uno BF16: https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/resolve/main/minimax_h3_crispvae_enc_bf16.safetensors
- Vídeo de comparacion (piel, Sol vs CrispVAE): https://huggingface.co/indhic-ai/MiniMax-H3-CrispVAE/resolve/main/examples/p001_skin_sol_vs_crispvae.mp4?download=true
