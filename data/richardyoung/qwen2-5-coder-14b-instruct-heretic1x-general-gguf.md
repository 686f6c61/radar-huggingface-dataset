# richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general-GGUF

## Resumen

`richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general-GGUF` es una cuantización en formato GGUF del modelo `Qwen2.5-Coder-14B-Instruct-heretic1x-general`, un derivado "abliterated" (sin censura) del Qwen2.5-Coder-14B-Instruct de Alibaba. El autor, `richardyoung`, publica esta variante orientada a investigación, con etiquetas explícitas de `heretic`, `abliterated`, `uncensored` e `imatrix`, lo que indica que se ha aplicado una técnica de abliteración para eliminar los mecanismos de rechazo del modelo original y una cuantización con matrices de importancia para preservar calidad.

El modelo conserva la arquitectura transformer densa de Qwen2.5-Coder-14B, con 14.770.033.664 parámetros totales, y está pensado para ejecutarse localmente mediante llama.cpp u Ollama. Su relevancia radica en ofrecer una versión sin restricciones de rechazo de un modelo de código ampliamente utilizado, lo que interesa a investigadores que estudian comportamiento de modelos, alineación y seguridad, así como a desarrolladores que necesitan un asistente de código local sin filtros de contenido.

El repositorio tiene un tamaño de 47,3 GB (múltiples cuantizaciones GGUF) y acceso restringido (gated), requiriendo aceptar condiciones en Hugging Face. La licencia es Apache 2.0. El modelo está etiquetado únicamente para inglés (`en`), aunque el modelo base Qwen2.5-Coder soporta múltiples idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el base Qwen2.5-Coder-14B-Instruct soporta 32.768 tokens nativos, ampliable a 131.072 con YaRN, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF con imatrix (múltiples niveles de cuantización; niveles concretos no disponibles) |
| Idiomas soportados | Inglés (etiqueta `en`); el base soporta multilingüe pero no se confirma aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de `richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general`, que a su vez es un derivado del Qwen2.5-Coder-14B-Instruct. La arquitectura subyacente es un transformer denso de 14.770.033.664 parámetros, la misma familia que Qwen2.5-Coder-14B-Instruct, entrenado originalmente por Alibaba con datos de código y texto, seguido de instrucción y alineación.

La innovación principal de esta variante es la técnica de "abliteración" (etiquetada como `heretic` y `abliterated`), que consiste en identificar y modificar direcciones en el espacio de activaciones asociadas al rechazo de peticiones, de modo que el modelo deje de negarse a responder a ciertos temas. El autor indica que se ha aplicado una cuantización con `imatrix` (matrices de importancia) para minimizar la pérdida de calidad durante la compresión a GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en esta variante concreta.

## Capacidades

- Generación de texto y código en inglés, heredadas del base Qwen2.5-Coder-14B-Instruct.
- Razonamiento y matemáticas (capacidades del base Qwen2.5-Coder).
- Relleno de código (fill-in-the-middle) y generación de código multi-lenguaje, según las capacidades del base.
- Conversación multi-turno (etiqueta `conversational`).
- Modo de razonamiento "thinking" no confirmado en esta variante; el base Qwen2.5-Coder-Instruct no lo incluye de forma explícita.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada (el base Qwen2.5-Coder sí lo soporta, pero no se verifica aquí).
- Capacidades de agente y razonamiento multi-paso: no confirmadas en esta variante.
- Capacidades multilingües: la etiqueta indica solo inglés, aunque el base es multilingüe.
- Comportamiento sin censura (abliterated): el modelo no aplica los mecanismos de rechazo del base, lo que es su rasgo diferencial.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un modelo de código cuando se eliminan los mecanismos de rechazo, comparando respuestas con el base Qwen2.5-Coder-14B-Instruct en experimentos controlados.
- Evaluación de técnicas de abliteración: sirve como caso de estudio para medir el impacto de la abliteración en la calidad del código generado, usando benchmarks como HumanEval o MBPP antes y después de la modificación.
- Asistente de código local sin filtros: desarrolladores que trabajan en entornos aislados y necesitan un modelo que no rechace peticiones legítimas de análisis de código sensible (por ejemplo, auditoría de seguridad de código propio) pueden ejecutarlo con llama.cpp u Ollama.
- Generación de código en pipelines de CI/CD: al ser GGUF, puede integrarse en flujos locales con llama.cpp para autocompletado o generación de tests, siempre que el hardware lo permita.
- Experimentos de red teaming: el modelo facilita la generación de escenarios de prueba para evaluar defensas de otros sistemas, al no aplicar rechazos.
- Docencia y formación en seguridad de IA: permite ilustrar en un entorno controlado las diferencias entre un modelo alineado y uno abliterated, con fines educativos.
- Prototipado de chatbots conversacionales en inglés: la etiqueta `conversational` y el formato GGUF permiten desplegar un asistente local con Ollama para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 14.770.033.664 parámetros, en cuantización Q4_K_M se estiman aproximadamente 9-10 GB de VRAM; en Q5_K_M, unos 11-12 GB; en Q8_0, unos 16 GB; en FP16, unos 30 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados en la ficha.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 a Q8; A100 40 GB o H100 para FP16 y contextos largos; RTX 3090 (24 GB) también es adecuada para cuantizaciones intermedias.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, con cuantizaciones Q4/Q5) y GPUs con 12 GB o más usando cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `ollama`), y cualquier runtime compatible con GGUF; también es compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general-GGUF | 14,77 B | No disponible | Apache 2.0 | Gated en HF | Variante abliterated en GGUF |
| Qwen2.5-Coder-14B-Instruct (base oficial) | 14,77 B | 32.768 (ampliable a 131.072 con YaRN) | Apache 2.0 | Público en HF | Modelo alineado, con rechazos |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Público en HF | Menor tamaño, menor VRAM |
| DeepSeek-Coder-V2-Lite-Instruct | 16 B (MoE, 2,4 B activos) | 128.000 | Licencia propia | Público en HF | MoE, más eficiente en inferencia |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido inapropiado, peligroso o ilegal; no debe desplegarse en producción sin filtros externos.
- Riesgo de alucinación: como cualquier modelo de 14 B, puede inventar APIs, funciones o hechos; la abliteración puede aumentar la confianza en respuestas incorrectas.
- Sesgos conocidos: hereda los sesgos de los datos de entrenamiento de Qwen2.5-Coder; no se han documentado evaluaciones específicas de sesgo en esta variante.
- Limitación de idioma: la etiqueta indica solo inglés; aunque el base es multilingüe, no se garantiza el rendimiento en otros idiomas tras la abliteración.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es restringido (gated) y requiere aceptar condiciones; el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales.
- Caveat para producción: el modelo está etiquetado como `research`; no se recomienda su uso en entornos de producción sin una evaluación exhaustiva de seguridad y calidad.
- La cuantización GGUF introduce pérdida de precisión; los niveles más agresivos (Q2, Q3) pueden degradar notablemente la calidad del código generado.
- No se dispone de datos de benchmarks que confirmen que la abliteración no haya degradado las capacidades de código del base.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general-GGUF
- Modelo base en HF: https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general
- Referencia arXiv citada en tags: arxiv:2612.06691 (no verificable en la información proporcionada)
- Qwen2.5-Coder-14B-Instruct oficial: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
