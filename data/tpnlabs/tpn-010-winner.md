# tpnlabs/tpn-010-winner

## Resumen

TPN-010 Winner es un modelo de generación de texto derivado de ornith-ai/Ornith-1.5-9B, publicado por tpnlabs como el artefacto ganador de la competición de optimización TPN-010. No se trata de un modelo entrenado desde cero, sino de una versión cuantizada y comprimida del modelo base de 9.197 millones de parámetros, seleccionada por su equilibrio entre rendimiento en la tarea Fluid Knowledge y fidelidad distribucional respecto al modelo de referencia. El resultado es un archivo GGUF de 4,85 GiB que cabe en menos de 5 GiB de VRAM, lo que lo sitúa en el rango de GPUs de consumo.

La relevancia del modelo reside en su metodología de evaluación: la competición impuso un techo de 5 GiB de memoria GPU y puntuó a los participantes combinando una métrica de conocimiento (Fluid Knowledge, 1.400 ítems zero-shot) con un multiplicador de fidelidad basado en el percentil 99 de la divergencia KL respecto al modelo original. El ganador obtuvo un 63,86% en Fluid Knowledge y una similitud media-KL del 86,29% frente a Ornith-1.5-9B, con una puntuación final combinada de 0,2486.

El modelo se distribuye bajo licencia MIT, emplea el tag qwen3_5 (lo que sugiere una arquitectura de la familia Qwen 3.5, aunque no se detalla en la información disponible) y está orientado a conversación y generación de texto. Su principal atractivo es ofrecer un rendimiento medido y reproducible en un espacio de memoria muy reducido, con artefactos de evaluación públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag qwen3_5; detalles no disponibles) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens solicitados en evaluación; contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF (archivo único de 4,85 GiB); esquema de cuantización exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (model.gguf) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base ornith-ai/Ornith-1.5-9B, fijado en la revisión `489cb97981b8654bcfcf30ce1f94ed1b62e07b53`. No se ha realizado un entrenamiento nuevo: el proceso consiste en compresión de pesos y conversión a GGUF, evaluada contra un "runtime control" (un GGUF sin cuantizar convertido desde la misma referencia) para separar las diferencias introducidas por el runtime de las introducidas por la cuantización. La model card menciona el tag `imatrix`, lo que sugiere el uso de matrices de importancia para guiar la cuantización, aunque no se detallan los parámetros exactos del esquema.

La evaluación de fidelidad se realizó comparando distribuciones de salida sobre un corpus no especificado, con 4.096 filas de activaciones muestreadas (semilla 28.445) a través de las 32 capas del transformer. El NRMSE medio de estados ocultos referencia-candidato fue de 0,265027, con un máximo por capa de 0,466253, frente a 0,0144563 del control de runtime. No se dispone de información sobre datos de entrenamiento originales, composición del dataset ni procesos de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional, con plantilla de chat aplicada en las evaluaciones.
- Soporte de modo thinking (etiquetas think) en la plantilla, con política `disable_thinking_if_supported` aplicada durante la evaluación.
- Razonamiento de conocimiento general medido mediante Fluid Knowledge (1.400 ítems zero-shot de opción múltiple).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Despliegue en GPUs de consumo: con 4,99 GiB de VRAM medida en inferencia, el modelo cabe en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060) y superiores, lo que permite ejecutar un modelo de 9B en hardware de gama media.
- Asistentes conversacionales locales: la plantilla de chat y el modo thinking permiten construir chatbots multi-turno que se ejecutan íntegramente en local sin depender de APIs externas.
- Evaluación de técnicas de cuantización: el modelo sirve como referencia reproducible para comparar esquemas de compresión, dado que publica métricas de KL, NRMSE por capa y tamaño de artefacto.
- Prototipado rápido con llama.cpp: al ser un GGUF compatible con llama-cpp-python (versión 0.3.37-cu121 usada en la evaluación), se integra en pipelines de Python para pruebas de concepto.
- Investigación sobre fidelidad distribucional: los datos de similitud mean-KL (86,29%) y el intervalo registrado (85,23%-87,26%) permiten estudiar la degradación introducida por la cuantización frente al modelo original.
- Educación y demostraciones: el tamaño reducido y la licencia MIT facilitan su uso en entornos docentes y demos de inferencia local sin coste de licencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fluid Knowledge (1.400 ítems zero-shot, exact_match) | 63,86% |
| Formato de respuesta final válido / estricto | 96,36% / 92,43% |
| Similitud mean-KL referencia-candidato | 86,29% (intervalo 85,23%-87,26%) |
| KL media referencia-candidato | 0,147405 nats |
| KL P99 referencia-candidato | 0,948267 nats |
| Ratio de perplejidad | 1,05667x |
| NRMSE medio de estados ocultos | 0,265027 (máx. 0,466253) |
| Puntuación combinada de competición (Fluid x multiplicador P99) | 0,2485608137 |
| Multiplicador de fidelidad exp(-P99 KL) | 0,3892451221 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,99 GiB medida (delta de memoria libre tras carga, una GPU, contexto de comparación de 2.048 tokens).
- Buffer de medición Fluid: 3,60 GiB (pesos + KV + buffer de cómputo máximo, contexto de 8.448 tokens).
- GPU utilizada en la evaluación: NVIDIA RTX PRO 4000 Blackwell.
- Cabe en GPUs de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070 y superiores).
- Opciones de despliegue: llama.cpp / llama-cpp-python (versión 0.3.37-cu121 probada), y por extensión Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no están confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fluid Knowledge | Similitud mean-KL | Licencia | VRAM medida |
|---|---|---|---|---|---|---|
| TPN-010 Winner | 9,197 M | 8.192 (evaluación) | 63,86% | 86,29% | MIT | 4,99 GiB |
| Ornith-1.5-9B (referencia) | 9,197 M | no disponible | no disponible | 100% (referencia) | no disponible | 20,73 GiB |
| Runtime control (GGUF sin cuantizar) | 9,197 M | no disponible | no disponible | 99,92% | no disponible | 16,96 GiB |

No se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría (otros modelos de 9B cuantizados). La comparación se limita a las variantes del propio modelo base evaluadas en la competición.

## Limitaciones y advertencias

- El modelo es una cuantización: la similitud mean-KL del 86,29% indica una divergencia distribucional medible respecto al original, con un ratio de perplejidad de 1,05667x.
- El NRMSE medio de estados ocultos (0,265027) es sustancialmente mayor que el del control de runtime (0,0144563), lo que refleja deriva interna acumulada por capas.
- La métrica Fluid Knowledge no equivale a precisión en tareas generales; la propia model card advierte que la similitud mean-KL no es una puntuación de capacidad general.
- El 3,39% de las respuestas (47 de 1.400) alcanzó el límite de generación, y un 7,57% no cumplió el formato estricto de respuesta final.
- La política de thinking deshabilitado no garantiza que todas las respuestas carezcan de razonamiento interno.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia MIT: permite uso comercial, pero se recomienda verificar las obligaciones de atribución y las condiciones del modelo base Ornith-1.5-9B, cuya licencia no se detalla.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tpnlabs/tpn-010-winner
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Revisión del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Resultados públicos de la competición: https://stats.trueperformancenetwork.com/competition?id=tpn-010
