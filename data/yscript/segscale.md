# yscript/SegScale

## Resumen

SegScale (publicado como SegScale-9B-RL en la model card) es un modelo de vision-lenguaje para segmentacion de imagenes medicas desarrollado por yscript (autoria academica recogida en la citacion: Sicheng Yang, Hongqiu Wang, Haipeng Zhou, Fei Song, Jiashu Xu, Rui Tang, Long Bai, Guang Yang, Nassir Navab, Yike Guo y Lei Zhu). Es un fine-tuning de Qwen/Qwen3.5-9B que, dada una imagen medica y un objetivo textual (por ejemplo, `liver`), traza el contorno del objetivo punto a punto y devuelve las coordenadas del poligono en JSON; un script de inferencia convierte esos poligonos en una mascara binaria a la resolucion original de la imagen.

El modelo se enmarca en un trabajo titulado "Exploring Scaling Laws for Generalizable Medical Image Segmentation" y cubre 12 modalidades de imagen: MRI, rayos X, PET, fotografia de fondo de ojo, OCT, CT, ecografia, microscopia, endoscopia, dermatoscopia, escaneo intraoral y patologia. Su relevancia practica es que unifica la segmentacion mediante prompting textual en un unico modelo conversacional de ~9.400 millones de parametros, en lugar de requerir un modelo especializado por modalidad o por organo.

Los metadatos del Hub indican 9.409.813.744 parametros de pesos completos, un tamano de repositorio de 18,8 GB y pesos en safetensors para la libreria transformers, con soporte de despliegue mediante vLLM. La informacion publicada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen/Qwen3.5-9B (transformers, image-text-to-text); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 9.409.813.744 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se documenta el uso de pesos safetensors con vLLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers; repo de 18,8 GB) |

## Arquitectura y entrenamiento

SegScale es un fine-tuning de Qwen/Qwen3.5-9B segun los metadatos del Hub (`base_model: Qwen/Qwen3.5-9B`, `base_model_relation: finetune`). La model card no describe la arquitectura interna del modelo base ni del adaptado: no se detalla si emplea atencion lineal, decodificacion especulativa, vision encoder concreto, ni la configuracion de capas.

El enfoque de la tarea es una segmentacion generativa: el modelo emite secuencialmente coordenadas de poligono normalizadas en el rango 1-1000 y las devuelve como JSON, que el script de inferencia (`evaluation/inference.py` del repositorio GitHub) convierte en mascara binaria a la resolucion original. La entrada debe ser RGB a 1024 x 1024; el script realiza la conversion a RGB y el reescalado bicubico sin recorte ni relleno, y la model card advierte de que otras resoluciones reducen sustancialmente la precision. El sufijo "RL" en la denominacion yscript/SegScale-9B-RL sugiere entrenamiento con refuerzo, pero no se publican detalles del procedimiento, del dataset de entrenamiento, del numero de tokens ni de las tecnicas de alineacion empleadas.

## Capacidades

- Segmentacion de imagenes medicas guiada por texto: recibe una imagen y un objetivo textual (por ejemplo, `liver`) y devuelve el contorno como poligono en JSON.
- Cobertura multimodal de entrada: 12 modalidades (MRI, rayos X, PET, fondo de ojo, OCT, CT, ecografia, microscopia, endoscopia, dermatoscopia, escaneo intraoral y patologia), segun la figura de referencia de la model card.
- Generacion de texto conversacional: el pipeline declarado es `image-text-to-text` con etiqueta `conversational`.
- Salida estructurada: coordenadas normalizadas en rango 1-1000 serializadas como JSON, consumibles por pipelines aguas abajo.
- Integracion con vLLM: la model card documenta inferencia con `vllm==0.24.0` sobre Python 3.12 y GPU con CUDA.
- Procesamiento por lotes: el repositorio GitHub dispone de seccion de batch inference y evaluacion.
- Tool calling, soporte de agentes, thinking mode, audio y vision general fuera del ambito medico: no disponible en la informacion publicada.

## Casos de uso

