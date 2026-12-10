# Smiling17/qwen35-2b-ocr-v2-merged

## Resumen

Smiling17/qwen35-2b-ocr-v2-merged es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-2B, orientado a tareas de reconocimiento optico de caracteres (OCR) y conversion de imagen a texto. Lo desarrolla el usuario Smiling17 y se distribuye con licencia Apache 2.0. El modelo conserva la arquitectura del Qwen3.5-2B original y anade la capacidad de procesar entradas de imagen junto con texto, segun indica su pipeline image-text-to-text.

El modelo resuelve el problema de extraer texto estructurado a partir de imagenes (documentos escaneados, capturas, formularios) dentro de un modelo compacto de unos 2.270 millones de parametros, lo que permite desplegarlo en hardware modesto. Es relevante por su tamano reducido y su licencia permisiva, que facilitan su integracion en pipelines de digitalizacion de documentos sin depender de servicios en la nube.

La informacion publicada por el autor es muy escasa: la model card se limita a indicar el modelo base, la licencia y que el entrenamiento se realizo con Unsloth y TRL. No se detallan datos de entrenamiento, composicion del dataset de OCR ni resultados de evaluacion, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 2.274.069.824 (aprox. 2,27 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B, un transformer de la familia Qwen3.5 con aproximadamente 2.270 millones de parametros. El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, segun declara el autor, lo que sugiere un entrenamiento supervisado (SFT) o posiblemente DPO sobre el modelo base. El pipeline declarado es image-text-to-text, lo que implica que el modelo incorpora un adaptador o proyector de vision que le permite aceptar imagenes como entrada ademas de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de OCR, el uso de RLHF/DPO ni innovaciones tecnicas concretas mas alla del uso de Unsloth para acelerar el entrenamiento. El sufijo "merged" del nombre indica que los pesos del adaptador se han fusionado con el modelo base para producir un checkpoint unico listo para inferencia.

## Capacidades

- Generacion de texto y conversion de imagen a texto (OCR) a partir de imagenes de documentos.
- Procesamiento multimodal: acepta entradas de imagen junto con instrucciones de texto.
- Conversacion multi-turno (etiqueta conversational).
- Compatible con text-generation-inference (TGI) y transformers.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo recibe la imagen de un documento y devuelve el texto extraido, adecuado para pipelines de archivo y gestion documental gracias a su tamano compacto.
- Extraccion de datos de formularios y facturas: se le puede pedir que transcriba campos concretos de una imagen, integrándolo en flujos de contabilidad o ERP.
- Procesamiento por lotes en hardware modesto: con 2,27 mil millones de parametros cabe en GPUs de consumo, lo que permite ejecutar OCR masivo sin coste de API.
- Preprocesado para sistemas RAG: convertir capturas o PDFs escaneados en texto indexable antes de pasarlo a un motor de busqueda vectorial.
- Accesibilidad: transcripcion de imagenes con texto para lectores de pantalla o herramientas de apoyo.
- Automatizacion de la entrada de datos: capturar tickets, albaranes o etiquetas y convertirlos en registros estructurados en un pipeline interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): en torno a 4,5-5 GB solo para los pesos, mas memoria para el proyector de vision y el cache de atencion.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,5-3 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1,5-2 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion de 4 u 8 bits (por ejemplo RTX 3060, RTX 4060 Ti).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; la conversion a GGUF para llama.cpp u Ollama no esta documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Smiling17/qwen35-2b-ocr-v2-merged | 2,27 B | no disponible | Apache 2.0 | OCR / image-text-to-text |
| Qwen2.5-VL-3B-Instruct | 3 B aprox. | 32k aprox. | Apache 2.0 | Vision-language general |
| SmolVLM-2B-Instruct | 2 B aprox. | 8k aprox. | Apache 2.0 | Vision-language ligero |
| PaddleOCR (familia) | variable | no aplica | Apache 2.0 | OCR especializado |

La comparativa con alternativas de OCR especializado es orientativa: no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconocen sesgos concretos y la cobertura de dominios (idiomas, tipografias, calidad de escaneo).
- Riesgo de alucinacion en la transcripcion: al ser un modelo generativo, puede inventar o corregir texto en imagenes de baja calidad.
- Idiomas: solo se declara ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sin resultados de benchmarks publicados, no es posible validar su precision frente a alternativas especializadas en OCR.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen3.5-2B) y de los datos de entrenamiento no documentados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion de la comunidad.
- Para produccion seria recomendable evaluar con un conjunto propio de imagenes antes de sustituir un motor de OCR dedicado.

## Enlaces

- Hugging Face: https://huggingface.co/Smiling17/qwen35-2b-ocr-v2-merged
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
