# sashisuseso/GPT-OSS-Swallow-20B-RL-v0.2-GGUF

## Resumen
GPT-OSS-Swallow-20B-RL-v0.2-GGUF es una conversión no oficial a formato GGUF del modelo tokyotech-llm/GPT-OSS-Swallow-20B-RL-v0.2, publicada por el usuario sashisuseso en Hugging Face. El modelo base procede de Tokyo Tech LLM, apunta a un público bilingüe inglés-japonés y se distribuye con licencia Apache 2.0. La ficha se centra en la versión cuantizada, que arrastra los pesos originales a formatos compatibles con motores de inferencia locales (llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF).

El interés práctico de esta release está en la disponibilidad de artefactos cuantizados con métricas de degradación explícitas: el autor publica PPL, KLD y porcentaje de coincidencia top-1 frente a la referencia BF16 para las variantes Q8_0, MXFP4_MOE y Q4_K_M. Con 20.914.757.184 parámetros en los tensores del Hub, el modelo se mueve en la franja de ~21B parámetros y la variante MXFP4_MOE ocupa 11,28 GiB, lo que lo hace viable en GPU de consumo con 16 GB de VRAM o incluso menos si se offloadea parcialmente a RAM.

La relevancia ahora es doble: por un lado, es un modelo bilingüe inglés-japonés que cubre un nicho poco atendido en la familia de pesos abiertos; por otro, la versión MXFP4_MOE mantiene un 90,28 % de coincidencia top-1 frente al original, un compromiso entre huella de memoria y fidelidad que sirve para desplegar asistentes conversacionales locales sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los metadatos no detallan arquitectura; el nombre del modelo apunta a la familia GPT-OSS) |
| Parametros totales | 20.914.757.184 (~20,9B) según los metadatos de pesos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0, MXFP4_MOE y Q4_K_M |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo; los pesos originales vienen del modelo base) |

Compresión y precisión declaradas por el autor:

| Cuantizacion | Tamano | BPW | PPL | Delta PPL | Mean KLD | Coincidencia top-1 |
|---|---|---|---|---|---|---|
| BF16 (referencia) | 38,99 GiB | 16,01 | 5,6282 ± 0,0867 | — | — | 100 % |
| Q8_0 | 20,72 GiB | 8,51 | 5,6546 ± 0,0873 | +0,0265 (+0,47 %) | 0,00978 ± 0,00022 | 96,17 % ± 0,12 % |
| MXFP4_MOE | 11,28 GiB | 4,63 | 5,8850 ± 0,0928 | +0,2568 (+4,56 %) | 0,05016 ± 0,00074 | 90,28 % ± 0,19 % |
| Q4_K_M | 14,71 GiB | 6,04 | 7,3426 ± 0,1158 | +1,7144 (+30,46 %) | 0,30772 ± 0,00365 | 78,66 % ± 0,26 % |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura en los datos disponibles. El identificador del modelo base (tokyotech-llm/GPT-OSS-Swallow-20B-RL-v0.2) sugiere que parte de la familia GPT-OSS y que el sufijo RL indica un ajuste por aprendizaje por refuerzo, pero la model card de esta conversión no aporta detalles sobre el número de capas, tipo de atención, mecanismo de mezcla de expertos o tokenizador. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del corpus ni si se emplearon técnicas como RLHF o DPO. No hay datos sobre innovaciones técnicas (decodificación especulativa, atención lineal, ventanas deslizantes, etc.) atribuibles a esta publicación.

La única información verificable con relación al proceso es la conversión a GGUF y la medición de degradación que el autor presenta frente al checkpoint BF16. Esa comparación, con intervalos de confianza y KLD, documenta el impacto del proceso de cuantización, no el del entrenamiento.

