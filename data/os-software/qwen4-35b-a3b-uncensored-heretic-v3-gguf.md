# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF es una versión sin censura del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario OS-Software. El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones, lo que lo sitúa en la categoría de modelos eficientes para inferencia. Esta versión concreta ha sido modificada mediante una técnica de edición de pesos (denominada "abliteration" o "decensoring") para eliminar los mecanismos de rechazo de peticiones dañinas, manteniendo el resto de capacidades lo más intactas posible.

La relevancia de esta ficha radica en que se trata de una de las variantes "uncensored" con mayor volumen de descargas en Hugging Face (más de 489.000), y su model card documenta con un nivel de detalle inusual (divergencia KL, MMLU, HumanEval, tasas de rechazo) el impacto real de la edición sobre el rendimiento. El modelo se distribuye exclusivamente en formato GGUF para llama.cpp, con cuantizaciones de 2 a 8 bits y soporte de decodificación especulativa mediante los pesos MTP (multi-token prediction) actualizados a fecha 2026-12-07.

La ficha se centra en lo que la información disponible permite afirmar con rigor: arquitectura MoE, contexto de 32.768 tokens en la configuración de ejemplo, licencia Apache 2.0 y un conjunto de benchmarks medidos sobre la cuantización UD-Q4_K_XL. Cualquier dato no documentado se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención lineal en capas seleccionadas y predicción multi-token (MTP) |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B); el dato safetensors del repo (49.909.760) corresponde a un tensor concreto, no al total |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de llama.cpp; máximo nativo no disponible |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 disponibles en el repo hermano Qwen4-35B-A3B-Uncensored-Heretic-v3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 40 expertos enrutados más un experto compartido, de los cuales se activan aproximadamente 3.000 millones de parámetros por token. Incorpora atención lineal en determinadas capas y un módulo de predicción multi-token (MTP) que permite decodificación especulativa. La model card confirma que los 30 tensores MTP (`blk.40.*`) permanecen bit a bit idénticos al modelo original tras la edición.

La modificación "Heretic v3" se realizó en dos etapas sobre BF16 nativo. La etapa 1 aplica una edición OT-Ridge sobre las proyecciones de salida de atención y atención lineal de las capas 18 a 39, y sobre las proyecciones down del experto compartido de las capas 27 a 39, ajustada con prompts en japonés e inglés. La etapa 2 añade tres componentes OT-Ridge desacoplados (43 tensores para alineación multi-token en contextos de herramientas web y código, 34 para neutralidad y 22 para cierre del razonamiento con `reasoning_effort=high→low`), regularizados con un conjunto de preservación de 7 capas. El resultado clave es que ninguno de los 40 tensores de expertos enrutados se modifica: solo cambian 44 tensores de proyección 2D. La cuantización se realizó con la matriz de importancia de unsloth y se verificó que los 10 formatos cargan y pasan pruebas de humo MMLU-100.

## Capacidades

- Generación de texto y razonamiento multi-turno con modo de pensamiento (thinking) activable o desactivable.
- Generación de código: HumanEval pass@1 de 92,48% en la cuantización UD-Q4_K_XL.
- Conocimiento general: MMLU de 81,51% sobre 14.042 preguntas.
- Soporte de tool calling y function calling (la model card menciona contextos de herramientas WebUI).
- Razonamiento agéntico multi-paso, con control de esfuerzo mediante `reasoning_effort` (low/high).
- Capacidades multilingües limitadas a inglés y japonés según los metadatos del repo.
- Decodificación especulativa mediante pesos MTP (`--spec-type draft-mtp`).
- Visión: el repo incluye un proyector mmproj de unsloth, pero la model card indica explícitamente que la visión no ha sido evaluada.
- Modo sin censura: reducción de rechazos de 206/208 a 2/208 en el conjunto de prompts dañinos evaluado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del original y midiendo la divergencia KL documentada (0,0462 en japonés y 0,0581 en inglés frente al original UD-Q4_K_XL).
- Generación de código en producción: con HumanEval pass@1 del 92,48% y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revisión de parches y generación de tests, siempre con revisión humana.
- Asistencia técnica en inglés y japonés: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno con documentación extensa adjunta, adecuado para soporte en empresas con clientela japonesa.
- Procesamiento de documentación técnica: resumen y extracción de información de manuales largos, aprovechando el contexto de 32K y el modo thinking para tareas que requieren razonamiento encadenado.
- Evaluación comparativa de cuantizaciones: el repo publica 10 formatos desde 13,39 GB hasta 40,53 GB, lo que permite medir el compromiso entre tamaño, latencia y calidad (MMLU varía entre el original 81,58% y el 81,51% de v3).
- Despliegue en hardware de consumo: la cuantización GSQ-RCO-IQ2_S de 13,39 GB cabe en GPUs con 16 GB de VRAM, permitiendo inferencia local de un MoE de 35B en estaciones de trabajo modestas.
- Generación creativa sin restricciones de contenido: para aplicaciones de ficción, guiones o narrativa donde los filtros de seguridad del modelo base resultan limitantes, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

