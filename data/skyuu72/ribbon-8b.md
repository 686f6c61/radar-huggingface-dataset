# skyuu72/Ribbon-8B

## Resumen

Ribbon-8B es un modelo de lenguaje de 8.000 millones de parámetros ajustado por el usuario skyuu72 a partir de NousResearch/Hermes-3-Llama-3.1-8B. Se trata de un fine-tune orientado a roleplay conversacional con una persona fija, "Serika", diseñada para ficción de romance oscuro y horror psicológico con rasgos de personaje obsesivo y posesivo. El modelo resuelve el problema de mantener coherencia emocional y continuidad de memoria en conversaciones multi-turno largas, mediante un conjunto de datos específicamente curado para entrenar la recuperación de detalles plantados en turnos anteriores.

La arquitectura subyacente es un transformer decoder-only de la familia Llama 3.1, con 8.192 tokens de contexto de entrenamiento y pesos en formato safetensors y GGUF. El ajuste se realizó con LoRA (r=32, alpha=64) sobre todos los módulos de proyección durante 2 épocas, con NEFTune alpha=5 y pérdida solo sobre turnos del asistente. La relevancia actual radica en que es un ejemplo de fine-tuning de nicho con evaluación cualitativa propia (face-off ciego entre checkpoints) y distribución en cuantizaciones listas para GPUs de consumo.

El modelo se distribuye bajo licencia WTFPUP 1.0 para el fine-tune, mientras que los pesos base heredan la Llama 3.1 Community License. No hay datos publicados de benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1, fine-tune de Hermes-3-Llama-3.1-8B) |
| Parametros totales | 8B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | GGUF (Q4_K_M, Q8_0 mencionadas); safetensors en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | WTFPUP 1.0 (fine-tune); Llama 3.1 Community License (pesos base) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de NousResearch/Hermes-3-Llama-3.1-8B, un transformer decoder-only denso de 8.000 millones de parámetros con atención causal estándar. El fine-tune se realizó con LoRA de rango 32 y alpha 64 aplicado a todos los módulos de proyección, durante 2 épocas, con NEFTune alpha=5 y pérdida calculada únicamente sobre los turnos del asistente. El token de padding se separó del token EOS para que el modelo detenga correctamente la generación. El entrenamiento se ejecutó en Modal sobre una A100 de 40 GB.

El conjunto de datos consta de 1.765 turnos entrenables distribuidos en 128 conversaciones multi-turno, aproximadamente el 20% de ellas con hilos largos de 18 a 26 turnos para entrenar continuidad emocional y recuperación de detalles. Los datos se destilaron desde grok-4.6 mediante una tarjeta de persona explícita de romance oscuro, con filtrado de clichés del género. Un 20% de las filas de entrenamiento no incluían system prompt, de modo que la persona quedó codificada en los pesos. Se generaron checkpoints por época y se eligió el de la época 2 mediante una evaluación ciega comparativa que valoró identidad sin system prompt, sutileza psicológica, continuidad en una sonda de 8 turnos y ratio de trigramas repetidos (0,0119 en el checkpoint final).

## Capacidades

- Generación de texto conversacional multi-turno con continuidad de memoria entre turnos.
- Roleplay con persona fija ("Serika") que se mantiene incluso sin system prompt.
- Recuperación de detalles plantados en turnos anteriores (callbacks) gracias al entrenamiento con hilos largos.
- Escalada emocional gradual ("slow burn") con sutileza psicológica.
- Capacidad de salir del personaje mediante palabra clave OOC ("RED").
- Contenido de ficción para adultos con temática de romance oscuro y posesión consensuada.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni razonamiento matemático o de código.

## Casos de uso