## Capacidades
- Generación de texto conversacional en inglés y japonés.
- Razonamiento multi-turno ligado al formato de chat, tal y como indican los tags `conversational` y `endpoints_compatible`.
- Compatibilidad con endpoints de inferencia que consumen GGUF (llamadas con formato de chat compatible con OpenAI).
- Uso con la configuración de muestreo recomendada por el autor: temperature=1.0, top_p=1.0, top_k=0, min_p=0.0 y repetition_penalty=1.0.
- Soporte de etiquetas think: no consta en la información disponible.
- Tool calling, function calling, modo agente ni capacidades multimodales (visión, audio): no consta información en la model card.

## Casos de uso
- Asistente conversacional local bilingüe inglés-japonés: con la variante Q8_0 (20,72 GiB) o MXFP4_MOE (11,28 GiB) el modelo se despliega en llama.cpp u Ollama y atiende conversaciones en los dos idiomas cubiertos sin depender de servicios en la nube.
- Atención al cliente en japonés: al ser uno de los pocos pesos abiertos con competencia declarada en japonés, encaja en mesas de ayuda o soporte técnico donde el cliente alterna inglés y japonés en una misma sesión.
- Generación de documentación interna en japonés para equipos internacionales: tareas de resumen, reescritura y traducción inglés-japonés apoyadas en la configuración de muestreo recomendada.
- Prototipado de endpoints compatibles con OpenAI: el tag `endpoints_compatible` permite levantar un servidor local (por ejemplo con llama.cpp server o vLLM con soporte GGUF, si procede) y probar gating y electrónica de cliente contra una API estándar antes de pasar a producción.
- Investigación sobre cuantización y degradación: el dataset de PPL, KLD y coincidencia top-1 entre cuantizaciones sirve para estudiar qué niveles de compresión toleran los modelos de ~21B en aplicaciones reales, especialmente en el lenguaje japonés.
- Experimentos de ajuste fino ligero (LoRA) sobre el modelo base: usar el GPT-OSS-Swallow-20B-RL original en safetensors para entrenar y cuantizar a GGUF después con el pipeline aqui documentado para la evaluación.
- Despliegue en equipos de laboratorio con una única RTX 4090 o A5000: la variante MXFP4_MOE de 11,28 GiB entra con holgura en 16 GB de VRAM si el contexto es moderado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación cuantitativa es la de fidelidad de cuantización frente al checkpoint BF16:

| Cuantizacion | PPL | Delta PPL | Mean KLD | Top-1 |
|---|---|---|---|---|
| BF16 (referencia) | 5,6282 ± 0,0867 | — | — | 100 % |
| Q8_0 | 5,6546 ± 0,0873 | +0,0265 (+0,47 %) | 0,00978 ± 0,00022 | 96,17 % ± 0,12 % |
| MXFP4_MOE | 5,8850 ± 0,0928 | +0,2568 (+4,56 %) | 0,05016 ± 0,00074 | 90,28 % ± 0,19 % |
| Q4_K_M | 7,3426 ± 0,1158 | +1,7144 (+30,46 %) | 0,30772 ± 0,00365 | 78,66 % ± 0,26 % |

Lectura rápida: Q8_0 es prácticamente indistinguible de BF16 (delta PPL de 0,47 % y coincidencia top-1 del 96,17 %), MXFP4_MOE presenta una degradación modesta (delta PPL del 4,56 %) y Q4_K_M degrada seriamente la distribución de salida (delta PPL del 30,46 %, coincidencia top-1 del 78,66 %). Para tareas de generación abierta se recomienda Q8_0 o MXFP4_MOE; Q4_K_M con los datos declarados no parece una opción segura para tareas de precisión.

