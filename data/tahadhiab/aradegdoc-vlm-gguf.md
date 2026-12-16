# tahadhiab/aradegdoc-vlm-gguf

## Resumen

AraDegDoc-VLM-2B v2.0.1 (GGUF) es la version cuantizada en formato GGUF de AraDegDoc-VLM, un modelo de vision-lenguaje (VLM) especializado en OCR y extraccion de campos de documentos en arabe. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab y se construye como un ajuste LoRA sobre Qwen/Qwen3.5-2B, por lo que hereda la arquitectura del modelo base de Qwen y anade capacidades de procesamiento de imagenes de documentos.

El modelo resuelve un problema concreto: la digitalizacion estructurada de documentos arabes (formularios, facturas, identificaciones) convirtiendo imagenes en JSON u otra salida estructurada. Su relevancia practica radica en que el formato GGUF permite ejecutarlo en hardware de consumo mediante llama.cpp, LM Studio u Ollama, algo poco habitual en modelos especializados en arabe con vision.

Con 1.881.825.088 parametros totales (aproximadamente 1,88 mil millones) y un repositorio de 4,0 GB que incluye varias cuantizaciones y el proyector multimodal, esta pensado para despliegues locales donde la privacidad de los documentos y la ausencia de coste de API son prioritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-2B (LoRA) con proyector multimodal |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (modelo); proyector mmproj en F16 |
| Idiomas soportados | No disponibles (etiquetado como arabe en los tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA sobre Qwen/Qwen3.5-2B, un transformer de aproximadamente 2 mil millones de parametros. La parte de vision se implementa mediante un proyector multimodal separado (mmproj), que en el repositorio se distribuye en precision F16 (637,27 MB) y se carga junto al modelo mediante llama.cpp, LM Studio u Ollama. Esta separacion entre pesos del lenguaje y proyector es el esquema estandar de llama.cpp para modelos multimodales.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los tags indican que el ajuste se orienta a tareas de OCR y extraccion de documentos en arabe, pero la model card no detalla la metodologia de entrenamiento ni el volumen de datos utilizados.

## Capacidades

- Procesamiento de imagenes de documentos y extraccion de campos estructurados (salida en JSON u otro formato).
- OCR de texto en arabe impreso en documentos.
- Generacion de texto y respuestas conversacionales (tag `conversational`).
- Compatibilidad con endpoints OpenAI a traves de `llama-server`.
- Capacidad de seguir instrucciones con prompts especificos de extraccion (ejemplo en la model card: "Extract the document fields from the image into a single JSON object").
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso.
- No se documentan capacidades de audio ni thinking mode.

## Casos de uso

- Digitalizacion de formularios administrativos arabes: el modelo recibe la imagen del formulario y devuelve un JSON con los campos extraidos, integrándose en un pipeline de gestion documental.
- Extraccion de datos de facturas y recibos: con un prompt de extraccion y temperatura 0, se obtiene una salida estructurada lista para insertar en una base de datos.
- Procesamiento local de documentos sensibles: al ejecutarse en GGUF con llama.cpp, los documentos no salen del equipo, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rapido en LM Studio: carga directa del GGUF y del mmproj para probar la extraccion sobre imagenes concretas sin montar infraestructura.
- Integracion en APIs internas: `llama-server` expone una API compatible con OpenAI, lo que permite sustituir llamadas a servicios en la nube por inferencia local.
- Clasificacion y enrutado de documentos: usar la salida del modelo para identificar el tipo de documento y decidir el flujo posterior en un sistema de gestion.
- Automatizacion en entornos con GPU de consumo: el tamano de 1,88 B y las cuantizaciones Q4_K_M/Q8_0 permiten desplegar el modelo en equipos modestos para tareas de OCR por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para Q4_K_M y 1,9 GB para Q8_0, mas unos 0,6 GB del proyector mmproj en F16 (en torno a 1,8-2,5 GB en total segun configuracion).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque en estas ultimas el modelo estara muy infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `llama-mtmd-cli` (CLI multimodal), `llama-server` (API compatible con OpenAI), LM Studio y Ollama. La model card advierte que la compatibilidad de vision/mmproj en Ollama depende de la version, y recomienda `llama-server`, `llama-mtmd-cli` o LM Studio para soporte multimodal garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B (GGUF) | ~1,88 B | No disponible | OCR y extraccion documental en arabe | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | ~2 B | No disponible | Modelo generalista de texto | No disponible en la informacion | Hugging Face |
| Otros VLM de ~2 B para OCR | No disponible | No disponible | OCR multimodal | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar especializado en arabe, el rendimiento en otros idiomas puede ser limitado.
- Riesgo de alucinacion: no se han publicado evaluaciones; en tareas de extraccion de campos conviene validar la salida JSON contra un esquema.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el etiquetado sugiere un enfoque en arabe, pero no se confirman los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base Qwen3.5-2B puede tener condiciones propias que conviene revisar.
- Caveat para produccion: la model card advierte que la compatibilidad multimodal en Ollama depende de la version; para produccion se recomienda `llama-server` o LM Studio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo muy reciente y sin validacion comunitaria.
- La fecha de creacion (2026-12-16) y el volumen de validacion disponible son limitados; conviene realizar pruebas propias antes de adoptarlo en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Modelo base (safetensors): https://huggingface.co/tahadhiab/aradegdoc-vlm
- Modelo Qwen3.5-2B (base del LoRA): https://huggingface.co/Qwen/Qwen3.5-2B
