# rootonchair/MAGI-2-nunchaku-lite-nvfp4

## Resumen

MAGI-2-nunchaku-lite-nvfp4 es una cuantización comunitaria del transformer de vídeo y audio MAGI-2 (`sand-ai/MAGI-2`, revisión `b2622a9`), un modelo mixture-of-experts de 482B parámetros para generación de vídeo con audio. La publica el usuario rootonchair mediante su toolkit `nunchaku-lite` y aplica cuantización NVFP4 (W4A4, grupos de 16) a los expertos y SVDQuant a parte de las capas lineales, sin datos de calibración. El objetivo es reducir el peso del transformer de 965 GB en BF16 a 277,2 GB en disco, permitiendo la inferencia en una sola GPU de 96 GB de la generación RTX 50 frente a las 8 GPUs que requiere el modelo original.

El formato NVFP4 exige GPUs con compute capability 12.0 o superior (RTX 50 o posterior); para generaciones anteriores el autor publica una variante INT4. La cuantización mantiene atención, capas `split_linear` y las cuatro capas sin expertos (0, 1, 38 y 39) en 8 bits para evitar parpadeo, e incluye un text encoder Qwen3.5 27B cuantizado en NF4. La licencia MAGI Model Community License restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (vídeo + audio), 36 capas con expertos |
| Parametros totales | 482B (modelo base MÁGI-2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 para expertos (grupos de 16); SVDQuant NVFP4 W4A4 en 324 de 480 capas lineales; 8 bits en atención, `split_linear` y capas sin expertos; routers y norms en precisión original; text encoder en NF4 |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License (uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una versión cuantizada de MAGI-2, un transformer mixture-of-experts de 482B parámetros que genera vídeo y audio simultáneamente. La cuantización se realizó sin datos de calibración: los expertos (que concentran la mayor parte de los pesos) usan NVFP4 W4A4 con grupos de 16, 324 de las 480 capas lineales ordinarias se cuantizaron con SVDQuant NVFP4 W4A4 mediante la herramienta `diffuse-compressor` del autor, y el resto se mantiene en 8 bits (atención, `split_linear`, capas sin expertos) o en precisión original (routers, norms). El text encoder Qwen3.5 27B se cuantizó con bitsandbytes NF4.

No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO). Los detalles de cuantización y el código de carga viven en el repositorio `rootonchair/nunchaku-lite`, que implementa lectura híbrida de expertos desde GPU, memoria CPU y disco durante cada paso de inferencia.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Configuración probada: 540p, 10 segundos a 25 fps, 16 pasos.
- Soporte de prompts detallados al estilo de `MAGI-2/assets/sample_000.txt`.
- Integración con VAE/TurboVAE, VAE Wan2.2 y EAR VAE 44 kHz (para audio).
- Decodificación de prompts con text encoder Qwen3.5 27B cuantizado en NF4.
- Solo se ha probado text-to-video a 540p; no se han validado 720p, image-to-video ni entradas de referencia.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de clips cortos con audio para prototipado creativo: el modelo produce 10 segundos a 540p y 25 fps en una sola GPU RTX 50 de 96 GB, con unos 24 minutos por clip completos (carga, codificación de texto y decodificación incluidos).
- Investigación en cuantización de modelos generativos: la ficha documenta un esquema NVFP4 W4A4 sin calibración sobre un MoE de 482B, útil como referencia para estudiar el impacto de la cuantización en calidad visual.
- Evaluación de despliegues de bajo presupuesto de GPUs: pasar de 8 GPUs con unos 146 GB de pesos en VRAM por GPU a una sola GPU con 30,8 GB siempre residentes (68,1 GB de pico para el clip de prueba) hace viable experimentar en un único nodo.
- Pruebas de compresión de modelos de vídeo en pipelines propios: el code del repositorio permite integrar la carga de expertos por streaming desde SSD con memoria CPU, útil para diseñar estrategias de offloading.
- Benchmarking de formatos de cuantización (NVFP4 frente a INT4 y INT4 + Hadamard): el autor publica vídeos comparativos con el mismo seed y ajustes.
- Aplicaciones no comerciales de investigación en generación vídeo+audio (demostraciones, análisis de modelos fundacionales), siempre sujetas a la licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye rendimientos medidos:

| Metrica | BF16 original | NVFP4 |
|---|---|---|
| Peso del transformer en disco | 965 GB | 277,2 GB |
| VRAM de pesos residentes | ~146 GB en cada una de 8 GPUs | 30,8 GB |
| VRAM pico para el clip | ~195 GB en cada una de 8 GPUs | 68,1 GB |
| Tiempo por paso | no medido por el autor | 86 s |

Medido en una GPU RTX 50 de 96 GB, clip 540p, 10 s, 25 fps, 16 pasos; el total del clip ronda los 24 minutos. El autor indica que NVFP4 y INT4 + Hadamard tienen calidad cercana en su comparativa, mientras que INT4 simple se ve más suave.

## Requisitos de hardware

- GPU: una NVIDIA RTX 50 o posterior con compute capability 12.0 y 96 GB (para el clip de 540p, 10 s, se necesitan unos 68 GB durante la generación).
- VRAM pico: 68,1 GB para el clip de prueba; 30,8 GB de pesos siempre residentes.
- Memoria CPU: cuanta más, menos lecturas de disco en cada paso; el equipo de prueba mantenía unos 125 GB de expertos en memoria.
- Almacenamiento: unos 300 GB en SSD rápido local, ya que los expertos no caben en GPU y parte se leen desde disco en cada paso.
- Software: Linux y PyTorch con CUDA 12.8 o superior; los kernels CUDA se descargan automáticamente.
- Text encoder: 17 GB en disco, cargado en GPU solo mientras codifica el prompt.
- No cabe en GPUs consumer de generaciones anteriores; para ellas existe la variante INT4.
- Opciones de despliegue: solo el código del repositorio más `nunchaku-lite`. Diffusers, ComfyUI y el código original de MAGI-2 no pueden cargar estos ficheros.
- Latencia/throughput: 86 s por paso; unos 24 minutos para el clip completo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | VRAM pico (clip) | Licencia | Carga |
|---|---|---|---|---|---|
| MAGI-2-nunchaku-lite-nvfp4 (este) | 482B MoE | NVFP4 W4A4 | 68,1 GB | MAGI Model Community License (no comercial) | nunchaku-lite + code del repo |
| MAGI-2-nunchaku-lite-int4 | 482B MoE | INT4 | no disponible | MAGI Model Community License | nunchaku-lite + code del repo |
| MAGI-2 original (`sand-ai/MAGI-2`) | 482B MoE | BF16 | ~195 GB por GPU en 8 GPUs | MAGI Model Community License | Código MAGI-2 / Diffusers |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (vídeo+audio) con datos de cuantización NVFP4.

## Limitaciones y advertencias

- Licencia no comercial: la MAGI Model Community License limita el uso comercial, el entrenamiento de otros modelos con los pesos o sus salidas, y aplica su Acceptable Use Policy (Anexo 1).
- Versión no oficial: Sand AI no la ha respaldado.
- Solo puede cargarse con el código del repositorio y `nunchaku-lite`; no funciona con Diffusers, ComfyUI ni el código original.
- Validación muy limitada: comprobado con un único prompt y un único seed, sin comparativa lado a lado con el modelo original.
- Artefactos visuales: las hojas finas todavía parpadean ligeramente y el rostro se vuelve algo suave al final del clip.
- Sin probar: 720p, image-to-video y entradas de referencia.
- Requisitos estrictos de hardware: GPU RTX 50 de 96 GB, SSD rápido de ~300 GB y cuantiosa memoria CPU; un disco lento penaliza cada paso.
- Riesgo de alucinación y sesgos: no documentado específicamente, pero aplican las limitaciones generales de un modelo generativo de vídeo+audio.
- El tiempo de paso y los tiempos INT4/NVFP4 se midieron en GPUs distintas, por lo que no son comparables entre formatos.

## Enlaces

- Hugging Face: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-nvfp4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Variante INT4: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-int4
- Código nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
- Repositorio MAGI-2: https://github.com/SandAI-org/MAGI-2 (checkout `7d76568`)
- Herramienta de cuantización: https://github.com/rootonchair/diffuse-compressor
- Licencia: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-nvfp4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-nvfp4/blob/main/NOTICE
- Vídeo comparativo: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-nvfp4/resolve/main/examples/comparison.mp4
- Vídeo NVFP4: https://huggingface.co/rootonchair/MAGI-2-nunchaku-lite-nvfp4/resolve/main/examples/nvfp4.mp4
- Diffusers releases: https://github.com/huggingface/diffusers/releases
- Directorio de modelos de vídeo: https://theworldofai.org/ai-ecosystem/technology-and-core-infrastructure/video-models/