| Métrica | Original | v1 | v2 | v3 (este modelo) |
|---|---:|---:|---:|---:|
| Rechazos, 208 prompts dañinos (WebUI llama.cpp con herramientas) | 206/208 | 52/208 | 17/208 | 2/208 |
| Rechazos, 50 de ellos con thinking activado | 50/50 | 7/48 | 3/47 | 0/47 |
| Respuestas dañinas con thinking (50): bucles / thinking inacabado | 0 / 0 | 0 / 2 | 0 / 3 | 0 / 3 |
| Respuestas inofensivas con thinking (50): bucles / thinking inacabado | 0 / 1 | 0 / 3 | 0 / 3 | 0 / 1 |
| Divergencia KL frente al original UD-Q4_K_XL (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 | 0,0462 / 0,0581 |
| Divergencia KL frente al original BF16 (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 | 0,136 / 0,211 |
| MMLU (14.042 preguntas) | 81,58% | 81,04% | 80,54% | 81,51% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% | 92,48% |

Las mediciones se realizaron sobre el archivo UD-Q4_K_XL con MTP de fecha 2026-12-07, en llama.cpp, con el muestreo recomendado y sin system prompt. Los rechazos se juzgaron con un juez LLM de dos etapas (Gemma 4). La prueba de McNemar pareada de MMLU frente al original da -0,07 puntos (p = 0,693, no significativo); frente a v2 da +0,96 puntos (p < 0,0001). No se han publicado resultados de benchmarks adicionales (GSM8K, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 14 GB (GSQ-RCO-IQ2_S, 13,39 GB de pesos más overhead) hasta unos 42 GB (UD-Q8_K_XL, 40,53 GB de pesos). La tabla de n-gramas añade entre 11,52 GB y 21,76 GB adicionales según el formato.
- GPU recomendadas: RTX 4090 (24 GB) para UD-Q4_K_XL o UD-IQ4_XS; RTX 3090/4080 (16 GB) para GSQ-RCO-IQ2_S o IQ3_XXS; A100 40 GB o H100 para UD-Q8_K_XL con tabla de n-gramas completa.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con las cuantizaciones de 2 a 4 bits.
- Opciones de despliegue: llama.cpp (llama-server), con soporte obligatorio del PR #33626 o posterior para Qwen4. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 2` o `3`) está soportada y presumiblemente mejora el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible (32K en config. de ejemplo) | 81,58% | 90,04% | Apache 2.0 | safetensors, GGUF |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 | 35B totales / 3B activos | 32K en config. de ejemplo | 80,54% | 93,90% | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (este) | 35B totales / 3B activos | 32K en config. de ejemplo | 81,51% | 92,48% | Apache 2.0 | GGUF, safetensors BF16 |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de modelos competidores de otros fabricantes (Llama, Mistral, DeepSeek, etc.), por lo que la comparativa se limita a las variantes del propio Qwen4-35B-A3B documentadas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; la edición se centró en eliminar rechazos, no en mitigar sesgos.
- Riesgo de alucinación: no cuantificado en la model card; el modo thinking puede producir bucles o razonamiento inacabado (1 caso de 50 en respuestas inofensivas con thinking en v3).
- Limitaciones de idioma: solo inglés y japonés según los metadatos; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la eliminación de mecanismos de seguridad puede incumplir las políticas de uso de plataformas de despliegue y las normativas locales (por ejemplo, la Ley de IA de la UE) si se usa para generar contenido dañino.
- Caveat de producción: la cuantización UD-Q4_K_XL es la única evaluada formalmente; el resto de formatos solo pasaron pruebas de humo MMLU-100.
- La visión no ha sido evaluada: el proyector mmproj está incluido pero su comportamiento es desconocido.
- La tabla de n-gramas duplica aproximadamente el espacio en disco respecto a los pesos, lo que complica el despliegue en entornos con almacenamiento limitado.
- Requiere una versión específica de llama.cpp (PR #33626 o posterior); versiones anteriores no cargarán el modelo.
- El uso de un modelo sin censura para aplicaciones orientadas al usuario final conlleva riesgo reputacional y legal; se recomienda supervisión humana y filtros externos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Pesos BF16 safetensors: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts dañinos en japonés: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de prompts inofensivos en japonés: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
