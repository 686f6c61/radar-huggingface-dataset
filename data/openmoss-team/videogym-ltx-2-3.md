# OpenMOSS-Team/VideoGym-LTX-2.3

## Resumen

VideoGym-LTX-2.3 es un modelo de generacion de video condicionado por imagen y texto, obtenido mediante ajuste fino supervisado (SFT) de parametros completos sobre Lightricks/LTX-2.3. Lo desarrolla el equipo OpenMOSS-Team en el marco del proyecto VideoGym, cuyo objetivo es estudiar si los modelos de generacion de video pueden aprender a razonar visualmente. El checkpoint publicado corresponde a la epoca 10 de entrenamiento sobre VideoGym-Train, un conjunto de 245.884 videos de razonamiento visual procedural distribuidos en 246 tareas y 11 familias.

La relevancia del modelo es fundamentalmente cientifica: sirve como evidencia empirica de que el post-entrenamiento sobre tareas visuales familiares mejora mucho el rendimiento dentro de dominio (56,34% pass@1) pero no generaliza a patrones de tarea nuevos (0,59% en composicion, 0,61% en cross-task). El backbone es un Diffusion Transformer (DiT) conjunto de audio y video de unos 22B parametros (18.988.838.144 parametros reales en safetensors), con 48 bloques, sobre el que se actualiza unicamente el modulo transformer mientras se congelan el codificador de texto Gemma 3, los conectores multimodales, el VAE de video, el VAE de audio y el vocoder.

El modelo se distribuye en formato diffusers con las pipelines LTX2Pipeline y LTX2ImageToVideoPipeline, es compatible con el backend nativo ltx-core de VideoGym y esta pensado para experimentacion e investigacion mas que para despliegue comercial en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) conjunto audio-video, 48 bloques (`LTX2VideoTransformer3DModel`) |
| Parametros totales | 18.988.838.144 (~22B de backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt de texto e imagen, sin ventana de contexto de tokens declarada) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (segun model card) |
| Licencia | ltx-video-2-open-source-license (otra, enlazada a Lightricks/LTX-2.3) |
| Formato de pesos | safetensors (layout diffusers, pipelines `LTX2Pipeline` / `LTX2ImageToVideoPipeline`) |

## Arquitectura y entrenamiento

El modelo parte de Lightricks/LTX-2.3 (diffusers/LTX-2.3-Diffusers), un DiT conjunto de audio y video de 48 capas. El ajuste fino actualiza los 48 bloques DiT completos (4.186 tensores, ~38,0 GB en bfloat16) y mantiene congelados el codificador de texto Gemma 3, los conectores de texto multimodal, el VAE de video, el VAE de audio y el vocoder. Como las tareas de VideoGym son trayectorias de razonamiento visual silenciosas, se aplica condicionamiento de primer fotograma con probabilidad 1,0 y se desactiva la perdida de reconstruccion de audio.

El entrenamiento se ejecuto durante 10 epocas (76.840 pasos de optimizador, 7.684 pasos por epoca) sobre VideoGym-Train (245.884 videos, 246 tareas, 11 familias), con 32 GPUs NVIDIA H200 en 4 nodos de 8 GPUs mediante PyTorch FSDP (FULL_SHARD, bf16), batch global de 32, AdamW, recorte de gradiente de norma 1,0, semilla 42 y tasa de aprendizaje de 1,0e-5 a 1,0e-6 con scheduler lineal. El lienzo nativo es de 768x512 (puzzle de 512x512 centrado con bordes negros) a 24 FPS, entregado a 512x512 y 16 FPS, con 28 buckets temporales de 8k+1 fotogramas (25, 33, 41, ..., 233, 241). En inferencia se emplean 30 pasos Euler, CFG 3,0, STG 1,0 en el bloque 28, guidance rescale 0,7 y prompt negativo vacio.

## Capacidades

- Generacion de video a partir de texto (text-to-video) y de imagen (image-to-video), asi como condicionamiento conjunto imagen-texto (image-text-to-video).
- Generacion conjunta de audio y video en la arquitectura base, aunque en este checkpoint la perdida de audio esta desactivada y las tareas son silenciosas.
- Razonamiento visual procedural dentro de las tareas de VideoGym: resolucion de puzzles y trayectorias visuales con verificacion fotograma a fotograma.
- Condicionamiento por primer fotograma con probabilidad 1,0, lo que lo hace adecuado para continuacion de video desde una imagen inicial.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de agente; el "multi-step" del proyecto se refiere a grupos de tareas de razonamiento visual, no a agentes.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible.
- Vision: si, como condicionamiento visual de entrada (imagen de primer fotograma), no como comprension visual general.

## Casos de uso

