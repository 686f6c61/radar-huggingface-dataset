# tagboada/InfraFloodVQA

## Resumen

InfraFloodVQA es un adaptador LoRA sobre LLaVA-1.5-7B especializado en una unica tarea de respuesta visual a preguntas (VQA) sobre imagenes aereas de inundaciones: determinar si el edificio situado en el centro de la imagen esta inundado, respondiendo "Yes." o "No.". Lo desarrolla T. Agboada (con L. Hashemi-Beni como coautora del trabajo asociado) y esta pensado para respuesta a desastres y mapeo de inundaciones a partir de imagery aerea y de UAV.

El modelo parte de la arquitectura multimodal de LLaVA-1.5-7B (un codificador visual acoplado a un LLM de 7B basado en Vicuna/Llama 2) y se afina mediante QLoRA con rango 16 sobre las proyecciones `q_proj` y `v_proj`. El adaptador se entrena con etiquetas a nivel de edificio del dataset InfraFlood-NC, correspondiente a inundaciones por huracan en el este de Carolina del Norte, y esta disenado para funcionar en hardware de borde con unos 5 GB de VRAM en cuantizacion 4-bit.

Su relevancia actual radica en que demuestra que un ajuste fino ligero y de bajo coste puede mejorar de forma estadisticamente significativa (p = 0.014) el rendimiento zero-shot del modelo base en una tarea critica de evaluacion de danos, manteniendo la latencia por debajo del segundo por edificio en una GPU de gama media como la RTX A4000. Es, sin embargo, un modelo de investigacion acotado geograficamente y no validado para decisiones operativas de emergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LLaVA-1.5-7B (transformer multimodal vision-language: codificador visual + LLM decoder) |
| Parametros totales | 7B (modelo base LLaVA-1.5-7B); el adaptador LoRA es de rango 16 sobre `q_proj` y `v_proj` |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del modelo base LLaVA-1.5-7B; no se especifica en la model card) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (QLoRA / bitsandbytes); fp16 en entrenamiento |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se descarga por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaVA-1.5-7B, un modelo vision-language que combina un codificador visual con un LLM de 7B y un proyector que alinea ambos espacios. El ajuste se realiza con QLoRA: el modelo base se carga en 4-bit NF4 con doble cuantizacion y se entrenan adaptadores LoRA de rango r = 16, alpha = 32 y dropout 0.05 unicamente en las proyecciones `q_proj` y `v_proj`. La perdida se calcula solo sobre los tokens de la respuesta ("Yes." / "No." seguido del token de fin de secuencia), no sobre el prompt.

Los datos de entrenamiento provienen de InfraFlood-NC: siete areas de entrenamiento (Elizabethtown 1-2, Grifton 1-2, Kinston 1-2 y Washington) con 8.457 edificios en total. Cada ejemplo es un recorte cuadrado de aproximadamente 100 m x 100 m centrado en el centroide del footprint del edificio en Web Mercator, redimensionado a 224 x 224 pixeles. La etiqueta es "inundado" si cualquier parte del footprint toca agua de inundacion en las mascaras DeepFlood. El entrenamiento se realizo durante 3 epocas con batch 2 x acumulacion de gradiente 4, tasa de aprendizaje 2e-4 y precision fp16.

## Capacidades

- Respuesta visual a preguntas binaria: dado un recorte aereo centrado en un edificio, responde "Yes." o "No." a la pregunta de si el edificio esta inundado.
- Descripcion en texto libre: cuando se le plantea una pregunta neutra, genera descripciones que concuerdan razonablemente con las mascaras de inundacion (describe inundacion en solo el 2% de edificios secos y omite el 14% de los inundados).
- Procesamiento de imagery aerea y de UAV de muy alta resolucion (heredado del modelo base y del dominio de entrenamiento).
- Conversacion de un solo turno orientada a una tarea concreta; no esta disenado para dialogos multi-turno generales.
- Capacidades generales del modelo base LLaVA-1.5-7B (descripcion de imagenes, VQA generica) potencialmente degradadas o desplazadas por el ajuste especifico.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- Multilingue: no; solo ingles.

## Casos de uso

- Triaje rapido de danos por inundacion a nivel de edificio: dado un recorte aereo centrado en cada edificio, el modelo clasifica en menos de un segundo (0,89 s por edificio en RTX A4000) si esta inundado, lo que permite procesar grandes lotes de footprints tras un evento.
- Priorizacion de inspecciones sobre el terreno: al generar un listado de edificios marcados como inundados, los equipos de respuesta pueden dirigir recursos limitados a las zonas con mayor densidad de positivos.
- Integracion en pipelines de mapeo de inundaciones: el adaptador se puede combinar con mascaras de inundacion existentes (como DeepFlood) para validacion cruzada o para extender la cobertura a nivel de infraestructura.
- Investigacion en VQA para respuesta a desastres: sirve como modelo de referencia en estudios sobre el equilibrio entre precision, razonamiento abierto y latencia en el borde (el "VQA trilemma" del articulo asociado).
- Despliegue en hardware de borde: con unos 5 GB de VRAM en 4-bit, cabe en GPUs de gama media y en estaciones de trabajo de campo, lo que facilita su uso en entornos con conectividad limitada.
- Filtrado previo en flujos de analisis geoespacial: puede actuar como primer clasificador que descarte edificios claramente secos antes de aplicar modelos mas costosos de segmentacion o inspeccion manual.
- Docencia y prototipado de QLoRA multimodal: el adaptador y su script `inference.py` constituyen un ejemplo reproducible y ligero de ajuste fino de un VLM para una tarea concreta.

