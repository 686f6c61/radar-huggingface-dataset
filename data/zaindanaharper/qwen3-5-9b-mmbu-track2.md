# zaindanaharper/qwen3.5-9b-mmbu-track2

## Resumen

Qwen3.5-9B MMBU Track 2 es un ajuste fino (finetune) del checkpoint base Qwen/Qwen3.5-9B, desarrollado por Zain Dana Harper como envio de investigacion para el Massive Multimodal Biomedical Understanding (MMBU) Challenge, en su Track 2 dedicado a la adaptacion al dominio medico. El modelo parte del checkpoint base sin modificar de Qwen3.5-9B (distinto del modelo de 4B usado en su Track 3) y busca maximizar la ganancia en percepcion visual biomedica respecto al modelo base, tanto en tareas abiertas de VQA biomedica (Pass 1) como en la identificacion de metadatos de imagenologia biomedica (Pass 2).

Se trata de un checkpoint VLM de extremo a extremo con 9.409.813.744 parametros activos en inferencia (9,41B), distribuidos en 760 tensores en bfloat16, por debajo del umbral publico de 27B de Hugging Face. No emplea ensembles, herramientas externas, recuperacion ni adaptacion en tiempo de test. Toda la adaptacion se ha integrado mediante la fusion de 202 adaptadores LoRA en los pesos estandar `nn.Linear`, con interpolacion en espacio de pesos WiSE-FT, de modo que no anade parametros extra en inferencia.

