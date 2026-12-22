# saivikasps/saralcreditai

## Resumen

SaralcreditAI (nombre en clave MunimAI) es un sistema agéntico de asistencia crediticia y de esquemas gubernamentales para pequeñas y medianas empresas (MSME) en India, desarrollado por el equipo Bharatstack (P S Saivikas Setty y Karthik S Rao, Nitte Meenakshi Institute of Technology) para el certamen Tech4Bharat 2026. El repositorio de Hugging Face no contiene pesos de modelo propios: es un paquete de distribución que reúne el código fuente del proyecto (licencia MIT), una guía de reinicio de despliegue y un manifiesto con los modelos de terceros utilizados y sus hashes SHA-256.

El sistema resuelve el problema de acceso al crédito de pequeños negocios indios mediante un flujo multiagente: el propietario habla o escribe en kannada, hindi o inglés, los agentes convierten facturas y documentos en registros contables, contrastan la situación del negocio con 24 esquemas gubernamentales y 1.283 reglas oficiales (cada respuesta cita la cláusula de origen) y preparan un expediente bancario sellado y verificable con código QR. El propietario controla qué ve el banco y este presta directamente, sin que el proyecto actúe como prestamista.

El stack de inferencia combina Qwen2.5-7B-Instruct-AWQ servido con vLLM para razonamiento y redacción, BAAI/bge-m3 para embeddings de búsqueda, Gemma 3n E4B en GGUF de 4 bits para matemáticas y EasyOCR para lectura de facturas fotografiadas. El proyecto fue prototipo de competición no seleccionado; la demo en vivo está desactivada y el repositorio conserva todo lo necesario para relanzarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: sistema multiagente orquestado sobre modelos de terceros (Qwen2.5-7B-Instruct-AWQ para razonamiento, BAAI/bge-m3 para embeddings, Gemma 3n E4B GGUF 4-bit para matemáticas, EasyOCR para OCR) |
| Parametros totales | No disponible (depende del modelo de cada tarea; el principal es Qwen2.5-7B, 7.000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (heredada de los modelos subyacentes; Qwen2.5-7B soporta hasta 128K tokens según su propia ficha) |
| Tipos de cuantizacion | AWQ (Qwen2.5-7B-Instruct-AWQ) y GGUF 4-bit (Gemma 3n E4B) |
| Idiomas soportados | Inglés (en), hindi (hi), kannada (kn) |
| Licencia | MIT para el código del proyecto; cada modelo de terceros conserva su propia licencia |
| Formato de pesos | El repositorio no incluye pesos (0,0 GB); el manifiesto referencia modelos públicos en AWQ y GGUF |

## Arquitectura y entrenamiento

SaralcreditAI no entrena un modelo fundacional propio: es una capa de orquestación agéntica sobre modelos preentrenados de terceros. El componente de razonamiento y redacción es Qwen2.5-7B-Instruct-AWQ, servido con vLLM; la búsqueda semántica sobre las 1.283 reglas de los 24 esquemas gubernamentales usa embeddings de BAAI/bge-m3; las operaciones matemáticas se delegan en Gemma 3n E4B cuantizado a 4 bits en GGUF; y la lectura de facturas fotografiadas se realiza con EasyOCR. El manifiesto (`models_manifest.json`) incluye el SHA-256 de cada archivo exacto y el repositorio público de origen, y el script `scripts/box/restore_models.py` permite descargar y verificar la identidad de los pesos.

El flujo de trabajo es multiagente y con recuperación aumentada (RAG): los agentes transforman facturas y documentos en libros contables, verifican al propietario frente a los esquemas con citación de cláusula, y generan un expediente bancario sellado y comprobable mediante código QR. El acceso del banco al expediente requiere el consentimiento explícito del propietario. No se dispone de información sobre datos de entrenamiento propio, ajuste fino, RLHF o DPO en la documentación proporcionada.

## Capacidades

- Procesamiento de lenguaje natural multilingüe en inglés, hindi y kannada, tanto por voz como por texto.
- Conversión de facturas y documentos (incluidas fotografías) en registros contables mediante OCR y agentes.
- Búsqueda y verificación sobre 24 esquemas gubernamentales indios con 1.283 reglas oficiales, con citación de la cláusula de origen en cada respuesta.
- Razonamiento multi-paso y orquestación de agentes para tareas financieras.
- Cálculos matemáticos delegados a Gemma 3n E4B.
- Generación de expedientes bancarios sellados y verificables con código QR.
- Control de acceso y consentimiento del propietario sobre qué información ve el banco.
- Integraciones en versión sandbox o de muestra con Account Aggregator, GST y Udyam.

## Casos de uso

- Atención y asesoría a pequeños comercios en su idioma: el propietario plantea su situación en kannada, hindi o inglés y los agentes responden citando la cláusula oficial aplicable, lo que reduce la barrera idiomática y documental en la solicitud de esquemas.
- Contabilidad automática a partir de facturas: las fotografías de facturas se procesan con EasyOCR y los agentes las convierten en libros contables, eliminando la transcripción manual para negocios sin personal administrativo.
- Verificación de elegibilidad para esquemas gubernamentales: el sistema contrasta los datos del negocio con 24 esquemas y 1.283 reglas, indicando qué programa aplica y por qué, con trazabilidad de la cláusula.
- Preparación de expedientes de crédito para bancos: los agentes generan un archivo sellado y comprobable con QR que el banco puede validar, actuando el sistema como enlace de confianza sin prestar directamente.
- Evaluación de riesgo preliminar para entidades financieras: el banco recibe un expediente estructurado y verificable solo con el consentimiento del propietario, lo que agiliza la originación de microcréditos.
- Formación y divulgación financiera: al explicar las reglas con su cláusula de origen, el sistema sirve como herramienta educativa para propietarios y agentes de extensión en zonas con baja alfabetización financiera.
- Integración en flujos de originación con sandbox de Account Aggregator, GST y Udyam: permite probar el pipeline completo antes de conectar APIs de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el componente principal (Qwen2.5-7B-Instruct-AWQ) requiere aproximadamente 6-8 GB de VRAM en cuantización AWQ de 4 bits, y Gemma 3n E4B en GGUF 4-bit añade unos 2-3 GB.
- GPU recomendadas: no especificadas en la documentación; el despliegue con vLLM sugiere GPU con al menos 16 GB de VRAM para el modelo principal con margen de caché KV.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas de 12-16 GB o superiores (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) para el modelo principal en AWQ; no confirmado por el autor.
- Opciones de despliegue: vLLM para Qwen2.5-7B-Instruct-AWQ; llama.cpp u Ollama para el GGUF de Gemma 3n E4B; EasyOCR y BAAI/bge-m3 como servicios auxiliares. La guía `RESTART_GUIDE.md` describe el montaje completo (GPU, base de datos, web y comprobaciones).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. El repositorio no publica comparativas frente a otros sistemas de asistencia crediticia o agentes financieros, y no se dispone de datos de rendimiento propios para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un prototipo de competición (Tech4Bharat 2026) que no fue seleccionado; la demo en vivo está desactivada.
- Los negocios de ejemplo son datos inventados y las comprobaciones con Account Aggregator, GST y Udyam son versiones sandbox o de muestra.
- Los socios mencionados en la presentación eran planes, no acuerdos firmados.
- El repositorio no contiene pesos de modelo: su uso requiere descargar los modelos de terceros y verificar sus hashes con el manifiesto.
- Cada modelo de terceros conserva su propia licencia, distinta de la MIT del código del proyecto; es necesario revisar las condiciones de Qwen2.5-7B, BAAI/bge-m3, Gemma 3n y EasyOCR antes de un uso comercial.
- Cobertura idiomática limitada a inglés, hindi y kannada; no se documenta soporte para otras lenguas de India.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de precisión en la verificación de reglas; al citar cláusulas oficiales, cualquier error de recuperación se propaga a la respuesta.
- No se documentan garantías de seguridad, auditoría ni cumplimiento normativo para uso en producción financiera real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saivikasps/saralcreditai
- Código fuente y documentación: https://github.com/sai20065/SaralcreditAI
- Qwen2.5-7B-Instruct-AWQ: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-AWQ
- BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Gemma 3n E4B GGUF (unsloth): https://huggingface.co/unsloth/gemma-3n-E4B-it-GGUF
