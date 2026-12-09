# XinchengTan/nsdl-7b-sft

## Resumen

NSDL 7B (SFT) es un ajuste fino supervisado del modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por Xincheng Tan y colaboradores (Ke Wang, Yining Di, Minfeng Zhu) en el contexto del articulo "NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning" (arXiv:2611.16671). El modelo esta disenado especificamente para la planificacion de tareas en entornos multi-robot, combinando percepcion visual con razonamiento simbolico dentro de una arquitectura neuro-simbolica de division del trabajo.

Se trata de un checkpoint de investigacion publicado como parte del material reproducible del paper, no de un modelo de proposito general. Hereda la arquitectura transformer multimodal de Qwen2.5-VL-7B-Instruct (vision-language model con atencion completa y ventana de contexto de 128K tokens en su version original) y anade 8.292 millones de parametros totales en pesos bfloat16. El repositorio ocupa 16,6 GB distribuidos en cuatro ficheros safetensors.

Su relevancia es acotada pero concreta: ofrece a la comunidad de robotica y planificacion multi-agente un punto de partida reproducible para experimentar con planificacion neuro-simbolica, con licencia Apache-2.0 y compatibilidad con el ecosistema transformers y text-generation-inference. No obstante, su naturaleza de checkpoint de investigacion implica que su uso en produccion generalista no esta validado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (Qwen2.5-VL) |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa imagenes y texto de forma conjunta mediante un codificador visual y un decoder de lenguaje. Sobre esta base, el autor aplica un ajuste fino supervisado (SFT) orientado a la planificacion de tareas multi-robot, siguiendo el marco NSDL (Neuro-Symbolic Division of Labor) descrito en el paper. La hipotesis del trabajo es que la division neuro-simbolica del trabajo permite repartir la carga entre componentes neuronales (percepcion, lenguaje) y simbolicos (planificacion formal, restricciones), lo que resulta adecuado para coordinar multiples robots con objetivos compartidos.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El checkpoint corresponde a la fila "NSDL 7B (SFT)" de la Tabla I del paper, a las ablaciones de la Tabla III y a la fila de transferencia entrenada en VIKI de la Tabla II. Los pesos se almacenan en bfloat16, el mismo dtype que usa el loader de evaluacion del repositorio de codigo, y se cargan mediante el codigo de `nsdl/` y el script `scripts/eval_lnsdl_agentic_viki_l2.py`.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas imagen-texto (pipeline `image-text-to-text`).
- Planificacion de tareas multi-robot dentro del marco neuro-simbolico NSDL.
- Razonamiento agentico de multiples pasos, segun el script de evaluacion `eval_lnsdl_agentic_viki_l2.py`.
- Comprension de imagenes y escenas visuales heredada de Qwen2.5-VL-7B-Instruct.
- Soporte de conversacion multi-turno mediante plantilla de chat incluida (`chat_template.json`).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de tareas en flotas de robots: el modelo recibe descripciones visuales del entorno y objetivos de alto nivel, y genera planes de accion coordinados entre varios robots, aprovechando el marco NSDL de division del trabajo.
- Investigacion en planificacion neuro-simbolica: sirve como checkpoint reproducible para replicar los resultados del paper y comparar variantes de division neuro-simbolica.
- Evaluacion agentica multi-paso: integrable en pipelines de evaluacion que requieren que el modelo razone secuencialmente sobre estados del entorno y acciones.
- Prototipado de asistentes de supervision robotica: un operador puede consultar al modelo sobre el estado de una escena captada por camaras y obtener recomendaciones de asignacion de tareas.
- Experimentos de transferencia entre entornos: la fila VIKI del paper sugiere utilidad para evaluar transferencia de planes entre dominios simulados.
- Base para ajuste fino adicional: al ser Apache-2.0 y compatible con transformers, puede reentrenarse para dominios roboticos especificos (logistica, almacenes, agricultura).
- Docencia y divulgacion: ejemplo practico de integracion de VLM con planificacion simbolica para cursos de robotica o IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper referencia tablas (Tabla I, Tabla II, Tabla III) con resultados, pero sus valores no se incluyen en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para inferencia comoda.
- En cuantizacion de 8 bits: en torno a 9-10 GB de VRAM; en 4 bits: en torno a 5-6 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090/4090 o GPUs con 12-16 GB para cuantizacion agresiva.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) en bfloat16 con margen ajustado; en 4 bits cabe en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), vLLM (compatible con arquitectura Qwen2.5-VL), llama.cpp/Ollama solo si se generan GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSDL 7B (SFT) | 8,29B | no disponible | Planificacion multi-robot | Apache-2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~8,3B | 128K (segun model card oficial) | Vision-language generalista | Apache-2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3,75B | 128K (segun model card oficial) | Vision-language generalista | Apache-2.0 | Hugging Face |
| LLaVA-OneVision-7B | ~7B | 32K (segun model card oficial) | Vision-language generalista | Apache-2.0 | Hugging Face |

La comparativa con alternativas especializadas en planificacion multi-robot no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: no esta validado para uso en produccion generalista; el autor lo publica como material reproducible del paper.
- Sesgos: no documentados en la informacion disponible; al heredar Qwen2.5-VL, puede arrastrar sesgos del corpus original de Qwen.
- Riesgo de alucinacion: presente como en cualquier VLM; en planificacion robotica, una alucinacion puede traducirse en planes invalidos o inseguros.
- Contexto e idiomas: no se especifican en la model card; no se garantiza un rendimiento multilingue optimo.
- Dependencia del codigo del autor: la evaluacion recomendada requiere el repositorio `Xincheng-Tan/NSDL` y el script `eval_lnsdl_agentic_viki_l2.py`; no se documenta un uso standalone sin ese codigo.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el rendimiento en dominios roboticos reales recae en el integrador.
- Fecha de publicacion (2026) y bajo numero de descargas (35) sugieren escasa validacion externa por la comunidad.
- No se han publicado resultados de benchmarks en la informacion disponible, lo que impide comparar su rendimiento con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/XinchengTan/nsdl-7b-sft
- Paper (arXiv): https://arxiv.org/abs/2611.16671
- Codigo: https://github.com/Xincheng-Tan/NSDL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
