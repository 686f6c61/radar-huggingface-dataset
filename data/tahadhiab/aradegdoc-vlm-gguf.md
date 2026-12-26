# tahadhiab/aradegdoc-vlm-gguf

## Resumen

AraDegDoc-VLM-2B v2.1.1 (GGUF) es una version cuantizada en formato GGUF del modelo de vision-lenguaje `tahadhiab/aradegdoc-vlm`, desarrollado por Taha Mohammed Mohammed Saleh Dhiab. Se trata de un modelo especializado en OCR y extraccion de campos de documentos en arabe, construido como un ajuste LoRA sobre `Qwen/Qwen3.5-2B`, lo que le da una base de aproximadamente 2.000 millones de parametros.

El modelo resuelve el problema de la extraccion estructurada de informacion a partir de imagenes de documentos en arabe, una tarea con escasez de modelos abiertos especificos. Su relevancia actual radica en que se distribuye en cuantizaciones Q4_K_M y Q8_0 junto con el proyector multimodal (`mmproj`), lo que permite ejecutarlo en hardware de consumo mediante `llama.cpp`, LM Studio u Ollama, sin necesidad de GPUs de centro de datos.

La ficha corresponde a la version GGUF publicada el 16 de diciembre de 2026, con un tamano de repositorio de 7,3 GB y 3602 descargas acumuladas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en `Qwen/Qwen3.5-2B` con ajuste LoRA y proyector multimodal (mmproj) |
| Parametros totales | Aproximadamente 2B (derivados del modelo base `Qwen/Qwen3.5-2B`; el recuento exacto no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (pesos del modelo); F16 (proyector multimodal y adaptador LoRA) |
| Idiomas soportados | No disponible (etiquetado como `arabic`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`aradegdoc-vlm-2b-Q4_K_M.gguf`, `aradegdoc-vlm-2b-Q8_0.gguf`, `mmproj-aradegdoc-vlm-2b-f16.gguf`, `aradegdoc-vlm-2b-lora-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre la base `Qwen/Qwen3.5-2B`, ajustada mediante LoRA (el repositorio incluye el adaptador `aradegdoc-vlm-2b-lora-f16.gguf` de 20,83 MB). La componente visual se distribuye como un proyector multimodal independiente (`mmproj-aradegdoc-vlm-2b-f16.gguf`, 637,27 MB), un patron habitual en los VLM convertidos a GGUF para `llama.cpp`. La nomenclatura "v2.1.1" indica una version revisada del ajuste orientado a OCR y extraccion de documentos en arabe.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla del ajuste LoRA sobre el modelo base y la conversion a GGUF. El pipeline declarado es `image-text-to-text` y los tags confirman la orientacion a OCR y `document-extraction` en arabe.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): el modelo recibe una imagen de documento y un prompt de texto y devuelve una respuesta.
- OCR y extraccion de campos de documentos en arabe: la model card muestra un ejemplo de prompt para extraer campos de un documento en un unico objeto JSON.
- Extraccion estructurada: el uso recomendado (`-p "Extract the document fields from the image into a single JSON object." -n 256 --temp 0`) sugiere salida en formato JSON determinista.
- Ejecucion local en hardware de consumo mediante cuantizacion Q4_K_M (~1,2 GB) y Q8_0 (~1,9 GB).
- Servido con API compatible con OpenAI mediante `llama-server`.
- No se documenta soporte de tool calling, agentes, multi-step reasoning, capacidades de audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- Digitalizacion de documentos administrativos arabes: el modelo recibe imagenes de formularios y devuelve los campos extraidos en JSON, apto para pipelines de ingestion documental donde no se quiere depender de servicios en la nube.
- Onboarding de expedientes en entornos con conectividad limitada: al ejecutarse en local con Q4_K_M (~1,2 GB) sobre GPU de consumo o CPU, permite procesar documentos sin enviar datos sensibles a terceros.
- Prototipado rapido de pipelines OCR con `llama-server`: la API compatible con OpenAI facilita integrar el modelo en aplicaciones existentes sin reescribir el codigo de cliente.
- Pruebas de calidad en investigacion sobre OCR en arabe: el formato GGUF y la disponibilidad del adaptador LoRA permiten comparar variantes cuantizadas (Q4_K_M frente a Q8_0) en terminos de precision de extraccion frente a coste computacional.
- Integracion en escritorio con LM Studio: el flujo documentado (cargar el GGUF y adjuntar el `mmproj` como proyector visual) permite a usuarios no tecnicos procesar documentos locales.
- Despliegue en edge computing: el tamano reducido de las cuantizaciones permite incluirlo en dispositivos con 4-8 GB de VRAM o en CPU con suficiente RAM, para tareas de digitacion en campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, metricas de OCR (CER/WER) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~1,2 GB de pesos + ~0,62 GB del proyector multimodal (~1,8 GB base, mas overhead de contexto y KV cache); Q8_0 ~1,9 GB de pesos + ~0,62 GB del proyector (~2,5 GB base).
- GPU recomendadas: cualquier GPU con al menos ~3-4 GB de VRAM libre para Q4_K_M; GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo soportan holgadamente.
- Caben en GPU de consumo: si, en GPUs consumer con >= 4 GB de VRAM (p. ej., RTX 3060/4060 o superiores).
- Opciones de despliegue: `llama-mtmd-cli`, `llama-server` (API compatible OpenAI), LM Studio, Ollama (con la advertencia del autor de que el soporte multimodal/mmproj en Ollama depende de la version).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B GGUF | ~2B | No disponible | OCR/document extraction en arabe | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3.5-2B (base) | ~2B | No disponible en la informacion | VLM generalista | Segun el modelo base | Hugging Face |
| Otros VLM especificos para arabe | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria. En la informacion proporcionada unicamente se identifica como referencia el modelo base `Qwen/Qwen3.5-2B` y el modelo no cuantizado `tahadhiab/aradegdoc-vlm`.

## Limitaciones y advertencias

- Alcance restringido: el modelo esta especializado en OCR y extraccion de documentos en arabe; no se documenta un rendimiento generalista fuera de esa tarea.
- Idioma: el etiquetado indica `arabic`, pero no hay informacion sobre idiomas secundarios soportados.
- Riesgo de alucinacion: no se han publicado evaluaciones que cuantifiquen el riesgo de alucinacion en la extraccion de campos, especialmente con documentos de baja calidad o ruido visual.
- Compatibilidad con Ollama: el autor advierte que el soporte vision/mmproj depende de la version de Ollama; recomienda `llama-server`, `llama-mtmd-cli` o LM Studio para asegurar la multimodalidad.
- Licencia Apache-2.0: permite uso comercial, aunque se debe verificar la licencia del modelo base (`Qwen/Qwen3.5-2B`) en su propio repositorio antes de produccion.
- Ausencia de datos de contexto: no se indica la longitud de contexto soportada, lo que limita la planificacion de conversaciones multi-turno o documentos con prompts extensos.
- Recuento de parametros no verificado: el tamano de ~2B se infiere del nombre y del modelo base; el autor no lo confirma explicitamente.
- Datos de robustez no disponibles: no hay informacion sobre sesgos, comportamiento con documentos manuscritos, tipos de letra variados o imagenes degradadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Modelo base: https://huggingface.co/tahadhiab/aradegdoc-vlm
- Modelo Qwen base mencionado: `Qwen/Qwen3.5-2B` (sin enlace directo proporcionado en la informacion disponible)
