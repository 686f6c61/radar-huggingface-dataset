# richardyoung/OLMo-2-0325-32B-Instruct-SOM-heretic-GGUF

## Resumen

OLMo-2-0325-32B-Instruct-SOM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/OLMo-2-0325-32B-Instruct-SOM-heretic, una variante modificada ("heretic", con tecnicas de abliteration) del modelo OLMo 2 32B Instruct de AI2 (Allen Institute for AI), orientada a eliminar los mecanismos de rechazo del modelo original. El modelo cuenta con 32.234.279.936 parametros (unos 32,2 mil millones) y esta empaquetado para su ejecucion en llama.cpp y Ollama, lo que facilita su despliegue en entornos locales y con cuantizaciones de distinto nivel.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: la base OLMo 2 (un modelo abierto con datos de entrenamiento y codigo publicados por AI2), una modificacion de tipo abliteration/heretic que suprime las negativas del modelo, y una cuantizacion GGUF con imatrix pensada para inferencia en hardware consumer. El acceso al repositorio esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

No se dispone de informacion detallada sobre el proceso de modificacion, los datos de entrenamiento de la variante heretic ni resultados de benchmarks en la informacion proporcionada; los datos que se indican a continuacion proceden de los metadatos del Hub y de las convenciones conocidas de la familia OLMo 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base OLMo 2 de AI2); detalles de la modificacion heretic no disponibles |
| Parametros totales | 32.234.279.936 (~32,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la familia OLMo 2 32B suele soportar hasta 4096 tokens en el modelo base; verificar en la model card) |
| Tipos de cuantizacion | GGUF (distintos niveles de cuantizacion; imatrix mencionado en los tags) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo deriva de OLMo 2 32B Instruct, un transformer decoder-only desarrollado por AI2 con pesos, datos y codigo abiertos. La variante SOM-heretic aplica tecnicas de abliteration (supresion de direcciones de rechazo en el espacio de activaciones) para reducir la tendencia del modelo a negarse a responder peticiones, manteniendo el resto de capacidades del modelo base. Los tags del repositorio incluyen "heretic", "abliterated", "uncensored" e "imatrix", lo que confirma el enfoque de la modificacion y el uso de una matriz de importancia para la cuantizacion GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento de la variante, la composicion del dataset de modificacion, ni si se aplicaron tecnicas de RLHF o DPO adicionales mas alla de las del modelo base. Tampoco se detalla la innovacion tecnica concreta del proceso heretic en la informacion proporcionada. El modelo base OLMo 2 32B Instruct fue entrenado por AI2 con un pipeline abierto (datos, codigo y checkpoints publicados), pero los detalles especificos de esta variante no estan disponibles.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (hereda las capacidades del modelo Instruct base).
- Generacion de codigo y matematicas (capacidades del modelo base OLMo 2 32B Instruct; sin datos de benchmarks en esta ficha).
- Comportamiento "uncensored": la modificacion heretic reduce los rechazos del modelo, lo que permite respuestas a peticiones que el modelo original declinaria.
- Soporte de inferencia local via llama.cpp y Ollama (formato GGUF).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido en esta variante.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration en el comportamiento del modelo, comparando respuestas con el OLMo 2 32B Instruct original en tareas de rechazo y sesgo.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo original aplicaria filtros de rechazo, ejecutado localmente con llama.cpp.
- Evaluacion de cuantizaciones GGUF: al incluir imatrix, es util para comparar calidad y latencia entre niveles de cuantizacion en hardware consumer, como parte de pipelines de benchmarking de inferencia.
- Despliegue local en estaciones de trabajo: con 32,2 B de parametros y cuantizaciones GGUF, puede ejecutarse en GPUs consumer de gama alta (por ejemplo, RTX 4090 con cuantizaciones agresivas) o en CPU con llama.cpp para tareas de generacion de texto sin conexion.
- Analisis de sesgos y robustez: util para investigadores que necesitan un modelo con menos rechazos para probar prompts adversarios y medir la respuesta del sistema.
- Prototipado de asistentes conversacionales en ingles: integrable via Ollama para desarrollo rapido de aplicaciones de chat local, con la advertencia de que el acceso esta restringido y la licencia Apache 2.0 permite uso comercial.
- Fine-tuning posterior: al ser Apache 2.0 y estar en GGUF, puede servir como base para experimentos de ajuste o destilacion en entornos de investigacion, aunque el formato GGUF no es el ideal para fine-tuning (requeriria los pesos originales en safetensors).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para un modelo de 32,2 B, las cuantizaciones Q4_K_M suelen ocupar aproximadamente 18-20 GB, Q5_K_M alrededor de 22-24 GB y Q8_0 cerca de 34 GB. El tamano del repo es de 26,4 GB, lo que sugiere que incluye varias cuantizaciones.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de gama alta como RTX 4090 (24 GB) para cuantizaciones Q4/Q5; RTX 3090 (24 GB) similar.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB requeriria cuantizaciones mas agresivas (Q3/Q2) con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama (tags del repo), y servidores compatibles con endpoints. vLLM y TGI no soportan GGUF de forma nativa (requeririan conversion a safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| richardyoung/OLMo-2-0325-32B-Instruct-SOM-heretic-GGUF | 32,2 B | No disponible | Apache 2.0 | Gated en HF | Variante abliterated en GGUF |
| OLMo 2 32B Instruct (AI2) | 32,2 B | 4096 (segun model card base) | Apache 2.0 | Publico en HF | Modelo original con filtros de rechazo |
| Llama 3.1 8B Instruct | 8 B | 128 K | Llama 3.1 Community License | Publico en HF | Menor tamano, contexto mucho mayor, licencia restrictiva |
| Qwen 2.5 32B Instruct | 32,5 B | 128 K | Apache 2.0 | Publico en HF | Alternativa de mismo tamano con contexto largo y multilingue |

La comparativa se basa en caracteristicas conocidas de los modelos citados; no hay datos de benchmarks de esta variante heretic para comparar rendimiento real.

## Limitaciones y advertencias

- La modificacion heretic/abliterated elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es adecuado para aplicaciones de produccion orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: como cualquier modelo de 32 B, puede inventar datos; la modificacion heretic no mejora la factualidad y podria empeorarla en dominios sensibles.
- Limitacion de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible en la informacion proporcionada; verificar en la model card del modelo base antes de usarlo en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face; ademas, el uso de un modelo abliterated puede conllevar responsabilidades legales y eticas adicionales segun la jurisdiccion.
- Caveat de produccion: el formato GGUF esta pensado para inferencia, no para fine-tuning; para ajuste se necesitarian los pesos originales en safetensors del modelo base o de la variante heretic.
- No se dispone de informacion sobre el proceso de cuantizacion (niveles incluidos, uso exacto de imatrix) ni sobre la calidad de cada cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/OLMo-2-0325-32B-Instruct-SOM-heretic-GGUF
- Modelo base en HF: https://huggingface.co/richardyoung/OLMo-2-0325-32B-Instruct-SOM-heretic
- Referencia arXiv mencionada en tags: arxiv:2611.17846 (no verificada en la informacion proporcionada)
- OLMo 2 de AI2 (modelo base): https://huggingface.co/allenai/OLMo-2-0325-32B-Instruct (referencia conocida, no incluida en la busqueda web proporcionada)
- llama.cpp: https://github.com/ggerganov/llama.cpp (herramienta de inferencia para GGUF)
- Ollama: https://ollama.com (herramienta de despliegue local mencionada en tags)
