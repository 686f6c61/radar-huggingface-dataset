# VisualGenMi/StepBridge-2step-LoRA

## Resumen

StepBridge-2step-LoRA es un paquete de pesos publicado por VisualGenMi que agrupa siete estudiantes de destilación de difusión para generación texto-a-vídeo, capaces de producir vídeo en solo dos pasos de muestreo (2 NFE). Los adaptadores se construyen sobre los backbones Wan2.1 de Wan-AI, en variantes de 1.3B y 14B parámetros, y se derivan de métodos de destilación existentes (SMD, DMD, DMD2, ADV y rCM) unificados bajo el marco StepBridge, presentado en el paper arXiv:2612.12794.

Cada directorio del repositorio contiene un adaptador LoRA independiente más un fichero `stepbridge_config.json` que indica al código de inferencia qué backbone, sampler y convención de embeddings debe aplicarse. La propuesta resuelve el coste computacional de la generación de vídeo por difusión, que normalmente requiere decenas de pasos de denoising: aquí se reduce a 2 pasos sin módulos auxiliares en inferencia, manteniendo resolución 480×832, 81 fotogramas a 16 fps.

El repositorio ocupa 8.4 GB en total y se distribuye bajo licencia CC BY-NC-SA 4.0, lo que restringe el uso comercial. Es relevante para investigadores que quieran evaluar o reproducir destilación de difusión en vídeo con distintos algoritmos sobre una misma base arquitectónica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre backbones de difusión Wan2.1 (transformer de difusión para texto-a-vídeo) |
| Parametros totales | No disponible (depende del backbone: 1.3B o 14B en Wan2.1; los LoRA añaden un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión texto-a-vídeo, no LLM; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (se mencionan pesos en bf16 para los backbones convertidos; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | No disponible (los prompts se proporcionan en inglés en los ejemplos; el modelo es texto-a-vídeo y no declara cobertura lingüística) |
| Licencia | CC BY-NC-SA 4.0 (no comercial, compartir igual) |
| Formato de pesos | safetensors (LoRA + `stepbridge_config.json`; los backbones convertidos se exportan a `.safetensors` en bf16) |

## Arquitectura y entrenamiento

Los siete estudiantes son adaptadores LoRA destilados mediante StepBridge, un marco que unifica supervisión de trayectoria y de distribución para generación de difusión en dos pasos. Cada estudiante se apoya en un backbone Wan2.1 (1.3B o 14B) y se obtiene a partir de un método de destilación concreto: SMD (sobre Wan2.1 base), DMD y DMD2 (sobre bridges de 4 pasos alojados en VisualGenMi/StepBridge-4step-bridge), ADV y rCM (sobre checkpoints oficiales de 4 pasos de sus autores, convertidos con `tools/convert_backbone.py`).

La inferencia emplea un sampler Euler sin CFG (classifier-free guidance) en 2 pasos sobre la rejilla de rectified flow con shift 5.0. Los estudiantes no añaden módulos auxiliares en inferencia. El resultado son vídeos de 81 fotogramas a 480×832 y 16 fps. Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; al tratarse de destilación de difusión, el entrenamiento se basa en los backbones preentrenados y en las trayectorias generadas por los profesores, no en un corpus textual documentado aquí.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en 2 pasos de muestreo (2 NFE).
- Salida de vídeo de 81 fotogramas a 480×832 y 16 fps.
- Muestreo Euler sin CFG sobre rectified flow (shift 5.0).
- Siete variantes de destilación intercambiables (SMD, DMD, DMD2, ADV, rCM) sobre backbones Wan2.1 de 1.3B y 14B.
- Compatibilidad con el código de inferencia del repositorio StepBridge (`infer.py`) y con `diffusers`, `transformers`, `safetensors`, `huggingface_hub`, `av` y `ftfy`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking (no aplica a un modelo de difusión texto-a-vídeo).
- Capacidades multilingües: no disponibles; los ejemplos de prompt están en inglés.

## Casos de uso

- Investigación en destilación de difusión: comparar SMD, DMD, DMD2, ADV y rCM bajo un mismo marco (StepBridge) sobre Wan2.1, usando los siete adaptadores como puntos de partida reproducibles.
- Generación rápida de clips de 81 fotogramas a 480×832: útil para prototipado de vídeo corto en 2 NFE, reduciendo el coste frente a samplers de decenas de pasos.
- Evaluación académica de trade-offs calidad-pasos: los estudiantes de 1.3B (0.7 GB por adaptador) permiten barridos experimentales en GPU de gama media; los de 14B (2.3 GB) para comparar escalado.
- Integración en pipelines de `diffusers`: al ser LoRA sobre backbones Wan2.1 estándar, se pueden cargar con el código de inferencia del repositorio y combinarse con prompts en inglés para pruebas automatizadas.
- Reproducción de resultados del paper: el repositorio incluye configuración (`stepbridge_config.json`) y scripts para descargar backbones y convertir checkpoints oficiales de ADV y rCM.
- Docencia y demostraciones: el ejemplo mínimo (`infer.py --prompt "A red kite flying over a green field."`) sirve para ilustrar destilación de difusión en vídeo con un único comando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, los adaptadores LoRA ocupan 0.7 GB (1.3B) o 2.3 GB (14B), pero el backbone Wan2.1 debe cargarse además en memoria (tamaño del backbone no indicado en la información proporcionada).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del backbone (1.3B o 14B) y de la precisión usada (bf16 en los backbones convertidos).
- Opciones de despliegue: código de inferencia propio del repositorio StepBridge (`infer.py`) con `torch`, `diffusers`, `transformers`, `safetensors`, `huggingface_hub`, `av` y `ftfy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles; el muestreo es de 2 NFE sin CFG, lo que reduce el número de evaluaciones del modelo frente a samplers multi-paso, pero no se publican cifras de tiempo por vídeo.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Pasos (NFE) | Tamano adaptador | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| StepBridge-2step-LoRA (SMD/DMD/DMD2/ADV/rCM) | LoRA de destilación texto-a-vídeo | Wan2.1 1.3B / 14B | 2 | 0.7 GB / 2.3 GB | CC BY-NC-SA 4.0 | Hugging Face (VisualGenMi) |
| StepBridge-4step-bridge | Bridges de 4 pasos | Wan2.1 1.3B / 14B | 4 | No disponible | No disponible | Hugging Face (VisualGenMi) |
| ADV (oficial) | Generador destilado 4 pasos | Wan2.1 1.3B | 4 | No disponible | No disponible | Hugging Face (adaptive-video-distillation/ADV) |
| rCM (oficial) | Checkpoint destilado 4 pasos | Wan2.1 1.3B (480p) | 4 | No disponible | No disponible | Hugging Face (worstcoder/Wan) |

La comparativa se limita a los métodos de destilación citados en la model card; no se dispone de datos de benchmarks ni de otros modelos texto-a-vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir igual; revisar implicaciones antes de cualquier despliegue productivo.
- Los estudiantes DMD y DMD2 son LoRA relativos a sus bridges de 4 pasos; fusionarlos sobre el Wan base mezcla dos conjuntos de pesos y produce un modelo incorrecto.
- Los estudiantes ADV y rCM requieren descargar los checkpoints oficiales de sus autores y convertirlos con `tools/convert_backbone.py`; no se redistribuyen en este repositorio.
- Resolución y duración fijas en los ejemplos (480×832, 81 fotogramas, 16 fps); no se documenta soporte para otras configuraciones.
- Idioma: no se declara cobertura multilingüe; los ejemplos usan prompts en inglés.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un modelo de difusión de vídeo, los riesgos se refieren a fidelidad prompt-vídeo y sesgos del dataset de entrenamiento del backbone, no detallados aquí.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documentan cuantizaciones ni requisitos de VRAM explícitos, lo que dificulta planificar despliegues en hardware concreto.

## Enlaces

- Hugging Face: https://huggingface.co/VisualGenMi/StepBridge-2step-LoRA
- Paper: https://arxiv.org/abs/2612.12794
- Project page: https://pixctrol.github.io/StepBridge/
- Código: https://github.com/PixCtrol/StepBridge
- Bridges de 4 pasos: https://huggingface.co/VisualGenMi/StepBridge-4step-bridge
- SMD: https://github.com/zjwfufu/SMD
- DMD: https://doi.org/10.48550/arXiv.2311.18828
- DMD2: https://tianweiy.github.io/dmd2/
- ADV: https://adaptive-video-distillation.github.io/ y https://huggingface.co/adaptive-video-distillation/ADV
- rCM: https://research.nvidia.com/labs/dir/rcm y https://huggingface.co/worstcoder/Wan
- Backbones Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers y https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
- Licencia: https://creativecommons.org/licenses/by-nc-sa/4.0/
