# tingcc01/Qwen2.5-VL-7B-Inst-BR-SFT-1

## Resumen
`tingcc01/Qwen2.5-VL-7B-Inst-BR-SFT-1` es un ajuste fino completo (full fine-tuning) del modelo multimodal Qwen2.5-VL-7B-Instruct, desarrollado por Qwen (Alibaba) y publicado por el usuario `tingcc01` en Hugging Face el 27 de diciembre de 2026. Se trata de un modelo de image-text-to-text orientado a conversacion, entrenado con Llama Factory sobre dos conjuntos de datos denominados `pos_rationale` y `neg_rationale`, presumiblemente para refinar el razonamiento y el comportamiento de generacion de justificaciones en tareas imagen-texto.

El modelo conserva la arquitectura visual-language de Qwen2.5-VL con aproximadamente 8.290 millones de parametros totales (8.292.166.656 segun los metadatos del Hub) y un repositorio de 16,6 GB en formato safetensors. Es relevante ahora como ejemplo de adaptacion de un modelo VL de referencia a un dominio especifico mediante SFT supervisado a gran escala (batch total de 64, 3 epocas), aunque la documentacion publicada es minima y no incluye evaluacion cuantitativa ni detalles de los datos.

La ficha se redacta con la informacion disponible; los campos no documentados por el autor se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (Qwen2.5-VL) |
| Parametros totales | 8.292.166.656 (~8,29 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-VL-7B-Instruct soporta hasta 128K tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base es multilingue) |
| Licencia | Other (licencia del modelo base Qwen2.5-VL) |
| Formato de pesos | safetensors |
| Framework de entrenamiento | Llama Factory (full fine-tuning) |
| Libreria de inferencia | transformers, text-generation-inference, endpoints compatible |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 16,6 GB |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-VL-7B-Instruct`, un transformer multimodal de tipo vision-language que proyecto un procesador de imagenes a traves de un codificador visual y un codificador de texto para generar respuestas en formato conversacional. El ajuste fue de tipo "full" (todos los parametros actualizados), segun el tag `full` y la plataforma Llama Factory reportada.

El entrenamiento se realizo sobre los conjuntos `pos_rationale` y `neg_rationale`, cuyos contenidos, tamanos y composicion no estan documentados. Los hiperparametros declarados son: learning rate 1e-05, tamano de batch por dispositivo 4, batch total 64 con gradient accumulation 16, 3 epocas, scheduler cosine con warmup del 10 por ciento, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, entrenamiento multi-GPU y semilla 42. El framework reportado incluye Transformers 5.24.1, PyTorch 2.14.1+cu126, Datasets 4.0.0 y Tokenizers 0.23.3. No consta informacion sobre datos de RLHF, DPO ni innovations adicionales.

## Capacidades
- Generacion de texto multimodal a partir de imagenes y texto (pipeline image-text-to-text).
- Razonamiento visual conversacional gracias a su origen en Qwen2.5-VL-7B-Instruct.
- Soporte de conversaciones multi-turno en formato chat (tags `conversational`).
- Compatibilidad con `text-generation-inference` y endpoints compatibles para despliegue.
- Capacidades de tool calling, function calling y agentes: no documentadas en la model card (potencialmente heredadas del modelo base, no confirmado).
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision de video, grounding): no documentadas en la ficha del autor.

## Casos de uso
- Analisis de imagenes con justificacion textual: el ajuste sobre `pos_rationale` y `neg_rationale` sugiere que el modelo puede aplicar criterios de razonamiento positivo y negativo al describir o evaluar imagenes. Se usaria pasando una imagen y un prompt solicitando una justificacion, util en triaje visual.
- Moderacion de contenido visual: dado el entrenamiento con conjuntos etiquetados como rationale positivo y negativo, el modelo puede apoyar la clasificacion de imagenes con explicacion textual del motivo, siempre que se valide su precision con datos propios.
- Asistencia en entornos conversacionales con imagenes: integracion en interfaces de chat donde el usuario adjunta una captura o foto y espera una respuesta contextual en varios turnos.
- Prototipado de agentes visuales multi-paso: el modelo puede encadenar descripciones de imagen con acciones de texto en entornos de prueba, sujeto a verificar su comportamiento agentico.
- Generacion de descripciones accesibles: redaccion de texto alternativo y descripciones detalladas para catologos o bases documentales con imagenes.
- Evaluacion comparativa de modelos VL: sirve como caso de estudio de fine-tuning completo con Llama Factory para reproducir el pipeline sobre datos propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` declara la entrada `Qwen2.5-VL-7B-Inst-BR-SFT-seed42` con la lista de resultados vacia, por lo que no hay metricas cuantitativas (MMLU, HumanEval, GSM8K, MMMU u otras) que presentar.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamano (8,29 mil millones de parametros) y el formato safetensors (16,6 GB en el repositorio, consistente con FP16/BF16), se requiere aproximadamente 16-17 GB de VRAM en precision media/alta para pesos, mas overhead de KV cache y procesador visual.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa con contexto largo; en consumer GPU, RTX 4090 (24 GB) cabe en BF16/FP16 ajustando contexto.
- GPU consumer: si cabe en RTX 4090, RTX 5090 (si se dispone) y, con cuantizacion, en tarjetas de 12-16 GB; la cuantizacion no esta documentada por el autor.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText`/equivalente), text-generation-inference y endpoints compatibles (tags declaradas); Llama Factory para reentrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tingcc01/Qwen2.5-VL-7B-Inst-BR-SFT-1 | ~8,29 mm | No disponible | Image-text-to-text | Other | Hugging Face (repo de usuario) |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | ~8,29 mm | Hasta 128K (segun Qwen) | Image-text-to-text | Qwen License | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3 mm | Hasta 128K (segun Qwen) | Image-text-to-text | Qwen License | Hugging Face |
| Qwen2.5-VL-72B-Instruct | ~72 mm | Hasta 128K (segun Qwen) | Image-text-to-text | Qwen License | Hugging Face |

La comparativa se limita al modelo base y sus variantes de tamano, ya que el autor no publica metricas propias ni documenta diferencias de rendimiento frente al base.

## Limitaciones y advertencias
- Documentacion minima: la model card contiene secciones "More information needed" para descripcion, usos, datos y resultados, lo que impide conocer el dominio y la calidad del ajuste.
- Sin benchmarks ni evaluacion publicada; no hay evidencia cuantitativa de mejora o regresion respecto al modelo base.
- Riesgo de alucinacion: al no estar documentado el dataset `pos_rationale`/`neg_rationale`, se desconoce si el ajuste sesga las justificaciones hacia patrones de los datos de entrenamiento.
- Licencia "other": las condiciones exactas no figuran en el repositorio; deben consultarse los terminos del modelo base Qwen2.5-VL antes de uso comercial.
- Idiomas soportados no declarados; el sufijo "BR" en el nombre del ID podria indicar datos en portugues o Brasil, pero no hay confirmacion en la ficha.
- Contexto maximo no documentado por el autor; heredado del base pero no garantizado tras el fine-tuning.
- Riesgo de sobreajuste: 3 epocas completas sobre dos datasets de rationale pueden degradar capacidades generales del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/tingcc01/Qwen2.5-VL-7B-Inst-BR-SFT-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Llama Factory: https://github.com/hiyouga/LLaMA-Factory (referenciado en los tags)
