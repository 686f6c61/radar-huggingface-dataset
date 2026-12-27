# zenlm/zen-designer-235b-a22b-instruct

## Resumen

Zen Designer 235B-A22B Instruct es un modelo multimodal de vision y lenguaje especializado en generacion y sintesis de diseno de interfaces, desarrollado por Zen LM en colaboracion con Hanzo AI, Inc. y Zoo Labs Foundation. Se presenta como el checkpoint de generacion directa de diseno dentro de la suite independiente de especialistas Zen LM, complementario a las variantes Thinking (razonamiento de diseno en varios pasos) y GGUF (cuantizada para entornos locales). El modelo resuelve tareas como sintesis de UI y layouts, critica visual, OCR y respuesta a preguntas sobre imagenes, con un pipeline declarado de visual-question-answering.

Con 235.670.022.896 parametros totales (metadatos del Hub) y una arquitectura MoE segun las etiquetas del modelo, el identificador 235B-A22B sugiere 22B parametros activos, aunque el autor no publica ese dato explicito en la model card. El repositorio pesa 471,3 GB en safetensors, lo que indica pesos en precision alta y un despliegue orientado a infraestructura de servidor. La licencia Apache-2.0 y el soporte declarado de ingles y chino lo hacen relevante para equipos que necesitan un modelo de diseno multimodal con permisos comerciales amplios y compatibilidad con el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer; detalles internos no disponibles) |
| Parametros totales | 235.670.022.896 |
| Parametros activos | 22B (inferido del nombre A22B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (repo separado zen-designer-gguf); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo es multimodal (image-text-to-text) y MoE, con 235.670.022.896 parametros totales segun los metadatos del Hub y un identificador que sugiere 22B parametros activos por token. La model card no detalla el numero de expertos, la dimension oculta, el encoder de vision ni la estrategia de enrutamiento. El pipeline declarado es visual-question-answering, lo que encaja con un uso centrado en entrada de imagenes y texto y salida de texto (descripciones, codigo de interfaz, criticas visuales, OCR).

No se publican datos de entrenamiento en la informacion disponible: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El autor menciona una "plantilla de razonamiento dedicada" solo para el checkpoint Thinking, no para este Instruct.

## Capacidades

- Generacion directa de diseno: sintesis de interfaces y layouts a partir de instrucciones de texto e imagenes.
- Critica visual y evaluacion de disenos existentes.
- OCR y extraccion de texto presente en imagenes.
- Visual question answering: responder preguntas sobre el contenido de imagenes.
- Multimodalidad image-text-to-text con salida en formato instruct.
- Soporte declarado de ingles y chino.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con la libreria transformers.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en esta variante (la model card remite a la variante Thinking para razonamiento de diseno en varios pasos).

## Casos de uso

- Generacion de prototipos de UI: a partir de una descripcion textual o una captura de referencia, el modelo produce estructuras de interfaz y layouts en formato instruct para acelerar el diseno inicial.
- Critica de disenos automatizada: como modelo de visual-question-answering, puede evaluar capturas de producto y devolver observaciones sobre jerarquia visual o coherencia, integr able en revisiones de diseno.
- OCR en flujos documentales: extraccion de texto de imagenes (capturas, mockups, documentos escaneados) con salida en ingles o chino.
- Asistentes de diseno en herramientas internas: el formato instruct y la compatibilidad con transformers permiten integrarlo como backend de una herramienta de generacion de mockups.
- Analisis de accesibilidad y consistencia visual: preguntas sobre capturas para detectar problemas de contraste, alineacion o espaciado en revisiones de QA de producto.
- Localizacion de interfaces: con soporte de ingles y chino, puede generar variantes de texto de interfaz en ambos idiomas a partir de la imagen de origen.
- Pipelines de extraccion de informacion visual: combinando OCR y VQA para convertir capturas de pantalla en datos estructurados antes de procesarlos en un flujo posterior.
- Nota: el despliegue real exige infraestructura de servidor (471,3 GB de pesos), por lo que los usos anteriores son viables en entornos con GPU de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors suman 471,3 GB, lo que implica del orden de 235 GB en BF16 solo para pesos (mas KV cache y overhead); el despliegue completo en precision nativa requiere un nodo multi-GPU de alta capacidad.
- Para cuantizacion GGUF (repo extensible a llama.cpp/Ollama), el tamano efectivo dependeria del nivel elegido, pero con un modelo MoE de 235B totales incluso niveles agresivos superan con holgura la memoria de una GPU de consumo.
- GPU recomendadas: H100/H200 o A100 en configuraciones multi-GPU; no cabe en GPUs de consumo (RTX 4090, 5090) en precision nativa.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; variante GGUF publicada para runtimes locales tipo llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; un modelo entrenado principalmente en ingles y chino puede ofrecer menor calidad en otros idiomas.
- Riesgo de alucinacion: inherente a modelos generativos; especialmente relevante en OCR y critica visual, donde puede inventar texto o elementos no presentes en la imagen.
- Idiomas: solo se declaran ingles y chino; no hay soporte confirmado para castellano.
- Contexto: la longitud de contexto no esta publicada, lo que dificulta estimar su comportamiento en conversaciones o imagenes multiples de gran extension.
- Licencia: Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE incluido en el repositorio por si anade atribuciones o condiciones.
- Produccion: el tamano de 471,3 GB exige infraestructura de servidor; la ausencia de benchmarks publicados obliga a evaluar el modelo con datos propios antes de adoptarlo.
- Separacion de checkpoints: para tareas de razonamiento de diseno multi-paso, la model card remite explicitamente a la variante Thinking; este checkpoint esta orientado a generacion directa.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante Thinking: https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Variante GGUF: https://huggingface.co/zenlm/zen-designer-gguf
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Sitio Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
