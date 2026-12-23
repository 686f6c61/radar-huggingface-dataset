# SLT-AI/SLT-0.8B-0.2B-MOE-safetensors

## Resumen

SLT-0.8B-0.2B-MOE (también referido como SLT-0.8B-A0.2B-MOE) es un checkpoint experimental de tipo Mixture-of-Experts (MoE) desarrollado por SLT-AI, derivado de la familia Phi-3.5-MoE y distribuido en formato Safetensors para la librería Transformers. Cuenta con 802,6 millones de parámetros totales y aproximadamente 0,2 mil millones activos por token, con una arquitectura `PhimoeForCausalLM` bilingüe en ruso e inglés.

El modelo se publica como una etapa intermedia de investigación: tras una fase de continued pre-training (CPT) de unos 126 millones de tokens y un full fine-tuning (FFT) de 4000 pasos sobre unos 175 000 registros empaquetados en bloques de 1536 tokens, el autor reconoce que el checkpoint aún no comprende de forma fiable la semántica de las preguntas y falla en hechos, aritmética, lógica y código Python. Es relevante ahora como ejemplo de entrenamiento MoE de escala reducida con datos bilingües RU/EN y como referencia para desarrolladores que quieran evaluar el estado de un modelo pequeño antes de su siguiente ronda de ajuste.

La licencia es MIT y el autor indica explícitamente que no es apto para producción. Existe una versión GGUF cuantizada publicada en un repositorio hermano del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`PhimoeForCausalLM`, derivada de Phi-3.5-MoE) |
| Parametros totales | 802.577.728 (802,6 M) |
| Parametros activos | Aproximadamente 0,2 B por token |
| Longitud de contexto | 1536 tokens (longitud máxima usada en el FFT; no se han probado contextos más largos) |
| Tipos de cuantizacion | No disponible en este repositorio Safetensors; el autor remite a la variante GGUF (SLT-AI/SLT-0.8B-0.2B-MOE-GGUF) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (Transformers); existe versión GGUF en repositorio separado |
| Tokenizador | Phi-3.5 de 32k tokens; token de fin de turno `<|end|>` con id 32007 y `eos_token_id` 32000 |
| Peso del repositorio | 3,2 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts de tipo Phi-3.5-MoE implementada como `PhimoeForCausalLM`, con 802,6 M de parámetros totales y aproximadamente 0,2 B activos por token. El entrenamiento se realizó sin LoRA ni PEFT, mediante full fine-tuning completo sobre un modelo base GGUF del propio autor (`SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF`).

El proceso constó de dos fases. La primera, continued pre-training (CPT), utilizó aproximadamente 126 millones de tokens en total, con checkpoints denominados `slt_08b_a02b_cpt_a100_max/best`. La segunda, FFT, procesó unos 175 000 registros empaquetados en bloques de 1536 tokens que mezclan ruso e inglés, código y razonamiento, durante 4000 pasos con batch efectivo de 20 (4 × 5 de acumulación de gradiente), tasa de aprendizaje 2,5e-5 con schedule coseno y una loss de entrenamiento de aproximadamente 3,2 que se estancó en meseta. El autor señala que el entrenamiento puede añadir claves `short_mscale` y `long_mscale` en `rope_parameters` (LongRoPE), lo que provoca advertencias en algunas versiones de `transformers`.

## Capacidades

- Generación de texto bilingüe ruso-inglés: el modelo alterna de idioma según el prompt recibido, según las pruebas manuales del autor.
- Formato Markdown: produce encabezados, listas y negrita de forma consistente en las pruebas realizadas.
- Generación rápida: aproximadamente 109 tokens por segundo en una GPU NVIDIA L4 según las mediciones del autor.
- Soporte de conversación multi-turno mediante etiquetas de rol del tokenizador Phi-3.5 (`<|system|>`, `<|user|>`, `<|assistant|>`) y token de cierre `<|end|>`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- El propio autor advierte que el modelo todavía no capta de forma fiable el significado de las preguntas y falla en hechos, aritmética, lógica, código Python y cumplimiento estricto de instrucciones de formato.

## Casos de uso

