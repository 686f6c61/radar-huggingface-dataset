# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

Este repositorio contiene un ajuste fino supervisado (SFT) del modelo Qwen 3.5 de 2B parámetros, identificado internamente por el autor como `qwen35-2b`, sobre el conjunto de datos GSM8K en inglés. Lo publica el usuario `sanggusti` en Hugging Face y se distribuye con la librería transformers en formato safetensors. El nombre del checkpoint (`gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3`) sugiere un experimento de entrenamiento orientado a razonamiento matemático de nivel escolar, probablemente dentro de una batería de pruebas de ajuste fino.

El interés de esta ficha es limitado desde el punto de vista de producción: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, con una model card autogenerada que no documenta datos de entrenamiento, hiperparámetros ni evaluación. Los datos verificables son escasos: 1.881.825.088 parámetros reales medidos sobre los pesos safetensors y un tamaño de repositorio de 3,9 GB, coherente con pesos en bf16/fp16 de un modelo de aproximadamente 1,9B de parámetros.

La arquitectura declarada en los tags es `qwen3_5_text`, lo que apunta a la familia Qwen 3.5 en su variante solo texto. No obstante, el autor no proporciona información sobre la longitud de contexto, los idiomas soportados, la licencia del ajuste ni los resultados del entrenamiento, por lo que cualquier uso en producción debería tratarse con cautela y validarse empíricamente antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia `qwen3_5_text` (según tag del repositorio) |
| Parametros totales | 1.881.825.088 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el ajuste se realiza sobre GSM8K en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint Qwen 3.5 de aproximadamente 1,9B de parámetros, presumiblemente un transformer decoder-only con atención causal estándar, aunque el autor no detalla la arquitectura interna (número de capas, dimensión oculta, cabezas de atención ni uso de atención lineal o híbrida). El tag `qwen3_5_text` indica que se emplea la variante solo texto de la familia Qwen 3.5.

El entrenamiento consiste en un ajuste fino supervisado (SFT) mediante la librería TRL, según los tags `trl` y `sft`. El nombre del checkpoint sugiere que el dataset de entrenamiento es GSM8K en inglés, probablemente con una configuración de "language medium" y una ronda de entrenamiento (`r3`). No se especifican el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO, la precisión mixta utilizada ni los hiperparámetros (learning rate, batch size, epochs). Tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen 3.5 y del ajuste SFT.
- Razonamiento matemático de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K (no verificado con benchmarks).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponibles (el ajuste se realiza sobre GSM8K en inglés y no se listan idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Evaluación de técnicas de SFT sobre modelos pequeños: el checkpoint sirve como referencia para comparar configuraciones de ajuste fino (por ejemplo, distintas rondas `r1`, `r2`, `r3`) sobre el mismo modelo base y dataset, midiendo la evolución de la precisión en GSM8K.
- Investigación en razonamiento matemático de nivel escolar: útil para estudiar cómo un modelo de ~1,9B parametros se comporta en problemas aritméticos de varios pasos tras un ajuste específico, sin necesidad de infraestructura grande.
- Prototipado de tutores matemáticos en inglés: el modelo puede generar explicaciones paso a paso para problemas de primaria/secundaria, aunque requiere validación humana por el riesgo de alucinación.
- Generación de datasets sintéticos de razonamiento: puede emplearse para producir cadenas de razonamiento (chain-of-thought) que luego se filtren y se usen en entrenamientos posteriores.
- Pruebas de regresión en pipelines de evaluación: al ser un checkpoint concreto y reproducible, sirve como baseline en suites de evaluación de matemáticas y generación de texto.
- Despliegue en entornos con recursos limitados: con ~1,9B de parámetros, cabe en GPUs de consumo (por ejemplo, RTX 3060/4060 en cuantización de 8 bits) para demos locales, siempre que se acepte la falta de documentación sobre licencia y sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, y el nombre del checkpoint sugiere un ajuste sobre GSM8K pero no aporta cifras de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 6-8 GB para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB para pesos, más overhead (4-5 GB en total).
- VRAM estimada en cuantización de 4 bits: aproximadamente 1 GB para pesos, más overhead (2-3 GB en total).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100. Cabe en GPUs de consumo con 8 GB o más en bf16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3 | 1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen 3.5 base (2B, variante texto) | ~1,9B | no disponible en esta ficha | según familia Qwen (no verificada aquí) | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1,54B | 32K (según documentación pública de Qwen 2.5) | Apache 2.0 (según documentación pública) | Hugging Face |
| SmolLM2 1.7B Instruct | 1,7B | 8K (según documentación pública) | Apache 2.0 (según documentación pública) | Hugging Face |

La comparativa es orientativa: los datos de los modelos alternativos provienen de documentación pública y no de la información proporcionada para este checkpoint, por lo que deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Model card autogenerada: no documenta datos de entrenamiento, hiperparámetros, evaluación ni procedencia del modelo base.
- Licencia no disponible: no se puede garantizar el uso comercial; hay que contactar con el autor o verificar la licencia del modelo base Qwen 3.5.
- Idiomas no documentados: el ajuste se realiza sobre GSM8K en inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación: al ser un ajuste SFT sobre un modelo pequeño, puede generar razonamientos matemáticos plausibles pero incorrectos.
- Sesgos desconocidos: no se documenta ningún análisis de sesgos ni de seguridad.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar usos con documentos largos.
- Cero descargas y cero likes: sin validación comunitaria; tratarlo como artefacto experimental.
- Fecha de creación futura (2026-12-07): metadato anómalo que sugiere que el repositorio puede ser de prueba o generado automáticamente.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3
- Paper de TRL (referencia del tag): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentación de transformers: https://huggingface.co/docs/transformers
