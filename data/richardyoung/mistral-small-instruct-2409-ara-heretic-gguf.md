# richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF

## Resumen

`richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF` es una cuantizacion en formato GGUF de un derivado del modelo Mistral Small Instruct 2409 de Mistral AI, publicado por el usuario richardyoung. El modelo base ha sido sometido a un proceso conocido como "abliteration" (etiquetado como *heretic*) para eliminar los mecanismos de rechazo aprendidos, junto con un ajuste adicional denominado ARA (según la referencia al paper arXiv:2611.17846 en los metadatos). El resultado es un modelo conversacional sin censura orientado a investigación.

La variante publicada está preparada para su uso con llama.cpp y Ollama, e incluye cuantizaciones generadas con el método imatrix. Se trata de un modelo denso de aproximadamente 22.247.282.688 parámetros (unos 22,2 mil millones) con una ventana de contexto heredada de Mistral Small 2409, del orden de 128 000 tokens según la documentación pública del modelo original de Mistral AI, aunque la información proporcionada en esta ficha no lo confirma explícitamente. Los pesos originales se distribuyen en safetensors; esta versión los convierte a GGUF.

El repo tiene un tamaño de 71,0 GB, lo que indica que incluye múltiples ficheros GGUF con diferentes niveles de cuantización. Es útil ahora para desarrolladores e investigadores que necesitan ejecutar localmente una variante sin rechazos de Mistral Small en GPUs de consumo o en entornos de servidor con llama.cpp, Ollama o endpoints compatibles, evitando los filtros de seguridad del modelo original.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredado de Mistral Small Instruct 2409; detalles no disponibles en la información proporcionada) |
| Parámetros totales | 22.247.282.688 (~22,2 B) |
| Parámetros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (Mistral Small 2409 soporta hasta 128 000 tokens según documentación oficial del original) |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix (niveles concretos no detallados) |
| Idiomas soportados | Inglés (tag `en`); no se declaran otros idiomas |
| Licencia | `mrl` (Mistral Research License, etiquetada como `other` y `license:other`) |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamaño del repositorio | 71,0 GB |

## Arquitectura y entrenamiento

El modelo deriva de Mistral Small Instruct 2409, un transformer denso de ~22 B parámetros entrenado por Mistral AI. Sobre ese checkpoint se aplicó un proceso de abliteration (el marcador *heretic*), una técnica que identifica y anula las direcciones de activación responsables del comportamiento de rechazo, dando lugar a un modelo "uncensored". Posteriormente se aplicó el ajuste denominado ARA, que presumiblemente corresponde al método descrito en el paper arXiv:2611.17846; no se dispone de detalles sobre sus datos, número de tokens ni si incluye RLHF o DPO.

No se dispone de información detallada sobre la composición del dataset, el número de tokens de entrenamiento ni innovaciones técnicas específicas del derivado. Las únicas innovaciones declaradas en los metadatos son el pipeline de abliteration (*heretic*), el ajuste ARA y la cuantización con imatrix para reducir el error de cuantización en GGUF respecto a métodos uniformes.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Hereda las capacidades de Mistral Small Instruct 2409: razonamiento, código, matemáticas y comprensión lectora (según la documentación pública del original; la información del repo no detalla estas capacidades).
- Comportamiento sin los rechazos aprendidos del modelo original: responde a peticiones que el modelo base filtraría, útil en investigación sobre seguridad y alineación.
- Compatible con llama.cpp, Ollama y endpoints compatibles con la API de chat.
- Tool calling / function calling: no se declara de forma explícita; heredado del base si el formato Mistral V3 lo mantiene.
- Capacidades de agente y razonamiento multi-paso: no declaradas explícitamente.
- Multilingüe: limitada a inglés según los tags (`en`).
- Capacidades multimodales (visión, audio): no disponibles; solo texto.

## Casos de uso

