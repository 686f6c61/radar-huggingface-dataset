# Xylolabs/InternVL3.5-8B-GGUF

## Resumen

InternVL3.5-8B-GGUF es la colección de cuantizaciones en formato GGUF del modelo OpenGVLab/InternVL3_5-8B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo multimodal de 8.190.735.360 parámetros desarrollado por OpenGVLab, y esta versión lo adapta al ecosistema GGUF mediante cuantizaciones calibradas con imatrix que cubren desde Q2_K hasta Q8_0.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B con capacidades de visión en hardware de consumo, incluyendo GPU de 24 GB o superior y Macs con Apple Silicon, con soporte de hasta 32K tokens de contexto usando la variante Q8_0. El repositorio incluye además ficheros sidecar mmproj (BF16 de 0,679 GB y Q8_0 de 0,365 GB) necesarios para el procesamiento de imágenes en llama.cpp.

La licencia Apache 2.0 facilita el uso comercial, y el modelo se distribuye con etiquetas de compatibilidad con endpoints y con el pipeline de text-generation en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base InternVL3_5-8B de OpenGVLab) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K tokens (según la model card, con Q8_0) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con sidecars mmproj BF16 y Q8_0 para visión) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base OpenGVLab/InternVL3_5-8B ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de cuantización: Xylolabs ha generado cuantizaciones GGUF calibradas con imatrix a partir del commit `9bb6a56a` del modelo base, cubriendo un rango de Q2_K a Q8_0.

La model card reporta métricas de fidelidad frente a la referencia BF16 en GGUF, medidas como divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out). Los valores muestran una degradación progresiva y controlada conforme baja el bit-width: Q8_0 alcanza 98,19% de acuerdo top-1 en WikiText-2 (KL 0,001352), Q4_K_M llega a 92,77% (KL 0,030895) y Q2_K cae a 76,19% (KL 0,370268). Estos datos permiten elegir el compromiso entre tamaño en disco y fidelidad.

## Capacidades

- Generación de texto conversacional en formato GGUF para llama.cpp.
- Procesamiento multimodal: el repositorio incluye sidecars mmproj (BF16 y Q8_0) que habilitan la entrada de imágenes en llama.cpp.
- Razonamiento y generación de código y matemáticas: capacidades heredadas del modelo base InternVL3_5-8B, aunque no se detallan en la información disponible.
- Soporte de contexto largo: hasta 32K tokens según la model card.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documenta soporte explícito de tool calling, agentes o modos de razonamiento extendido en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo: el modelo puede ejecutarse con llama.cpp en GPU de 24 GB o Macs Apple Silicon, gestionando conversaciones multi-turno con hasta 32K tokens de contexto usando Q8_0.
- Análisis de documentos con imágenes: gracias a los sidecars mmproj, se pueden procesar capturas, diagramas o páginas escaneadas junto con texto en un flujo local sin depender de APIs externas.
- Prototipado de aplicaciones multimodales en llama.cpp: los desarrolladores pueden integrar el modelo mediante `llama-cli -hf Xylolabs/InternVL3.5-8B-GGUF:Q4_K_M` para validar pipelines de visión y texto antes de pasar a producción.
- Despliegue en entornos con restricciones de conectividad: al ser un GGUF autocontenido con licencia Apache 2.0, es adecuado para instalaciones on-premise donde no se permite enviar datos a servicios en la nube.
- Evaluación comparativa de cuantizaciones: las métricas de KL y top-1 publicadas permiten seleccionar la variante (Q2_K a Q8_0) según el presupuesto de memoria y el requisito de fidelidad en una aplicación concreta.
- Generación de código asistida en IDE local: con Q4_K_M (5,03 GB) o Q5_K_M (5,85 GB) se obtiene un equilibrio razonable entre calidad y huella de memoria para autocompletado y explicación de código en local.
- Investigación en cuantización: el repositorio sirve como referencia reproducible para estudiar el impacto de imatrix y distintos esquemas de cuantización en un modelo de 8B.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,28 GB | 0,370268 | 76,19% | 0,563895 | 72,51% |
| Q3_K_M | 4,12 GB | 0,244798 | 83,60% | 0,273383 | 82,15% |
| IQ4_XS | 4,56 GB | 0,105761 | 90,08% | 0,059973 | 90,21% |
| Q4_K_S | 4,80 GB | 0,043666 | 91,81% | 0,052669 | 90,51% |
| Q4_K_M | 5,03 GB | 0,030895 | 92,77% | 0,066071 | 91,47% |
| Q5_K_M | 5,85 GB | 0,020468 | 94,66% | 0,013339 | 94,79% |
| Q6_K | 6,73 GB | 0,012574 | 96,12% | 0,013232 | 95,63% |
| Q8_0 | 8,71 GB | 0,001352 | 98,19% | 0,002113 | 97,68% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 3,28 GB (Q2_K) y 8,71 GB (Q8_0) solo para los pesos; hay que sumar el sidecar mmproj (0,365 GB en Q8_0 o 0,679 GB en BF16) si se usa visión, más la caché KV para el contexto.
- GPU recomendadas: la model card indica que cabe en GPU de 24 GB o más (por ejemplo RTX 4090, A100, H100) y en Macs Apple Silicon, con hasta 32K de contexto usando Q8_0.
- GPU de consumo: las variantes Q4_K_M (5,03 GB) y Q5_K_M (5,85 GB) son aptas para GPU de 8-12 GB si se limita el contexto; Q8_0 requiere alrededor de 9 GB solo en pesos.
- Opciones de despliegue: llama.cpp (comando documentado `llama-cli -hf Xylolabs/InternVL3.5-8B-GGUF:Q4_K_M`); el formato GGUF es compatible con otros runners basados en llama.cpp, aunque no se enumeran explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base ni de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo estructural, esta ficha se posiciona como una cuantización GGUF de un modelo multimodal de 8B con licencia Apache 2.0, orientada a ejecución local en llama.cpp; la comparación con otros modelos de la misma categoría requeriría datos de rendimiento que no se han publicado aquí.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredarse del modelo base, conviene evaluar sesgos antes de uso en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto.
- Limitaciones de contexto o idioma: el contexto máximo documentado es de 32K tokens con Q8_0; no se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribución y avisos de la licencia.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_M) muestran una degradación notable de fidelidad (top-1 de 76,19% y 83,60% en WikiText-2); para tareas sensibles se recomienda Q4_K_M o superior. El uso de visión requiere cargar el sidecar mmproj correspondiente, lo que incrementa el consumo de memoria. No se documentan garantías de rendimiento ni latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
