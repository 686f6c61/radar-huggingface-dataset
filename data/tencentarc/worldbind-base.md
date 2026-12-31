# TencentARC/WorldBind-Base

## Resumen

WorldBind-Base es un modelo generativo de vídeo con control de cámara desarrollado por TencentARC (ARC Lab de Tencent), presentado junto al artículo arXiv 2612.47186 "Surfel-Anchored Memory for Persistent World Generation". Se trata de un modelo del mundo (world model) de tipo image-to-video basado en difusión, inicializado y ajustado (fine-tuning) a partir del backbone Helios-Base de BestWishYsh, que genera trayectorias de cámara largas y coherentes a partir de una imagen de entrada.

Su innovación principal es una memoria 3D híbrida anclada en surfels: combina geometría explícita de surfels 3D con texturas de keyframes históricos, rastrea correspondencias de superficie en espacio 2D, actualiza los surfels solo bajo rayos multivista consistentes y ancla la apariencia a keyframes anteriores mediante backward warping. Con ello suprime la deriva en bucle cerrado y conserva detalle fino en horizontes largos y revisiones repetidas de una misma zona.

Es relevante porque, según la model card, ocupa el puesto 3 global (76,80) en el leaderboard ORBIA v1.1 y el puesto 1 en autoconsistencia 3D (75,75) entre todos los modelos del mundo con control de cámara evaluados (35 modelos, a diciembre de 2026). El checkpoint publicado corresponde a los pesos de difusión a 50 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo con transformer de memoria densa y memoria 3D híbrida de surfels anclados en keyframes |
| Parametros totales | No disponible (el recuento de parámetros no está verificado en la información proporcionada) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible (no aplica en el sentido de ventana de texto; la generación de referencia alcanza trayectorias de 357 fotogramas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformer/, LoRA en adapter/pytorch_lora_weights.safetensors y adaptador de cámara UCPE en adapter/transformer_partial.pth); componentes compartidos del backbone Helios en model_index.json, scheduler/, tokenizer/, text_encoder/ y vae/ |

## Arquitectura y entrenamiento

WorldBind-Base es un modelo de difusión de vídeo condicionado por cámara y por imagen inicial (pipeline image-to-video). El componente principal es un transformer de memoria densa (`transformer/`) empleado para la inferencia a 50 pasos y que también sirve como inicialización del transformer durante el entrenamiento. Sobre él se aplica un LoRA específico de WorldBind-Base y un adaptador de cámara UCPE (`transformer_partial.pth`). El modelo parte del backbone Helios-Base de BestWishYsh, cuyos componentes compartidos (VAE, text encoder, tokenizer y scheduler) se leen de los repositorios WorldBind-Fast o Helios-Base.

La contribución técnica es la memoria 3D híbrida anclada en surfels: se acopla geometría explícita de surfels 3D con texturas de keyframes históricos, se rastrean correspondencias de superficie en espacio 2D, se actualizan los surfels únicamente cuando hay consistencia multivista y se ancla la apariencia a keyframes anteriores fiables mediante backward warping. Este diseño está orientado a evitar la deriva acumulada en generación en bucle cerrado y a mantener el detalle en revisiones repetidas. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. El pipeline de inferencia requiere modelos auxiliares de profundidad y correspondencia (Depth Anything DA3NESTED-GIANT-LARGE-1.1 y UFM-Base-DINOv2G-init).

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) con trayectorias de cámara controladas.
- Control explícito de cámara mediante el adaptador UCPE incluido en el checkpoint.
- Memoria 3D persistente basada en surfels para mantener coherencia geométrica y de apariencia en trayectorias largas.
- Generación de trayectorias extensas: el ejemplo incluido en el repositorio permite generar una trayectoria completa de 357 fotogramas (frente a una vista previa de 2 chunks / 65 fotogramas).
- Consistencia en revisiones repetidas (revisit consistency) de zonas ya observadas, con anclaje de apariencia a keyframes previos.
- Inferencia de profundidad y correspondencias como parte del pipeline (modelos auxiliares DA3NESTED y UFM-Base-DINOv2G).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, texto conversacional, audio ni visión de propósito general fuera del pipeline de vídeo.

## Casos de uso

- Generación de entornos 3D navegables para videojuegos y prototipado: a partir de una imagen de referencia, WorldBind-Base permite recorrer el entorno con control de cámara manteniendo coherencia de geometría y apariencia durante cientos de fotogramas, gracias a su memoria de surfels.
- Creación de vídeo cinematográfico con movimientos de cámara precisos: el adaptador UCPE permite especificar la trayectoria de cámara, útil para previsualización (previs) de planos y secuencias con continuidad espacial.
- Simulación y entrenamiento de robots o agentes embebidos: generar observaciones visuales consistentes de un entorno desde múltiples puntos de vista sirve para aumentar datos de entrenamiento con etiquetas de cámara conocidas.
- Gemelos digitales y recorridos virtuales de inmuebles o espacios: dada una imagen de una estancia, generar un recorrido con revisiones repetidas que mantengan el mobiliario y el detalle sin deriva.
- Evaluación de modelos del mundo: el checkpoint está integrado con el benchmark ORBIA v1.1 (casos como `orbia_case_0001`), por lo que sirve como referencia para medir consistencia 3D y revisita.
- Investigación en generación de vídeo de largo horizonte: el código y los pesos permiten reproducir el caso de 357 fotogramas y analizar la deriva en bucle cerrado frente a modelos sin memoria explícita.

