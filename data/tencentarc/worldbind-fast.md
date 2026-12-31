# TencentARC/WorldBind-Fast

## Resumen

WorldBind-Fast es la variante destilada y de pocos pasos de WorldBind (*Surfel-Anchored Memory for Persistent World Generation*), un modelo generativo de vídeo condicionado por cámara que actúa como world model: recibe una imagen y una trayectoria de cámara y genera una secuencia de vídeo coherente a lo largo de horizontes largos y de múltiples revisiones de la misma escena. Lo desarrolla TencentARC y se distribuye en Hugging Face bajo licencia Apache 2.0, con `pipeline_tag` `image-to-video` y librería `diffusers` (aunque no es un pipeline autónomo de `from_pretrained`, como advierte la propia model card).

Su aportación técnica es una memoria 3D híbrida anclada a surfels: combina geometría explícita de surfels 3D con texturas de keyframes históricos. El modelo rastrea correspondencias de superficie en espacio 2D, actualiza los surfels solo bajo rayos multivista consistentes y ancla la apariencia a keyframes anteriores mediante *backward warping*. Con ello se suprime la deriva en bucle cerrado y se preservan detalles finos en trayectorias largas y en revisiones repetidas.

Se publica el 28 de diciembre de 2026, con una actualización el 31 de diciembre de 2026, y declara el puesto número 3 global (76,80) y el número 1 en autoconsistencia 3D entre modelos de mundo con control de cámara (75,75) en el leaderboard ORBIA v1.1, sobre 35 modelos evaluados. Es relevante ahora porque el control de cámara persistente y la consistencia multi-revisita son los cuellos de botella principales de los world models de vídeo, y este checkpoint ofrece los pesos ya destilados y fusionados para inferencia en pocos pasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de vídeo difusivo tipo transformer (backbone Helios), con memoria 3D híbrida de surfels anclada a keyframes; etapa de destilación DMD (DMD-distilled) y adaptador de cámara UCPE |
| Parámetros totales | no disponible (el recuento de parámetros del repositorio no está verificado; el tamaño del repo es de 88,6 GB) |
| Parámetros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformer pre-fusionado, LoRA de identidad destilada, `transformer_partial.pth` para el adaptador UCPE, `dmd_timestep_contract.json`, más `model_index.json`, scheduler, tokenizer, text encoder y VAE del backbone Helios) |

## Arquitectura y entrenamiento

El modelo parte del backbone Helios (`BestWishYsh/Helios-Base`) y sobre él implementa la memoria de surfels anclada. El repositorio empaqueta un transformer denso ya fusionado (`transformer/`) que integra las etapas Base e Identity-Mid, por lo que no hace falta fusionar LoRA manualmente. El directorio `adapter/` contiene un LoRA `Identity-DMD` destilado (`pytorch_lora_weights.safetensors`), el adaptador de cámara UCPE (`transformer_partial.pth`) y un contrato de pasos de tiempo verificado (`dmd_timestep_contract.json`). Se incluyen además `model_index.json`, `scheduler/`, `tokenizer/`, `text_encoder/` y `vae/` para que la inferencia Fast funcione de forma autónoma sin descargar el modelo base, y pesos opcionales de inicialización (`repencoder/`, `ucpe_init/`) para entrenar WorldBind-Base desde cero. El repo incorpora `SHA256SUMS` con checksums de todos los ficheros empaquetados.