## Requisitos de hardware
- VRAM para inferencia: Q8_0 requiere ~20,7 GiB de pesos; MXFP4_MOE ~11,3 GiB; Q4_K_M ~14,7 GiB. Hay que sumar la caché KV y el contexto; no se le ha documentado el tamaño de contexto, así que no es posible calcular la VRAM adicional con precisión.
- GPU de centro de datos: A100 40/80 GB, H100 80 GB o L40S 48 GB acomodan Q8_0 con contexto amplio. Una A6000 (48 GB) o RTX 6000 Ada también sirven.
- GPU de consumo: MXFP4_MOE (11,28 GiB) cabe en RTX 4090, RTX 4080 Super, RTX 4070 Ti Super, RTX 3090 (24 GB) y RX 7900 XTX. Q8_0 solo cabe en tarjetas de 24 GB si se reduce contexto o se hace offload parcial.
- Offload y despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (con soporte GGUF en versiones recientes) y servidores GGUF compatibles con la API de OpenAI. El tag `endpoints_compatible` de los metadatos del Hub apunta a este uso.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repo: 92,0 GiB en total, lo que implica que la descarga completa incluye las tres cuantizaciones; para un despliegue típico conviene descargar solo el archivo de pesos deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato | Notas |
|---|---|---|---|---|---|---|
| GPT-OSS-Swallow-20B-RL-v0.2-GGUF (este repo) | ~20,9B | No disponible | Apache 2.0 | en, ja | GGUF (Q8_0, MXFP4_MOE, Q4_K_M) | Cuantización no oficial con métricas de degradación publicadas |
| tokyotech-llm/GPT-OSS-Swallow-20B-RL-v0.2 (base) | ~20,9B | No disponible | Apache 2.0 | en, ja | Safetensors | Modelo original, referencia de la cuantización |
| Modelos OpenAI GPT-OSS (familia) | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos concretos en esta búsqueda |

No se dispone de modelos comparables de 20B bilingües inglés-japonés con cuantizaciones documentadas al nivel de detalle de esta release en la información disponible.

## Limitaciones y advertencias
- Conversión no oficial: la release la publica el usuario sashisuseso, no Tokyo Tech LLM; no es la versión elegida por el desarrollador del modelo base. Hay que asumir la ausencia de garantías del autor original sobre el resultado de la cuantización.
- Evaluación restringida a fidelidad de cuantización: no hay benchmarks de tareas (MMLU, HumanEval, GSM8K) que permitan juzgar la calidad absoluta del modelo, solo la distancia respecto al BF16.
- Limitaciones del modelo base: no se documentan sesgos conocidos, riesgos de alucinación ni el tamaño de contexto; conviene asumir alucinación conversacional estándar en un modelo de ~21B sin evidencias de mitigación.
- Idiomas: cobertura oficial solo en inglés y japonés; cualquier otro idioma (incluido el español) queda fuera de las especificaciones y su calidad no está verificada.
- Q4_K_M desaconsejado: la propia tabla del autor muestra un delta de perplejidad del 30,46 % y un 78,66 % de coincidencia top-1; usar Q4_K_M en producción con la configuración recomendada (temperature=1.0) tendería a amplificar los errores sobre tareas de precisión.
- Licencia Apache 2.0: uso comercial permitido, pero sin garantía implícita. Conviene mantener la notificación de licencia y citar el modelo base al redistribuir.
- Repo muy grande: 92,0 GiB totales por la coexistencia de tres cuantizaciones; descargar la ficha completa consume el triple del espacio necesario para un solo artefacto.
- Sin datos de parámetros activos: no se puede confirmar si el modelo es de mezcla de expertos o denso; la etiqueta MXFP4_MOE en la cuantización sugiere configuración de MoE, pero no está confirmado en la model card.
- Configuración de muestreo recomendada por el autor (temperature=1.0, top_p=1.0, top_k=0, min_p=0.0, repetition_penalty=1.0): desviarse de ella puede producir salidas degeneradas y dificulta reproducir los resultados de la tabla de PPL.
- No hay información sobre tool calling, modo agente ni capacidades multimodales; si se requieren, hay que validarlas antes de integrar el modelo en pipelines de producción.

## Enlaces
- Repo de la cuantización: https://huggingface.co/sashisuseso/GPT-OSS-Swallow-20B-RL-v0.2-GGUF
- Modelo base: https://huggingface.co/tokyotech-llm/GPT-OSS-Swallow-20B-RL-v0.2
- Página raíz del modelo en Hugging Face (consulta general): https://huggingface.co/sashisuseso
- No se han encontrado papers, blogs, repositorios de código, demos ni páginas adicionales proporcionados en la búsqueda web para esta ficha.
