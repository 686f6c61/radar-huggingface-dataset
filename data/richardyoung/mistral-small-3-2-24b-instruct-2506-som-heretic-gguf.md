# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic-GGUF

## Resumen

El modelo `richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic-GGUF` es una cuantización en formato GGUF, generada con imatrix y orientada a llama.cpp y Ollama, de un ajuste derivado de Mistral Small 3.2 24B Instruct 2506. El autor, richardyoung, ha aplicado técnicas de "abliteration" y "heretic" sobre una variante denominada SOM (probablemente técnica de modificación de pesos para eliminar rechazos), produciendo un modelo conversacional "uncensored" con fines de investigación. Cuenta con aproximadamente 23.570 millones de parámetros según los metadatos del Hub.

Su relevancia radica en que permite ejecutar un modelo de 24B en hardware de consumo mediante cuantizaciones GGUF optimizadas con imatrix, y en que forma parte de una línea de investigación sobre cómo la modificación de direcciones en el espacio de activaciones afecta al comportamiento de seguridad y al rendimiento del modelo. No obstante, se trata de un modelo derivado de terceros, con acceso restringido (gated), cero descargas registradas y soporte declarado únicamente en inglés.

Al estar basado en Mistral Small 3.2 24B Instruct 2506, hereda la arquitectura transformer densa de la familia Mistral Small 3.2, con una ventana de contexto nominal de 128k tokens (según la documentación pública de Mistral, no confirmada en esta ficha), aunque la información proporcionada no detalla todas las especificaciones originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 3.2 24B Instruct 2506); "no disponible" el detalle exacto del ajuste SOM/heretic |
| Parametros totales | 23.572.403.200 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Mistral Small 3.2 declara 128k tokens) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; niveles concretos no disponibles |
| Idiomas soportados | Inglés (según tags: `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de `Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic`, un ajuste derivado de Mistral Small 3.2 24B Instruct 2506. La variante "heretic" y la etiqueta "abliterated/uncensored" indican que se han aplicado técnicas de edición de pesos (abliteración) destinadas a eliminar las direcciones de rechazo en las activaciones o pesos, evitando la generación de respuestas negativas o restrictivas. El sufijo "SOM" (según los nombres de pesos) sugiere una técnica propia de selección o modificación de direcciones, aunque no se documenta el método exacto.

No se proporcionan datos sobre el dataset de entrenamiento, número de tokens, uso de RLHF o DPO, ni innovaciones técnicas específicas más allá de la cuantización con imatrix. La referencia arXiv 2611.17846 incluida en los tags sugiere un enfoque de investigación relacionado, pero su contenido no está disponible para esta ficha. La cuantización con imatrix (importance matrix) busca preservar las capas más sensibles durante la reducción de precisión, lo cual es especialmente relevante en modelos abliterados.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation).
- Modelo "uncensored/abliterated": reduce rechazos, aunque no documenta capacidades adicionales de razonamiento.
- Compatible con endpoints conversacionales (`endpoints_compatible`).
- Ejecución mediante llama.cpp y Ollama en formato GGUF.
- No se confirma soporte de tool calling, agentes, visión ni capacidades multilingües más allá del inglés.
- No se confirma modo de razonamiento extendido (etiquetas think) ni capacidades de audio.

## Casos de uso

- **Investigación en seguridad y alineamiento**: el modelo permite evaluar cómo la abliteración afecta al comportamiento y a los benchmarks de seguridad; útil en laboratorios que estudian mecanismos de rechazo en LLMs.
- **Inferencia local en hardware de consumo**: al ser GGUF con cuantización imatrix, permite ejecutar un 24B en GPUs con 12–24 GB de VRAM usando llama.cpp u Ollama, reduciendo la dependencia de la nube.
- **Prototipos conversacionales sin censura en entornos cerrados**: para pruebas controladas de chatbots o asistentes internos donde se necesita baja tasa de rechazos, con revisión humana obligatoria.
- **Generación de texto creativo**: redacción de guiones, ficción o contenido donde los rechazos del modelo base pueden ser un obstáculo; siempre en entornos con política editorial y revisión.
- **Evaluación comparativa de cuantizaciones**: al combinar imatrix, SOM y heretic, es útil para medir degradación de calidad entre cuantizaciones GGUF y comparar con el modelo base no abliterado.
- **Banco de pruebas de endpoints**: su compatibilidad con endpoints conversacionales permite integrarlo en infraestructura de pruebas para validar pipelines de inferencia (vLLM no soporta GGUF para este modelo; llama.cpp y Ollama sí).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimación orientativa, no confirmada por el autor): Q4_K_M ≈ 14–16 GB; Q8_0 ≈ 25–28 GB; FP16 ≈ 47–50 GB.
- GPU recomendadas: una RTX 4090 (24 GB) puede ejecutar cuantizaciones Q4/Q5; para Q8 se recomienda A100 40 GB o H100 80 GB.
- Cabe en GPU de consumo (RTX 3090, 4090, 4080) si se usan cuantizaciones de 4–6 bits, con posible offload de capas a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF. No para vLLM en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506 (oficial) | ~24B | 128k (según documentación pública) | No disponible aquí | Apache 2.0 | Pública |
| Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic (base del GGUF) | 23,57B | No disponible | No disponible | Apache 2.0 | Restringida (gated) |
| Este modelo (GGUF cuantizado) | 23,57B (cuantizado) | No disponible | No disponible | Apache 2.0 | Restringida (gated) |

No hay datos de benchmarks comparativos en la información proporcionada; sólo se contrasta tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": puede generar contenido sensible o inapropiado; requiere moderación externa en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Soporte declarado sólo en inglés; el rendimiento en castellano no está garantizado.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Cuantizaciones GGUF pueden degradar calidad frente al modelo base en tareas complejas; la cuantización imatrix mitiga, pero no elimina este efecto.
- No apto para uso directo en entornos donde se exija cumplimiento normativo sin revisión humana.
- Licencia Apache 2.0 heredada del base, pero el autor no ofrece garantías sobre comportamiento ni seguridad del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic-GGUF
- Modelo base en el Hub: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2611.17846