El mecanismo de memoria funciona en tres pasos: seguimiento de correspondencias de superficie en 2D entre fotogramas, actualización de surfels 3D solo cuando los rayos son consistentes desde múltiples vistas, y anclaje de apariencia a keyframes fiables anteriores mediante *backward warping*. La variante Fast es una destilación por DMD que reduce la inferencia a pocos pasos. En la model card no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el paper asociado es arXiv:2612.47186.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) con control explícito de trayectoria de cámara.
- World model persistente: mantiene la coherencia de la escena a lo largo de trayectorias largas (la demo incluida llega a 357 fotogramas) y en revisiones repetidas de la misma zona.
- Memoria 3D híbrida surfel + keyframes históricos, orientada a suprimir la deriva acumulada en generación en bucle cerrado.
- Generación en pocos pasos gracias a la destilación DMD, con un contrato de pasos de tiempo específico (`dmd_timestep_contract.json`).
- Control de cámara mediante el adaptador UCPE y trayectorias definidas en un manifiesto (`manifest.json`) junto con assets de ejemplo.
- Generación por *chunks*: la inferencia admite limitar el número de bloques (`--max-chunks`) para vistas previas, por ejemplo 2 chunks equivalen a 65 fotogramas.
- Salida de métricas de consistencia en revisitas cuando se genera la trayectoria completa, integrables con el benchmark ORBIA.
- Capacidades de texto, razonamiento, código, tool calling, agentes o multilingüismo: no disponibles (es un modelo de generación de vídeo, no un LLM de propósito general).

## Casos de uso

- Exploración interactiva de escenas 3D a partir de una sola imagen: generar un recorrido de cámara controlado sobre una foto o render para prototipar visualizaciones de entornos antes de construir geometría real, aprovechando la memoria de surfels para que los objetos vuelvan a aparecer consistentes al revisitar zonas.
- Previsualización de trayectorias de cámara en producción audiovisual: validar movimientos de cámara sobre un *plate* fotográfico antes del rodaje o del render, con generación en pocos pasos que permite iterar rápido sobre varias trayectorias.
- Generación de vídeo de mundo para videojuegos y simuladores ligeros: producir *backdrops* reproducibles y coherentes con la posición de cámara, útil para secuencias de fondo que deben mantener detalle fino en planos largos.
- Evaluación comparativa de world models: usar el checkpoint como referencia en pipelines de benchmarking tipo ORBIA, donde la trayectoria completa permite calcular métricas de consistencia en revisitas.
- Investigación en *novel view synthesis* y consistencia temporal: servir de base para estudiar la deriva en bucle cerrado y comparar estrategias de memoria 3D, ya que el repo expone pesos de inicialización (`repencoder/`, `ucpe_init/`) para reentrenar la variante Base.
- Creación de demostraciones y prototipos con control de cámara: generar clips cortos (por ejemplo los 65 fotogramas de 2 chunks) para probar guiones, encuadres y transiciones sin infraestructura de render 3D.
- Pipeline de datos sintéticos para visión por computador: recorridos de cámara largos y consistentes sobre una escena de partida, con anclaje a keyframes para reducir artefactos de apariencia entre fotogramas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al leaderboard ORBIA v1.1 (35 modelos evaluados, a diciembre de 2026):

