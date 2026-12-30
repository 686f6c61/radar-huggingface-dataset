# niuhw649/IVT-Guard

## Resumen

IVT-Guard es un modelo de deteccion de contenido generado por IA que cubre tres modalidades en un unico checkpoint: imagen, video y texto. Lo desarrolla el usuario niuhw649 y se publica bajo licencia Apache 2.0 con el identificador `niuhw649/IVT-Guard`. Su funcion no es solo clasificar, sino acompanar cada prediccion con una explicacion estructurada de las pistas forenses (artifact cues) que sustentan el veredicto, que termina en una etiqueta `real` o `fake`.

El modelo se distribuye en tres variantes de backbone, todas de aproximadamente 8 a 9 mil millones de parametros: Qwen3-VL-8B-Instruct, InternVL3.5-8B y GLM-4.6V-Flash (9B). Cada backbone tiene dos checkpoints, uno tras ajuste fino supervisado (A2E-SFT) y otro tras optimizacion con refuerzo (EVC-GRPO), que es el recomendado para inferencia. El repositorio completo ocupa 116,6 GB e incluye los encoders visuales compartidos y modulos de fusion especificos para imagen y video.

Es relevante porque unifica la deteccion forense multimodal con razonamiento explicito mediante tecnicas de RL verificable, lo que permite auditar el motivo de la decision en lugar de obtener una puntuacion opaca. Las visitas son escasas (38 descargas y 1 like en el momento de la consulta) y el modelo depende de codigo personalizado con `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder de vision doble (CLIP ViT-L/14 y PE-Core-L14 a 336 px) y backbone VLM; modulos de fusion SPA (imagen) y TPA (video) |
| Parametros totales | No disponible de forma explicita; backbones de 8B (Qwen3-VL-8B, InternVL3.5-8B) y 9B (GLM-4.6V-Flash) mas encoders y modulos de fusion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16) |
| Idiomas soportados | No disponibles (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone mezclado en `huggingface/`) y ficheros PyTorch `.pt` para los modulos de fusion (`clip_fusion.pt`, `pe_fusion.pt`) |

## Arquitectura y entrenamiento

IVT-Guard se construye sobre tres backbones VLM distintos (Qwen3-VL-8B-Instruct, InternVL3.5-8B y GLM-4.6V-Flash 9B), a los que se anaden dos encoders visuales dedicados: CLIP ViT-L/14 y PE-Core-L14, ambos a 336 pixeles. Para imagenes se aplica un Spatial Perceptual Amplifier (SPA) que extrae caracteristicas de artefactos; para video se aplica un Temporal Perceptual Amplifier (TPA) sobre ocho fotogramas muestreados uniformemente, incorporando sus marcas de tiempo en el prompt. Las entradas de texto prescinden de los encoders visuales.

El entrenamiento se divide en tres etapas: Artifact-Aware Pre-training (AAP), que entrena los encoders visuales compartidos por los seis checkpoints; Artifact-to-Evidence Supervised Fine-Tuning (A2E-SFT), que ensena a mapear pistas forenses a evidencia explicita; y Evidence-Verdict Consistency Group Relative Policy Optimization (EVC-GRPO), un RL con recompensas que premian la consistencia entre la evidencia descrita y el veredicto final. La salida es una explicacion estructurada seguida de etiquetas `answer` con el valor `real` o `fake`. No se documentan en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset, mas alla de la referencia a IVT-Set.

## Capacidades

- Deteccion binaria de contenido generado por IA (`real` / `fake`) en imagen, video y texto.
- Generacion de explicaciones forenses estructuradas con las pistas de artefacto que fundamentan el veredicto.
- Procesamiento de video mediante muestreo de ocho fotogramas con marcas de tiempo en el prompt.
- Procesamiento de secuencias de fotogramas con marca temporal.
- Modo de razonamiento con etiquetas think, segun la model card.
- Inferencia en Python con Hugging Face Transformers y con vLLM (`backend="vllm"`).
- Servido online mediante un servidor FastAPI incluido que expone `POST /detect` con `multipart/form-data` (campo `image`, `video` o `text`).
- Capacidades multilingues: no disponibles de forma declarada.

## Casos de uso

- Moderacion de plataformas: verificar automaticamente imagenes y videos subidos por usuarios y obtener, ademas de la etiqueta, una justificacion auditable de cada rechazo.
- Verificacion periodistica: someter material audiovisual recibido por redaccion a un analisis forense que documente las pistas visuales detectadas antes de publicar.
- Proteccion frente a desinformacion: clasificar clips virales con fotogramas temporizados para distinguir contenido sintetico de grabaciones reales.
- Deteccion de fraude documental por imagen: analizar capturas y fotografias de documentos con el modulo SPA para senalar artefactos de sintesis.
- Deteccion de texto generado: filtrar articulos o resenas producidas por modelos de lenguaje usando la rama de texto, que no requiere encoders visuales.
- Integracion en pipelines de confianza y seguridad: desplegar el servidor FastAPI o vLLM y consumir `POST /detect` desde sistemas de revision previa a la publicacion.
- Evaluacion comparativa de generadores: medir la detectabilidad de salidas de distintos modelos generativos con un unico detector y seis variantes de backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entorno de referencia del autor: Linux, Python 3.12 y una unica GPU NVIDIA H100 de 80 GB.
- La inferencia exige una GPU CUDA con soporte BF16.
- VRAM estimada: no disponible de forma explicita; con backbones de 8-9B en BF16 mas los encoders visuales y modulos de fusion, el entorno validado es el H100 de 80 GB.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: Hugging Face Transformers (`AutoModel.from_pretrained` con `trust_remote_code=True`), vLLM 0.18.0 en modo offline y en modo servidor, y servidor FastAPI integrado con `model.serve()` en `127.0.0.1:8000`.
- Dependencias fijadas: `torch==2.10.0`, `torchvision==0.25.0`, `transformers==4.57.1`, `huggingface-hub>=0.36,<1`, `openai-clip==1.0.1`, `numpy>=2,<2.3`, `Pillow>=10`, `opencv-python-headless>=4.10`.
- Latencia y throughput: no disponibles. La model card advierte de que las predicciones y explicaciones pueden diferir entre Transformers y vLLM para la misma entrada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de deteccion comparables en la informacion disponible. La comparativa se limita a los tres backbones que ofrece el propio modelo:

| Backbone | Parametros | Checkpoints disponibles | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct | 8B | A2E-SFT y EVC-GRPO | no disponible | Apache-2.0 (IVT-Guard) | HF: niuhw649/IVT-Guard |
| InternVL3.5-8B | 8B | A2E-SFT y EVC-GRPO | no disponible | Apache-2.0 (IVT-Guard) | HF: niuhw649/IVT-Guard |
| GLM-4.6V-Flash | 9B | A2E-SFT y EVC-GRPO | no disponible | Apache-2.0 (IVT-Guard) | HF: niuhw649/IVT-Guard |

Rendimiento comparativo entre los tres backbones: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion en las explicaciones forenses: la propia salida combina evidencia textual y veredicto, por lo que una explicacion puede resultar plausible sin estar sustentada; conviene tratar la etiqueta como senal y no como prueba definitiva.
- Requiere codigo personalizado: la ejecucion necesita `trust_remote_code=True`; la model card pide revisar el codigo del modelo antes de activarlo.
- Discrepancias entre backends: las predicciones y explicaciones pueden variar entre Transformers y vLLM para la misma entrada.
- Contexto e idiomas: no se documentan la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial con obligaciones de atribucion; el repo pesa 116,6 GB, por lo que conviene seleccionar un unico backbone y etapa.
- Metadatos incompletos: el pipeline de Hugging Face no esta disponible y los idiomas no aparecen declarados.
- Madurez: 38 descargas y 1 like; no hay benchmarks publicados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/niuhw649/IVT-Guard
- Paper: https://arxiv.org/abs/2609.33585
- Codigo: https://github.com/nhw649/IVT-Guard
- Documentacion de entrenamiento (EVC-GRPO): https://github.com/nhw649/IVT-Guard/blob/main/docs/training.md#3-evc-grpo
- Dataset: https://huggingface.co/datasets/niuhw649/IVT-Set
- Encoders visuales AAP: https://huggingface.co/niuhw649/IVT-Guard/tree/main/aap
- Checkpoint Qwen3-VL-8B A2E-SFT: https://huggingface.co/niuhw649/IVT-Guard/tree/main/qwen3_vl_8b/a2e_sft
- Checkpoint Qwen3-VL-8B EVC-GRPO: https://huggingface.co/niuhw649/IVT-Guard/tree/main/qwen3_vl_8b/evc_grpo
- Checkpoint InternVL3.5-8B A2E-SFT: https://huggingface.co/niuhw649/IVT-Guard/tree/main/internvl3_5_8b/a2e_sft
- Checkpoint InternVL3.5-8B EVC-GRPO: https://huggingface.co/niuhw649/IVT-Guard/tree/main/internvl3_5_8b/evc_grpo
- Checkpoint GLM-4.6V-Flash A2E-SFT: https://huggingface.co/niuhw649/IVT-Guard/tree/main/glm4_6v_flash_9b/a2e_sft
- Checkpoint GLM-4.6V-Flash EVC-GRPO: https://huggingface.co/niuhw649/IVT-Guard/tree/main/glm4_6v_flash_9b/evc_grpo
- Backbones: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct, https://huggingface.co/OpenGVLab/InternVL3_5-8B, https://huggingface.co/zai-org/GLM-4.6V-Flash