- Evaluación de arquitecturas MoE de escala reducida: el checkpoint sirve como banco de pruebas para medir el comportamiento de un MoE de 802,6 M parámetros con 0,2 B activos antes de aplicar la siguiente ronda de FFT, comparando curvas de loss y estabilidad del enrutado.
- Estudio de entrenamiento bilingüe RU/EN: útil para analizar cómo un tokenizador Phi-3.5 de 32k tokens fragmenta el cirílico en muchos subtokens y cómo afecta eso al aprendizaje del ruso frente al inglés.
- Base para investigación sobre continued pre-training: los datos de CPT (126 M tokens) y el esquema de FFT (175 000 registros en bloques de 1536 tokens) permiten reproducir o contrastar configuraciones de CPT + FFT sin LoRA.
- Experimentos de cuantización: al existir una versión GGUF hermana, el checkpoint Safetensors puede usarse para validar conversiones y comparar la degradación de calidad entre formatos y niveles de cuantización.
- Generación de texto exploratoria en entornos de laboratorio: con prompts simples en ruso o inglés, el modelo produce salida con Markdown y velocidad alta (109 tok/s en L4), lo que resulta útil para pruebas de tuberías de inferencia con `transformers`.
- Docencia y demostraciones: por su tamaño reducido y su licencia MIT, sirve para ilustrar el funcionamiento de un MoE con expertos activos parciales en charlas o talleres, siempre dejando claro su carácter experimental.
- No se recomienda su uso en atención al cliente, generación de código en producción, cálculo matemático ni tareas que exijan hechos verificables, dado que el propio autor documenta fallos en esas áreas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta pruebas manuales de humo (smoke tests) sobre `checkpoint-4000`: alternancia correcta de idioma RU/EN, salida en Markdown y una velocidad de generación de aproximadamente 109 tokens por segundo en una GPU L4. También indica un `train_loss` de aproximadamente 3,2 en meseta, sin métricas de evaluación estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con 802,6 M parámetros en bfloat16, el peso ocupa aproximadamente 1,6 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM; en cuantizaciones GGUF de 4 bits el peso bajaría a menos de 0,5 GB, aunque esos datos no están publicados en este repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; el autor midió aproximadamente 109 tok/s en una NVIDIA L4, una GPU de perfil profesional de gama media.
- Cabe en GPU consumer: sí, con amplio margen, incluso en tarjetas de 4 GB en bfloat16 y en configuraciones menores con cuantización GGUF.
- Opciones de despliegue: `transformers` con `device_map="auto"` y `dtype=torch.bfloat16` (documentado en la model card); para cuantizaciones, el autor remite a la variante GGUF compatible con llama.cpp u Ollama, aunque no se detallan comandos concretos.
- Latencia y throughput estimados: aproximadamente 109 tokens por segundo en L4 según las pruebas del autor; no hay datos publicados para otras GPU ni para lotes mayores.
- Nota de configuración: es necesario pasar `eos_token_id=[32007, 32000]` para detener correctamente la generación, ya que el token `<|end|>` (32007) no coincide con el `eos_token_id` estándar (32000).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SLT-0.8B-0.2B-MOE | 802,6 M / ~0,2 B | 1536 tokens (entrenado) | MIT | Experimental, no apto para producción |
| Phi-3.5-MoE (familia base) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Modelo de referencia del que deriva la arquitectura |
| SLT-AI/SLT-0.8B-0.2B-MOE-GGUF | Mismos parámetros, formato GGUF | No disponible | MIT (según repositorio hermano) | Versión cuantizada del mismo checkpoint |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría (modelos MoE pequeños bilingües RU/EN), por lo que la comparación se limita a la relación con la familia Phi-3.5-MoE y con la variante GGUF del propio autor. Cualquier comparación de calidad con otros modelos pequeños requeriría ejecutar evaluaciones propias, dado que el autor no publica benchmarks.

## Limitaciones y advertencias

- Checkpoint experimental: el autor declara explícitamente que no es apto para producción y que se trata de una release intermedia a la espera de otra ronda de FFT.
- Semántica débil: no comprende de forma fiable el significado de las preguntas; falla en hechos, aritmética, lógica, código Python y cumplimiento estricto de instrucciones de formato.
- Riesgo de bucles degenerados: puede entrar en repeticiones de ceros o fragmentos con barras invertidas durante la generación.
- Contexto limitado: el FFT se entrenó hasta 1536 tokens y no se han probado contextos más largos; no debe asumirse un rendimiento correcto por encima de esa longitud.
- Tokenización del cirílico: el tokenizador Phi-3.5 de 32k tokens divide el cirílico en muchos subtokens pequeños, lo que dificulta el aprendizaje del ruso y puede afectar a la calidad de las respuestas en ese idioma.
- Configuración de parada obligatoria: debe incluirse el token 32007 (`<|end|>`) junto con `eos_token_id` 32000; de lo contrario, la generación puede no detenerse correctamente.
- Avisos de RoPE: el entrenamiento puede haber añadido claves `short_mscale` y `long_mscale` en `rope_parameters` (LongRoPE), lo que genera advertencias en algunas versiones de `transformers`.
- Sin ajuste de seguridad: no se ha aplicado safety tuning, por lo que no hay garantías sobre contenido dañino o sesgado.
- Sin benchmarks automatizados: las únicas evaluaciones son pruebas manuales de humo del autor.
- Licencia MIT: permite uso comercial, pero el estado experimental del checkpoint desaconseja su despliegue en producción independientemente de la licencia.

## Enlaces

- Repositorio Hugging Face (Safetensors): https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-safetensors
- Repositorio GGUF del autor: https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-GGUF
- Modelo base declarado: SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF (referenciado en la model card del repositorio principal)
