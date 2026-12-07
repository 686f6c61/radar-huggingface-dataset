# vergeimpex/VergeOCR-4B

## Resumen

VergeOCR-4B es un modelo de visión-lenguaje especializado en OCR y parseo de documentos, desarrollado por vergeimpex como un fine-tuning de LightOnOCR-3-4B. Está construido sobre la arquitectura Qwen3.5 (tag `qwen3_5` en Hugging Face) y se distribuye con pipeline `image-text-to-text`, lo que significa que recibe imágenes y produce texto, con especial énfasis en la extracción estructurada de contenido documental, incluyendo tablas en HTML.

El modelo cuenta con 4.539.265.536 parámetros totales (aproximadamente 4,5 mil millones), según los pesos en safetensors, y un repositorio de 9,1 GB. Su licencia es Apache 2.0, aunque el acceso está restringido mediante gating en Hugging Face, por lo que es necesario aceptar las condiciones del autor antes de descargarlo.

Es relevante para flujos de digitalización y comprensión documental: al derivar de LightOnOCR-3-4B y mantener la familia Qwen3.5, se posiciona como una alternativa especializada para convertir imágenes de documentos en texto y estructuras tabulares, aunque su publicación muy reciente (diciembre de 2026) y la ausencia de métricas publicadas obligan a validarlo empíricamente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basado en Qwen3.5 (tag `qwen3_5`) |
| Parametros totales | 4.539.265.536 (aprox. 4,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | lightonai/LightOnOCR-3-4B (fine-tune) |
| Tamano del repositorio | 9,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

VergeOCR-4B es un fine-tune de LightOnOCR-3-4B, que a su vez se apoya en la familia Qwen3.5 según los tags del repositorio. Se trata, por tanto, de un modelo vision-lenguaje con un codificador de imagen acoplado a un decoder de lenguaje, orientado a tareas de image-text-to-text. Los tags `ocr`, `document-parsing` y `html-tables` indican que el ajuste fino se ha centrado en la transcripción de texto en imágenes y en la conversión de tablas documentales a HTML estructurado.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) más allá de la herencia arquitectónica de Qwen3.5 y del modelo base LightOnOCR-3-4B.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Parseo de documentos: extracción de texto estructurado a partir de capturas o escaneos.
- Conversión de tablas a HTML (`html-tables`), útil para preservar la estructura tabular en la salida.
- Generación de texto conversacional en el contexto de image-text-to-text (tag `conversational`).
- Procesamiento de entradas imagen-texto mediante el pipeline `transformers` de image-text-to-text.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia compatibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo recibe la imagen del documento y devuelve el texto transcrito, lo que permite alimentar sistemas de contabilidad con datos extraídos de forma automática.
- Extracción de tablas financieras: gracias a su especialización en `html-tables`, puede convertir tablas de balances o informes en HTML estructurado para su posterior parseo y carga en bases de datos.
- Procesamiento de formularios escaneados: uso en pipelines de back-office para convertir formularios en papel o PDF rasterizado en texto editable, reduciendo la introducción manual de datos.
- Enriquecimiento de archivos históricos: digitalización de documentos antiguos o mal escaneados donde un OCR clásico falla y se requiere un modelo vision-lenguaje que interprete el contexto visual.
- Automatización de la ingesta documental en RAG: el texto y las tablas extraídas por VergeOCR-4B pueden indexarse en un sistema de recuperación aumentada para consultar documentación corporativa.
- Verificación de documentos en procesos KYC: extracción de campos de identificadores o contratos a partir de imágenes, con revisión humana posterior dado que no hay benchmarks publicados que garanticen la precisión.
- Preprocesado en pipelines de accesibilidad: conversión de documentos escaneados en texto legible por lectores de pantalla, aprovechando la salida conversacional del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,5 B parámetros en safetensors (fp16/bf16), se requieren aproximadamente 9 GB solo para los pesos, más el overhead del codificador visual y de la caché KV; en la práctica, entre 12 y 16 GB de VRAM para inferencia en precisión nativa.
- Cuantización: no se publican variantes GGUF ni cuantizadas en el repositorio; sería necesario generarlas a partir de los safetensors para reducir requisitos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegues de producción; en consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubren la inferencia en fp16 con margen.
- ¿Cabe en consumer GPU? Sí, en GPUs de 16-24 GB (RTX 4080/4090, 3090, 4060 Ti de 16 GB con cuantización), siempre que se gestione el codificador visual y el contexto.
- Opciones de despliegue: `transformers` (librería declarada), y por compatibilidad con endpoints, servidores de inferencia tipo TGI o vLLM si soportan la arquitectura Qwen3.5; llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| VergeOCR-4B | 4,5 B | no disponible | OCR y parseo de documentos (fine-tune de LightOnOCR-3-4B) | Apache 2.0 | Gated |
| LightOnOCR-3-4B | no disponible en la información | no disponible | OCR (modelo base) | no disponible en la información | no disponible |
| Qwen3.5 (familia base) | no disponible en la información | no disponible | Vision-lenguaje generalista | no disponible en la información | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de precisión: no hay evidencia pública de su calidad en OCR o parseo de tablas frente al modelo base.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear automatizaciones de CI/CD.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin validación previa.
- Longitud de contexto no disponible: el rendimiento en documentos muy largos o con muchas páginas es desconocido.
- Riesgo de alucinación inherente a los modelos vision-lenguaje: puede generar texto o celdas de tabla que no aparecen en la imagen, especialmente con documentos de baja calidad.
- Sesgos: no documentados por el autor; al derivar de un modelo base, puede heredar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el gating y la ausencia de garantías del autor recomiendan revisar los términos antes de integrarlo en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin comunidad que reporte incidencias ni correcciones.
- No se ofrecen pesos cuantizados: el despliegue en hardware limitado exige conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vergeimpex/VergeOCR-4B
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
