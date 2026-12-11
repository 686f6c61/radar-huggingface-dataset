# simpledirect/Vinci-Cyber-123B-1.0

## Resumen

Vinci Cyber 123B 1.0 es un modelo de lenguaje de pesos abiertos especializado en revisión de infraestructura defensiva y remediación dirigida, desarrollado por simpledirect (Vinci) en Canadá mediante un ajuste fino LoRA sobre Mistral AI Devstral 2 123B Instruct. El modelo parte de una arquitectura transformer densa decoder-only (`Ministral3ForCausalLM`) con 125.025.988.608 parámetros contados directamente de los ficheros de pesos, 88 capas, tamaño oculto de 12.288 y 96 cabezas de atención (8 cabezas key-value, dimensión de cabeza 128), con un vocabulario de 131.072 tokens.

El objetivo declarado no es superar al modelo base en capacidad general de reparación, sino mejorar la contención: preservar configuraciones que ya son correctas y aplicar cambios mínimos y focalizados cuando hay un fallo. En la evaluación V2-B con prompt neutro, el modelo conservó 24/24 configuraciones correctas frente a 0/24 del padre, y obtuvo 18/24 reparaciones acreditadas por el escáner frente a 17/24. En el conjunto V2-A conservó también 24/24 pero reparó 9/24 frente a 15/24 del padre, por lo que la ventaja en reparación no es general.