- Delineado de organos en CT abdominal: pasar una rodaja de CT con ventana ajustada y el objetivo `liver` para obtener el poligono y la mascara binaria; el modelo esta entrenado especificamente para esta tarea y el script conserva la resolucion original.
- Segmentacion de lesiones en dermatoscopia: consultar un objetivo concreto sobre imagenes de dermatoscopia para obtener contornos normalizados y medir area o perimetro tras volver a la escala original.
- Analisis de fondo de ojo: delimitar estructuras en fotografias de retina mediante prompt textual, evitando mantener modelos especializados por tejido.
- Segmentacion en ecografia: extraer contornos de estructuras en imagenes ecograficas de cara a mediciones y comparativas entre estudios.
- Revision de patologia digital: generar mascaras de regiones de interes sobre laminas de microscopia como paso previo a conteos o analisis morfometricos.
- Escaneo intraoral y odontologia: segmentar piezas o estructuras definidas por palabra clave a partir de modelos intraorales renderizados en 2D.
- Evaluacion academica de leyes de escalado: el modelo forma parte de un estudio sobre scaling laws en segmentacion medica generalizable; sirve como punto de comparacion en experimentos reproducibles con el script de evaluacion del repositorio.
- Preanotacion en pipelines de etiquetado: generar mascaras iniciales para que un especialista las revise, reduciendo el coste de anotacion manual en conjuntos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica cifra. Con 9.409.813.744 parametros, la carga en bf16/fp16 requiere del orden de 18-19 GB de pesos, mas la cache KV y el overhead de vision; en cuantizaciones de 8 y 4 bits el peso baja aproximadamente a 9-10 GB y 5-6 GB respectivamente, aunque la model card solo documenta pesos safetensors sin cuantizacion.
- GPU recomendadas: la model card exige GPU con soporte CUDA y Python 3.12 con vLLM 0.24.0; no especifica modelos concretos. Por tamano, encajan GPU de datacenter (A100 40/80 GB, H100) y, en cuantizacion, GPU de consumo de gama alta.
- Cabe en GPU de consumo: previsiblemente en tarjetas de 24 GB en bf16 con margen ajustado, y con holgura en cuantizaciones de 8 o 4 bits; no confirmado por el autor.
- Opciones de despliegue: vLLM (documentado y etiquetado en el Hub), libreria transformers (declarada), y compatibilidad con endpoints (`endpoints_compatible` en los tags). El repositorio de 18,8 GB sugiere pesos en precision alta en safetensors.
- Latencia y throughput estimados: no disponible. La model card advierte de que la entrada debe ser 1024 x 1024 RGB y que otras resoluciones reducen sustancialmente la precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yscript/SegScale | 9.409.813.744 | no disponible | Segmentacion medica guiada por texto sobre Qwen3.5-9B | no disponible | Hugging Face + GitHub |
| Qwen/Qwen3.5-9B (modelo base) | no disponible en esta ficha | no disponible | Vision-lenguaje generalista | no disponible | Hugging Face |
| Modelos especializados de segmentacion medica (p. ej. SAM y variantes) | no disponible | no disponible | Segmentacion por prompts visuales | no disponible | no disponible |

No se dispone de datos publicados para comparar cifras de rendimiento entre SegScale y alternativas. La unica comparacion objetiva documentada es la relacion de fine-tuning con Qwen/Qwen3.5-9B.

## Limitaciones y advertencias

- Resolucion de entrada restringida: la model card indica explicitamente que se requieren 1024 x 1024 RGB y que otras resoluciones reducen sustancialmente la precision; no hay recorte ni relleno automatico.
- Licencia no disponible: no se publica la licencia del modelo, por lo que no puede asumirse uso comercial sin consultar al autor.
- Idiomas no disponibles: no se documenta el soporte multilingue; la segmentacion depende de prompts de objetivo en un idioma no especificado.
- Datos de entrenamiento no publicados: sin informacion sobre volumen de datos, composicion por modalidad ni posible sobreajuste a las 12 modalidades mostradas; el rendimiento en modalidades fuera de ese conjunto no esta validado.
- Riesgo de alucinacion: como modelo generativo de texto, puede emitir poligonos mal formados, coordenadas fuera de rango o contornos inventados cuando el objetivo no existe en la imagen; no se documenta mecanismo de rechazo.
- Ambito clinico: no se publican validaciones regulatorias ni estudios prospectivos; cualquier uso en contexto asistencial requiere supervision de un especialista.
- Tamano del repositorio elevado (18,8 GB) para pesos safetensors, lo que complica el despliegue en entornos con almacenamiento o ancho de banda limitados.
- Sin resultados de benchmarks publicados en la informacion disponible, lo que impide verificar comparativas frente a alternativas.
- Popularidad y trazabilidad: 0 descargas y 0 likes en el momento de la consulta, y modelo creado y actualizado el mismo dia; el paper figura como "coming soon", por lo que la revision por parte de la comunidad es practicamente inexistente.
- Dependencia de script externo: la conversion de poligonos a mascara y el preprocesado residen en `evaluation/inference.py` del repositorio GitHub, no en el propio modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yscript/SegScale
- Repositorio GitHub: https://github.com/script-Yang/SegScale
- Script de inferencia: https://github.com/script-Yang/SegScale/blob/main/evaluation/inference.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: no disponible (anunciado como "coming soon" en la model card)
