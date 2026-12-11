# quan186/hoi-thi-ai-2026-vlm-v4-merged

## Resumen

Hoi-thi-ai-2026-vlm-v4-merged es un ajuste fino (fine-tuning) del modelo vision-lenguaje Qwen2-VL-2B-Instruct, desarrollado por el usuario quan186 y publicado bajo licencia Apache 2.0. El modelo está orientado a una tarea muy concreta: leer imágenes de documentos y devolver la información extraída en formato JSON. Se trata de un checkpoint que fusiona (merge) un adaptador LoRA sobre el modelo base, por lo que conserva la arquitectura y el tamaño del original.

El modelo base, Qwen2-VL-2B-Instruct, es un transformer multimodal de la familia Qwen2-VL con aproximadamente 2.200 millones de parámetros, capaz de procesar imágenes y texto de forma conjunta. Este ajuste fino añade un comportamiento específico de extracción estructurada de documentos, con soporte declarado para vietnamita e inglés.

Su relevancia es acotada: es un modelo experimental de competición (Hội thi Kỹ thuật AI 2026), con muy pocas descargas y sin benchmarks publicados. Resulta útil como referencia para casos de extracción de datos de documentos en vietnamita, pero no debe considerarse un modelo de propósito general ni un modelo validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL), vision-lenguaje |
| Parametros totales | 2.208.985.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar, pero no se documenta en esta ficha) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2-VL-2B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar imágenes y texto. El checkpoint publicado es el resultado de fusionar un adaptador LoRA (denominado V4) sobre el modelo base, de modo que los pesos finales son los del modelo base con las actualizaciones del ajuste fino incorporadas. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card indica únicamente que el modelo está entrenado para "leer imágenes de documentos y devolver JSON", lo que sugiere un ajuste supervisado orientado a extracción estructurada. No se documentan innovaciones técnicas adicionales ni detalles sobre el proceso de fusión del LoRA.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y texto, heredados del modelo base Qwen2-VL-2B-Instruct.
- Extracción de información de imágenes de documentos con salida en formato JSON, que es el objetivo declarado del ajuste fino.
- Comprensión de imágenes (visión) combinada con instrucciones en lenguaje natural.
- Soporte de vietnamita e inglés según la model card.
- Carga directa mediante `Qwen2VLForConditionalGeneration` y `AutoProcessor`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y recibos en vietnamita: el modelo puede recibir la imagen de un documento y devolver un JSON con los campos extraídos, lo que encaja con su entrenamiento específico de lectura de documentos.
- Extracción de datos de formularios escaneados: útil para convertir formularios en papel o PDF renderizados a imagen en registros estructurados listos para una base de datos.
- Procesamiento de documentos administrativos bilingües (vietnamita-inglés): el soporte declarado de ambos idiomas permite abordar documentos mixtos en entornos de Vietnam.
- Prototipado rápido de pipelines de OCR estructurado: al devolver JSON directamente, se puede integrar en un script de Python con `transformers` sin postprocesado complejo.
- Automatización de entrada de datos en sistemas internos: un servicio que reciba imágenes y devuelva JSON puede alimentar APIs o bases de datos con validación posterior.
- Pruebas de concepto en investigación sobre extracción de información multimodal: su tamaño reducido (2.200 millones de parámetros) permite experimentar en hardware modesto.
- Evaluación comparativa de ajustes finos con LoRA en tareas de documentos: sirve como referencia de un checkpoint fusionado frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors en precisión de 16 bits, el modelo ocupa aproximadamente 4,4 GB, por lo que se necesitan alrededor de 6-8 GB de VRAM contando caché de activaciones y el codificador visual.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o superiores; para mayor comodidad, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en FP16; con cuantización a 8 bits o 4 bits podría caber en GPUs de 6 GB, aunque no se documenta soporte de cuantización específico para este checkpoint.
- Opciones de despliegue: `transformers` con `Qwen2VLForConditionalGeneration` y `AutoProcessor` es la vía documentada; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hoi-thi-ai-2026-vlm-v4-merged | 2.208.985.600 | no disponible | Apache 2.0 | Hugging Face | Ajuste fino de Qwen2-VL-2B para extracción JSON de documentos |
| Qwen/Qwen2-VL-2B-Instruct | ~2.200 millones | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base, propósito general multimodal |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la información proporcionada |

La comparación cuantitativa con alternativas no está disponible; el único punto de referencia documentado es el propio modelo base Qwen2-VL-2B-Instruct, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- Modelo experimental de competición: solo 2 descargas y 0 likes en el momento de la consulta, sin validación externa ni benchmarks publicados.
- Riesgo de alucinación: al generar JSON, puede inventar campos o valores si la imagen es ambigua, de baja calidad o contiene un formato no visto durante el ajuste.
- Idiomas limitados: la model card declara únicamente vietnamita e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto y límites de imagen: no se documenta la longitud de contexto ni la resolución máxima de imagen soportada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del modelo base y de los datos de entrenamiento del LoRA.
- Sin documentación del dataset de ajuste: no se puede evaluar el sesgo ni la cobertura de dominios de los documentos de entrenamiento.
- No confirmado para producción: no hay información sobre latencia, throughput ni estabilidad en despliegues a gran escala.
- La fusión del LoRA puede degradar capacidades generales del modelo base; no se han publicado evaluaciones que lo confirmen o descarten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quan186/hoi-thi-ai-2026-vlm-v4-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Repositorio de Qwen2-VL (referencia del modelo base): no disponible en la información proporcionada
- Paper de Qwen2-VL: no disponible en la información proporcionada
- Demos o blogs del autor: no disponible en la información proporcionada