- Investigacion sobre razonamiento visual en generacion de video: el modelo es el checkpoint oficial del estudio "Can Video Generation Models Really Learn to Reason?" y permite reproducir los experimentos de generalizacion en siete niveles sobre VideoGym-Test.
- Generacion image-to-video controlada: partiendo de un primer fotograma fijo, el modelo produce continuaciones de video coherentes, util para prototipos de animacion y demostraciones de sintesis condicionada.
- Evaluacion de generalizacion de modelos generativos: sirve como referencia para medir la brecha entre rendimiento en dominio (56,34% pass@1) y fuera de dominio (0,59% en composicion), informando decisiones de diseno de datasets de post-entrenamiento.
- Reproduccion de experimentos de SFT con FSDP: las configuraciones archivadas en `training_config/` permiten replicar el entrenamiento en clusters con GPUs H200 y comparar recetas.
- Benchmarking de pipelines de video: al ser compatible con diffusers y con el backend ltx-core, se puede integrar en suites de evaluacion automatizada de generacion de video.
- Estudio de sesgos de plantilla en modelos generativos: el modelo ilustra como el post-entrenamiento ajusta plantillas de tarea separadas y dependientes del ritmo, util para analizar fallos de composicion y cross-task.
- Docencia y divulgacion: ejemplo concreto de Diffusion Transformer de ~22B con codificador de texto Gemma 3 congelado para explicar arquitecturas de generacion de video.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre VideoGym-Test, evaluados a pass@1 sin reescritura de prompt por LLM/VLM externo y con verificacion de video completo fotograma a fotograma:

| Metrica | VideoGym-LTX-2.3 (epoca 10) | LTX-2.3 base |
|---|---|---|
| Pass@1 en dominio | 56,34% | 0,00% |
| Pass@1 grupo de un solo paso | 70,45% | no disponible |
| Pass@1 composicion | 0,59% | no disponible |
| Pass@1 cross-task | 0,61% | no disponible |
| Pass@1 cross-benchmark | 4,60% | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de generacion de video.

## Requisitos de hardware

- VRAM estimada para inferencia: el modulo transformer entrenable ocupa ~38,0 GB en bfloat16; el checkpoint completo en el repositorio pesa 101,3 GB, por lo que la inferencia en bfloat16 requiere del orden de 40-50 GB solo para el DiT, mas los VAEs y el codificador Gemma 3.
- GPU recomendadas: NVIDIA H200 (usadas en entrenamiento), A100 80 GB y H100 80 GB para inferencia en bf16 sin cuantizacion.
- Cabe en GPU de consumo: no de forma directa en bf16; se requeriria cuantizacion o descarga por capas, no documentada en la model card.
- Opciones de despliegue: pipelines diffusers (`LTX2Pipeline`, `LTX2ImageToVideoPipeline`) y backend nativo `ltx-core` de VideoGym (`python -m inference.backends.ltx`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuracion de inferencia usa 30 pasos Euler con CFG 3,0 y STG 1,0, lo que implica multiples evaluaciones del DiT por video generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / condicionamiento | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoGym-LTX-2.3 | ~22B (18.988.838.144) | imagen + texto, 28 buckets de 25 a 241 fotogramas | 56,34% en dominio, 0,59% composicion en VideoGym-Test | ltx-video-2-open-source-license | Hugging Face, diffusers |
| Lightricks/LTX-2.3 (base) | ~22B | imagen + texto | 0,00% pass@1 en dominio en VideoGym-Test | ltx-video-2-open-source-license | Hugging Face, diffusers |
| diffusers/LTX-2.3-Diffusers | ~22B | imagen + texto | no disponible | ltx-video-2-open-source-license | Hugging Face, diffusers |

No se dispone en la informacion proporcionada de datos de otros modelos de generacion de video comparables (por ejemplo, de la familia Wan o HunyuanVideo) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Generalizacion muy limitada: el propio estudio concluye que el modelo actua como renderizador visual y no como razonador visual; el rendimiento cae a ~0% en composicion y cross-task.
- Dependencia de plantillas de tarea: el post-entrenamiento ajusta plantillas separadas y ligadas al ritmo, lo que provoca fallos fuera de los patrones vistos en entrenamiento.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede producir contenido plausible pero incorrecto respecto a la tarea solicitada, especialmente en tareas novedosas.
- Idioma: solo se declara soporte de ingles.
- Audio: la perdida de reconstruccion de audio esta desactivada y las tareas son silenciosas; no debe esperarse salida de audio fiable de este checkpoint.
- Licencia: se rige por la ltx-video-2-open-source-license, con posibles restricciones para uso comercial; es necesario revisar el texto completo antes de cualquier despliegue productivo.
- Uso previsto: orientado a investigacion y estudios de razonamiento visual, no a produccion comercial ni a atencion al cliente.
- Requisitos de hardware elevados: ~38 GB solo para el DiT en bf16, lo que excluye GPUs de consumo sin cuantizacion no documentada.
- Sin datos publicados de sesgos especificos ni de evaluacion en benchmarks estandar de video.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMOSS-Team/VideoGym-LTX-2.3
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
- Modelo base en diffusers: https://huggingface.co/diffusers/LTX-2.3-Diffusers
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenMOSS-Team/VideoGym-Train
- Benchmark de evaluacion: https://huggingface.co/datasets/OpenMOSS-Team/VideoGym-Test
- Web del proyecto: https://videogym.github.io/VideoGym/
- Repositorio GitHub: https://github.com/VideoGym/VideoGym
- Licencia: https://huggingface.co/Lightricks/LTX-2.3/blob/main/LICENSE
- Paper en arXiv: anunciado como "Coming Soon" en la model card, sin enlace disponible.
