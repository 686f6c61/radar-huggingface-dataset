# vogel61/medgemma-2-26B-A4B-it-oQ5e-mtp

## Resumen

MedGemma 2 26B MoE (A4B) es la variante de mayor capacidad de la colección MedGemma 2 de Google, una familia de modelos derivados de Gemma 4 entrenados especificamente para comprension de texto e imagen de caracter medico. Se distribuye como checkpoint instruction-tuned con arquitectura Mixture-of-Experts de 25,2 mil millones de parametros totales y aproximadamente 3,8 mil millones de parametros activos por token, sobre un transformer decoder-only sin modificaciones estructurales respecto a la base Gemma 4.

El modelo esta disenado para cargas de trabajo clinicas en servidores on-premise hospitalarios y nube privada, con una ventana de contexto validada de 128K tokens (la model card menciona soporte de hasta 256K en la descripcion general, aunque la tabla de especificaciones valida 128K para ambos tamanos). Acepta texto, imagenes, volumenes y video como entrada, y produce unicamente texto.

La ficha que nos ocupa, `vogel61/medgemma-2-26B-A4B-it-oQ5e-mtp`, es una republicacion de terceros (usuario vogel61) del checkpoint oficial de Google, cuantizada a 5 bits (etiqueta `5-bit` y sufijo `oQ5e` en el nombre) y empaquetada en formato safetensors para su uso con transformers. El repo ocupa 20,0 GB y declara 26.225.647.442 parametros reales en los tensores. No es una version oficial de Google y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts en la variante 26B |
| Parametros totales | 26.225.647.442 (segun safetensors); 25,2B segun la model card oficial |
| Parametros activos | ~3,8B por token (8 expertos activos de 128 totales + 1 compartido) |
| Longitud de contexto | 128K tokens validados (hasta 256K mencionados en la descripcion general) |
| Tipos de cuantizacion | 5 bits (esta republicacion); el checkpoint oficial se distribuye sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (esta republicacion); transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 sin modificaciones: transformer decoder-only con atencion local/global en proporcion 5 a 1, sliding window de 1.024 tokens en la variante 26B, codificacion posicional p-RoPE con p = 0,25 en capas de atencion global y RoPE estandar en capas locales (frecuencias de 1M y 10k respectivamente), vocabulario de 262K tokens y 30 capas. La componente MoE emplea 8 expertos activos de 128 totales mas un experto compartido. El encoder de vision tiene aproximadamente 550M de parametros y es el nativo de Gemma 4, sin preentrenamiento medico adicional, a diferencia de MedGemma 1 y 1.5, que usaban un encoder derivado de MedSigLIP.

El post-entrenamiento parte de Gemma 4 y utiliza datos medicos desidentificados y con licencia: texto medico, pares pregunta-respuesta clinicos, datos EHR en formato FHIR, imagenes de radiologia 2D y 3D, histopatologia, oftalmologia, dermatologia y documentos medicos. La model card no detalla el volumen de tokens de entrenamiento ni si se emplearon tecnicas concretas de RLHF o DPO. La publicacion de referencia es Sellergren et al., "An open vision-language model for diverse medical applications", Nature Medicine (2026).

## Capacidades

- Generacion de texto y razonamiento clinico sobre contenido medico, con modo de razonamiento orientado a flujos de trabajo reales.
- Comprension de imagen medica: radiologia 2D y 3D, volumenes, video, histopatologia, oftalmologia y dermatologia.
- Procesamiento de documentos medicos y datos EHR estructurados en FHIR.
- Uso de herramientas y agentes: la model card menciona evaluacion en tareas de agentic tool use y grounding.
- Razonamiento multi-paso y cadenas de razonamiento (la familia se describe como "reasoning-capable").
- Manejo de contexto largo para historiales clinicos extensos (128K tokens validados).
- Salida exclusivamente de texto (no genera imagenes).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de radiologia asistido: el modelo puede recibir estudios 2D o volumenes 3D y generar informes descriptivos o responder preguntas estructuradas sobre hallazgos, aprovechando el encoder de vision nativo de Gemma 4 y el contexto de 128K tokens para series completas.
- Revision de historiales clinicos largos: con 128K tokens de contexto puede ingerir multiples encuentros EHR en FHIR y responder consultas de sintesis (evolucion, medicacion, alergias) sin truncar el historial.
- Triaje y soporte a la decision clinica en servidor hospitalario: el despliegue on-premise con ~3,8B parametros activos permite inferencia con latencia contenida en GPUs de centro de datos, manteniendo los datos dentro del perimetro del hospital.
- Procesamiento de documentos medicos: extraccion y resumen de informes, notas de alta y resultados de laboratorio en pipelines documentales, con salida de texto estructurado.
- Agentes clinicos con tool calling: integracion en flujos que consultan APIs de EHR, calculadoras clinicas o bases de conocimiento, usando las capacidades de agentic tool use evaluadas por Google.
- Apoyo en dermatologia y oftalmologia: clasificacion y descripcion de imagenes de piel y fondo de ojo como paso previo a revision especializada, sobre la base de los datos de entrenamiento declarados.
- Investigacion traslacional: fine-tuning sobre cohortes locales para tareas especificas (por ejemplo, deteccion de hallazgos en histopatologia) partiendo del checkpoint instruction-tuned.