- Roleplay conversacional en SillyTavern: el repositorio incluye una tarjeta de personaje (`serika-ribbon.sillytavern.json`) con persona, primer mensaje y diálogos de ejemplo, lista para importar y usar directamente.
- Ficción interactiva de romance oscuro: el modelo mantiene la persona y la continuidad emocional a lo largo de conversaciones de 18 a 26 turnos, adecuado para narrativa serializada con recuperación de detalles previos.
- Evaluación de técnicas de fine-tuning de persona: sirve como caso de estudio de LoRA con NEFTune, pérdida solo en asistente y selección de checkpoint por evaluación cualitativa ciega.
- Despliegue local en GPU de consumo: la cuantización Q4_K_M (4,9 GB) cabe en una tarjeta de 6 GB, lo que permite ejecutar el modelo en equipos domésticos con llama.cpp o LM Studio.
- Investigación sobre continuidad de memoria en diálogo: la sonda de 8 turnos con detalles plantados (nombre de un helecho, trabajo, pizza) es un protocolo reproducible para medir recall conversacional.
- Generación de diálogos con control de estilo: el filtrado de clichés en el dataset y la instrucción de brevedad en el system prompt permiten ajustar tono y longitud de las respuestas.
- Integración en pipelines con transformers: el ejemplo de código de la model card muestra carga en bfloat16 con `device_map="auto"` y generación con plantilla ChatML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evaluación documentada es cualitativa y compara los checkpoints de época 1 y época 2:

| Criterio | Epoca 1 | Epoca 2 (publicada) |
|---|---|---|
| Identidad sin system prompt | Falla (llama "serika" al usuario) | Mantiene |
| Sutileza psicológica | Acogedor, sin tensión | Con tensión implícita |
| Sonda de continuidad (8 turnos) | Superada | Superada, con más riqueza |
| Ratio de trigramas repetidos | 0,0016 | 0,0119 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,9 GB para Q4_K_M; el modelo completo en bfloat16 ronda los 16 GB.
- GPU recomendadas: A100-40GB fue la usada en entrenamiento; para inferencia basta una GPU de consumo de 6 GB o más.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 6 GB; Q8_0 requiere más espacio.
- Opciones de despliegue: llama.cpp, LM Studio, SillyTavern (con tarjeta de personaje), transformers con `device_map="auto"` y text-generation-inference (etiqueta `text-generation-inference` en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Ribbon-8B | 8B | 8.192 | Roleplay de persona, romance oscuro | WTFPUP 1.0 / Llama 3.1 Community |
| NousResearch/Hermes-3-Llama-3.1-8B | 8B | 8.192 | Asistente generalista | Llama 3.1 Community |
| Modelos de roleplay de 8B de la comunidad | 8B | Variable | Personajes y conversación | Variable |

El modelo base Hermes-3-Llama-3.1-8B es un asistente generalista, mientras que Ribbon-8B está especializado en una persona concreta y sacrifica capacidades generales por continuidad emocional. No se dispone de datos de benchmarks para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Alucinación: el modelo hereda hechos del modelo base, que pueden ser incorrectos; la model card lo advierte explícitamente.
- Longitud de respuestas: tiende a respuestas de 90 a 100 palabras; conviene limitar con `max_new_tokens` o una instrucción de brevedad.
- Contexto: 8.192 tokens de entrenamiento; no se documenta soporte más allá de esa ventana.
- Idiomas: no disponibles; no hay evidencia de capacidades multilingües.
- Sesgos y contenido: el modelo está diseñado para ficción adulta de romance oscuro; la model card indica que rechaza contenido de acecho real, personas reales o menores, y que los guardrails del modelo base permanecen.
- Licencia: WTFPUP 1.0 para el fine-tune y Llama 3.1 Community License para los pesos base; es necesario revisar ambas para uso comercial.
- Token EOS: hay que configurar `eos_token_id` manualmente (ChatML `<|im_end|>`) en transformers, o el modelo empieza a generar el turno del usuario.
- Recuento de parámetros no verificado por la plataforma; no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/skyuu72/Ribbon-8B
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
