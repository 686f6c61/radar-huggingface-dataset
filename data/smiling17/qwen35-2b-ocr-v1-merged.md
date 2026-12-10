# Smiling17/qwen35-2b-ocr-v1-merged

## Resumen

Smiling17/qwen35-2b-ocr-v1-merged es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-2B, orientado a tareas de reconocimiento óptico de caracteres (OCR) y conversion de imagen a texto. Lo desarrolla el usuario Smiling17 y se distribuye con licencia Apache 2.0. El modelo hereda la arquitectura Qwen3.5 en su variante de 2B parametros y anade la capacidad de procesar entradas multimodales de imagen y texto, segun indica su pipeline image-text-to-text.

El modelo resuelve el problema de extraer texto estructurado a partir de imagenes (documentos, capturas, formularios) manteniendo una huella de memoria reducida gracias a sus aproximadamente 2.270 millones de parametros. Es relevante para quienes necesitan un OCR ligero, desplegable en hardware modesto y con licencia permisiva para uso comercial.

La model card es minima: solo indica el modelo base, la licencia y que el entrenamiento se realizo con Unsloth y TRL de Hugging Face. No se documentan detalles del dataset de ajuste fino, la composicion de datos ni los hiperparametros empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (familia Qwen3.5) |
| Parametros totales | 2.274.069.824 (aprox. 2,27 mil millones) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/bitsandbytes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,6 GB |
| Modelo base | unsloth/Qwen3.5-2B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 con aproximadamente 2.270 millones de parametros. Al tratarse de un ajuste fino multimodal (pipeline image-text-to-text), incorpora un codificador visual o adaptador que permite procesar imagenes junto con texto, aunque la model card no detalla la configuracion exacta del componente visual ni el rango de resoluciones admitidas.

El entrenamiento se realizo con la libreria Unsloth y TRL de Hugging Face, segun declara el autor, lo que sugiere un ajuste fino supervisado (SFT) eficiente en memoria. No se especifican el numero de tokens de entrenamiento, la composicion del dataset de OCR, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Conversion de imagen a texto (OCR): extraccion de texto a partir de imagenes de documentos, capturas de pantalla y formularios.
- Generacion de texto: capacidad heredada del modelo base Qwen3.5-2B.
- Procesamiento multimodal: acepta entradas combinadas de imagen y texto segun el pipeline image-text-to-text.
- Idiomas: entrenado y declarado para ingles (en).
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, vision avanzada o audio: no documentado.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede recibir la imagen de una pagina y devolver el texto transcrito, util para pipelines de archivo y gestion documental.
- Extraccion de datos de formularios: a partir de la imagen de un formulario rellenado, generar el texto de los campos para su posterior parseo estructurado.
- Procesamiento de capturas de pantalla en soporte tecnico: transcribir el contenido de capturas enviadas por usuarios para clasificar incidencias automaticamente.
- OCR en dispositivos con recursos limitados: gracias a sus ~2,27B parametros, puede desplegarse en GPUs de consumo o entornos edge para tareas de lectura de texto.
- Preprocesado en pipelines de RAG sobre documentos fisicos: convertir imagenes de documentos a texto antes de indexarlos en un sistema de recuperacion.
- Prototipado rapido de aplicaciones OCR: al tener licencia Apache 2.0 y pesos en safetensors, permite integrarse en prototipos comerciales sin restricciones de licencia.
- Automatizacion de lectura de tickets o recibos: transcribir imagenes de comprobantes para sistemas de contabilidad o gastos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4,5-5 GB solo para pesos, mas overhead de activaciones y del componente visual (estimacion orientativa, no confirmada por el autor).
- VRAM estimada en cuantizacion de 8 bits: en torno a 2,5-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones orientativas).
- GPU recomendadas: tarjetas consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB o mas de VRAM en FP16, y en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-v1-merged | ~2,27B | no disponible | apache-2.0 | OCR / image-text-to-text |
| Qwen2.5-VL-3B (referencia de la familia) | ~3B | no disponible en esta ficha | apache-2.0 | vision-lenguaje general |
| PaddleOCR / modelos OCR clasicos | variable (menor) | no aplica | Apache 2.0 / otras | OCR especializado |

La comparacion con alternativas concretas no puede completarse con rigor porque no se dispone de datos de rendimiento del modelo evaluado ni de especificaciones confirmadas de sus competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan dataset, hiperparametros ni evaluacion, lo que dificulta validar su calidad en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto no presente en la imagen, especialmente en documentos con baja calidad o tipografias complejas.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no esta documentada, lo que limita la planificacion de cargas con documentos largos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base unsloth/Qwen3.5-2B.
- Ausencia de benchmarks: no se puede comparar objetivamente con alternativas sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-v1-merged
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
