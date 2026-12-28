# Xylolabs/medgemma-2-E4B-it-GGUF

## Resumen
medgemma-2-E4B-it-GGUF es la version cuantizada en formato GGUF del modelo MedGemma 2 E4B-it de Google, una variante multimodal de 4B (denominada E4B en la nomenclatura de la coleccion) construida sobre la arquitectura Gemma 4 y afinada para instrucciones en el ambito sanitario. La cuantizacion la publica Xylolabs Inc. y esta pensada para su ejecucion local con llama.cpp, con soporte de entrada de imagen y texto (pipeline image-text-to-text) mediante un proyector de vision separado (mmproj).

El modelo base resuelve el problema de llevar un modelo multimodal de razonamiento medico a despliegues con recursos limitados (edge, portatiles, servidores modestos), manteniendo el soporte de entrada visual y de conversacion. La cuantizacion se ha realizado con OBS/GPTQ y una matriz de importancia (imatrix), preservando en BF16 las puertas de entrada y proyecciones por capa, con paquetes que van desde IQ2_M (3,5 GB) hasta Q8_K_XL (8,6 GB).

Es relevante ahora por tres motivos: el despliegue en hardware de consumo con ventanas de hasta 64K de contexto, la publicacion de medidas de fidelidad respecto a BF16 (KL y Top-1) que permiten elegir cuantizacion con criterio, y el numero de descargas acumuladas (21.701) en solo unas semanas, que indica una adopcion activa en la comunidad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal con proyector de vision); variante E4B segun la model card de Google |
| Parametros totales | 7.518.069.290 segun los metadatos del Hub para los pesos completos; la etiqueta del modelo base es E4B (4B efectivos) y no se detalla la discrepancia |
| Parametros activos | No disponible (la variante E4B es multimodal densa; la variante MoE es la A4B, distinta del modelo base de esta ficha) |
| Longitud de contexto | Hasta 64K segun la tabla de hardware del autor (ejemplo de arranque con `-c 32768`) |
| Tipos de cuantizacion | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyector de vision en mmproj-BF16 y mmproj-Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (Google), con restricciones de Section 3.2 y Prohibited Use Policy |
| Formato de pesos | GGUF (llama.cpp) + GGUF de proyector multimodal (mmproj) |

## Arquitectura y entrenamiento
El modelo base MedGemma 2 E4B-it se apoya en la arquitectura Gemma 4 sin modificaciones estructurales, segun la model card de Google. Es un modelo multimodal instruction-tuned que procesa texto e imagen, orientado a flujos clinicos: la ficha del modelo base indica que MedGemma 2 pasa de un enfoque de respuesta a preguntas multimodal pasiva a modelos con capacidad de razonamiento, tanto en servidores como en despliegues edge con recursos limitados. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion procede de Xylolabs y aplica OBS/GPTQ sobre el checkpoint `394ee9f08c07` de google/medgemma-2-E4B-it, combinado con imatrix para calibrar las matrices de importancia. Las puertas de entrada y las proyecciones por capa se mantienen en BF16, y se distribuyen dos opciones de proyector de vision (BF16 y Q8_0) para acoplar la entrada de imagen al espacio del modelo cuantizado. La evaluacion de fidelidad se realizo en NVIDIA H200 con llama.cpp con todos los capas descargadas en GPU (`-ngl 99`), comparando contra la referencia BF16 en WikiText-2, en chat y en texto reservado.

## Capacidades
- Generacion de texto y respuesta a preguntas en dominio sanitario, con enfoque de razonamiento en el modelo base MedGemma 2.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text) mediante el proyector mmproj.
- Conversacion multi-turno (tag conversational en el Hub), adecuada para asistentes y triaje estructurado.
- Capacidades de razonamiento en varios pasos, orientadas a flujos clinicos, segun la descripcion del modelo base.
- Ejecucion local en llama.cpp con contexto hasta 64K, lo que permite historiales largos o estudios extensos.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita el despliegue como servicio HTTP.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Multiidioma: no disponible; no se declara cobertura de idiomas en la ficha.

## Casos de uso
- Asistente clinico local: el modelo puede atender consultas de apoyo al profesional con contexto de hasta 64K, usando Q4_K_XL en un equipo de 8 GB y Q8_K_XL en 12 GB o mas.
- Lectura de informes e imagenes medicas por lotes: con el proyector Q8_0 se puede pasar texto e imagen en un flujo llama-server y automatizar la extraccion y resumen de documentos.
- Despliegue en entornos con privacidad estricta: al ejecutarse en local con llama.cpp, los datos del paciente no salen del equipo, algo critico en contextos hospitalarios regulados.
- Herramienta de documentacion clinica: integracion en un pipeline backend para redactar borradores, resumir historiales y normalizar notas usando el servidor HTTP de llama.cpp.
- Evaluacion de cuantizaciones y fine-tuning ligero: las metricas KL y Top-1 publicadas por el autor sirven para elegir el paquete segun memoria disponible antes de llevar el modelo a produccion.
- Prototipado de aplicaciones edge en dispositivos de consumo: la variante IQ2_M o Q2_K_XL (3,5-3,7 GB) cabe en tarjetas de 6-8 GB con proyectores Q8_0, permitiendo prototipos en pocos minutos con `llama-server -hf`.
- Uso como componente multimodal en cadena con otros modelos: al exponer una API local, puede combinarse con modelos de razonamiento o agentes externos dentro de una arquitectura multi-agente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MedQA) en la informacion disponible. El autor publica, sin embargo, medidas de fidelidad de la cuantizacion respecto a BF16 en tres dominios:

| Cuantizacion | Tamano (GB) | Wiki KL | Wiki Top-1 | Chat KL | Chat Top-1 | Held KL | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3.528 | 0.048707 | 91.34% | 0.032417 | 93.60% | 0.041451 | 92.78% |
| Q2_K_XL | 3.700 | 0.041587 | 92.01% | 0.027424 | 93.91% | 0.037661 | 93.05% |
| IQ3_XXS | 3.740 | 0.040546 | 92.18% | 0.027067 | 93.95% | 0.036624 | 93.01% |
| Q3_K_XL | 4.571 | 0.014728 | 95.13% | 0.010189 | 96.72% | 0.014604 | 95.71% |
| Q4_K_XL | 5.109 | 0.007215 | 96.58% | 0.004763 | 97.41% | 0.006536 | 96.98% |
| Q5_K_XL | 6.639 | 0.002097 | 98.24% | 0.001183 | 98.73% | 0.001839 | 98.39% |
| Q6_K_XL | 7.360 | 0.001316 | 98.46% | 0.000845 | 98.99% | 0.001069 | 98.66% |
| Q8_K_XL | 8.601 | 0.001123 | 98.74% | 0.000634 | 99.13% | 0.000857 | 99.03% |

Medido en NVIDIA H200 con llama.cpp (`-ngl 99`) frente a BF16.

## Requisitos de hardware
- Memoria: 8 GB para Q4_K_XL (5,1 GB) con contexto hasta 64K; 12 GB o mas para Q8_K_XL (8,6 GB) con contexto 64K.
- GPU recomendadas: no se especifican en la ficha. La medicion se realizo en H200, pero cualquier GPU con al menos 8-12 GB de VRAM puede ejecutar las cuantizaciones bajas.
- Consumidor: la serie Q4_K_XL cabe en tarjetas de 8 GB (RTX 3060, RTX 4060, RTX 2070) y la Q8_K_XL en 12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080). Los paquetes Q2/IQ2 (3,5-3,7 GB) entran en 6 GB.
- Despliegue: llama.cpp (recomendado por el autor, version b13681 o posterior), llama-server; tambien deberia funcionar en Ollama y otros clientes GGUF, aunque no esta verificado en la informacion disponible. vLLM y TGI no trabajan con GGUF.
- Latencia y throughput: no disponibles; no se han publicado cifras de tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-E4B-it-GGUF (este) | 7.518M segun Hub (etiqueta E4B) | hasta 64K | Si (imagen+texto) | HAI-DEF Terms of Use, con restricciones | GGUF en HF + llama.cpp |
| google/medgemma-2-E4B-it (base BF16) | 7.518M segun Hub | no disponible en la ficha | Si | HAI-DEF Terms of Use | HF, Model Garden, GitHub |
| medgemma-2-A4B (variante MoE 26B) | 26B (MoE) | no disponible en la informacion disponible | Si | HAI-DEF Terms of Use | HF, Model Garden |
| MedGemma 1.5 (variante anterior) | no disponible | no disponible | Si | HAI-DEF Terms of Use | HF, docs |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Restricciones de licencia: Health AI Developer Foundations Terms of Use, con la Prohibited Use Policy de Section 3.2. Es imprescindible revisar esos terminos antes de uso comercial o cl\u00ednico.
- Dominio sanitario: el modelo esta especializado en salud; puede no ser adecuado para tareas generalistas y tiene sesgos propios del dato cl\u00ednico de entrenamiento, aunque estos no se detallan en la informacion proporcionada.
- Riesgo de alucinacion: como cualquier LLM sin datos especificos de evaluacion, no se han publicado metricas de precision factual ni de seguridad cl\u00ednica; no debe usarse como unico responsable de decisiones medicas.
- Idiomas: no se declara cobertura de idiomas, por lo que el rendimiento en castellano u otros idiomas no es verificable.
- Contexto: 64K es un maximo que requiere GPU con memoria suficiente; con cuantizaciones bajas y contextos largos la ventana de tokens efectiva puede verse reducida.
- Dependencia de versiones: el autor exige llama.cpp b13681 o posterior y el proyector mmproj correspondiente; usar versiones antiguas puede romper el soporte de imagen.
- Cuantizacion extrema (IQ2_M o Q2_K_XL): reducen el tamano a 3,5-3,7 GB pero degradan la fidelidad (KL 0,04-0,05 y Top-1 91-93%), lo que puede ser insuficiente en tareas clinicas sensibles.
- Discrepancia de parametros: los metadatos del Hub reflejan 7.518.069.290 parametros mientras que la etiqueta del modelo base indica E4B; conviene verificar antes de dimensionar infraestructura.
- No apto como dispositivo m\u00e9dico: la model card de Google no incluye certificacion regulatoria; el uso en entorno clinico requiere validacion adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Model Garden (Google Cloud): https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Coleccion MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion: https://developers.google.com/health-ai-developer-foundations/medgemma
- Soporte: https://developers.google.com/health-ai-developer-foundations/medgemma/get-started#contact
