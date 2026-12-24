# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic-GGUF

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic-GGUF es una cuantización en formato GGUF, publicada por el usuario richardyoung, del modelo derivado Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic, a su vez una modificación del Mistral Small 3.2 24B Instruct (versión 2506) de Mistral AI. Se trata, por tanto, de un derivado de tercera generación: sobre el modelo instructivo original se ha aplicado un proceso de tipo "abliterated/heretic" (eliminación o atenuación de la capa de rechazo) y una fase adicional denominada MPOA, y finalmente se ha convertido a GGUF con cuantización guiada por matrices de importancia (imatrix) para su uso en llama.cpp y Ollama.

El problema que resuelve es permitir la ejecución local y en hardware modesto de un modelo de 23.572.403.200 parámetros (aproximadamente 23,6 B) con pesos cuantizados, manteniendo la naturaleza conversacional del modelo original, pero sin las restricciones de rechazo típicas de los modelos alineados con RLHF. Está etiquetado como "uncensored", "abliterated" y "research", lo que indica un uso orientado a investigación más que a despliegues comerciales convencionales.

El repositorio es de acceso restringido (gated) en Hugging Face, requiere aceptar condiciones y tiene un tamaño de 75,5 GB, lo que refleja la inclusión de múltiples variantes de cuantización en un mismo repositorio. Su relevancia actual radica en que permite probar variantes sin filtros de seguridad de un modelo de tamaño medio-grande en entornos locales mediante llama.cpp u Ollama, algo de interés para investigadores que estudian comportamiento de modelos, robustez y alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica la variante exacta en la información disponible) |
| Parametros totales | 23.572.403.200 (aproximadamente 23,6 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; no se detallan los niveles concretos (Q4, Q5, Q8, etc.) en la información disponible |
| Idiomas soportados | Ingles (en) segun los metadatos; el modelo base Mistral Small 3.2 es multilingüe, pero la ficha solo declara en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existen los pesos originales del modelo base en el repositorio richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic, cuyo formato no se detalla) |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Mistral Small 3.2 24B Instruct 2506 de Mistral AI. Sobre ese modelo instructivo se aplicó primero un proceso de "abliteration" o "heretic", técnica que modifica los pesos para suprimir la dirección de rechazo aprendida durante el ajuste de alineación, y después una fase adicional denominada MPOA (el significado exacto de las siglas no se documenta en la información disponible; el repositorio referencia el paper arXiv:2611.17846). No se especifican en los metadatos el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de optimización en las fases de modificación.

