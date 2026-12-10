# themohal/saraiki-qwen3-vl-8b-vqa

## Resumen

Saraiki Qwen3-VL 8B VQA es un adaptador LoRA (QLoRA) sobre el modelo base Qwen3-VL-8B-Instruct de Alibaba, desarrollado por el usuario themohal. Su objetivo es especializar un modelo vision-language de proposito general en tareas de respuesta visual a preguntas (VQA), captioning de imagenes, OCR y grounding visual para el idioma saraiki (jataki-saraiki, codigo ISO `skr`), una lengua indoaria de la region de Punjab con recursos digitales muy limitados.

El modelo resuelve el problema de la baja cobertura de lenguas de bajos recursos en modelos multimodales: en lugar de entrenar desde cero, se aplica un ajuste fino eficiente sobre un backbone ya capaz de razonar sobre imagenes, preservando sus capacidades generales y anadiendo competencia en saraiki. El repositorio ocupa 12,4 GB y se distribuye como pesos PEFT en safetensors junto al adaptador, no como modelo completo fusionado.

Es relevante para investigadores en NLP de lenguas de bajos recursos y para desarrolladores que necesiten interfaces visuales en saraiki (accesibilidad, digitalizacion documental, educacion). La licencia CC BY-NC 4.0 restringe el uso comercial y el acceso esta restringido en Hugging Face, lo que limita su adopcion en produccion sin autorizacion expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (base Qwen3-VL-8B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | 8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-VL-8B-Instruct, no especificada en la informacion) |
| Tipos de cuantizacion | QLoRA implica cuantizacion 4-bit durante el entrenamiento; cuantizaciones de inferencia no publicadas |
| Idiomas soportados | saraiki (skr), jataki-saraiki; el resto de idiomas del base no documentados en la ficha |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |
| Modelo base | unsloth/Qwen3-VL-8B-Instruct |
| Tamano del repositorio | 12,4 GB |
| Acceso | restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA entrenado con QLoRA sobre el checkpoint unsloth/Qwen3-VL-8B-Instruct, un transformer multimodal que combina un codificador visual con un decoder de lenguaje. El ajuste se realizo con la libreria Unsloth, orientada a entrenamiento eficiente en memoria mediante cuantizacion de 4 bits y kernels optimizados. No se especifican en la informacion disponible el rango del LoRA, el alpha, los modulos objetivo ni el numero de pasos de entrenamiento.

Los datos de entrenamiento provienen del dataset themohal/saraiki-vqa-dataset, orientado a pares imagen-pregunta-respuesta en saraiki, con tareas adicionales de captioning, OCR y grounding visual segun los tags del repositorio. No se documentan el volumen de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste supervisado. La innovacion principal es el uso de un backbone multimodal fuerte y un adaptador ligero para una lengua de bajos recursos, evitando el coste de un preentrenamiento desde cero.

## Capacidades

- Respuesta visual a preguntas (VQA) en saraiki sobre imagenes.
- Generacion de descripciones de imagenes (image captioning) en saraiki.
- Reconocimiento optico de caracteres (OCR) sobre texto en imagen, segun los tags del repositorio.
- Grounding visual, es decir, localizacion de regiones de la imagen referidas en la respuesta.
- Conversacion multimodal multi-turno (pipeline image-text-to-text, tag conversational).
- Razonamiento sobre el contenido visual heredado del base Qwen3-VL-8B-Instruct.
- Soporte de tool calling y agentes: no documentado especificamente para el adaptador, aunque el base podria conservarlo parcialmente.
- Capacidades multilingues: centradas en saraiki; el resto de idiomas no esta verificado tras el ajuste.

## Casos de uso

- Digitalizacion de documentos en saraiki: el modelo puede leer y transcribir texto de imagenes escaneadas mediante OCR y responder preguntas sobre el contenido, util para archivos historicos y administrativos de la region.
- Educacion inclusiva: generar descripciones de imagenes y responder preguntas en saraiki para materiales escolares, aprovechando el captioning y el VQA en la lengua materna de los estudiantes.
- Accesibilidad visual: describir escenas o imagenes a usuarios saraikiparlantes con discapacidad visual, usando el modo conversacional del pipeline image-text-to-text.
- Investigacion en lenguas de bajos recursos: servir como punto de partida para experimentos de transferencia multimodal a saraiki, dado que el adaptador es ligero y reutilizable sobre el base.
- Catalogacion de patrimonio cultural: etiquetar y describir fotografias de objetos, manuscritos o lugares con preguntas guiadas en saraiki, apoyando tareas de archivo y museistica.
- Asistencia en atencion al ciudadano: responder consultas sobre formularios o documentos escaneados en saraiki, siempre que se obtenga autorizacion por la licencia no comercial y el acceso restringido.
- Prototipado de asistentes visuales locales: integrar el adaptador en demos de investigacion con llama.cpp o vLLM (si se fusionan los pesos) para validar flujos de VQA antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 8B en precision completa requiere aproximadamente 16-20 GB; en cuantizacion 4-bit, en torno a 6-8 GB. El adaptador anade una carga minima, pero el repositorio de 12,4 GB sugiere pesos en varios formatos o precision alta.
- GPU recomendadas: A100 40 GB o H100 para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o 8-bit; RTX 3090/4080 para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB usando cuantizacion (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM y TGI para servidores; llama.cpp y Ollama si se convierte a GGUF; transformers con peft para cargar el adaptador directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Saraiki Qwen3-VL 8B VQA | 8B + LoRA | no disponible | saraiki | CC BY-NC 4.0 | restringido |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | multilingue general | segun Qwen (no confirmada aqui) | publico |
| LLaVA-OneVision 7B | 7B | no disponible | ingles principalmente | Apache 2.0 / Llama segun version | publico |
| InternVL 2.5 8B | 8B | no disponible | multilingue | MIT / variantes | publico |

La ventaja diferencial del modelo es la cobertura de saraiki en tareas visuales, inexistente en los alternativas generales. La desventaja es la licencia no comercial y el acceso restringido, frente a licencias permisivas de LLaVA o InternVL.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin permiso expreso del autor.
- Acceso restringido en Hugging Face: requiere aceptar condiciones y puede no estar disponible para descarga automatizada.
- Dataset de entrenamiento no documentado en detalle: riesgo de sesgos derivados de la composicion del corpus saraiki y de la calidad de las anotaciones.
- Riesgo de alucinacion en OCR y grounding, especialmente con imagenes de baja resolucion o texto manuscrito.
- Cobertura limitada a saraiki y posible degradacion de las capacidades multilingues del base tras el ajuste.
- No hay benchmarks publicados: el rendimiento real en VQA, OCR y captioning no esta verificado de forma independiente.
- El adaptador depende del base unsloth/Qwen3-VL-8B-Instruct: cambios o retirada del base afectan a la reproducibilidad.
- Uso en produccion desaconsejado sin evaluacion propia y sin aclarar la licencia con el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themohal/saraiki-qwen3-vl-8b-vqa
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/themohal/saraiki-vqa-dataset
- Libreria PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