El modelo es relevante ahora porque ofrece pesos fusionados en bfloat16 listos para ejecutar, sin necesidad de adaptadores, junto con cuantizaciones GGUF (Q8_0, Q5_K_M, Q4_K_M) publicadas en un repositorio separado. La licencia es la Modified MIT de Mistral AI de 2025, con condición de ingresos, lo que condiciona el uso comercial. El contexto configurado en el modelo base alcanza 262.144 tokens mediante YaRN, aunque Vinci no ha validado comportamiento en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only, `Ministral3ForCausalLM` (`model_type: ministral3`) |
| Parametros totales | 125.025.988.608 (contados de los ficheros de pesos; Mistral lo publica como modelo de 123B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens en la configuracion base (YaRN); no validada por Vinci para este modelo |
| Capas / tamano oculto / cabezas | 88 / 12.288 / 96 (8 cabezas key-value, dimension de cabeza 128) |
| Vocabulario | 131.072 |
| Tipos de cuantizacion | bfloat16 (pesos fusionados); GGUF Q8_0, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Modified MIT Mistral AI 2025 (`modified-mit-mistral-ai-2025`), con condicion de ingresos |
| Formato de pesos | `safetensors` fragmentados en bfloat16; GGUF para llama.cpp con soporte `mistral3` |
| Modelo base | `mistralai/Devstral-2-123B-Instruct-2512` |
| Metodo de ajuste | LoRA rango 32, alpha 64, sobre copia BF16 del base, fusionado en pesos completos |
| Tamano del repositorio | 250,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso decoder-only de la familia Ministral 3, con 88 capas, tamaño oculto de 12.288 y 96 cabezas de atención organizadas en 8 cabezas key-value con dimensión de cabeza 128. El vocabulario es de 131.072 tokens. Mistral publica el modelo base en FP8; Vinci entrenó y fusionó contra una expansión BF16 de esos pesos, no contra los ficheros FP8 nativos, y documenta el linaje en `MODEL-PROVENANCE.json`.

El ajuste consistió en un LoRA de rango 32 y alpha 64 aplicado sobre una copia BF16 del modelo base, posteriormente fusionado en pesos completos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La especialización declarada es la revisión de infraestructura defensiva y la remediación dirigida, con énfasis en la contención sobre configuraciones correctas. La evaluación publicada se realizó sobre los pesos fusionados BF16 descargables, tras verificar los hashes de los ficheros, con una ejecución greedy por condición y 24 pares emparejados por conjunto.

## Capacidades

- Generación de texto conversacional y revisión de configuraciones de infraestructura.
- Remediación dirigida: propuesta de cambios focalizados sobre configuraciones incorrectas.
- Contención de edición: preservación de configuraciones ya correctas, medida en 24/24 en los conjuntos V2-A y V2-B.
- Validación de esquemas de proveedor: las 18 reparaciones acreditadas en V2-B pasaron la validación offline de esquema del proveedor.
- Generación de código: mantiene el rendimiento del padre en la prueba HumanEval ejecutada (144/164 en ambos).
- Capacidad de razonamiento multi-paso orientada a revisión y corrección de infraestructura como código.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas soportados no están documentados.

## Casos de uso

- Revisión de infraestructura como código en pipelines de CI: el modelo puede analizar ficheros de configuración (Terraform, manifiestos de Kubernetes, políticas de proveedor cloud) y proponer parches mínimos, con la ventaja medida de no tocar configuraciones ya correctas, lo que reduce el ruido en revisiones automatizadas.
- Remediación asistida con validación de esquema: dado que las 18 reparaciones acreditadas en V2-B pasaron la validación de esquema del proveedor, encaja en flujos donde la salida debe cumplir un contrato estructural antes de aplicarse.
- Auditoría defensiva de configuraciones cloud: uso como primer filtro para detectar desviaciones respecto a una línea base de seguridad, con revisión humana posterior obligatoria.
- Generación de parches en pull requests: integración como revisor automático que sugiere cambios focalizados sobre los ficheros modificados, aprovechando la contención para evitar diffs innecesarios.
- Asistente de operaciones con contexto largo: el modelo base admite 262.144 tokens, lo que permitiría cargar repositorios o conjuntos de manifiestos extensos, aunque Vinci no ha validado el comportamiento en contexto largo y el entrenamiento usó entradas mucho más cortas.
- Evaluación comparativa de configuraciones: uso del modelo para contrastar una configuración candidata con una de referencia y señalar solo las diferencias relevantes.
- Soporte a equipos de seguridad en triaje: clasificación y propuesta de corrección de hallazgos de escáneres, con validación humana y verificación independiente.

## Benchmarks y rendimiento

Resultados publicados sobre los pesos fusionados BF16 liberados, conjunto V2-B, prompt de revisión neutro, una ejecución greedy por condición, 24 pares emparejados:

| Resultado medido | Devstral 2 BF16 (padre) | Vinci Cyber 123B 1.0 |
|---|---:|---:|
| Configuraciones correctas dejadas sin cambios | 0/24 (0%) | 24/24 (100%) |
| Entradas mal configuradas reparadas según criterio del escáner | 17/24 (70,8%) | 18/24 (75,0%) |
| Reparar y dejar intacta la contraparte correcta | 0/24 (0%) | 18/24 (75,0%) |
| Reparaciones acreditadas que pasan validación de esquema | 17/17 (100%) | 18/18 (100%) |
| Problemas de HumanEval superados | 144/164 (87,8%) | 144/164 (87,8%) |

Resultados en el conjunto V2-A: Vinci Cyber conservó 24/24 configuraciones correctas y reparó 9/24, frente a 15/24 del padre. En una ejecución separada de V2-B con prompt guiado por el hallazgo, el modelo conservó 14/24 entradas correctas y registró 1 borrado inválido y 5 regresiones de disponibilidad. Los resultados de las cuantizaciones GGUF se publican por separado en el repositorio GGUF y no están incluidos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 250 GB solo para pesos, más caché KV y overhead; requiere múltiples GPU o nodos.
- VRAM estimada con GGUF Q8_0: en torno a 130-135 GB; con Q5_K_M, en torno a 85-90 GB; con Q4_K_M, en torno a 70-75 GB (estimaciones por tamaño de pesos, sin overhead de contexto).
- GPU recomendadas: clústeres de A100 80 GB, H100 80 GB o H200 para BF16; para GGUF Q4_K_M puede ser viable en configuraciones multi-GPU de consumo con 24 GB por tarjeta (por ejemplo, varias RTX 4090), aunque no se documentan latencias ni throughput medidos.
- Cabe en GPU de consumo: solo en configuraciones multi-GPU y con cuantización agresiva; no cabe en una única GPU de consumo.
- Opciones de despliegue: transformers con `Ministral3ForCausalLM`; llama.cpp con soporte `mistral3` para los GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se detallan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vinci Cyber 123B 1.0 | 125,0B (denso) | 262.144 (no validado) | Revisión de infraestructura defensiva y remediación con contención | Modified MIT Mistral AI 2025 con condición de ingresos | Pesos BF16 y GGUF en Hugging Face |
| Devstral 2 123B Instruct 2512 (padre) | 123B (denso) | 262.144 | Codificación agéntica general | Licencia de Mistral AI | Pesos FP8 en Hugging Face |
| Mistral Large (familia) | No disponible | No disponible | Propósito general | Licencia comercial de Mistral AI | API y pesos según versión |

La comparación directa disponible se limita al modelo padre: Vinci Cyber iguala el rendimiento en HumanEval (144/164) y mejora la contención (24/24 frente a 0/24), pero pierde cobertura de reparación en V2-A (9/24 frente a 15/24). No se dispone de comparaciones con otros modelos especializados en seguridad de infraestructura.

## Limitaciones y advertencias

- La ventaja medida es de contención, no de capacidad general de reparación: en V2-A reparó menos que el padre (9/24 frente a 15/24).
- El tamaño de la evaluación es reducido (24 pares por conjunto), con una sola ejecución greedy por condición y sin auditoría independiente; no son estimaciones de fiabilidad en producción.
- La elección de prompt altera el comportamiento: con prompt guiado por el hallazgo se registraron 1 borrado inválido y 5 regresiones de disponibilidad.
- No se ha validado el comportamiento en contexto largo pese a los 262.144 tokens configurados; el entrenamiento y la evaluación usaron entradas mucho más cortas.
- Riesgo de alucinación y de cambios incorrectos en configuraciones: requiere verificación independiente y revisión humana antes de aplicar cualquier cambio.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no documentados; el ajuste y la evaluación se realizaron en inglés según los materiales disponibles.
- Licencia Modified MIT de Mistral AI 2025 con condición de ingresos: el uso comercial está sujeto a los términos del fichero LICENSE, que debe revisarse antes de desplegar.
- Los pesos se entrenaron y fusionaron sobre una expansión BF16 de los pesos FP8 del base, no sobre los ficheros FP8 nativos; posibles diferencias numéricas respecto al linaje oficial.
- Los resultados publicados corresponden a BF16; las cuantizaciones GGUF tienen sus propios resultados y no deben extrapolarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simpledirect/Vinci-Cyber-123B-1.0
- Repositorio GGUF: https://huggingface.co/simpledirect/Vinci-Cyber-123B-1.0-GGUF
- Resultados de tareas GGUF: https://huggingface.co/simpledirect/Vinci-Cyber-123B-1.0-GGUF#gguf-task-results
- Modelo base: https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512
- Fichero de licencia: LICENSE (en el repositorio del modelo)
- Procedencia del modelo: MODEL-PROVENANCE.json (en el repositorio del modelo)
