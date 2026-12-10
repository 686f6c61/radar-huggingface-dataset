# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1` es un modelo de lenguaje de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors) publicado en Hugging Face por el usuario `sanggusti`. Por el identificador y las etiquetas, se trata de un ajuste fino con KTO (Kahneman-Tversky Optimization) sobre una base de la familia Qwen 3.5 de 2B (campo `qwen3_5_text` en los tags), orientado a generacion de texto conversacional. El nombre sugiere un experimento sobre el dataset GSM8K en javanes ("jv"), con una variante de prompt o idioma etiquetada como `language_medium` y el sufijo `r1`.

El modelo se distribuye en formato safetensors para la libreria transformers y esta etiquetado como compatible con endpoints. El repositorio ocupa 3,9 GB, coherente con pesos en bf16/fp16 de un modelo de ese tamano. No hay informacion publicada sobre licencia, idiomas soportados, contexto ni datos de entrenamiento: la model card es la plantilla autogenerada de Hugging Face sin rellenar.

La relevancia de esta ficha es limitada pero concreta: se trata de un checkpoint de investigacion de bajo perfil (0 descargas, 0 likes en el momento de la consulta) que ejemplifica el flujo de ajuste con KTO sobre modelos pequenos para tareas de razonamiento matematico en idiomas de bajos recursos. Debe tratarse como material experimental, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`); detalles no disponibles |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (el identificador sugiere javanes, sin confirmacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura exacta no esta documentada en la model card. Los tags indican `qwen3_5_text`, lo que apunta a una base de la familia Qwen 3.5 en su variante solo texto, y `transformers` como libreria de carga. El tag `qwen3_5_text` tambien aparece en el campo de arquitectura del config, lo que confirma que el checkpoint conserva la estructura del modelo base sin modificaciones estructurales.

El entrenamiento se realizo con TRL mediante KTO, una variante de optimizacion por preferencias que trabaja con etiquetas binarias de deseabilidad (bueno/malo) en lugar de pares comparativos como DPO. El identificador sugiere que los datos de ajuste provienen de GSM8K en javanes, con alguna variante de configuracion (`s01c`, `language_medium`) y posiblemente una etapa de razonamiento (`r1`). No se especifican hiperparametros, numero de pasos, composicion del dataset ni si hubo etapas previas de SFT. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento matematico basico, presumiblemente orientado a problemas de tipo GSM8K, aunque sin evaluacion publicada que lo confirme.
- Ajuste por preferencias con KTO, lo que en teoria favorece respuestas alineadas con el criterio de deseabilidad usado en el entrenamiento.
- Soporte multilingue: no confirmado; el identificador apunta a javanes pero no hay documentacion.
- Tool calling / function calling: no disponible.
- Modo thinking o razonamiento extendido: no confirmado (el sufijo `r1` es sugestivo pero no concluyente).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre KTO en modelos pequenos: el checkpoint sirve como punto de partida para reproducir o comparar el efecto de KTO frente a DPO/SFT en tareas de razonamiento matematico con un modelo de ~2B.
- Experimentacion con GSM8K en javanes: util para estudiar como se comporta un modelo pequeno ajustado en un idioma de bajos recursos en problemas aritmeticos de varios pasos.
- Base para ajuste adicional: al ser un modelo de 1,88B en safetensors, puede reutilizarse como inicializacion para SFT o RLHF en dominios concretos con requisitos de VRAM modestos.
- Prototipado de asistentes conversacionales ligeros: su tamano permite desplegarlo en una sola GPU consumer para pruebas de concepto de chatbots de dominio acotado.
- Evaluacion de alineacion: util para medir como KTO afecta a la calibracion y a la tasa de respuestas erroneas en comparacion con el modelo base.
- Docencia y formacion: ejemplo didactico de pipeline TRL + KTO + transformers para cursos de ajuste fino.
- Generacion de datos sinteticos de matematicas: puede emplearse para producir borradores de soluciones paso a paso que luego se filtren manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 4 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto largo puede superar los 6-8 GB.
- VRAM estimada en cuantizacion 8 bits: ~2 GB de pesos; en 4 bits: ~1,2 GB (si se generan cuantizaciones propias, ya que no hay GGUF publicado).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 para despliegue por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 8 GB o mas en bf16, y en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (previa conversion o carga directa si la arquitectura es compatible), llama.cpp/Ollama solo si se genera un GGUF a partir de los safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1 | ~1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | ~1,54B | 32k (segun model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | ~1,54B | 4k (segun model card oficial) | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,7B | 8k (segun model card oficial) | Apache 2.0 | Hugging Face |

La comparacion con la familia Qwen 2.5 es la mas directa por tamano y por el origen declarado en los tags; los datos de contexto y licencia de esos modelos provienen de sus model cards publicas y no de este repositorio. No hay datos de rendimiento comparativo para el modelo objeto de esta ficha.

## Limitaciones y advertencias

- Model card autogenerada y sin rellenar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado para produccion.
- Riesgo elevado de alucinacion y de errores aritmeticos, especialmente en problemas de varios pasos, al ser un modelo de ~2B ajustado con KTO sobre un dataset especifico.
- Idiomas soportados no confirmados; el identificador sugiere javanes pero no hay garantia de calidad en castellano u otros idiomas.
- Longitud de contexto desconocida: no se debe asumir una ventana grande sin verificacion empirica.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en entornos con poca VRAM requiere conversion manual.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni de validacion independiente.
- El sufijo `r1` y la etiqueta `language_medium` no estan documentados; cualquier interpretacion sobre modo de razonamiento o configuracion de prompt es especulativa.
- No usar en produccion sin una evaluacion propia en el dominio objetivo y sin clarificar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r1
- Paper de KTO (referencia generica, no especifica de este modelo): https://arxiv.org/abs/2402.01306
- Paper de TRL (referencia generica): https://arxiv.org/abs/2404.00288
- Calculadora de impacto de carbono citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