La contribución práctica de este repositorio es la conversión a GGUF con cuantización basada en imatrix, que mide la importancia de cada tensor para reducir la pérdida de calidad al cuantizar. El resultado son pesos ejecutables en llama.cpp y Ollama, con el modelo etiquetado como `endpoints_compatible` y de pipeline `text-generation` de tipo conversacional. No se detallan innovaciones técnicas adicionales más allá del propio proceso de abliteración y la cuantización imatrix.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo instructivo base.
- Razonamiento y respuesta a instrucciones generales propias de un modelo de 24 B.
- Generación de código y matemáticas (capacidad esperable del modelo base Mistral Small 3.2, aunque no se aportan benchmarks en esta ficha).
- Comportamiento sin rechazo (abliterated/uncensored): responde a peticiones que los modelos alineados suelen declinar.
- Soporte de cuantización GGUF para ejecución local en llama.cpp, Ollama y servidores compatibles con la API de OpenAI (`endpoints_compatible`).
- Capacidad multilingüe no garantizada: los metadatos solo declaran inglés (`en`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre alineación y robustez: el modelo permite estudiar cómo cambia el comportamiento de un transformer de 23,6 B cuando se elimina la dirección de rechazo, comparando respuestas frente al Mistral Small 3.2 original. Es adecuado por su carácter "research" y su disponibilidad en GGUF para experimentos reproducibles en local.
- Evaluación de seguridad en entornos controlados: equipos de red team pueden emplear la variante sin filtros para generar casos adversarios y medir la eficacia de sus propios clasificadores de contenido, con la ventaja de ejecutarse en una sola máquina.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede servirse con llama.cpp u Ollama en equipos con GPU de consumo o CPU, sin depender de APIs externas, lo que encaja en entornos con requisitos de privacidad de datos.
- Prototipado de asistentes conversacionales sin restricciones de tema: para aplicaciones internas donde el equipo asume la responsabilidad del filtrado de salida (por ejemplo, generación de guiones o ficción con temáticas sensibles), el modelo evita bloqueos intermedios.
- Generación de datos sintéticos para entrenamiento: investigadores pueden generar corpus variados y sin rechazo para estudiar sesgos, toxicidad o distribuciones lingüísticas, usando la cuantización para alojar el modelo en una única GPU.
- Comparación de cuantizaciones: el repositorio, con 75,5 GB de variantes, sirve para medir el impacto de la cuantización imatrix frente a los pesos originales en tareas de razonamiento y código, como referencia metodológica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se proporcionan cifras específicas por nivel de cuantización. Como referencia orientativa basada en el tamaño de 23,57 B parámetros, la inferencia en bf16 requiere del orden de 47 GB de VRAM, con cuantización de 8 bits alrededor de 24-26 GB y con cuantización de 4 bits alrededor de 13-15 GB; estas cifras son estimaciones generales, no datos publicados en la ficha.
- GPU recomendadas: no disponibles en la información del repositorio. Por el tamaño del modelo, cabría en A100 80GB o H100 con comodidad, y en RTX 4090 (24 GB) solo con cuantizaciones de 8 bits o inferiores.
- Cabe en GPU de consumo: previsiblemente sí con cuantizaciones agresivas (4-5 bits), aunque el repositorio no confirma qué niveles incluye ni sus tamaños exactos.
- Opciones de despliegue: llama.cpp y Ollama, según los tags `gguf`, `llama.cpp` y `ollama`; compatible con endpoints mediante el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic-GGUF (este) | 23,6 B | No disponible | Apache-2.0 | Gated en Hugging Face |
| Mistral Small 3.2 24B Instruct 2506 (original de Mistral AI) | 24 B | No disponible en esta ficha | Apache-2.0 | Publico en Hugging Face |
| Otras variantes abliterated de la familia Mistral Small | No disponible | No disponible | Habitualmente Apache-2.0 | No disponible |

La principal diferencia respecto al original de Mistral es la eliminación del rechazo (abliteration) y la cuantización GGUF con imatrix; el resto de especificaciones (contexto, rendimiento en benchmarks, cuantizaciones) no se detalla en la información disponible, por lo que no puede hacerse una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos: al derivar de un modelo entrenado principalmente en inglés y haber sido modificado con abliteration, pueden amplificarse sesgos o comportamientos que el modelo original mitigaba.
- Riesgo de alucinación: no hay evidencia publicada en la ficha sobre la tasa de alucinación tras la modificación de pesos; la cuantización añade pérdida adicional de precisión.
- Limitaciones de idioma: los metadatos solo declaran inglés; el rendimiento en castellano u otros idiomas no está verificado para esta variante.
- Restricciones de licencia: la licencia declarada es Apache-2.0, pero el acceso está restringido (gated) y la etiqueta "research" sugiere que el autor la destina a fines de investigación; conviene revisar los términos del repositorio antes de uso comercial.
- Advertencia de producción: al tratarse de una variante "uncensored/abliterated", no aplica filtros de rechazo; no es adecuada para aplicaciones de cara al público sin una capa de moderación externa.
- Fecha de creación (2026-11-11) y número de descargas (1) indican un modelo reciente y poco validado por la comunidad.
- El repositorio referencia el paper arXiv:2611.17846, cuyos detalles no se incluyen en la información disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic-GGUF
- Modelo base (no cuantizado): richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic (en Hugging Face)
- Paper de referencia: arXiv:2611.17846
- Modelo original de Mistral AI: Mistral Small 3.2 24B Instruct 2506 (en Hugging Face)