El modelo es relevante por su enfoque metodologico: un curriculum de datos equilibrado por categoria (80% tarea, 20% contexto biomedico) sobre 29.703 filas de 66 conjuntos de datos publicos de imagenologia biomedica, con un cortafuegos de contaminacion estricto (cero filas de `mmbu/mmbu-public`) y una politica de higiene de licencias que descarta las 1.000 filas de REAL_COLON (CC BY-NC-SA 4.0). Esta pensado exclusivamente como envio de benchmark de investigacion y no para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-9B; tower de vision + merger multimodal + proyecciones de lenguaje |
| Parametros totales | 9.409.813.744 (9,41B) |
| Parametros activos | No aplica (no es MoE); 9,41B activos en inferencia |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-sa-4.0 (etiqueta conservadora por fuentes CC BY-SA en el corpus; el LICENSE del modelo base es Apache-2.0) |
| Formato de pesos | safetensors (760 tensores en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un VLM de extremo a extremo construido sobre Qwen3.5-9B. La adaptacion se realizo mediante 202 adaptadores LoRA aplicados sobre los bloques superiores del tower de vision, el merger multimodal y las proyecciones de lenguaje. Estos adaptadores se fusionaron directamente en los pesos estandar `nn.Linear` mediante interpolacion en espacio de pesos WiSE-FT, con coeficientes `alpha_llm=0.55` y `alpha_vision=0.85`, de forma que el checkpoint final no incorpora parametros adicionales en inferencia. Los tensores de prediccion multi-token (MTP) del modelo base se omitieron (0 tensores MTP).

El entrenamiento partio del checkpoint base sin modificar de Qwen/Qwen3.5-9B y utilizo un curriculum equilibrado por categoria con un 80% de filas de tarea y un 20% de filas de contexto biomedico, ponderando las respuestas por tasa-distorsion (3,5x para tokens de respuesta de Pass 1 y 3,0x para campos de metadatos de Pass 2). El corpus total fue de 29.703 filas limpias (16.877 de tarea y 12.826 de contexto) procedentes de 66 conjuntos de datos publicos de imagenologia biomedica. Se aplico un cortafuegos de contaminacion con cero coincidencias respecto a `mmbu/mmbu-public`, excluyendo previamente las imagenes casi duplicadas de BBBC010 que se habian marcado, y se descartaron las 1.000 filas de REAL_COLON por su licencia CC BY-NC-SA 4.0. La model card no documenta explicitamente el uso de RLHF o DPO; el ajuste descrito es un finetune supervisado con LoRA fusionado.

## Capacidades

- Generacion de texto y respuestas conversacionales en ingles.
- Comprension de imagen y texto (image-text-to-text) orientada a VQA biomedica.
- Respuesta a preguntas abiertas sobre imagenes biomedicas (Pass 1 del challenge).
- Identificacion de metadatos de imagenologia biomedica (Pass 2 del challenge).
- Modo de pensamiento opcional: la plantilla de chat `chat_template.jinja` usa por defecto modo no-thinking, salvo que se pase `enable_thinking=True` explicitamente (etiquetas think).
- Decodificacion greedy configurada por defecto (`do_sample=False`, `max_new_tokens=768`), con parada en `<|im_end|>` y `<|endoftext|>` y supresion de prefijos de valor `"unknown"`.
- Carga estandar con `transformers` y `trust_remote_code=False`.
- No se documentan capacidades de tool calling, function calling, agentes, audio ni vision general mas alla del dominio biomedico.

## Casos de uso

- Investigacion en VQA biomedica: el modelo responde preguntas abiertas sobre imagenes medicas en el marco del MMBU Challenge, lo que permite evaluar la ganancia de adaptacion de dominio frente al modelo base.
- Identificacion de metadatos de imagenologia: puede extraer y clasificar metadatos asociados a imagenes biomedicas (Pass 2), util para tareas de catalogacion automatizada en conjuntos de datos de investigacion.
- Benchmarking de adaptacion de dominio: sirve como referencia metodologica para estudiar el efecto de LoRA fusionado con WiSE-FT sobre un VLM base en dominios especializados.
- Prototipado de pipelines multimodales de investigacion: al cargarse con `transformers` estandar y sin codigo remoto, se integra facilmente en cuadernos y scripts de experimentacion.
- Estudio de curriculum de datos: el diseno 80/20 tarea/contexto y la ponderacion por tasa-distorsion pueden replicarse o compararse en experimentos academicos.
- Evaluacion de higiene de datos y licencias: el checkpoint documenta un cortafuegos de contaminacion y una politica de licencias que puede servir de ejemplo en auditorias de conjuntos de datos biomedicos.
- Generacion de descripciones de imagenes biomedicas para anotacion asistida en entornos de investigacion (nunca para diagnostico ni triaje clinico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion se realizo localmente frente al Qwen/Qwen3.5-9B sin modificar sobre el conjunto de desarrollo publico, con metricas proxy automatizadas para verificacion interna de ganancia positiva, pero que los analisis detallados y las puntuaciones permanecen privados hasta el cierre de envios del challenge (posterior al 31 de diciembre de 2026), conforme a la Regla 14 (Anti-Collusion) del MMBU Challenge.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18,8 GB solo para pesos (tamano del repo), mas memoria para activaciones y cache KV; en la practica se recomienda al menos 24 GB para secuencias cortas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16 con secuencias moderadas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con bfloat16 y gestion cuidadosa de la memoria; en GPUs de 16 GB requeriria cuantizacion, que no esta documentada para este checkpoint.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (metodo documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no se garantiza su uso en llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B MMBU Track 2 (este) | 9,41B | No disponible | cc-by-sa-4.0 | Finetune biomedico VQA (MMBU Track 2) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9,41B (aprox.) | No disponible | Apache-2.0 | VLM base generalista | Hugging Face |
| Qwen3.5-4B MMBU Track 3 (mismo autor) | ~4B | No disponible | No disponible | Finetune biomedico (MMBU Track 3) | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para este checkpoint, por lo que la comparacion se limita a parametros, licencia y enfoque. Otras alternativas de la misma categoria (VLM biomedicos de ~9B) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para uso clinico: la model card prohibe explicitamente su uso para leer, triar, diagnosticar o interpretar imagenes medicas en atencion al paciente.
- Solo ingles: el modelo esta etiquetado unicamente para el idioma ingles.
- Riesgo de alucinacion: como VLM generativo, puede producir respuestas o metadatos plausibles pero incorrectos, especialmente en imagenes fuera de la distribucion de entrenamiento.
- Sesgos desconocidos: no se documentan analisis de sesgo; el corpus proviene de 66 conjuntos publicos con posibles sesgos de poblacion y adquisicion.
- Restricciones de licencia: la etiqueta cc-by-sa-4.0 (compartir igual) es mas restrictiva que la Apache-2.0 del modelo base y puede condicionar el uso comercial y la redistribucion de derivados.
- Contexto maximo no documentado: se desconoce la longitud de contexto soportada, lo que limita la planificacion de despliegues con prompts largos.
- Sin cuantizaciones publicadas: no se documentan pesos GGUF, AWQ ni GPTQ, lo que dificulta el despliegue en hardware de baja VRAM.
- Envio de investigacion con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion externa.
- Evaluacion privada: los resultados del challenge no estan disponibles hasta despues del 31 de diciembre de 2026, por lo que no puede verificarse de forma independiente la ganancia declarada frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaindanaharper/qwen3.5-9b-mmbu-track2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Conjunto de datos del challenge (referenciado, no enlazado en la model card): `mmbu/mmbu-public`
