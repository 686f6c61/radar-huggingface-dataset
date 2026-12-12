# professorf/SmolVLM2-2.2B-Instruct-gguf

## Resumen

SmolVLM2-2.2B-Instruct es un modelo multimodal ligero desarrollado por Hugging Face, disenado para analizar contenido de video, imagenes y texto y generar respuestas textuales. Esta ficha concreta corresponde al repositorio `professorf/SmolVLM2-2.2B-Instruct-gguf`, una publicacion de pesos en formato GGUF realizada por Nick V. Flor (ProfessorF) con fines de reproducibilidad de investigacion, derivada del modelo original `HuggingFaceTB/SmolVLM2-2.2B-Instruct`.

La arquitectura se basa en Idefics3, con un total de 1.812.563.968 parametros reales en safetensors. Su propuesta de valor es ofrecer capacidades de comprension de video e imagen con un consumo de VRAM muy contenido (5,2 GB para inferencia de video segun la model card), lo que lo hace apto para despliegue en dispositivos con recursos limitados y en el borde (edge).

Es relevante ahora porque cubre el hueco de los modelos multimodales pequenos que pueden ejecutarse en GPU de consumo y entornos on-device, manteniendo un rendimiento competitivo en benchmarks de video como Video-MME (52,1), MLVU (55,2) y MVBench (46,27). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Idefics3 (multimodal transformer) |
| Parametros totales | 1.812.563.968 (1,81 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes no detalladas en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors disponible en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Idefics3, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar entradas intercaladas de texto, imagen y video. Permite intercalar libremente texto y archivos multimedia, lo que habilita tareas como captioning, respuesta a preguntas visuales y narracion a partir de contenido visual. No soporta generacion de imagen ni de video.

El entrenamiento del modelo base original empleo un conjunto amplio de datasets multimodales, entre ellos HuggingFaceM4/the_cauldron, HuggingFaceM4/Docmatix, lmms-lab/LLaVA-OneVision-Data, lmms-lab/M4-Instruct-Data, HuggingFaceFV/finevideo, MAmmoTH-VL/MAmmoTH-VL-Instruct-12M, lmms-lab/LLaVA-Video-178K, orrzohar/Video-STaR, Mutonix/Vript, TIGER-Lab/VISTA-400K, Enxin/MovieChat-1K_train, ShareGPT4Video/ShareGPT4Video. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. El repositorio de ProfessorF es una cuantizacion GGUF del modelo base, no un reentrenamiento.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text) y de video (video-text-to-text).
- Respuesta a preguntas visuales (VQA) sobre imagenes unicas, multiples imagenes y videos.
- Descripcion y captioning de contenido visual.
- Transcripcion de texto presente en imagenes (OCR), con 72,9 en OCRBench.
- Razonamiento matematico y cientifico sobre contenido visual (MathVista 51,5; ScienceQA 90).
- Comprension de graficos y documentos (ChartQA 68,84; DocVQA 79,98).
- Entrada multimodal intercalada: texto e imagenes o video en cualquier orden.
- Soporte conversacional mediante plantillas de chat.
- Capacidad multilingue limitada al ingles.
- No soporta generacion de imagen ni de video.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Analisis de video on-device: el modelo procesa videos y responde preguntas sobre su contenido con solo 5,2 GB de VRAM, lo que permite integrarlo en dispositivos con GPU modesta para tareas de vigilancia, resumen de grabaciones o indexacion de archivos audiovisuales.
- Accesibilidad visual: descripcion automatica de imagenes y videos para personas con discapacidad visual, generando narraciones textuales en tiempo real gracias a su baja huella de memoria.
- Extraccion de texto de documentos: uso de OCR y comprension de documentos (DocVQA 79,98, OCRBench 72,9) para digitalizar facturas, formularios o capturas y convertirlos en datos estructurados.
- Comprension de graficos en informes: interpretacion de ChartQA para responder preguntas sobre tendencias y valores en graficos de negocio o cientificos.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes o fotogramas de video en pipelines de revision, aprovechando el bajo coste de inferencia.
- Asistencia educativa: resolucion de problemas matematicos y cientificos a partir de fotografias de enunciados (MathVista 51,5, ScienceQA 90) en aplicaciones de tutoria.
- Prototipado rapido en investigacion: la publicacion GGUF de ProfessorF esta pensada para reproducibilidad, facilitando experimentos con llama.cpp u otros runners GGUF sin depender de infraestructura pesada.

