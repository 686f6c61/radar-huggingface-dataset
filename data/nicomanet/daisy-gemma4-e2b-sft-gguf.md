# nicomanet/daisy-gemma4-e2b-sft-gguf

## Resumen

Daisy Gemma 4 E2B SFT es un ajuste fino por supervisión (SFT) del modelo google/gemma-4-E2B-it, desarrollado por el usuario nicomanet y publicado como artefacto de investigación con cuantización GGUF. El modelo está orientado a roleplay conversacional y forma parte de un estudio de tres niveles (270M, E2B y E4B) que compara checkpoints ajustados frente a los modelos base originales. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 3,4 GB, con un único archivo Q4_K_M verificado.

La relevancia de esta ficha es fundamentalmente metodológica: el propio autor advierte que el modelo base original (Stock) superó a este ajuste en los casos evaluados, con una media Sol de 57,74 frente a 53,29 en el conjunto emparejado de 23 pares (−3,83 puntos), además de más banderas de continuidad y bucles de 4 gramos. Por tanto, no se trata de una recomendación de despliegue, sino de un artefacto para inspeccionar regresiones introducidas por el SFT en tareas de rol.

El checkpoint se convirtió a GGUF con llama.cpp (commit 88405c1afe4557e6e90e078650d94d61a3a568aa, runtime oficial b13171), es solo texto y se validó con pruebas de humo en una GPU L4 con contexto de 8.192 y guarda de 1.024 tokens generados. Los metadatos del Hub indican 4.628.569.635 parámetros en los pesos, aunque el modelo base pertenece a la familia Gemma 4 E2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B-it); detalles internos no disponibles |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (usada en la verificación de los GGUF) |
| Tipos de cuantizacion | Q4_K_M (único archivo incluido); matrices de importancia (imatrix) aplicadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo texto); no se incluye formato de respaldo adicional |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4, y se ha sometido a un ajuste fino supervisado (SFT) orientado a roleplay. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO; únicamente indica que las matrices de importancia (imatrix) se ajustaron sobre texto de entrenamiento y no sobre el paquete de desarrollo bloqueado, y que no se incluyen datasets, trazas ni matrices en el repositorio.

La conversión a GGUF se realizó desde el checkpoint aprobado con SHA-256 `5dec56c705f8d5cdde54a8ad22f260085e75914de4516f7c239e62997c259b58`, usando el conversor oficial de llama.cpp. La verificación de cuantización se limita a un diagnóstico direccional de perplejidad sobre una porción privada de validación (cuatro fragmentos de 256 tokens): el GGUF Q4_K_M obtuvo una perplejidad de 40,3995 frente a 41,3527 del BF16 de referencia, una mejora relativa del 2,31 %. Las pruebas de humo (8 turnos de respuesta por GGUF, en diálogos cortos de dos turnos bajo cada sampler) terminaron con el ID nativo EOT 106 y sin fugas detectadas de pensamiento, protocolo o `unused49`. No se caracterizan memoria ni throughput.

## Capacidades

- Generación de texto conversacional orientada a roleplay y diálogo multi-turno.
- Razonamiento de personaje y mantenimiento de estado de rol, aunque el autor señala fallos esperables en estado, seguimiento de instrucciones y agencia del jugador.
- Modo de pensamiento desactivable mediante `enable_thinking` en los kwargs de plantilla de chat; la evaluación se realizó explícitamente con el pensamiento desactivado.
- Soporte de plantilla de chat Jinja (`--jinja`) en llama.cpp, con control de sampler (temperatura, top-p, min-p, top-k).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con Ollama mediante importación de Modelfile.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes multi-paso, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Estudio de regresiones de SFT: comparar este checkpoint con google/gemma-4-E2B-it sobre el mismo conjunto de briefs y samplers para identificar qué comportamientos de rol empeoran tras el ajuste fino (el autor reporta −3,83 puntos Sol y más bucles de 4 gramos).
- Investigación sobre agencia del jugador en roleplay: usar el banco de 24 briefs con cinco beats bloqueados y control fijo frente a adaptativo para medir agencia mecánica y continuidad, aprovechando que el artefacto incluye métricas desglosadas por brazo.
- Evaluación de cuantización GGUF: emplear el archivo Q4_K_M y la perplejidad reportada (40,3995 frente a 41,3527 en BF16) como referencia para estudiar el impacto de la cuantización con imatrix en modelos pequeños de rol.
- Pruebas de humo de plantillas de chat: validar el comportamiento de la plantilla Jinja, el ID EOT nativo 106 y la ausencia de fugas de protocolo en despliegues llama.cpp b13171 o posteriores.
- Reproducción de pipelines de conversión: reutilizar los comandos de llama-server y llama-cli documentados (contexto 8.192, guarda de 1.024, temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado) para replicar la paridad de evaluación.
- Docencia y divulgación sobre evaluación de modelos: ilustrar con un caso real cómo un ajuste fino puede degradar el rendimiento respecto al modelo base y por qué conviene mantener el Stock como línea base en entornos móviles o edge.
- Integración ligera en Ollama para experimentación local: importar el GGUF con `ollama create` y ejecutar sesiones de prueba sin pretensiones de producción, dado el tamaño de 3,4 GB del repositorio.

## Benchmarks y rendimiento

La model card incluye un marcador completo de seis brazos (eval_v2, BF16 upstream, no GGUF), con 24 intercambios por modo (Adaptive / Fixed). Se reproduce a continuación la información principal; los valores de bytes Q4_0 son estimaciones metodológicas, no los tamaños reales del Q4_K_M.