## Benchmarks y rendimiento

Evaluacion sobre 582 edificios en tres areas no vistas en entrenamiento, con el modelo en 4-bit y decodificacion greedy en una NVIDIA RTX A4000:

| Modelo | F1 | Precision | Recall | Accuracy | Latencia por edificio | Memoria GPU pico |
|---|---|---|---|---|---|---|
| LLaVA-1.5-7B zero-shot | 0.828 | 0.782 | 0.878 | 0.840 | 0.59 s | 4,23 GB |
| InfraFloodVQA | 0.856 (IC 95% 0,823-0,886) | 0.827 | 0.886 | 0.869 | 0.89 s | 4,26 GB |

La mejora sobre zero-shot es significativa (test pareado, p = 0.014). Resultados desglosados por area:

| Area | Edificios (inundados) | F1 | Recall |
|---|---|---|---|
| Kinston 3 | 487 (208) | 0.840 | 0.885 |
| Princeville | 41 (40) | 0.988 | 1.000 |
| Lumberton | 54 (6) | 0.286 | 0.167 |

Si el adaptador se fusiona en los pesos base, la latencia baja a 0,74 s con F1 de 0,854.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB libres en cuantizacion 4-bit NF4 (medido: 4,26 GB de pico en RTX A4000).
- GPU recomendadas: NVIDIA RTX A4000 (hardware de referencia de la evaluacion); cualquier GPU CUDA con al menos 5 GB libres, como RTX 3060/4060, RTX 3080/4080, A10, L4, A100 o H100.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas de VRAM (RTX 3060 en adelante) usando 4-bit.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (via oficial documentada); el repositorio incluye `inference.py` para uso por linea de comandos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 0,89 s por edificio con el adaptador sin fusionar y 0,74 s con el adaptador fusionado en los pesos base (greedy decoding, 4-bit, RTX A4000).
- Dependencias: `torch`, `transformers`, `peft`, `bitsandbytes`, `pillow`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfraFloodVQA | 7B (base) + LoRA r=16 | no disponible | 0.856 | llama2 | Hugging Face (26 descargas) |
| LLaVA-1.5-7B zero-shot | 7B | no disponible | 0.828 | llama2 | Hugging Face (modelo base publico) |
| Otros VLM genericos (p. ej. LLaVA-1.6, Qwen-VL) | variable | no disponible | no disponible | variable | Hugging Face |

La unica comparacion con datos publicados en la model card es frente al modelo base zero-shot. No se han publicado comparaciones con otros adaptadores especializados en mapeo de inundaciones en la informacion disponible.

## Limitaciones y advertencias

- Preguntas tendenciosas: el modelo sigue la premisa de preguntas que asumen inundacion. Una pregunta como "Describe the flooding around the building" producira una descripcion de inundacion aunque no haya agua. Debe usarse la pregunta exacta de entrenamiento o preguntas neutras.
- Debil en inundaciones raras y pequenas: en Lumberton, con solo 6 de 54 edificios inundados, encontro 1 (recall 0.167), menos que el modelo zero-shot.
- Geografia estrecha: todo el entrenamiento y la evaluacion proceden del este de Carolina del Norte con imagery aereo y de UAV de muy alta resolucion tras inundaciones por huracan. Se espera menor precision en otras regiones, sensores, resoluciones o tipos de desastre.
- Inundacion bajo dosel vegetal: el agua poco profunda y la vegetacion inundada son dificiles de detectar, por lo que puede omitir inundaciones bajo arboles.
- No es una herramienta operativa: es un modelo de investigacion no validado para decisiones de emergencia.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Licencia: derivado de LLaVA-1.5, construido sobre Vicuna/Llama 2; su uso se rige por la Llama 2 Community License y los terminos del modelo base, con las restricciones comerciales que ello implica.
- Riesgo de alucinacion: como otros VLM, puede generar descripciones plausibles no sustentadas en la imagen, especialmente ante preguntas abiertas o tendenciosas.
- Datos de entrenamiento: las etiquetas provienen de InfraFlood-NC (figshare, DOI 10.6084/m9.figshare.31817134) y su calidad condiciona el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tagboada/InfraFloodVQA
- Modelo base LLaVA-1.5-7B: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Dataset InfraFlood-NC (figshare): https://doi.org/10.6084/m9.figshare.31817134
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Articulo asociado: T. Agboada and L. Hashemi-Beni, "The VQA Trilemma in Aerial Imagery-Based Natural Disaster Response: Balancing Accuracy, Open-Ended Reasoning, and Edge-Viable Latency," under review, 2026 (sin enlace disponible)