## Benchmarks y rendimiento

Evaluacion de vision (model card del modelo base):

| Modelo | MathVista | MMMU | OCRBench | MMStar | AI2D | ChartQA_Test | ScienceQA | TextVQA Val | DocVQA Val |
|---|---|---|---|---|---|---|---|---|---|
| SmolVLM2 2.2B | 51,5 | 42 | 72,9 | 46 | 70 | 68,84 | 90 | 73,21 | 79,98 |
| SmolVLM 2.2B | 43,9 | 38,3 | 65,5 | 41,8 | 84,5 | 71,6 | 84,5 | 72,1 | 79,7 |

Evaluacion de video:

| Tamano | Video-MME | MLVU | MVBench |
|---|---|---|---|
| 2.2B | 52,1 | 55,2 | 46,27 |
| 500M | 42,2 | 47,3 | 39,73 |
| 256M | 33,7 | 40,6 | 32,7 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,2 GB de RAM de GPU para inferencia de video en bfloat16, segun la model card del modelo base.
- En cuantizacion GGUF (formatos de 4-8 bits), la huella puede reducirse adicionalmente, aunque no se detallan tamanos exactos por variante en la informacion disponible.
- GPU recomendadas: tarjetas de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores pueden alojar el modelo con holgura; tambien es viable en RTX 4090 y en GPU de datacenter (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, gracias a su tamano de 1,81 B de parametros y los 5,2 GB de VRAM requeridos para video.
- Opciones de despliegue: transformers (con flash-attn y num2words), llama.cpp y runners compatibles con GGUF, Ollama y vLLM (para el modelo base en safetensors). Para video se requiere la libreria decord en el flujo de transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Video-MME | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM2 2.2B | 1,81 B | No disponible | 52,1 | Apache 2.0 | Hugging Face |
| SmolVLM 2.2B | 2,2 B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| SmolVLM2 500M | 0,5 B | No disponible | 42,2 | Apache 2.0 | Hugging Face |
| SmolVLM2 256M | 0,256 B | No disponible | 33,7 | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia SmolVLM2, ya que la informacion disponible no incluye datos de modelos de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- Idiomas: el modelo solo soporta ingles de forma declarada, lo que limita su uso en castellano sin fine-tuning.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; como modelo entrenado con datasets web a gran escala, es probable que herede sesgos presentes en esos datos.
- Alucinacion: riesgo inherente a los modelos generativos multimodales; las descripciones de imagenes o videos pueden contener detalles no presentes en el contenido original.
- Longitud de contexto: no se especifica en la informacion disponible, lo que dificulta planificar tareas con entradas muy largas o videos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento subyacentes y del repositorio GGUF concreto.
- Repositorio GGUF de terceros: la publicacion de ProfessorF es una cuantizacion no oficial; la calidad y fidelidad de los pesos cuantizados respecto al modelo original no se certifican en la informacion disponible.
- Sin soporte de generacion visual: no puede producir imagenes ni videos, solo texto.
- Capacidades de agente y tool calling: no documentadas; no asumir su disponibilidad en produccion sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/professorf/SmolVLM2-2.2B-Instruct-gguf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-Instruct
- Modelo original SmolVLM2-2.2B-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Blog de SmolVLM2: https://huggingface.co/blog/smolvlm2
- Demo Video Highlight Generator: https://huggingface.co/spaces/HuggingFaceTB/SmolVLM2-HighlightGenerator
- Tutorial de fine-tuning: https://github.com/huggingface/smollm/blob/main/vision/finetuning/Smol_VLM_FT.ipynb
- Paper (arXiv 2504.05299): https://arxiv.org/abs/2504.05299
- Arquitectura Idefics3: https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3
