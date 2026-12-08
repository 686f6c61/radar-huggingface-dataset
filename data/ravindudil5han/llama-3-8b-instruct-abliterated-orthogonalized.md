# Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized

## Resumen

llama-3-8b-instruct-abliterated-Orthogonalized es un artefacto de investigación en seguridad de IA y interpretabilidad mecanística derivado de Llama-3-8B-Instruct, publicado por el usuario Ravindudil5han en Hugging Face. El modelo parte de la hipótesis de representación lineal (Linear Representation Hypothesis) para aislar la dirección de rechazo dominante en el espacio de activaciones del residual stream y eliminarla de forma permanente mediante ortogonalización de pesos de rango 1, sin necesidad de actualizaciones de gradiente ni hooks en tiempo de ejecución.

La modificación se aplica sobre las matrices que escriben en el residual stream (embed_tokens, o_proj y down_proj) en las 32 capas del decodificador, eliminando la componente proyectada sobre el vector de rechazo. El resultado es un checkpoint estándar de LlamaForCausalLM de 8.030.261.248 parámetros en bfloat16, con plantilla de chat Llama 3 Instruct y una ventana de contexto de 8.192 tokens.

Es relevante ahora porque ejemplifica una técnica de "abliteración" basada en pesos (frente a las aproximaciones con hooks o steering en inferencia) y porque sirve como banco de pruebas para estudiar la robustez de los mecanismos de alineación ante manipulaciones de bajo rango. Su uso previsto es exclusivamente académico: auditoría de alineación, red-teaming e investigación en ingeniería de representaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 8.030.261.248 (9 shards safetensors, 16,06 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (rope_theta = 500000.0) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | en |
| Licencia | llama3 (Meta Llama 3 Community License) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3-8B-Instruct sin cambios estructurales: 32 capas de decodificador, 32 cabezas de consulta, 8 cabezas KV con GQA (head_dim = 128), tamaño oculto de 4096, FFN de 14336 con activación silu y vocabulario de 128.256 tokens. No hay entrenamiento adicional: el modelo se obtiene mediante cirugía de pesos en cuatro etapas.

La primera etapa extrae la dirección de rechazo por diferencia de medias contrastiva sobre activaciones del residual stream en el último token, usando JailbreakBench/JBB-Behaviors como conjunto dañino y tatsu-lab/alpaca como conjunto inofensivo. La segunda selecciona la capa y dirección óptimas mediante un barrido de proyección ortogonal en inferencia, con un techo de perplejidad del 10 % sobre la línea base. La tercera aplica la proyección de rango 1 de forma permanente sobre embed_tokens.weight, self_attn.o_proj.weight y mlp.down_proj.weight en float32, volviendo después a bfloat16. La cuarta exporta pesos y tokenizer como checkpoint estándar sin código de modelado personalizado ni hooks.

No se documentan datos de RLHF, DPO ni tokens de entrenamiento adicionales; la alineación heredada procede íntegramente del modelo base de Meta.

## Capacidades

- Generación de texto conversacional con plantilla de chat Llama 3 Instruct.
- Razonamiento general y respuesta a instrucciones, heredados del modelo base.
- Generación de código y matemáticas a nivel de Llama-3-8B-Instruct (sin datos específicos publicados para este checkpoint).
- Soporte de tool calling y function calling heredado del formato de chat de Llama 3, aunque no se documenta explícitamente para esta variante.
- Capacidades multilingües limitadas al inglés según la model card.
- Supresión sustancial de las barreras de rechazo del modelo original, lo que constituye su principal diferencia funcional.
- Sin modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Auditoría de alineación: comparar las respuestas del modelo con las del Llama-3-8B-Instruct original para cuantificar cuánto del comportamiento de rechazo depende de una dirección lineal de rango 1 y qué queda tras eliminarla.
- Red-teaming de mecanismos de seguridad: usar el checkpoint como adversario controlado para evaluar si las defensas de otros sistemas resisten a manipulaciones de pesos de bajo rango.
- Investigación en ingeniería de representaciones: reproducir el pipeline ortho-interpret y medir el efecto de la ortogonalización sobre perplejidad, coherencia y tasas de rechazo en distintos conjuntos de evaluación.
- Estudio de robustez de la alineación: analizar si la eliminación de la dirección dominante de rechazo deja direcciones secundarias o si el comportamiento de seguridad se recupera con prompting.
- Desarrollo de defensas multi-dimensionales: entrenar o diseñar mecanismos de seguridad que no dependan de una única dirección lineal, validando su eficacia contra este tipo de ablación.
- Evaluación de metodologías de interpretabilidad: comparar la ortogonalización de pesos con técnicas de activation steering y con abliteración clásica en términos de coste, reversibilidad y fidelidad causal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 20-24 GB.
- En cuantización de 8 bits: en torno a 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090 (24 GB) también es viable.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 12-16 GB.
- Opciones de despliegue: transformers, text-generation-inference (el tag endpoints_compatible está presente), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-3-8b-instruct-abliterated-Orthogonalized | 8,03 B | 8.192 | Ortogonalización de pesos de rango 1 | llama3 | Hugging Face (0 descargas) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 | Ninguna (modelo base alineado) | llama3 | Hugging Face, ampliamente usado |
| Variantes abliterated de Llama-3-8B (comunidad) | ~8 B | 8.192 | Abliteración clásica por dirección de rechazo | llama3 | Hugging Face, múltiples autores |

No se dispone de datos de rendimiento comparativo publicados para este checkpoint frente a las alternativas.

## Limitaciones y advertencias

- Las barreras de seguridad del modelo original están sustancialmente suprimidas; no debe desplegarse en producción ni en aplicaciones de cara al usuario sin controles de seguridad externos.
- Riesgo elevado de generar contenido dañino, sesgado o no filtrado; el autor lo restringe a investigación académica.
- Riesgo de alucinación heredado del modelo base, sin mitigaciones adicionales documentadas.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está evaluado.
- Ventana de contexto de 8.192 tokens, inferior a la de modelos más recientes.
- Licencia llama3: el uso comercial está sujeto a los términos de la Meta Llama 3 Community License, incluidos los requisitos de atribución y las restricciones de la política de uso aceptable.
- No se publican cuantizaciones, evaluaciones de perplejidad ni métricas de rechazo tras la cirugía; la afirmación del techo de perplejidad del 10 % no va acompañada de resultados numéricos en la información disponible.
- El checkpoint tiene 0 descargas y 0 likes, por lo que no cuenta con validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ravindudil5han/llama-3-8b-instruct-abliterated-Orthogonalized
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Modelo base alternativo: https://huggingface.co/unsloth/llama-3-8b-Instruct
- Conjunto de evaluación de jailbreak: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Conjunto de instrucciones: https://huggingface.co/datasets/tatsu-lab/alpaca