## Benchmarks y rendimiento

| Benchmark | Resultado | Posición |
|---|---|---|
| ORBIA v1.1 (global) | 76,80 | Puesto 3 de 35 modelos evaluados (diciembre de 2026) |
| ORBIA v1.1 (autoconsistencia 3D) | 75,75 | Puesto 1 entre modelos del mundo con control de cámara |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que no aplican a un modelo de generación de vídeo.

## Requisitos de hardware

- El repositorio ocupa 59,5 GB; el tamaño exacto de pesos por componente no está disponible, por lo que no se puede estimar con fiabilidad la VRAM mínima.
- Se requiere además descargar los modelos auxiliares DA3NESTED-GIANT-LARGE-1.1 y UFM-Base-DINOv2G-init, y los componentes compartidos del backbone Helios-Base, lo que incrementa notablemente el espacio en disco y la memoria necesaria.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: la carga debe hacerse a través del repositorio de GitHub de WorldBind (`scripts/inference/run_worldbind.py` con configuración `scripts/inference/configs/base.yaml`); no es un paquete autónomo de `diffusers.DiffusionPipeline.from_pretrained`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; la inferencia de referencia emplea 50 pasos de difusión y el ejemplo admite generar 65 fotogramas (2 chunks) o la trayectoria completa de 357 fotogramas.

## Comparativa con modelos similares

| Modelo | Tipo | Memoria / control | Resultado ORBIA v1.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldBind-Base | Difusión image-to-video | Surfels anclados + control de cámara (UCPE), 50 pasos | 76,80 global / 75,75 autoconsistencia 3D | Apache 2.0 | Hugging Face (TencentARC) |
| WorldBind-Fast | Difusión image-to-video | Misma familia WorldBind, variante rápida | No disponible | Apache 2.0 (según repositorio) | Hugging Face (TencentARC) |
| Helios-Base (BestWishYsh) | Backbone de difusión de vídeo | Backbone base sin la memoria WorldBind | No disponible | No disponible | Hugging Face (BestWishYsh) |

No se dispone en la información proporcionada de resultados numéricos de modelos competidores del leaderboard ORBIA más allá de la posición relativa de WorldBind-Base.

## Limitaciones y advertencias

- El checkpoint no es un pipeline autónomo de `diffusers`: requiere el repositorio de GitHub de WorldBind, los modelos auxiliares de profundidad y correspondencia, y los componentes compartidos del backbone Helios.
- El modelo está pensado para generación de vídeo con control de cámara; no es un modelo de lenguaje y no ofrece capacidades de texto, razonamiento o tool calling.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni datos de evaluación cualitativa fuera de ORBIA.
- Riesgo de deriva y artefactos en trayectorias muy largas fuera de las condiciones evaluadas: la memoria de surfels mitiga la deriva, pero no se documentan garantías más allá de los casos de referencia (357 fotogramas).
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; conviene revisar el archivo LICENSE.txt del repositorio de GitHub.
- Los repositorios figuran con 0 descargas y 2 likes en el momento de la consulta (creado el 28 de diciembre de 2026), por lo que la comunidad y el soporte son aún incipientes.
- El ejemplo de generación de la model card aparece truncado en la documentación disponible; conviene consultar el repositorio para los parámetros completos.

## Enlaces

- Hugging Face: https://huggingface.co/TencentARC/WorldBind-Base
- Artículo arXiv: https://arxiv.org/abs/2612.47186
- Página de Daily Papers: https://huggingface.co/papers/2612.47186
- Web del proyecto: https://jarrentwu1031.github.io/WorldBind/
- Vídeo demo (YouTube): https://youtu.be/F3cvhYpTSOU
- Repositorio GitHub: https://github.com/TencentARC/WorldBind
- Licencia en GitHub: https://github.com/TencentARC/WorldBind/blob/main/LICENSE.txt
- WorldBind-Fast: https://huggingface.co/TencentARC/WorldBind-Fast
- Leaderboard ORBIA v1.1: https://orbia-bench.github.io/
- Modelo base Helios-Base: https://huggingface.co/BestWishYsh/Helios-Base
- Modelo auxiliar de profundidad: https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE-1.1
- Modelo auxiliar de correspondencias: https://huggingface.co/infinity1096/UFM-Base-DINOv2G-init
