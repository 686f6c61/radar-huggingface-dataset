# oneiron-dev/platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1

## Resumen
platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1 es una publicación de investigación de oneiron-dev que aplica edición de pesos sin entrenamiento para transferir hechos multipalabra desde el Transformer Qwen2.5 7B hacia el modelo de espacio de estados Mamba-2 2.7B (AntonV/mamba2-2.7b-hf). El resultado no es un modelo conversacional, sino un conjunto de ediciones de pesos y utilidades para aplicarlas, verificarlas y revertirlas.

La relevancia técnica es que demuestra que información factual puede escribirse directamente en los pesos de un modelo SSM sin attention a partir de las respuestas de un modelo Transformer donante. Las ediciones se reconstruyen desde factores QR mediante un loader, y el donante no es necesario en inferencia.

El repositorio tiene 0.1 GB y contiene las ediciones, el loader, un ejemplo funcional (cookbook) y pruebas de control. En una ronda sellada (r4), la exactitud de cadena en paráfrasis largas pasó de 0.104167 a 0.895833.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 (modelo de espacio de estados, sin attention) sobre AntonV/mamba2-2.7b-hf; donante Qwen2.5-7B (Transformer) |
| Parametros totales | 2.7B (receptor Mamba-2); donante 7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las pruebas documentadas son de entidades en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | factores QR y utilidades propias reconstruidas por loader.py; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento
El receptor es Mamba-2 2.7B, un modelo de espacio de estados sin mecanismo de attention; el donante es Qwen2.5-7B, un Transformer. El procedimiento no utiliza entrenamiento ni fine-tuning: extrae las respuestas de Qwen para hechos multipalabra y las inyecta como actualizaciones de pesos en Mamba-2 (edición de pesos tipo suma de matrices de bajo rango, almacenadas como factores QR). El loader reconstruye cada actualización al cargar el modelo.

El flujo de ejemplo consulta al donante con una respuesta deliberadamente incorrecta, descarga el donante completamente, escribe la cadena en el receptor, comprueba controles no relacionados y revierte la edición de forma ciega. La reversión no requiere copia de seguridad de los pesos originales y devuelve los pesos casi por completo, pero no certifica el borrado de los hechos.

## Capacidades
- Transferencia de hechos multipalabra entre arquitecturas (Transformer a SSM) sin entrenamiento.
- Edición de pesos dirigida con aplicación y reversión sin backup del modelo original.
- Verificación mediante controles y evaluación de especificidad.
- Suministro de resultados en JSON (results_summary.json) y metadatos en oneiron-release.json.
- Capacidades conversacionales, tool calling, agentes, visión, audio, matemáticas o razonamiento experto: no disponibilidad declarada; es una publicación de investigación, no un modelo para chatear.

## Casos de uso
- Investigación en interpretabilidad mecanística: usar las ediciones como caso controlado para estudiar cómo se almacena un hecho en pesos SSM y cómo cambia tras la escritura.
- Edición de modelos en producción (prototipos): corregir respuestas de Mamba-2 sobre entidades concretas sin reentrenar, aplicando el loader y verificado con los controles de no influencia.
- Auditoría de borrado y desaprendizaje: emplear la reversión ciega para evaluar cuánto del cambio persiste y documentar que no equivale a eliminar información.
- Estudio de transferencia SSM frente a Transformer: comparar la persistencia de hechos entre Mamba-2 y modelos Transformer alternativos en condiciones controladas.
- Reproducción científica y docencia: ejecutar el ejemplo del cookbook para ilustrar la inyección de estados en pesos y el papel del donante solo en edición.
- Diseño de pipelines de especificidad: usar la métrica de especificidad vista/no vista (0.90625/0.510417) para ajustar umbrales de despliegue de ediciones en entornos controlados.

## Benchmarks y rendimiento
Ronda r4 seleccionada, una ronda sin repeticiones; tasas en fracción, no en porcentaje.

| Métrica | Valor |
|---|---|
| Exactitud de cadena (paráfrasis largas) | 0.895833 (baseline 0.104167) |
| Exactitud de cadena (token) | 0.885417 |
| Exactitud de cadena (canónica) | 0.791667 |
| Baseline comparativo r3 / r1 | 0.802083 / 0.75 |
| Deranged null | 0.09375 |
| Preservación | 0.95625 |
| Bleeding | 0.0 |
| Especificidad vista | 0.90625 |
| Especificidad no vista | 0.510417 |
| Índice de borrado | 0.989519 |
| Diferencia de recarga | 0.0 |

No se publican benchmarks clásicos (MMLU, HumanEval, GSM8K).

## Requisitos de hardware
- VRAM estimada: no disponible en la información; el receptor Mamba-2 2.7B cabe en GPU de consumo con cuantización, pero no se detallan formatos.
- GPU: no disponible; no se especifican GPU recomendadas.
- Consumer GPU: no se indica compatibilidad concreta.
- Despliegue: mediante loader.py y dependencias de COOKBOOK.md; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Arquitectura | Params | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1 | Edición sobre Mamba-2 2.7B | 2.7B | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B (donante) | Transformer | 7B | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| AntonV/mamba2-2.7b-hf (receptor) | Mamba-2 | 2.7B | no disponible | no disponible | Hugging Face |
| platos-imprint-multitoken-qwen3-mistral-v1 | Edición Transformer a Transformer | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- No es un modelo conversacional; no está destinado a chat ni a uso productivo general.
- Las pruebas documentadas son de entidades en inglés; no hay datos de idiomas adicionales.
- Copia las respuestas de Qwen sin validar contra la verdad: un error del donante se escribe tal cual (el ejemplo lo demuestra con una ciudad incorrecta).
- Coste de especificidad: ante preguntas de otro tipo sobre los mismos sujetos, Mamba-2 conserva su respuesta original solo aproximadamente la mitad de las veces (0.510417 en datos no vistos).
- La reversión aproxima los pesos originales (índice de borrado 0.989519) pero no demuestra eliminación de los hechos; el índice mide recuperación de pesos, no olvido.
- Requiere aplicar el loader y dependencias del cookbook; no se detalla cuantización ni soporte de runners estándar.
- Resultados de una sola ronda sin repeticiones; sin intervalos de confianza publicados.
- Uso comercial permitido por Apache-2.0, pero no hay validación de seguridad ni de sesgos.

## Enlaces
- Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1
- Modelo base donante: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo base receptor: https://huggingface.co/AntonV/mamba2-2.7b-hf
- Liberación relacionada (Qwen3 a Mistral): https://huggingface.co/oneiron-dev/platos-imprint-multitoken-qwen3-mistral-v1
- Metadatos JSON: https://huggingface.co/oneiron-dev/platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1/resolve/main/oneiron-release.json
