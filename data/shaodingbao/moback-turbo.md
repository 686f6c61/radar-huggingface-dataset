# ShaoDingBao/MoBack-Turbo

## Resumen

MoBack-Turbo es un modelo de difusion de video para reemplazo de fondos (background replacement) end-to-end, publicado por el autor ShaoDingBao como implementacion destilada del trabajo MoBack: End-to-End Video Background Replacement with Versatile Guidance (arXiv:2612.03507). Resuelve el problema de sustituir el fondo de un video preservando la identidad del primer plano, el movimiento original y una iluminacion armonizada, algo que tradicionalmente requiere pipelines de segmentacion, matting e inpainting por separado.

El modelo se construye sobre el backbone de difusion Wan2.2-T2V-A14B (arquitectura DiT de 14B parametros con dos expertos, uno de alto ruido y otro de bajo ruido) y utiliza Qwen3-VL-8B-Instruct como acondicionador multimodal (MLLM) que traduce video e instrucciones a queries para el DiT. La variante Turbo aplica destilacion determinista para reducir la inferencia a 4 pasos (2 del experto de alto ruido y 2 del de bajo ruido, con guidance = 1), lo que abarata mucho el coste frente al muestreo estandar de difusion.

Es relevante ahora porque unifica tres modos de guiado en un solo modelo (reemplazo guiado por texto, por imagenes de referencia de fondo y por propagacion de keyframes editados) y porque incluye, ademas, un acondicionador Stage-1 de text-to-video sobre Wan2.2 nativo. El repositorio pesa 65.5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) Wan2.2 con dos expertos (alto ruido y bajo ruido) + acondicionador MLLM Qwen3-VL-8B-Instruct |
| Parametros totales | 2 x 14B en los expertos DiT (alto y bajo ruido); acondicionador Qwen3-VL-8B adicional |
| Parametros activos | no disponible (no es MoE en sentido estricto; usa dos expertos DiT secuenciales) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/FP8 indicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards por experto), LoRA adapters en safetensors, configuracion JSON |

## Arquitectura y entrenamiento

MoBack-Turbo sigue un esquema MLLM-DiT: Qwen3-VL-8B-Instruct procesa el video fuente, las imagenes o keyframes de referencia y la instruccion de texto, y un query conditioner (pesos `query_ema.safetensors` con `query_contract.json`) proyecta esa representacion hacia el DiT de Wan2.2. El DiT mantiene la estructura de dos expertos de Wan2.2-T2V-A14B (alto ruido y bajo ruido), cada uno con su propio conjunto de 7 shards safetensors. Sobre esa base se aplican adaptadores LoRA Turbo emparejados por experto, inicializados a partir de lightx2v/Wan2.2-Lightning (Seko V2.0), que permiten la inferencia en 4 pasos deterministas con guidance = 1.

El entrenamiento combina destilacion por pasos (4-step deterministic distillation) con el paradigma de guiado versatil del paper: el mismo modelo aprende tres tareas (reemplazo guiado por texto, por imagenes de fondo con anclajes de frame, y por propagacion de keyframes editados). El repositorio incluye ademas un acondicionador Stage-1 de text-to-video (`stage1_t2v/`, 845 MB) compuesto por un LoRA rank-64 sobre Qwen3-VL, queries aprendibles y un conector MLP de 2 capas, entrenado por destilacion de vision y reportado con VBench Total 82.61 sobre Wan2.2-T2V-A14B nativo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF/DPO.

## Capacidades

