# SLM-Quant/Supra-50M-Reasoning-GGUF

## Resumen
Supra-50M-Reasoning-GGUF es la versión cuantizada en formato GGUF del modelo SupraLabs/Supra-50M-Reasoning, publicado por SLM-Quant. Se trata de un modelo de lenguaje de pequeño tamaño (SLM) con 51.786.240 parámetros totales, orientado a tareas de razonamiento y distribuido bajo licencia Apache 2.0. El repositorio ocupa 0,1 GB y ofrece tres niveles de cuantización (Q4_K_M, Q5_K_M y Q8_0) para facilitar su despliegue en entornos con recursos limitados.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de ~52M de parámetros en CPU o GPU de gama baja mediante llama.cpp y derivados, algo útil para prototipado, investigación educativa y experimentación con modelos compactos. No obstante, el autor advierte de que la conversión del tokenizador se realizó con una copia parcheada del converter de llama.cpp usando el pre-tokenizador `gpt-2`, y que la coincidencia de token IDs con Hugging Face solo se verificó en las entradas de prueba, no de forma exhaustiva.

El modelo no cuenta con descargas ni likes en el momento de la consulta (0/0) y fue creado el 1 de enero de 2027. La model card no detalla arquitectura interna, idiomas soportados ni datos de entrenamiento; toda esa información se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer presumible por el tag `base_model`; no confirmado en la model card) |
| Parametros totales | 51.786.240 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

Datos de los archivos publicados en el repositorio:

| Archivo | Tamano | Tipos de tensor |
|---|---|---|
| Supra-50M-Reasoning-Q4_K_M.gguf | 35,71 MB | F32: 25, Q6_K: 7, Q4_K: 66, Q8_0: 6, Q5_0: 6 |
| Supra-50M-Reasoning-Q5_K_M.gguf | 39,07 MB | F32: 25, Q6_K: 7, Q5_K: 66, Q8_0: 6, Q5_1: 6 |
| Supra-50M-Reasoning-Q8_0.gguf | 53,60 MB | F32: 25, Q8_0: 85 |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo base, ni el número de capas, dimensiones ocultas, mecanismo de atención o tipo de embeddings. Los metadatos del Hub solo indican que deriva de SupraLabs/Supra-50M-Reasoning como cuantización (`base_model_relation: quantized`). El patrón de tensores de los archivos GGUF (25 tensores F32, 85 tensores cuantizados en Q8_0 para Q8_0; 66 tensores Q4_K y 7 Q6_K en Q4_K_M) sugiere una arquitectura transformer estándar con embeddings y capas de atención/MLP, pero no hay confirmación oficial en la información disponible.

Tampoco se dispone de datos sobre el corpus de entrenamiento, número de tokens, composición del dataset, ni si se aplicaron técnicas como RLHF, DPO o destilación. El nombre "Reasoning" indica que el modelo fue entrenado o ajustado para tareas de razonamiento, pero el autor no detalla el proceso. La única innovación técnica documentada es la cuantización mediante el pipeline `slm-quant-pipeline` con conversion del tokenizador usando el pre-tokenizador `gpt-2` y una copia parcheada del converter de llama.cpp.

## Capacidades
- Generación de texto autoregresiva en modelo de ~52M de parámetros.
- Orientado a tareas de razonamiento (según el nombre del modelo), sin benchmarks que lo verifiquen.
- Soporte de cuantización GGUF para ejecución local con llama.cpp y ecosistemas compatibles.
- Compatibilidad con endpoints Hugging Face (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible (el nombre indica reasoning pero no hay documentación).
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso
- Prototipado rápido en local: el tamaño de 35-54 MB permite cargar el modelo en memoria en cualquier portátil y ejecutar llama.cpp para pruebas de generación de texto sin GPU dedicada.
- Investigación educativa sobre cuantización: los tres niveles (Q4_K_M, Q5_K_M, Q8_0) permiten comparar pérdida de calidad frente a tamaño en un modelo pequeño y manejable.
- Evaluación de pipelines de conversión GGUF: útil como banco de pruebas para validar el converter de llama.cpp y detectar problemas de tokenizador con el pre-tokenizador `gpt-2`.
- Despliegue en dispositivos edge con recursos muy limitados: al ocupar decenas de megabytes, puede integrarse en aplicaciones móviles o embebidas que requieran inferencia textual local sin conexión.
- Generación de texto corto en entornos CI/CD: el bajo coste de carga permite ejecutar pruebas de integración con el modelo como fixture para validar pipelines de inferencia.
- Experimentación con fine-tuning ligero: el modelo base de 52M puede servir como punto de partida para ajustes LoRA en tareas acotadas sin requerir hardware de gama alta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre ~40 MB y ~120 MB según cuantización (Q4_K_M: 35,71 MB de pesos; Q8_0: 53,60 MB), más el coste de la KV cache, que depende del contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es sobrada; funciona incluso en CPU. Se puede ejecutar en A100, H100, RTX 4090, RTX 3060 o GPU integrada.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o incluso en Raspberry Pi por CPU.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, y cualquier runtime compatible con GGUF. Compatible con endpoints Hugging Face según los tags.
- Latencia y throughput estimados: no disponibles. Por el tamaño (52M parámetros) se espera inferencia en milisegundos por token en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Supra-50M-Reasoning-GGUF | 51,8M | no disponible | Apache 2.0 | GGUF | Hugging Face (0 descargas) |
| SupraLabs/Supra-50M-Reasoning (base) | 51,8M | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Modelos SLM comparables de ~50M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (SLM de ~50M orientados a razonamiento) en la documentación consultada.

## Limitaciones y advertencias
- La model card no detalla sesgos conocidos ni composición del dataset de entrenamiento; no se pueden evaluar sesgos sistemáticos.
- Riesgo de alucinación alto esperable en un modelo de 52M de parámetros, aunque no hay evaluaciones publicadas.
- La conversión del tokenizador usó una copia parcheada del converter de llama.cpp con pre-tokenizador `gpt-2`; la coincidencia de token IDs con Hugging Face solo se verificó en los inputs de prueba, no exhaustivamente. Puede haber discrepancias en entradas no probadas.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe.
- Longitud de contexto no disponible; no se recomienda su uso en tareas que requieran ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base de SupraLabs conviene revisar las condiciones del modelo original.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni comunidad que lo respalde.
- No hay benchmarks publicados que permitan comparar su calidad frente a alternativas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/SLM-Quant/Supra-50M-Reasoning-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra-50M-Reasoning
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
