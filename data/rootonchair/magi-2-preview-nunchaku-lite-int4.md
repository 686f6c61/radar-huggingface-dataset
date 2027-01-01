# rootonchair/MAGI-2-preview-nunchaku-lite-int4

## Resumen

MAGI-2-preview-nunchaku-lite-int4 es una versión cuantizada en INT4 (W4A4) del transformer de vídeo y audio MAGI-2-preview de SandAI, un modelo de arquitectura mixture-of-experts con 114.000 millones de parámetros totales. La cuantización la ha desarrollado el usuario rootonchair y reduce el peso en memoria de GPU de los expertos a 4 bits tanto en pesos como en activaciones, empleando un kernel CUDA propio que se compila en el momento de la instalación.

El objetivo es hacer viable la inferencia del modelo original en una única GPU de 80 GB: con el checkpoint cuantizado, los pesos ocupan 65,6 GB y la generación a 540p y 10 segundos alcanza un pico de 78,9 GB en una A100 de 80 GB. Se incluye además un codificador de texto Qwen3.5 27B cuantizado en NF4 (16 GB en lugar de 56 GB).

La relevancia de esta ficha es doble: por un lado, permite ejecutar un generador text-to-video de gran escala en hardware de un solo nodo; por otro, ilustra una técnica de cuantización sin datos de calibración aplicada a un MoE de vídeo, con un aviso importante sobre compatibilidad, ya que estos archivos solo cargan con el código incluido en el repositorio y con la librería nunchaku-lite, y no con Diffusers, ComfyUI estándar ni el código original de MAGI-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (vídeo + audio) |
| Parametros totales | 114B (modelo base); checkpoint cuantizado: 65,6 GB en GPU |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A4 (grupos de 64) en expertos; SVDQuant INT4 W4A4 rango 32 en expertos compartidos y por modalidad; NF4 en el codificador de texto Qwen3.5 27B; variante con rotación Hadamard |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer mixture-of-experts de 114B parámetros orientado a generación conjunta de vídeo y audio. La cuantización afecta a 36 capas de expertos, que concentran la mayor parte de los pesos, en formato INT4 W4A4 con grupos de 64; los expertos compartidos y los expertos por modalidad junto con `merge_linear` pasan a SVDQuant INT4 W4A4 con rango 32. Se dejan en precisión original la atención, `split_linear`, las cuatro capas sin expertos (0, 1, 38 y 39), los routers y las normalizaciones, decisión tomada porque cuantizar esas partes en W4A4 producía parpadeo visible en el vídeo.

La cuantización se realizó sin datos de calibración y el kernel CUDA de multiplicación de matrices para expertos W4A4 (`moe_w4a4.cu`) se compila con `nvcc` en la máquina del usuario. Existe una variante adicional con rotación Hadamard que reduce el error de cuantización; en el ejemplo publicado no se observó una mejora medible frente a la versión INT4 simple. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto con audio sincronizado (pipeline text-to-video).
- Generación condicionada mediante prompts descriptivos detallados, en el estilo de `examples/prompt.txt`.
- Inferencia a resolución 540p con 32 pasos de difusión (etapa de preview).
- Codificación de texto con Qwen3.5 27B en precisión NF4.
- Variante con rotación Hadamard para reducir el error de cuantización.
- No se documentan capacidades de tool calling, agentes, visión sobre imagen de entrada ni razonamiento multi-paso.

## Casos de uso

- Prototipado de vídeo generativo en un solo nodo: el checkpoint ocupa 65,6 GB y cabe en una A100 de 80 GB, lo que permite generar clips de 540p y 10 segundos sin infraestructura multi-GPU.
- Investigación sobre cuantización de modelos MoE de difusión: el repositorio separa explícitamente qué partes se cuantizan y cuáles se dejan en precisión original, sirviendo de referencia reproducible para experimentos con W4A4 sin calibración.
- Evaluación de kernels CUDA propios: el flujo exige compilar `moe_w4a4.cu` con `nvcc`, por lo que es adecuado para equipos que quieran medir rendimiento de kernels INT4 en hardware A100.
- Generación de vídeo con audio para prototipos creativos: el modelo produce vídeo y sonido de forma conjunta, útil para maquetas de anuncios o escenas antes de una producción final.
- Benchmarking de fidelidad de cuantización: la comparación lado a lado entre INT4 e INT4 con Hadamard con el mismo prompt y semilla permite medir artefactos temporales.
- Integración en un pipeline de generación con etapa de refinado: el checkpoint cubre la etapa de preview a 540p, que puede alimentar un refinador 1080p posterior (no incluido en la cuantización).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 65,6 GB de pesos en memoria de GPU; pico medido de 78,9 GB a 540p y 10 segundos.
- GPU recomendada: NVIDIA A100 de 80 GB (única configuración probada). El autor indica que otras GPU no han sido testadas.
- No cabe en GPU de consumo (RTX 4090 de 24 GB u similares).
- Para GPU de 96 GB de la generación RTX 50 existe una versión NVFP4 alternativa con menos parpadeo.
- Despliegue: no es compatible con Diffusers, ComfyUI estándar ni el código original de MAGI-2; requiere el código del repositorio, la librería nunchaku-lite, `kernels>=0.14,<0.15`, `transformers>=5.5`, triton, accelerate, bitsandbytes, diffusers, einops, pydantic, scipy, soundfile, imageio[ffmpeg], av y sentencepiece, además del CUDA toolkit para compilar el kernel.
- El codificador de texto NF4 ocupa 16 GB y solo se carga durante la codificación del prompt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rootonchair/MAGI-2-preview-nunchaku-lite-int4 | 114B (MoE), 65,6 GB en GPU | no disponible | 540p, 10 s, 32 pasos en A100 80 GB | Apache 2.0 | Hugging Face |
| rootonchair/MAGI-2-preview-nunchaku-lite-nvfp4 | no disponible | no disponible | NVFP4, menos parpadeo; requiere GPU de 96 GB RTX 50 | no disponible | Hugging Face |
| sand-ai/MAGI-2-preview (original) | 114B (MoE) | no disponible | Referencia sin cuantizar | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Validación muy limitada: el autor solo comprobó un prompt y una semilla a 540p, 10 segundos y 32 pasos, y no realizó comparación lado a lado con el modelo original.
- Artefactos temporales: las hojas y puntas de rama en escenas de bosque cambian de forma entre fotogramas más que en la versión NVFP4.
- La variante con rotación Hadamard no resultó mediblemente mejor que el INT4 simple en el clip de ejemplo.
- Solo se incluye la etapa de preview a 540p; el refinador 1080p no está cuantizado ni ha sido probado.
- Incompatibilidad de carga: los archivos solo funcionan con el código del repositorio y nunchaku-lite; Diffusers, ComfyUI y el código original de MAGI-2 no pueden cargarlos.
- Requiere compilar un kernel CUDA con `nvcc` y disponer de una GPU NVIDIA de 80 GB; el resto de GPU no están soportadas oficialmente.
- El checkpoint deriva del modelo base de SandAI con pesos modificados (cuantizados); la licencia Apache 2.0 se mantiene, pero conviene revisar las condiciones del modelo original para uso comercial.
- No hay información sobre idiomas soportados ni sobre sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rootonchair/MAGI-2-preview-nunchaku-lite-int4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
- Versión NVFP4: https://huggingface.co/rootonchair/MAGI-2-preview-nunchaku-lite-nvfp4
- Librería nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
- Código de inferencia (comfyui-magi2-native): https://github.com/Colnb83/comfyui-magi2-native
- Herramienta de cuantización: https://github.com/rootonchair/diffuse-compressor