| Brazo | Bytes BF16 | Complete A/F | Bucles 4-gram A/F | Agencia mecánica A/F | Palabras medianas A/F | Sol válido / elegible | Media Sol | Δ emparejado | Agencia Sol | Continuidad Sol |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 270M Stock | 536.223.056 | 20/24 / 22/24 | 5 / 6 | 1 / 1 | 12,5 / 10,5 | 20/20 | 31,10 | referencia | 1/20 (5,0 %) | 12/20 (60,0 %) |
| 270M Daisy E3 | 536.223.056 | 23/24 / 24/24 | 3 / 3 | 9 / 13 | 36 / 39,0 | 22/23 | 41,18 | +9,58 (19 pares) | 9/22 (40,9 %) | 19/22 (86,4 %) |
| E2B Stock | 10.246.621.918 | 24/24 / 24/24 | 0 / 0 | 3 / 3 | 27,0 / 28,0 | 23/24 | 57,74 | referencia | 2/23 (8,7 %) | 13/23 (56,5 %) |
| Daisy-E2B | 10.208.852.910 | 24/24 / 24/24 | 2 / 2 | 5 / 6 | 26,5 / 26,0 | 24/24 | 53,29 | −3,83 (23 pares) | 2/24 (8,3 %) | 18/24 (75,0 %) |
| E4B Stock | 15.992.595.884 | 24/24 / 24/24 | 0 / 0 | 6 / 13 | 42,0 / 43,0 | 23/24 | 67,22 | referencia | 3/23 (13,0 %) | 11/23 (47,8 %) |
| Daisy-E4B | 15.882.477.500 | 24/24 / 24/24 | 6 / 3 | 10 / 8 | 35,0 / 35,5 | 24/24 | 58,21 | −8,70 (23 pares) | 3/24 (12,5 %) | 19/24 (79,2 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores corresponden a la evaluación interna de roleplay del autor y no son comparables con marcadores académicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa exactamente 3.416.114.432 bytes (unos 3,4 GB); el BF16 de referencia ronda los 10,2 GB según la tabla de bytes del brazo E2B.
- GPU recomendadas: la verificación de humo se realizó en una NVIDIA L4 con contexto de 8.192 y guarda de 1.024 tokens; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM para el Q4_K_M, aunque el autor no caracteriza memoria ni velocidad.
- Opciones de despliegue: llama.cpp b13171 o posterior compatible (llama-server, llama-cli) y Ollama 0.40.22 (verificado) mediante Modelfile. vLLM y TGI no se mencionan.
- Latencia y throughput: no caracterizados en la información disponible. El autor indica explícitamente que no se establecen velocidad ni uso de memoria en dispositivos móviles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media Sol (roleplay) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Daisy Gemma 4 E2B SFT (este) | 4.628.569.635 | 8.192 | 53,29 | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| google/gemma-4-E2B-it (Stock) | 10.246.621.918 bytes BF16 | 8.192 en la evaluación | 57,74 | Apache 2.0 (según este repo) | Modelo base en Hugging Face |
| Daisy Gemma 4 E4B SFT | 15.882.477.500 bytes BF16 | 8.192 en la evaluación | 58,21 | Apache 2.0 (según este repo) | GGUF en Hugging Face (mxwashington) |
| Daisy 270M E3 SFT | 536.223.056 bytes BF16 | 8.192 en la evaluación | 41,18 | Apache 2.0 (según este repo) | GGUF en Hugging Face |

La comparación relevante es frente al propio modelo base: el Stock supera al ajuste en 3,83 puntos de media Sol sobre 23 pares emparejados, con cuatro banderas de continuidad menos y menos bucles. El brazo E4B ajustado también queda por debajo de su Stock (−8,70 puntos). El autor recomienda el Stock como línea base real para teléfono o edge.

## Limitaciones y advertencias

- Artefacto de investigación, no listo para producción: el propio autor lo declara explícitamente y advierte de fallos en estado de rol, seguimiento de instrucciones y agencia del jugador.
- Regresión medida frente al modelo base: media Sol de 53,29 frente a 57,74, −3,83 puntos en 23 pares emparejados, cuatro banderas de continuidad más y más bucles de 4 gramos.
- El par faltante implica que la dirección de paquete conjuntamente completo no está garantizada.
- Riesgo de alucinación y de deriva conversacional en diálogos largos: no se caracteriza el comportamiento a largo plazo ni en dispositivos móviles.
- Solo texto: los GGUF exportados son text-only; no hay visión, audio ni otras modalidades.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it antes de uso comercial.
- La perplejidad reportada es un diagnóstico direccional sobre una porción privada pequeña (cuatro fragmentos de 256 tokens), no una puntuación de rol retenida.
- No se incluyen datasets, trazas ni matrices de importancia; la reproducibilidad del entrenamiento es limitada.
- Las pruebas de humo son sanity checks y no garantizan comportamiento en prompts arbitrarios.
- Memoria, latencia y throughput no están caracterizados; el uso en móvil o edge no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicomanet/daisy-gemma4-e2b-sft-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio gemelo citado: https://huggingface.co/mxwashington/daisy-gemma4-e2b-sft-gguf
- llama.cpp (commit de conversión): https://github.com/ggml-org/llama.cpp/commit/88405c1afe4557e6e90e078650d94d61a3a568aa
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