| Benchmark | Métrica | Resultado | Posición |
|---|---|---|---|
| ORBIA v1.1 | Global (Overall) | 76,80 | #3 entre 35 modelos |
| ORBIA v1.1 | Autoconsistencia 3D | 75,75 | #1 entre modelos de mundo con control de cámara |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; dichos benchmarks no aplican a un modelo de generación de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 88,6 GB, pero el recuento de parámetros no está verificado y no se debe inferir de ese dato ni del tamaño de los pesos.
- GPU recomendadas: no disponible. No se especifican GPU concretas (A100, H100, RTX 4090, etc.) en la información disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (88,6 GB) sugiere que no es un modelo ligero, pero no hay datos verificados para afirmar en qué tarjetas cabe.
- Opciones de despliegue: la model card indica explícitamente que el checkpoint se carga a través del repositorio de WorldBind (`scripts/inference/run_worldbind.py`, con `--model fast`, `--config scripts/inference/configs/fast.yaml`, `--base-model`, `--transformer` y `--checkpoint ./models/WorldBind-Fast/adapter`) y que **no** es un paquete autónomo de `diffusers.DiffusionPipeline.from_pretrained`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son vías habituales para modelos difusivos de vídeo.
- Dependencias adicionales de inferencia: hay que descargar también `depth-anything/DA3NESTED-GIANT-LARGE-1.1` y `infinity1096/UFM-Base-DINOv2G-init` (config.json y model.safetensors) además de los pesos de WorldBind-Fast.
- Latencia y throughput estimados: no disponibles, aunque la destilación DMD está orientada a reducir el número de pasos y permitir inferencia en pocos pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldBind-Fast (este) | no disponible | no disponible (demo de 357 fotogramas) | ORBIA v1.1: 76,80 global (#3), 75,75 autoconsistencia 3D (#1 en control de cámara) | Apache 2.0 | Hugging Face: TencentARC/WorldBind-Fast; requiere repo WorldBind |
| WorldBind-Base | no disponible | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face: TencentARC/WorldBind-Base (mencionado en la model card) |
| Helios-Base (`BestWishYsh/Helios-Base`) | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face; backbone sobre el que se construye WorldBind-Fast |
| Otros modelos de mundo con control de cámara evaluados en ORBIA | no disponible | no disponible | Evaluados junto a WorldBind en ORBIA v1.1 (35 modelos); resultados individuales no incluidos en la información | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que el checkpoint **no** es un `diffusers.DiffusionPipeline.from_pretrained` autónomo: hay que cargarlo mediante `scripts/inference/run_worldbind.py` del repositorio GitHub de WorldBind y seguir su configuración de entorno. Cualquier intento de carga directa fallará.
- Son necesarios modelos auxiliares externos (`depth-anything/DA3NESTED-GIANT-LARGE-1.1` y `infinity1096/UFM-Base-DINOv2G-init`) además de los pesos; no se listan cuantizaciones oficiales, por lo que el consumo de memoria depende del *setup* completo.
- Los ficheros `adapter/transformer_partial.pth` y `dmd_timestep_contract.json` implican un acoplamiento estricto a los pasos de tiempo y al adaptador UCPE verificados; usar otros schedulers o número de pasos puede degradar los resultados.
- Los datos de parámetros, contexto, idiomas y benchmarks están parcialmente ausentes en la información disponible; no se han publicado métricas de calidad visual, FVD ni latencias en la documentación revisada.
- El modelo es un generador de vídeo condicionado por cámara: no debe esperarse de él texto, razonamiento, código ni tool calling. Las etiquetas de idioma no están disponibles y la salida es visual, no textual.
- Riesgos típicos de modelos generativos de vídeo: contenido visual inventado o incoherente, artefactos en objetos o superficies poco observadas y deriva residual si la trayectoria de cámara se aleja mucho de las zonas ancoradas; la propia memoria de surfels mitiga, pero no elimina, estos fenómenos.
- Sesgos y datos de entrenamiento: no se documentan la composición del dataset ni posibles sesgos demográficos o de escena. Las capacidades declaradas de consistencia se miden frente al benchmark ORBIA v1.1 de TencentARC, por lo que conviene validarlas con datos propios.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos; no obstante, revisar las licencias y restricciones de los modelos auxiliares de profundidad y de características (`DA3NESTED-GIANT-LARGE-1.1`, `UFM-Base-DINOv2G-init`) antes de desplegar en producción.
- No hay datos de cuantización, latencia ni requisitos de VRAM, por lo que el coste de despliegue debe medirse empíricamente antes de planificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TencentARC/WorldBind-Fast
- Paper (arXiv): https://arxiv.org/abs/2612.47186
- Página del paper en Hugging Face Papers: https://huggingface.co/papers/2612.47186
- Repositorio GitHub: https://github.com/TencentARC/WorldBind
- Web del proyecto: https://jarrentwu1031.github.io/WorldBind/
- Vídeo demo: https://youtu.be/F3cvhYpTSOU
- Leaderboard ORBIA v1.1: https://orbia-bench.github.io/
- Variante Base: https://huggingface.co/TencentARC/WorldBind-Base
- Modelo base: https://huggingface.co/BestWishYsh/Helios-Base
- Representación de profundidad requerida: https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE-1.1
- Inicialización de características requerida: https://huggingface.co/infinity1096/UFM-Base-DINOv2G-init
- Licencia: https://github.com/TencentARC/WorldBind/blob/main/LICENSE.txt
