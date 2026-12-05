# SoftMaxRD/Kurdish-OCR

## Resumen

SoftMax Kurdish OCR es un modelo de reconocimiento optico de caracteres (OCR) especializado en kurdo sorani (codigo de idioma `ckb`), desarrollado por SoftMaxRD mediante ajuste fino supervisado sobre Surya OCR 2.5 de Datalab. El modelo resuelve el problema de la baja cobertura del OCR generico en escrituras arabigas utilizadas por el kurdo sorani, un idioma con escasez de herramientas de digitalizacion de calidad. Se distribuye como un modelo de 689 millones de parametros en formato safetensors, con un repositorio de 1,4 GB.

Arquitectura basada en la familia Qwen (etiqueta `qwen3_5` en Hugging Face), adaptada para la tarea image-text-to-text: recibe una imagen de documento y genera el texto transcrito. El ajuste fino conserva el pipeline y la interfaz de uso del modelo base, por lo que puede integrarse en los mismos flujos que Surya OCR 2.5 sin cambios en el codigo de inferencia.

Es relevante ahora porque el kurdo sorani carece de modelos OCR publicos de calidad y este es uno de los primeros ajustes finos abiertos sobre un OCR moderno de proposito general. No obstante, el modelo es muy reciente (publicado en diciembre de 2026) y cuenta con cero descargas y cero likes en el momento de redactar esta ficha, por lo que su validacion practica por parte de la comunidad es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, etiqueta `qwen3_5`), pipeline image-text-to-text |
| Parametros totales | 689.356.864 (aproximadamente 689 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Kurdo sorani (`ckb`), arabe (`ar`), ingles (`en`) |
| Licencia | Datalab OpenRAIL-M (`datalab-openrail-m`), con restricciones de uso |
| Formato de pesos | safetensors |
| Modelo base | datalab-to/surya-ocr-2.5 (ajuste fino) |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Surya OCR 2.5, un OCR de proposito general de Datalab, y se ajusta finamente para el reconocimiento de texto en kurdo sorani. La etiqueta `qwen3_5` sugiere que el backbone del modelo base pertenece a la familia Qwen, configurado como modelo multimodal de imagen a texto: un codificador visual procesa la imagen del documento y un decodificador de lenguaje genera la transcripcion. Con 689 millones de parametros, el modelo es lo suficientemente compacto para inferencia en una sola GPU.

La model card no aporta detalles sobre el dataset de ajuste fino: no se indica el numero de imagenes o paginas utilizadas, la composicion del corpus (documentos escaneados, capturas, texto impreso frente a manuscrito), ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la herencia del modelo base. La unica indicacion practica es que debe usarse exactamente igual que Surya OCR 2.5.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de documentos en kurdo sorani (escritura arabiga).
- Transcripcion de texto en arabe e ingles, heredada del modelo base y potencialmente reforzada por el ajuste fino.
- Entrada multimodal imagen-texto con salida de texto estructurado (pipeline image-text-to-text).
- Compatibilidad directa con la interfaz de inferencia de Surya OCR 2.5.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explicito (thinking mode) ni capacidades de agente multi-paso.
- No se documentan capacidades de audio ni de vision mas alla del OCR.

## Casos de uso

- Digitalizacion de archivos administrativos kurdos: el modelo transcribe documentos escaneados en sorani, lo que permite indexar y buscar texto en archivos publicos que hasta ahora solo existian en papel.
- Extraccion de texto de prensa y publicaciones en kurdo: util para construir corpus linguisticos y archivos digitales de medios en sorani, un idioma con pocos recursos textuales digitalizados.
- Procesamiento de documentos bilingues kurdo-arabe: al cubrir `ckb` y `ar`, puede emplearse en administraciones y organizaciones de la region donde conviven ambos idiomas en un mismo expediente.
- Digitalizacion de material educativo: transcripcion de libros de texto y examenes en sorani para plataformas de aprendizaje electronico.
- Pipelines de ingestion documental: integrado como etapa OCR dentro de un sistema RAG o de gestion documental, convierte imagenes de documentos en texto para su posterior indexacion.
- Preservacion cultural y linguistica: digitalizacion de literatura y manuscritos en sorani para proyectos de archivo abierto, aprovechando que el modelo es un ajuste fino abierto sobre una base publica.
- Normalizacion de formularios y facturas en entornos kurdo-parlantes: extraccion de campos de texto de documentos comerciales escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (CER/WER), comparaciones con otros OCR ni evaluaciones sobre conjuntos de validacion en kurdo sorani. Cualquier cifra de rendimiento deberia obtenerse mediante evaluacion propia sobre un corpus representativo antes de adoptar el modelo en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,4-2 GB para los pesos, mas el coste del codificador visual y las activaciones; en la practica, entre 3 y 6 GB segun el tamano de imagen y el lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes de alta throughput, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU de consumo: si, con holgura, en tarjetas de 8 GB o mas.
- Opciones de despliegue: al seguir la interfaz de Surya OCR 2.5, lo natural es usar el paquete y los scripts de Datalab (repositorio `datalab-to/surya`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; dado el formato safetensors y la arquitectura multimodal, vLLM o TGI requeririan verificacion de compatibilidad con el codificador visual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftMax Kurdish OCR | 689 M | No disponible | ckb, ar, en | Datalab OpenRAIL-M | Hugging Face, 0 descargas |
| Surya OCR 2.5 (base) | Similar (misma familia) | No disponible | Multiples, sin especializacion en ckb | Datalab OpenRAIL-M | Hugging Face / GitHub de Datalab |
| Tesseract OCR | No aplica (motor clasico) | No aplica | Amplio, kurdo con calidad limitada | Apache 2.0 | Ampliamente disponible |
| PaddleOCR | Variable (modelos ligeros) | No aplica | Amplio, cobertura de ckb no documentada | Apache 2.0 | Ampliamente disponible |

La ventaja diferencial frente al modelo base es la especializacion en sorani; frente a Tesseract y PaddleOCR, la arquitectura transformer multimodal suele manejar mejor documentos con ruido, pero no hay datos publicados que lo confirmen para este ajuste concreto.

## Limitaciones y advertencias

- Ausencia total de validacion publica: cero descargas y cero likes en el momento de la ficha; no hay evidencia independiente de su calidad.
- Sin metricas de error (CER/WER) publicadas, ni sobre sorani ni sobre arabe o ingles; el rendimiento real es desconocido.
- Riesgo de alucinacion en la transcripcion: como todo modelo generativo de OCR, puede inventar o corregir texto en documentos degradados, especialmente en pasajes con baja legibilidad.
- Sesgos potenciales derivados del dataset de ajuste fino, que no se documenta: posible infrarepresentacion de dialectos, manuscritos o tipografias concretas.
- Cobertura limitada a tres idiomas; no se garantiza un comportamiento correcto en otras escrituras arabigas (persa, urdu) ni en kurdo kurmanji (escritura latina).
- Licencia Datalab OpenRAIL-M: permite uso comercial pero impone restricciones de uso basadas en el modelo OpenRAIL; es imprescindible revisar el archivo `LICENSE` antes de desplegar en produccion.
- El modelo no esta respaldado por Datalab; el soporte depende del autor del ajuste fino.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita el despliegue en entornos sin soporte de safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Kurdish-OCR
- Modelo base en Hugging Face: https://huggingface.co/datalab-to/surya-ocr-2.5
- Repositorio de Surya OCR (Datalab): https://github.com/datalab-to/surya
- Licencia Datalab OpenRAIL-M: disponible en el archivo `LICENSE` del repositorio del modelo
