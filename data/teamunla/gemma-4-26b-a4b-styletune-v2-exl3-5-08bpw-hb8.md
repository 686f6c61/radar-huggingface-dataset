# TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-5.08bpw-hb8

## Resumen

Gemma-4-26B-A4B-StyleTune-V2-exl3-5.08bpw-hb8 es una conversión al formato ExLlamaV3 (EXL3) del modelo Gryphe/Gemma-4-26B-A4B-StyleTune-V2, un fine-tune orientado a roleplay y escritura creativa del modelo Gemma 4 en su variante MoE de 26B parámetros totales con aproximadamente 4B activos por token. La conversión la ha realizado TeamUNLa (Comunidad de Sistemas de la Universidad Nacional de Lanús) con el objetivo de que el modelo pueda ejecutarse en equipos domésticos mediante offloading entre VRAM y RAM del sistema.

El modelo resultante ocupa 18,3 GB en disco (19,7 GB de repositorio) gracias a una cuantización no uniforme de 5,08 bits por peso (bpw) con cabecera de 8 bits, aplicada con ExLlamaV3. La receta asigna 8 bpw a tensores críticos (`mlp`, `self_attn`, `lm_head`), entre 5 y 6 bpw a las capas de borde y entre 4 y 5 bpw a los expertos enrutados intermedios, buscando preservar la calidad de razonamiento y escritura con una huella de memoria reducida.

Es relevante ahora porque permite ejecutar un modelo MoE de 26B parámetros en GPUs de consumo con tan solo 8 GB de VRAM si se combina con RAM del sistema (40 GB totales recomendados), manteniendo el pipeline de texto conversacional e instructivo del modelo base. El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado para inglés y español, aunque los metadatos del Hub solo listan inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), cuantizado en formato ExLlamaV3 (EXL3) |
| Parametros totales | 26B (según model card); 9.837.029.838 parámetros en los pesos publicados |
| Parametros activos | ~4B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5.08 bpw (hb8), asignación no uniforme por tensor (4-8 bpw) |
| Idiomas soportados | Inglés y español (según model card); metadatos del Hub solo listan inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato ExLlamaV3 (EXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) de la familia Gemma 4, con 26B parámetros totales y aproximadamente 4B activos por token. La model card de esta conversión no detalla la composición del dataset de entrenamiento del fine-tune StyleTune V2 ni si se emplearon técnicas de RLHF o DPO; esa información correspondería al modelo base Gryphe/Gemma-4-26B-A4B-StyleTune-V2, no disponible en la información proporcionada.

La innovación técnica principal de esta variante es la receta de cuantización no uniforme aplicada con ExLlamaV3: se asignan 8 bpw a `mlp`, `self_attn` y `lm_head`; 6 bpw a los expertos de las capas 0-1 y 28-29; 5-6 bpw a las capas 2-6 y 23-27; y 4-5 bpw a los expertos enrutados intermedios (`gate_proj`/`up_proj` a 4 bpw y `down_proj` a 5 bpw). Esta estrategia busca concentrar la precisión en los tensores más sensibles a la calidad mientras reduce el peso de los expertos intermedios, que son los que dominan el tamaño total del modelo.

## Capacidades

- Generación de texto conversacional e instructiva, con fine-tune orientado a roleplay y escritura creativa.
- Razonamiento y generación de código heredados del modelo base Gemma 4 (no verificados en la información disponible).
- Capacidades multilingües: inglés y español según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Compatibilidad con la API de OpenAI a través de TabbyAPI, lo que permite integrarlo en IDEs, WebUIs, editores de texto y flujos agénticos.

## Casos de uso

- Escritura creativa y roleplay local: el fine-tune StyleTune V2 está específicamente orientado a este dominio, y la cuantización EXL3 de 5,08 bpw permite ejecutarlo en un PC doméstico con 8 GB de VRAM más RAM del sistema, sin depender de servicios en la nube.
- Asistente conversacional personal en IDE o editor: mediante TabbyAPI se expone un endpoint compatible con la API de OpenAI, de modo que herramientas como extensiones de VS Code o editores de texto pueden consumir el modelo localmente.
- Generación de texto en español: aunque los metadatos del Hub solo listan inglés, la model card declara soporte para español, lo que lo hace adecuado para tareas de redacción y conversación en castellano en entornos privados.
- Prototipado de flujos agénticos: al servir el modelo con TabbyAPI se puede integrar en cadenas de agentes que requieran un LLM local con baja latencia y sin coste por token.
- Evaluación de calidad de cuantizaciones: la receta no uniforme de bits por tensor permite comparar el impacto de distintas asignaciones de precisión sobre la calidad de razonamiento y escritura, útil para investigadores que estudian cuantización de MoE.
- Despliegue en hardware modesto: con 8 GB de VRAM mínimos y 40 GB totales recomendados, es una opción para laboratorios o usuarios con GPUs de consumo (GTX 10 en adelante para CUDA, RX 7000 para ROCm) que quieran probar un MoE de 26B sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 8 GB, repartiendo capas y expertos entre VRAM y RAM del sistema.
- Memoria total recomendada (VRAM + RAM): aproximadamente 40 GB.
- Tamaño de descarga: 18,3 GB (repositorio de 19,7 GB).
- GPUs compatibles con TabbyAPI: cualquier GeForce GTX 10 o posterior para CUDA (con VRAM suficiente); para ROCm, serie RX 7000 o posterior (RX 6800 y superiores de la serie RX 6000 deberían funcionar, aunque no fueron probados). GPUs Intel no están soportadas.
- Opciones de despliegue: TabbyAPI (servidor local compatible con la API de OpenAI) sobre ExLlamaV3. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.
- Parámetros de muestreo recomendados: temperature=0.75, top_p=0.95, top_k=64, min_p=0.5, presence_penalty=0.6.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-5.08bpw-hb8 | 26B totales / ~4B activos (MoE) | no disponible | EXL3 5.08 bpw | Apache 2.0 | Hugging Face, 32 descargas |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | 26B totales / ~4B activos (MoE) | no disponible | Safetensors (modelo base sin cuantizar) | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable en la información disponible es el modelo base sin cuantizar de Gryphe, del que esta variante es una conversión EXL3. No se dispone de datos de benchmarks ni de otros modelos de la misma categoría para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al tratarse de un fine-tune orientado a roleplay y escritura creativa, la fidelidad factual puede verse comprometida en tareas de recuperación de información.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información disponible.
- Idioma: los metadatos del Hub solo listan inglés, aunque la model card declara inglés y español; conviene validar el rendimiento en español antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gryphe/Gemma-4-26B-A4B-StyleTune-V2 no tiene licencia documentada en la información proporcionada, por lo que conviene verificar los términos del modelo original antes de un despliegue comercial.
- Compatibilidad de hardware: TabbyAPI solo soporta CUDA y ROCm; las GPUs Intel no están soportadas. El formato EXL3 no es portable a otros motores de inferencia como llama.cpp o vLLM.
- Caveat de cuantización: la cuantización a 5,08 bpw con asignación no uniforme puede degradar la calidad de razonamiento frente al modelo base sin cuantizar; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Repositorio con muy poca tracción (32 descargas, 0 likes), lo que reduce la validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamUNLa/Gemma-4-26B-A4B-StyleTune-V2-exl3-5.08bpw-hb8
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- Índice de modelos LLMs-UNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
- TabbyAPI (servidor compatible con la API de OpenAI): https://github.com/theroyallab/tabbyAPI