- Reemplazo de fondo de video guiado por texto: recibe video fuente e instruccion textual y genera el video con el nuevo fondo.
- Reemplazo guiado por imagenes de referencia: acepta 1-3 imagenes de fondo junto con anclajes de frame para fijar la composicion.
- Propagacion de keyframes editados: acepta 1-3 keyframes ya editados y los propaga al resto del video manteniendo coherencia temporal.
- Preservacion de identidad del primer plano, movimiento original e iluminacion armonizada entre primer plano y nuevo fondo.
- Inferencia determinista en 4 pasos (2 alto ruido + 2 bajo ruido) con guidance = 1 en una sola GPU.
- Generacion text-to-video mediante el acondicionador Stage-1 sobre Wan2.2-T2V-A14B nativo.
- Integracion con ComfyUI mediante nodos publicados en el repositorio de codigo.
- Soporte de video-to-video como pipeline principal (pipeline_tag: video-to-video).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Postproduccion publicitaria: sustituir el fondo de un spot grabado en plato por escenarios generados o imagenes de referencia del cliente, manteniendo al actor y su movimiento intactos gracias al modo Task B con 1-3 imagenes de fondo y anclajes de frame.
- Edicion de contenido para redes sociales: cambiar el entorno de un video grabado en interior por una localizacion exterior usando solo una instruccion de texto (Task A), con 4 pasos de inferencia que permiten iterar rapidamente.
- Virtual production y previsualizacion: propagar keyframes editados manualmente (Task C) al resto del plano para generar previos coherentes antes del rodaje real.
- Creacion de material formativo: reemplazar fondos de videos corporativos por entornos neutros o de marca de forma consistente en lotes, aprovechando la preservacion de iluminacion.
- Prototipado de escenas para cine o animacion: usar el acondicionador Stage-1 de text-to-video para generar borradores de planos y despues refinar el fondo con los modos de reemplazo sobre metraje real.
- Flujos en ComfyUI para estudios pequenos: integrar los nodos publicados en un pipeline de edicion existente y aplicar reemplazo de fondo sin salir del entorno de nodos.
- Investigacion en edicion de video guiada: utilizar los tres modos de guiado como banco de pruebas para estudiar harmonizacion de iluminacion y consistencia temporal en difusion de video.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| VBench Total | 82.61 | Acondicionador Stage-1 KD T2V sobre Wan2.2-T2V-A14B nativo |

No se han publicado en la informacion disponible resultados de benchmarks del modulo de reemplazo de fondo (MMLU, HumanEval, GSM8K u otras metricas de edicion de video) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el bundle completo pesa 65.5 GB y contiene dos expertos DiT de 14B mas el MLLM Qwen3-VL-8B, por lo que la inferencia en precision nativa requiere GPUs de数据中心 (A100 80 GB, H100 80 GB) o configuraciones multi-GPU.
- El modelo declara inferencia en una sola GPU en 4 pasos, pero no especifica el minimo de VRAM; con cuantizacion no documentada no se puede confirmar su viabilidad en GPUs de consumo.
- GPUs recomendadas: A100 80 GB o H100 para ejecucion comoda; RTX 4090 (24 GB) probablemente insuficiente para el pipeline completo sin cuantizacion, dato no confirmado en la informacion.
- Opciones de despliegue: script `infer.py` (reemplazo de fondo) e `infer_t2v.py` (Stage-1 T2V) del repositorio Orange-3DV-Team/MoBack; nodos de ComfyUI; integracion con diffusers como libreria declarada.
- Dependencias externas obligatorias: descarga completa de Qwen/Qwen3-VL-8B-Instruct y de Wan-AI/Wan2.2-T2V-A14B (incluido `Wan2.1_VAE.pth`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoBack-Turbo | 2 x 14B DiT + Qwen3-VL-8B | 4 pasos deterministas, guidance 1 | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Wan2.2-T2V-A14B (base) | 2 x 14B DiT | muestreo estandar, mas pasos | no disponible en la informacion | Hugging Face |
| lightx2v/Wan2.2-Lightning | adaptadores sobre Wan2.2 | destilacion few-step | no disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparativos con otros modelos de reemplazo de fondo de video, por lo que la comparativa se limita a la relacion con los modelos base y los adaptadores de los que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el backbone Wan2.2 y el MLLM Qwen3-VL, es plausible que arrastre sesgos de esos modelos, pero no se confirma.
- Riesgo de alucinacion: al ser un modelo generativo de difusion, puede producir fondos incoherentes con la instruccion o artefactos temporales; no se documentan tasas de fallo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud maxima de video de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de Wan2.2-T2V-A14B y Qwen3-VL-8B-Instruct, cuyas licencias deben verificarse por separado antes de produccion.
- La inferencia en 4 pasos depende de los adaptadores Turbo inicializados desde lightx2v/Wan2.2-Lightning; cambios en esos adaptadores pueden alterar la calidad.
- Requiere descargar dependencias externas de gran tamano (Qwen3-VL-8B y Wan2.2-T2V-A14B) ademas del bundle de 65.5 GB, lo que eleva el coste de almacenamiento y despliegue.
- No hay datos publicados de latencia, throughput ni VRAM minima, lo que dificulta planificar capacidad en produccion.
- El repositorio tiene muy pocas descargas (11) y ningun like en el momento de la consulta, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ShaoDingBao/MoBack-Turbo
- Paper (arXiv): https://arxiv.org/abs/2612.03507
- Project page: https://orange-3dv-team.github.io/MoBack/
- Codigo, pipeline T2V y nodos ComfyUI: https://github.com/Orange-3DV-Team/MoBack
- Mirror en ModelScope: https://www.modelscope.cn/models/lalaalla/MoBack-Turbo
- Modelo base Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Adaptadores de origen: https://huggingface.co/lightx2v/Wan2.2-Lightning