## Benchmarks y rendimiento

La model card indica que MedGemma 2 fue evaluado en tareas de clasificacion multimodal, uso agentico de herramientas, grounding, contexto largo sobre EHR y tareas de texto, pero el texto proporcionado se interrumpe antes de presentar los resultados numericos. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: esta republicacion cuantizada a 5 bits ocupa 20,0 GB en disco, por lo que la inferencia requiere del orden de 20-24 GB de VRAM solo para pesos, mas overhead de KV cache (que crece con el contexto y puede ser sustancial a 128K tokens).
- GPU de centro de datos: A100 40/80 GB, H100 80 GB y L40S son opciones adecuadas para el checkpoint oficial sin cuantizar y para contextos largos.
- GPU de consumo: una RTX 4090 (24 GB) o RTX 5090 puede alojar esta version de 5 bits en contextos moderados; una RTX 3090 (24 GB) queda al limite. Contextos de 128K probablemente exijan offloading o GPUs profesionales.
- Despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura Gemma 4 MoE en la informacion disponible.
- Latencia y throughput: no disponible. La activacion de ~3,8B parametros por token deberia ofrecer un coste computacional por token propio de un modelo denso de ese tamano, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B MoE (A4B) | 25,2B | ~3,8B | 128K validados | HAI-DEF | Hugging Face, Model Garden |
| MedGemma 2 4B (E4B) | ~8B (4,5B efectivos) | denso | 128K validados | HAI-DEF | Hugging Face, Model Garden |
| MedGemma 1.5 | no disponible | no disponible | no disponible | HAI-DEF | Hugging Face |
| MedGemma 1 | no disponible | no disponible | no disponible | HAI-DEF | Hugging Face |

La comparacion con alternativas de otros proveedores (por ejemplo, modelos medicos abiertos de terceros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es una version oficial de Google: es una republicacion de terceros cuantizada a 5 bits, sin garantia de equivalencia numerica con el checkpoint original.
- Licencia HAI-DEF con terminos especificos: el uso comercial esta sujeto a las condiciones de Google Health AI Developer Foundations, que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion clinica: como cualquier LLM, puede generar afirmaciones medicas incorrectas; requiere supervision profesional y validacion en el dominio de uso.
- No es un dispositivo medico: la model card no declara uso diagnostico autonomo; se presenta como base para fine-tuning y evaluacion por desarrolladores.
- Sesgos: no se detalla en la informacion disponible la composicion demografica del dataset ni evaluaciones de sesgo.
- Idiomas soportados no declarados; el rendimiento fuera del ingles (incluido el castellano) no esta documentado.
- La ventana de contexto aparece como 128K validados en la tabla y hasta 256K en la descripcion general; conviene tratar 128K como el limite fiable.
- El encoder de vision no recibe preentrenamiento medico adicional, lo que puede limitar el rendimiento en modalidades muy especializadas frente a MedGemma 1.x.
- Contextos muy largos incrementan de forma notable el consumo de KV cache y pueden degradar el throughput en GPUs de consumo.

## Enlaces

- Hugging Face (esta republicacion): https://huggingface.co/vogel61/medgemma-2-26B-A4B-it-oQ5e-mtp
- Coleccion oficial MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Gemma 4: https://gemma.ai/models/gemma-4/
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
