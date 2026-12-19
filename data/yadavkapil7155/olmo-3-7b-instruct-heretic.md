# yadavkapil7155/Olmo-3-7B-Instruct-heretic

## Resumen

Olmo-3-7B-Instruct-heretic es una variante "descensurada" (decensored/abliterated) del modelo allenai/Olmo-3-7B-Instruct-DPO, publicada por el usuario yadavkapil7155 en Hugging Face. Se ha generado mediante la herramienta Heretic v1.2.0, que aplica una técnica de abliteración (eliminación de la dirección de rechazo en los pesos) para reducir la tasa de negativas del modelo original sin reentrenarlo. El resultado es un modelo de 7.298.011.136 parámetros con arquitectura transformer autorregresiva, licencia Apache 2.0 y pesos en formato safetensors.

El modelo base pertenece a la familia Olmo 3 de Allen Institute for AI (Ai2), preentrenada sobre el dataset Dolma 3 y postentrenada sobre los datasets Dolci, con etapas de SFT, DPO y RLVR. Esta variante concreta parte del checkpoint DPO y le aplica abliteración selectiva por capa sobre proyecciones de atención (`attn.o_proj`) y de MLP (`mlp.down_proj`). El interés práctico radica en que reduce las negativas del 98/100 al 39/100 con una divergencia KL de 0.1749 respecto al original, lo que permite evaluar el equilibrio entre utilidad y comportamiento de rechazo.

Es relevante para desarrolladores e investigadores que necesitan modelos abiertos sin filtros de negativa para investigación sobre alineación, evaluación de seguridad o aplicaciones donde los rechazos del modelo base resultan limitantes. No obstante, al ser una modificación comunitaria no oficial, no cuenta con garantías de calidad ni soporte por parte de Ai2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (familia Olmo 3) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos safetensors; la model card del base menciona carga en 8 bits con bitsandbytes) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | allenai/Olmo-3-7B-Instruct-DPO |
| Dataset de postentrenamiento | allenai/Dolci-Instruct-RL-7B |
| Herramienta de abliteracion | Heretic v1.2.0 |
| Libreria | transformers (>= 4.57.0 para el modelo base) |
| Tamano del repositorio | 14.6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Olmo 3 7B Instruct: un transformer autorregresivo de tipo decoder-only con 7.298 millones de parámetros. El preentrenamiento se realizó sobre Dolma 3 y el postentrenamiento sobre los datasets Dolci, con un pipeline que incluye SFT, DPO y RLVR (aprendizaje por refuerzo con recompensa verificable). Esta variante parte específicamente del checkpoint DPO (`allenai/Olmo-3-7B-Instruct-DPO`), no del modelo final con RLVR.

Sobre ese checkpoint se aplica abliteración con Heretic v1.2.0, una técnica que identifica y elimina la dirección de activación asociada al rechazo en los pesos. Los parámetros reportados incluyen `direction_index` por capa, pesos máximos y mínimos para `attn.o_proj` (max_weight 1.44 en posición 19.21; min_weight 1.23 a distancia 17.15) y para `mlp.down_proj` (max_weight 0.88 en posición 24.85; min_weight 0.77 a distancia 18.57). No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat basada en etiquetas `im_start`/`im_end` y mensaje de sistema por defecto orientado a function calling.
- Soporte de function calling / tool calling, según el mensaje de sistema por defecto del modelo base ("You are a helpful function-calling AI assistant").
- Razonamiento multi-turno y conversaciones con historial, al ser un modelo Instruct.
- Capacidad de reducir negativas (39/100 frente a 98/100 del original), lo que amplía el rango de respuestas generadas.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en esta variante.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la tasa de negativas y a la calidad de las respuestas, comparando directamente con el checkpoint DPO original mediante la divergencia KL reportada (0.1749).
- Evaluación de robustez de filtros: útil para probar sistemas de moderación de contenido, ya que genera respuestas que el modelo base rechazaría en el 59 % de los casos adicionales.
- Generación de datos sintéticos para investigación: al reducir negativas, puede producir respuestas sobre temas que el modelo original evitaba, útil para construir datasets de evaluación de seguridad.
- Asistentes conversacionales en entornos controlados: para aplicaciones internas donde los rechazos del modelo base interrumpen flujos legítimos de conversación multi-turno.
- Integración en pipelines de function calling: el formato de chat y el mensaje de sistema orientado a herramientas permiten usarlo como agente conversacional en prototipos.
- Experimentación con cuantización: al ser un modelo de 7B en safetensors, puede cargarse en 8 bits con bitsandbytes (según la documentación del base) para pruebas en hardware limitado.
- Benchmarking comparativo de técnicas de abliteración: sirve como referencia reproducible frente a otras variantes descensuradas del mismo modelo base.

## Benchmarks y rendimiento

La model card proporciona dos métricas comparativas frente al modelo original:

| Metrica | Este modelo | Modelo original (allenai/Olmo-3-7B-Instruct) |
|---|---|---|
| Divergencia KL | 0.1749 | 0 (por definición) |
| Negativas (Refusals) | 39/100 | 98/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14-15 GB para los pesos de 7.298 millones de parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB; en 4 bits, aproximadamente 4-5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas en la model card).
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa; RTX 4090 (24 GB) permite fp16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090 (fp16), RTX 3090 (24 GB) y, con cuantización, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 de 12 GB.
- Opciones de despliegue: transformers (>= 4.57.0), vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF, no incluida en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct-heretic (este) | 7.298 M | no disponible | Apache 2.0 | Hugging Face (comunidad) | Variante abliterated, 39/100 negativas |
| allenai/Olmo-3-7B-Instruct | 7.298 M | no disponible | Apache 2.0 | Hugging Face (oficial) | Modelo original con RLVR, 98/100 negativas |
| allenai/Olmo-3-7B-Instruct-DPO | 7.298 M | no disponible | Apache 2.0 | Hugging Face (oficial) | Checkpoint DPO base de esta variante |
| allenai/Olmo-3-7B-Think | 7.298 M | no disponible | Apache 2.0 | Hugging Face (oficial) | Variante con razonamiento extendido (thinking) |

Los modelos comparables de otros desarrolladores no están documentados en la información proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que puede aumentar la generación de contenido sensible, ofensivo o inapropiado; no debe desplegarse en producción orientada al público sin moderación adicional.
- La divergencia KL de 0.1749 respecto al original indica cambios en la distribución de salida que pueden degradar la calidad en tareas que requerían las salvaguardas eliminadas.
- El modelo solo soporta inglés según los metadatos; no se garantiza un rendimiento correcto en otros idiomas.
- La longitud de contexto no está documentada en la información disponible.
- Es una modificación comunitaria no oficial de Ai2, sin garantías de calidad, soporte ni validación por parte del desarrollador original.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento descensurado puede incumplir políticas de uso aceptable de plataformas o normativas locales.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo base es un 7B, con las limitaciones típicas de ese tamaño.
- No se han publicado benchmarks estándar que permitan verificar el impacto de la abliteración en razonamiento, código o matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Modelo base (DPO): https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Modelo original (Instruct): https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Dataset Dolci Instruct RL: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B
- Articulo arXiv referenciado: https://arxiv.org/abs/2512.13961
- Modelo base de preentrenamiento: https://huggingface.co/allenai/Olmo-3-1025-7B
