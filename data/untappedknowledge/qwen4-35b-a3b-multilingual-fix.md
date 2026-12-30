# untappedknowledge/Qwen4-35B-A3B-Multilingual-Fix

## Resumen

Qwen4-35B-A3B-Multilingual-Fix es una modificación no oficial de Qwen4-35B-A3B (Alibaba), un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. El autor, untappedknowledge, ha fusionado la LoRA Multilingual Fix v3.2 de LPFchan (escala 1.0) en tres variantes del modelo base: los empaquetados Strata Ultra y Balanced de strata-engine y el GGUF GSQ-RCO IQ3_XXS de ISTA-DASLab.

El problema que resuelve es concreto: en las respuestas en coreano, el modelo original mezcla con frecuencia caracteres hanja y kana. Según las pruebas del autor, con la LoRA fusionada las respuestas con caracteres Han o kana bajan de 26/30 a 2/30 en Ultra, de 8/12 a 1/12 en Balanced y de 6/12 a 2/12 en IQ3_XXS. La modificación afecta únicamente a la cabeza de salida (`lm_head.weight` en Ultra y Balanced, `output.weight` en IQ3_XXS); el resto de los tensores es idéntico byte a byte a los originales.

Es relevante porque permite a desarrolladores que despliegan Qwen4 en entornos con coreano como idioma principal aplicar la corrección sin reentrenar, a costa de sustituir un único fichero y de perder el pinning de SHA-256 del launcher de Strata. El repositorio, de 68,5 GB, se publicó el 27 de diciembre de 2026 y acumula 738 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, con PLE table, MTP y capacidad de vision según los ficheros base no incluidos |
| Parametros totales | 35.000 millones (por el identificador del modelo; no detallado en la información disponible) |
| Parametros activos | 3.000 millones (por el identificador del modelo; no detallado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | S8_K (Ultra y Balanced, cabeza de salida), Q6_K (cabeza de salida en IQ3_XXS), IQ3_XXS (pesos del GGUF) |
| Idiomas soportados | ko, en, zh (según metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (`.strata`) y GGUF (dos fragmentos para IQ3_XXS) |

Tamano de los ficheros incluidos:

| Fichero | Tamano | SHA-256 |
|---|---:|---|
| `Qwen4-35B-A3B-Ultra-Multilingual-Fix.strata` | 28.078.309.376 B | `8aa13cb27b5202635d873c932567baa1e391e4f9ea9a75d80f85cf19850e795f` |
| `Qwen4-35B-A3B-Balanced-v3-Multilingual-Fix.strata` | 24.869.666.816 B | `5b3bfa00d10f1b776eafbe168c90ec131cd4f459bbf8904ac35d80d1c55a836f` |
| `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Multilingual-Fix-00001-of-00002.gguf` | 15.537.914.144 B | `e52ec20729d70f1f322f5b6f6bdf028b0dfd107e723cb5bdce19208930f2b1e9` |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento de Qwen4-35B-A3B original ni el de la LoRA Multilingual Fix; solo indica que la arquitectura es MoE (indicada por la etiqueta `moe` y el sufijo A3B del nombre) y que los ficheros base incluyen una tabla PLE, MTP, vision y tokenizer, aunque no se especifican sus detalles. No consta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación concreta de esta ficha es de tipo merge, no de arquitectura. En Ultra y Balanced, `lm_head.weight` se ha reencodificado como S8_K y se ha recalculado la huella SHA-256 de su sección en la cabecera del fichero (`scripts/merge_lm_head.py`). En IQ3_XXS, `output.weight` se mantiene en Q6_K y se ha cuantizado una sola vez a partir de la cabeza más precisa del paquete Ultra con la LoRA fusionada (`scripts/merge_gguf_head.py`). El autor advierte que para Ultra y Balanced falta el resto de ficheros (tabla PLE, MTP, vision y tokenizer), que deben obtenerse de `strata-engine/Qwen4-35B-A3B-Strata`, y que para IQ3_XXS el segundo fragmento procede de `ngram/` de `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`.

## Capacidades

- Generación de texto en coreano, inglés y chino, con corrección específica de la deriva hacia caracteres Han y kana en respuestas en coreano.
- Razonamiento en modo thinking (etiquetas think presentes en la familia; el autor no lo comparó en sus pruebas).
- Procesamiento de entrada de imagen: los ficheros base incluyen componentes de vision, aunque el autor no evaluó la entrada de imagen.
- Capacidades multilingües limitadas a los tres idiomas declarados; no se detallan otros.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Predicción multi-token (MTP) según los componentes de los ficheros base; no detallado.

## Casos de uso

- Atención al cliente en coreano: el modelo reduce de forma medida la aparición de hanja y kana en respuestas en coreano (de 26/30 a 2/30 respuestas afectadas en Ultra), lo que mejora la legibilidad de respuestas automáticas sin postprocesado. Requiere añadir los ficheros complementarios de Strata.
- Generación de contenido editorial y marketing en coreano: útil cuando el texto debe publicarse tal cual y el mezclado de caracteres obligaría a revisión manual. La mejora se midió hasta 400 tokens en Ultra y 250 en Balanced.
- Chatbots multilingües ko/en/zh: cobertura de los tres idiomas declarados con una sola instancia; útil en soporte regional de Asia oriental.
- Despliegue local en hardware Apple Silicon: el autor sirvió el modelo con Strata sobre un Apple M2 Max, lo que indica viabilidad en estaciones de trabajo con memoria unificada alta.
- Evaluación de la LoRA Multilingual Fix en pipelines de investigación: permite comparar la cabeza corregida frente a la original en los mismos seeds y con thinking desactivado.
- Sustitución de cabeza en cuantizaciones IQ3_XXS: el GGUF de 15,5 GB es adecuado para entornos con VRAM/VRAM unificada limitada que necesitan el modelo en cuantización muy baja, siempre que se aporte el segundo fragmento de `ngram/`.
- Prototipado de asistentes con vision: el modelo admite imagen según los componentes base, aunque el autor no midió la calidad con entrada de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K, etc.). El autor solo aporta una comparación cualitativa del problema de caracteres Han y kana en respuestas en coreano, con 30 prompts (Ultra), 12 (Balanced) e IQ3_XXS (12), thinking desactivado y los mismos seeds:

| Variante | Métrica | Original | Este modelo |
|---|---|---:|---:|
| Ultra | Respuestas con caracteres Han o kana (hasta 400 tokens) | 26/30 | 2/30 |
| Ultra | Caracteres Han o kana en total | 167 | 4 |
| Balanced | Respuestas con caracteres Han o kana (hasta 250 tokens) | 8/12 | 1/12 |
| Balanced | Caracteres Han o kana en total | 50 | 2 |
| IQ3_XXS | Respuestas con caracteres Han o kana (hasta 250 tokens) | 6/12 | 2/12 |
| IQ3_XXS | Caracteres Han o kana en total | 45 | 2 |

## Requisitos de hardware

- Ultra `.strata`: 28,08 GB de fichero; VRAM o memoria unificada recomendada en torno a 30 GB o superior para inferencia con overhead.
- Balanced `.strata`: 24,87 GB de fichero; VRAM o memoria unificada recomendada en torno a 26-28 GB.
- IQ3_XXS GGUF: 15,54 GB por fragmento de cuantización (más el segundo fragmento de `ngram/`); encaja en GPUs de 24 GB (RTX 4090) y en Apple Silicon de 32 GB o más.
- GPU recomendadas: no disponibles en la información proporcionada; el único entorno de prueba documentado es un Apple M2 Max con servidor Strata.
- Opciones de despliegue: Strata para los ficheros `.strata`; llama.cpp para GGUF (el autor no probó el IQ3_XXS en llama.cpp). vLLM, Ollama y TGI no están documentados para estos formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Multilingual-Fix (esta ficha) | 35B totales / 3B activos | no disponible | Sin benchmarks; 2/30 respuestas con Han/kana en coreano (Ultra) | Apache 2.0 | HF, 738 descargas, 0 likes |
| Qwen4-35B-A3B (Alibaba) | 35B totales / 3B activos | no disponible | Sin datos en la información disponible | Apache 2.0 | Oficial en HF |
| Qwen4-35B-A3B-Strata (strata-engine) | 35B totales / 3B activos | no disponible | Sin datos en la información disponible | Apache 2.0 | HF |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B totales / 3B activos | no disponible | Sin datos en la información disponible | Apache 2.0 | HF |

Las alternativas comparten arquitectura y parámetros; la única diferencia medida es la corrección de caracteres en coreano en la cabeza de salida.

## Limitaciones y advertencias

- Modificación no oficial: no está hecha ni respaldada por Alibaba, strata-engine, ISTA-DASLab ni LPFchan.
- Los empaquetados Ultra y Balanced están incompletos por diseño: faltan la tabla PLE, el MTP, la vision y el tokenizer, que deben obtenerse de `strata-engine/Qwen4-35B-A3B-Strata`.
- El launcher de Strata fija los SHA-256 de los ficheros oficiales, por lo que rechaza estos ficheros tal cual; requiere configuración adicional o saltarse la verificación.
- El GGUF IQ3_XXS solo incluye el primer fragmento; el segundo fragmento (tabla n-gram) está en `ngram/` de ISTA-DASLab y no se ha probado en llama.cpp.
- Pruebas pequeñas y acotadas: 30, 12 y 12 prompts, thinking desactivado, respuestas cortas (250-400 tokens). No se compararon el modo thinking, respuestas largas ni entrada de imagen.
- Riesgo de alucinación: no medido; la modificación solo afecta a la cabeza de salida y no cambia la capacidad del modelo base.
- Sesgos: no disponibles; la evaluación no cubre sesgos en los tres idiomas declarados.
- Idiomas: solo ko, en y zh; la corrección está orientada al coreano y no se documenta su efecto en inglés o chino.
- Licencia Apache 2.0 compatible con uso comercial, pero al ser un merge no oficial conviene revisar las condiciones de los repositorios base.
- Sin datos de contexto, latencia, throughput ni benchmarks estándar, el uso en producción requiere validación propia.

## Enlaces

- [untappedknowledge/Qwen4-35B-A3B-Multilingual-Fix (Hugging Face)](https://huggingface.co/untappedknowledge/Qwen4-35B-A3B-Multilingual-Fix)
- [strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
