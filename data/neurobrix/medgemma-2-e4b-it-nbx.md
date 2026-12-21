# Neurobrix/medgemma-2-E4B-it-nbx

## Resumen

Neurobrix/medgemma-2-E4B-it-nbx es una distribucion optimizada del modelo multimodal medico google/medgemma-2-E4B-it, publicada por Neurobrix bajo su runtime propio (libreria `neurobrix`, con soporte de kernels Triton para inferencia local). El modelo base es un modelo de vision-lenguaje de Google orientado a tareas clinicas, con arquitectura de tipo Mixture of Experts (el sufijo E4B indica aproximadamente 4B de parametros activos) y capacidad image-text-to-text: recibe imagenes medicas junto con texto y genera respuestas en lenguaje natural.

La relevancia de esta variante radica en que empaqueta el modelo base en un formato pensado para ejecucion local con el stack de Neurobrix, lo que facilita el despliegue en entornos con requisitos de privacidad (datos clinicos que no deben salir del perimetro) y reduce la dependencia de infraestructura cloud. El repositorio ocupa 17,3 GB, coherente con pesos en precision alta del modelo base.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es Health AI Developer Foundations, una licencia especifica de Google para modelos de salud que impone obligaciones adicionales frente a licencias permisivas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), variante Mixture of Experts segun el sufijo E4B del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el nombre E4B sugiere ~4B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos de 17,3 GB; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (acceso gated) |
| Formato de pesos | no disponible (libreria `neurobrix`; tamano del repo 17,3 GB) |

## Arquitectura y entrenamiento

El modelo deriva de google/medgemma-2-E4B-it, un modelo multimodal de Google disenado para interpretacion de imagenes medicas y texto clinico. La nomenclatura E4B apunta a una arquitectura Mixture of Experts con aproximadamente 4B de parametros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. La informacion proporcionada no detalla el numero de expertos, el numero total de parametros ni la longitud de contexto nativa.

La variante de Neurobrix no es un reentrenamiento: los tags indican `base_model:finetune:google/medgemma-2-E4B-it`, por lo que se trata de una adaptacion de formato y runtime (kernels Triton, libreria `neurobrix`) sobre los pesos del modelo base. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el volumen de tokens, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento sobre contenido clinico en formato image-text-to-text.
- Comprension de imagenes medicas (radiologia, dermatologia, histologia y otras modalidades, segun el diseno del modelo base MedGemma).
- Respuesta a preguntas medicas en lenguaje natural a partir de una imagen y un prompt textual.
- Capacidad multimodal nativa: entrada conjunta de imagen y texto, salida textual.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Ejecucion local mediante runtime Neurobrix con kernels Triton.

## Casos de uso

- Triaje asistido de radiologia: el modelo recibe una radiografia junto con una pregunta estructurada y devuelve una descripcion preliminar; al ejecutarse localmente con Neurobrix, las imagenes no abandonan la infraestructura hospitalaria.
- Apoyo a la documentacion clinica: a partir de una imagen de una lesion o un estudio y notas del facultativo, el modelo genera un borrador de informe que el profesional revisa antes de firmar.
- Formacion medica y simulacion: se usa como tutor interactivo que responde preguntas sobre imagenes de atlas anatomicos o casos de estudio, con la ventaja de poder desplegarse en aulas sin conexion a servicios externos.
- Investigacion en imagen medica: generacion de descripciones automaticas de cohortes de imagenes para preetiquetado y filtrado previo en pipelines de anotacion.
- Asistencia en consulta de atencion primaria: analisis de imagenes dermatologicas capturadas con camara para orientar la derivacion, con el modelo ejecutandose en un equipo del centro sanitario.
- Integracion en aplicaciones de salud con requisitos de soberania del dato: el runtime local y la licencia especifica de salud permiten construir productos donde la inferencia ocurre en el perimetro del cliente.
- Prototipado rapido con el stack Neurobrix: desarrolladores que ya usan la libreria `neurobrix` pueden cargar este checkpoint sin adaptar su codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 17,3 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp16 del modelo completo); una carga completa en GPU requeriria al menos ~18-20 GB de VRAM, aunque el dato no esta confirmado.
- GPU recomendadas: no disponible. Por tamano del repo, GPUs de 24 GB o mas (RTX 4090, L40S, A100 40GB, H100) serian las candidatas naturales, pero no hay recomendacion oficial en la informacion proporcionada.
- Cabe en consumer GPU: previsiblemente si en RTX 4090 (24 GB) si se confirma el tamano de pesos; no confirmado para GPUs de 16 GB o menos.
- Opciones de despliegue: runtime `neurobrix` con kernels Triton (libreria declarada en el repo). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/medgemma-2-E4B-it-nbx | no disponible (~4B activos por nomenclatura E4B) | no disponible | health-ai-developer-foundations | Gated en Hugging Face |
| google/medgemma-2-E4B-it (modelo base) | no disponible | no disponible | Health AI Developer Foundations | Gated en Hugging Face |
| google/medgemma-4b-it (generacion anterior) | ~4B | no disponible | Health AI Developer Foundations | Gated en Hugging Face |
| google/medgemma-27b-text-it | ~27B | no disponible | Health AI Developer Foundations | Gated en Hugging Face |

La comparativa se limita a la familia MedGemma porque la informacion disponible no incluye otros modelos medicos multimodales con datos verificables. La diferencia clave de la variante Neurobrix frente al modelo base es el empaquetado y el runtime (libreria `neurobrix` + Triton) para inferencia local; los pesos subyacentes son los mismos.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia Health AI Developer Foundations: no es una licencia permisiva estandar; impone obligaciones especificas para uso en salud y debe revisarse antes de cualquier despliegue comercial o clinico.
- Uso clinico: el modelo es una herramienta de apoyo; no sustituye el juicio de un profesional sanitario y no debe usarse como diagnostico autonomo.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones o hallazgos inexistentes en la imagen; en contexto medico el impacto es alto.
- Sesgos conocidos: no disponible en la informacion proporcionada; los modelos medicos suelen arrastrar sesgos de los datasets de entrenamiento (demografia, modalidades sobrerrepresentadas).
- Idiomas soportados: no especificados, lo que impide garantizar calidad multilingue.
- Longitud de contexto: no documentada, lo que limita planificar casos de uso con historiales clinicos largos.
- Documentacion tecnica escasa: sin detalles de cuantizacion, formato exacto de pesos ni requisitos de hardware verificados.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad.
- Dependencia del runtime `neurobrix`: la portabilidad a otros motores de inferencia no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/medgemma-2-E4B-it-nbx
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