- Investigación en seguridad y alineación: estudiar el efecto de la abliteration sobre el comportamiento del modelo comparándolo con el Mistral Small Instruct original, midiendo cambios en tasas de rechazo, seguridad y capacidad.
- Evaluación de robustez frente a jailbreaks: disponer de una variante sin filtros permite generar muestras adversarias sin el sesgo introducido por los rechazos del base.
- Inferencia local en GPUs de consumo: los GGUF con imatrix permiten ejecutar el modelo con llama.cpp en GPUs como RTX 4090 usando cuantizaciones Q4_K_M o similares, con contexto reducido.
- Servicio de chat privado en Ollama: desplegar el modelo en entornos on-premise para generación de texto conversacional sin depender de servicios externos.
- Generación de datos de entrenamiento (synthetic data): producir respuestas sin rechazaos para construir datasets sobre dominios sensibles que un modelo alineado filtraría, con revisión posterior humana.
- Análisis comparativo de cuantizaciones: usar los distintos ficheros GGUF del repo (71,0 GB totales) para medir degradación por bits de cuantización con imatrix frente a cuantización estándar.
- Red teaming automatizado: el modelo puede servir como generador de prompts y respuestas en pipelines de pruebas de seguridad de otros sistemas LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo denso de ~22,2 B parámetros, aproximadamente 13-15 GB en Q4_K_M, 16-20 GB en Q5_K_M, 22-25 GB en Q8_0 y ~44 GB en FP16 (estimaciones estándar para GGUF según tamaño de parámetros).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M a Q8_0 con contexto moderado; A100 40 GB o H100 80 GB para cuantizaciones altas o contexto largo; RTX 3090 (24 GB) como opción consumer viable.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) con Q4_K_M o inferior; en GPUs de 12-16 GB, solo con cuantizaciones Q3 o inferiores y contexto reducido (estimación estándar).
- Opciones de despliegue: llama.cpp (nativo GGUF), Ollama (etiqueta `ollama` en los tags) y cualquier endpoint compatible con la API de chat (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia |
|---|---|---|---|---|
| richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF | ~22,2 B denso | no disponible (base: 128k) | GGUF, gated | mrl (Mistral Research License) |
| Mistral-Small-Instruct-2409 (original Mistral AI) | ~22 B denso | 128k | safetensors | Mistral Research / Apache según versión |
| Mistral-Small-Instruct-2409-heretic (otras abliteraciones) | ~22 B denso | 128k | GGUF | mrl / otras |
| Mistral-Nemo-Instruct-2407 | ~12 B denso | 128k | safetensors/GGUF | Apache 2.0 |

No se han publicado datos de benchmarks comparativos en la información disponible; las comparaciones de licencia y disponibilidad se limitan a los metadatos del repo.

## Limitaciones y advertencias

- Modelo abliterado y "uncensored": puede generar contenido inseguro, ofensivo o inapropiado; no debe usarse en producción orientada a usuarios finales sin filtros adicionales.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad; la abliteration puede degradar la coherencia en dominios donde el base dependía de rechazos.
- Licencia `mrl` (Mistral Research License): restringe el uso comercial; revisar los términos exactos antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la redistribución automatizada.
- Solo inglés declarado: no apto para producción multilingüe sin validación.
- Cuantizaciones GGUF: puede haber pérdida de calidad frente a FP16, especialmente con cuantizaciones bajas; los metadatos no detallan qué niveles incluye el repo.
- El tag `arxiv:2611.17846` referencia un paper no consultado en esta ficha; los detalles de ARA no están verificados.
- Contexto: no confirmado en los metadatos proporcionados; asumir el máximo del base (128k) solo con validación empírica.
- Marca como "heretic" y sin filtros: posible responsabilidad legal y ética en su uso; documentar claramente la procedencia en cualquier aplicación derivada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF
- Modelo base en Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-ARA-heretic
- Paper ARA referenciado en metadatos: https://arxiv.org/abs/2611.17846
- Mistral Small Instruct 2409 (original): https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
