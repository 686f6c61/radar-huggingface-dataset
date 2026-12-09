# tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise065-hires

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise065-hires` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen, especializado en extraccion estructurada de documentos vietnamitas. Lo publica el usuario independiente tanphongsudo y esta disenado para dos tareas concretas: extraccion de JSON guiada por esquema (Part 1 Schema-Guided JSON) e induccion de esquema (Part 2 Schema Induction), es decir, generar la estructura JSON a partir del contenido del documento cuando no se proporciona un esquema previo.

Se trata de un modelo de vision-lenguaje (VLM) multimodal con pipeline `image-text-to-text`, exportado como pesos fusionados en `bfloat16` (merged 16-bit) a partir de un checkpoint de ajuste fino. El ajuste emplea la tecnica WiSE-FT con un coeficiente alpha de 0,65, que interpola los pesos del modelo ajustado con los del modelo base para mitigar el olvido catastrofico y preservar capacidades generales del modelo original.

El modelo tiene 2.213.241.664 parametros (aproximadamente 2,2 mil millones) y un repositorio de 4,4 GB. Su relevancia radica en que aborda un nicho poco cubierto: la digitalizacion y estructuración de documentos en vietnamita, un idioma con escasa representacion en modelos de OCR y extraccion de documentos. El checkpoint fusionado se publica con el preprocesador nativo completo del modelo base, incluyendo un `longest_edge` de 16.777.216, lo que sugiere soporte para imagenes de muy alta resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-2B; vision-lenguaje con pipeline image-text-to-text |
| Parametros totales | 2.213.241.664 (aprox. 2,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bfloat16 (merged 16-bit); otras cuantizaciones no disponibles |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer multimodal de la familia Qwen3.5 que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. El ajuste fino se realizo sobre la revision fijada `15852e8c16360a2fea060d615a32b45270f8a8fc` del modelo base y se exporto como checkpoint fusionado en `bfloat16`.

La innovacion tecnica principal es el uso de WiSE-FT (Weight-Space Ensembling for Fine-Tuning) con alpha=0,65. Esta tecnica interpola linealmente los pesos del modelo ajustado y del modelo base, lo que reduce la degradacion de capacidades generales (olvido catastrofico) a costa de un ajuste algo menos agresivo a la tarea objetivo. El checkpoint se publica junto con el `preprocessor_config` nativo del modelo base, con `longest_edge=16777216`, lo que habilita el procesamiento de imagenes de resolucion muy alta, adecuado para documentos escaneados con texto denso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Extraccion estructurada de documentos: generacion de JSON guiado por un esquema proporcionado (Part 1 Schema-Guided JSON).
- Induccion de esquema: generacion de la estructura JSON a partir del contenido del documento sin esquema previo (Part 2 Schema Induction).
- OCR y comprension de documentos en vietnamita: lectura de texto en imagenes y su conversion a datos estructurados.
- Procesamiento de imagenes de alta resolucion gracias al `longest_edge` de 16.777.216 del preprocesador nativo.
- Capacidades bilingues limitadas a vietnamita e ingles.
- Conversacional (tag `conversational`), con soporte para interacciones multi-turno segun los metadatos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision general (mas alla de OCR de documentos): no documentadas.

## Casos de uso

- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y genera un JSON con los campos extraidos (importes, fechas, proveedores) siguiendo un esquema predefinido, lo que permite integrar los datos directamente en sistemas de contabilidad.
- Extraccion de datos de formularios y solicitudes: dado un formulario escaneado y su esquema de campos, el modelo produce la representacion JSON estructurada para su volcado en bases de datos o CRM.
- Procesamiento de documentos de identidad y certificados: lectura de documentos oficiales vietnamitas con texto denso, aprovechando la alta resolucion de imagen soportada por el preprocesador.
- Induccion de esquema para documentos desconocidos: cuando no se dispone de un esquema previo, el modelo infiere la estructura de campos del documento (Part 2), util para explorar lotes de documentos heterogeneos antes de definir un pipeline de extraccion.
- Automatizacion de archivo y gestion documental: clasificacion y estructuración de grandes volumenes de documentos escaneados en vietnamita para su indexacion y busqueda posterior.
- Pipeline de OCR asistido en entornos con recursos limitados: con solo 2,2 B de parametros, el modelo puede desplegarse en infraestructura modesta (una sola GPU consumer de gama alta) para tareas de extraccion por lotes, donde modelos mayores resultarian prohibitivos en coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4-5 GB solo para pesos, mas el overhead del codificador visual y las activaciones; en la practica, entre 6 y 8 GB para contextos cortos.
- Cuantizacion a 8 bits: aproximadamente 2,5-3 GB de pesos; a 4 bits: aproximadamente 1,5-2 GB, aunque no se han publicado versiones GGUF oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100 o H100 para despliegues por lotes de alto throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en bf16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servir a escala; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise065-hires | 2,2 B | no disponible | VLM OCR y extraccion de documentos en vietnamita | no disponible | Hugging Face (repo propio) |
| Qwen/Qwen3.5-2B (base) | 2,2 B | no disponible | VLM generalista multilingue | no disponible | Hugging Face |
| Modelos OCR especializados en vietnamita (p. ej. VietOCR) | variable (decenas de millones) | no aplica | OCR de texto, sin salida JSON estructurada | variable | Hugging Face / GitHub |
| VLMs generalistas de 2-3 B (p. ej. Qwen2-VL-2B) | 2-3 B | no disponible | Vision-lenguaje generalista | variable | Hugging Face |

La comparativa con VietOCR es cualitativa: VietOCR realiza reconocimiento de texto sin generar estructuras JSON, mientras que este modelo aborda la extraccion estructurada extremo a extremo. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a extraccion estructurada de documentos vietnamitas; su rendimiento en otras tareas de vision o en otros idiomas puede degradarse respecto al modelo base.
- Idiomas limitados: solo vietnamita e ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen3.5-2B y contactar con el autor antes de un despliegue en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en el JSON de salida, especialmente con documentos de baja calidad o esquemas ambiguos; se recomienda validacion posterior contra el esquema.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas, por lo que la evaluacion debe hacerse sobre el dominio concreto de uso.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente y sin validacion por parte de la comunidad; no hay informes de terceros sobre su comportamiento.
- Tecnica WiSE-FT con alpha=0,65: la interpolacion con el modelo base reduce el ajuste a la tarea; puede ser menos preciso que un ajuste completo en casos dificiles.
- Sin versiones cuantizadas publicadas: el despliegue en hardware limitado requiere convertir los pesos manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise065-hires
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de Qwen en GitHub: https://github.com/QwenLM
- Paper de WiSE-FT (Weight-Space Ensembling for Fine-Tuning): https://arxiv.org/abs/2109.01903
- Configuracion de la submission: `submission_config.json` dentro del repositorio del modelo
