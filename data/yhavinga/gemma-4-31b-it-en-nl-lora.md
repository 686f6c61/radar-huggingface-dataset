# yhavinga/gemma-4-31b-it-en-nl-lora

## Resumen
`yhavinga/gemma-4-31b-it-en-nl-lora` es un adaptador LoRA (PEFT) para el modelo base `google/gemma-4-31B-it` que especializa el modelo en traducción de inglés a neerlandés. Lo desarrolla el usuario yhavinga y se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 1,0 GB y 52 descargas en el momento de la consulta.

El adaptador se entrena sobre las propias traducciones del modelo base: para cada pasaje en inglés se generan ocho candidatas, el mismo modelo actúa como juez por pares frente a su decodificación greedy, y se conserva una traducción solo si no empeora según la estimación de calidad MetricX-24. Se usan 24.000 pasajes en inglés procedentes de cinco datasets de back-translation (FineWeb-2, actas de la Tweede Kamer, OpenRaadsinformatie, webs del Rijksoverheid y Rechtspraak) más `flan-nl`.

Es relevante porque demuestra una técnica de auto-mejora (self-distillation con filtrado por QE) aplicable a modelos de 31B sin reentrenar los pesos base, y porque permite despliegues multi-LoRA que intercambian adaptadores de ~1,9 GB sobre un servidor `gemma-4-31B-it` sin modificar. El autor marca este repositorio como obsoleto en favor de `yhavinga/gemma-4-31b-translate-en-nl` (pesos completos en bfloat16) y su variante GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4 31B); adaptador LoRA de bajo rango sobre la capa de atención/proyecciones del base |
| Parametros totales | 31B en el modelo base (30,7B en la parte de lenguaje según la model card); adaptador LoRA de ~1,9 GB en disco (según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 4.096 tokens; contexto nativo del base no disponible en la información proporcionada |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (bf16); existen versiones GGUF Q4_K_M y Q8_0 del adaptador fusionado en `yhavinga/gemma-4-31b-it-en-nl-GGUF` |
| Idiomas soportados | Inglés (en) y neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); GGUF disponible en repositorio derivado |

## Arquitectura y entrenamiento
El adaptador se aplica sobre `google/gemma-4-31B-it`, un transformer decoder-only de 31B parámetros. El LoRA se entrena mediante SFT con selección best-of-8: para cada fuente en inglés el modelo base genera ocho traducciones candidatas, el mismo modelo las evalúa por pares contra su traducción greedy, y se retiene únicamente la candidata que no empeora la calidad estimada por MetricX-24. Los datos proceden de 24.000 pasajes en inglés extraídos de cinco datasets de back-translation más `flan-nl`.

El entrenamiento usa secuencias de hasta 4.096 tokens y se recomienda inferencia con la plantilla de chat del base, thinking desactivado (el valor por defecto) y decodificación greedy. El autor publica además un adaptador alternativo entrenado con GRPO online (`yhavinga/gemma-4-31b-it-en-nl-grpo-lora`) y una versión sucesora de parámetros completos entrenada con pretraining continuado en neerlandés (2,28B tokens), SFT en dos etapas Dual-Mode, Diff-WPO y Dr. GRPO online, que soporta traducción con planificación de razonamiento (Modo B) y traducción rápida sin pensamiento (Modo A).

## Capacidades
- Traducción directa inglés → neerlandés con instrucciones de estilo (natural, idiomático, sin calcos), preservando nombres, números, matices, tono, párrafos y formato.
- Generación de texto en inglés y neerlandés heredada del modelo base `gemma-4-31B-it`.
- Razonamiento y modo thinking del base (la model card recomienda desactivarlo para traducción).
- Soporte de chat multi-turno mediante la plantilla de chat de Gemma 4.
- Capacidad de servir como adaptador intercambiable en despliegues multi-LoRA sobre un servidor del base sin recargar los pesos.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni otras modalidades específicas del adaptador.

## Casos de uso
- Traducción de documentación técnica y artículos de FineWeb-2 al neerlandés: el adaptador se aplica sobre el base y traduce pasajes largos (hasta 4.096 tokens) manteniendo formato y terminología, útil para pipelines de localización de contenido web.
- Traducción de actas parlamentarias (Tweede Kamer) y documentos de gobiernos locales (OpenRaadsinformatie): el adaptador fue entrenado con ese dominio, por lo que preserva terminología institucional y nombres propios en contextos administrativos neerlandeses.
- Traducción de webs institucionales del Rijksoverheid: adecuado para portales públicos bilingües donde se requiere fidelidad de cifras y referencias legales.
- Traducción de resoluciones judiciales (Rechtspraak): el entrenamiento incluye este corpus, lo que reduce errores en terminología jurídica y estructuras formales.
- Despliegue multi-LoRA en producción: al ocupar ~1,9 GB en disco, el adaptador puede cargarse dinámicamente sobre un servidor `gemma-4-31B-it` compartido para atender tareas de traducción sin duplicar el modelo base de 31B.
- Evaluación de técnicas de auto-mejora: sirve como referencia reproducible para estudiar best-of-N con juez LLM y filtrado por MetricX-24 en tareas de traducción automática.
- Investigación en traducción automática de bajo recurso: permite comparar SFT best-of-8 frente a GRPO online (adaptador hermano) sobre el mismo modelo base y datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en bfloat16: ~62 GB de memoria de acelerador o CPU para cargar el base de 31B junto con el adaptador (dato de la model card).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× A100 40 GB) para bf16; el adaptador fusionado en GGUF Q4_K_M permite despliegue en GPUs de 24 GB (RTX 4090) con cuantización de 4 bits.
- Cabe en GPU de consumo: sí, mediante las versiones GGUF fusionadas (`yhavinga/gemma-4-31b-it-en-nl-GGUF`, Q4_K_M y Q8_0) en llama.cpp o LM Studio; en bf16 no cabe en una GPU de consumo.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el base), fusión con `merge_and_unload()` para inferencia más rápida, llama.cpp y LM Studio con los GGUF derivados, y servidores multi-LoRA que intercambian adaptadores PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yhavinga/gemma-4-31b-it-en-nl-lora` (este) | 31B base + LoRA ~1,9 GB | Entrenamiento hasta 4.096 tokens | LoRA SFT best-of-8 sobre `gemma-4-31B-it` | Apache 2.0 | Hugging Face (obsoleto) |
| `yhavinga/gemma-4-31b-translate-en-nl` | 31B (pesos completos bf16) | No disponible | Full-parameter Dual-Mode (Modo A/B) con pretraining continuado y RL | No disponible en la información | Hugging Face (sucesor recomendado) |
| `yhavinga/gemma-4-31b-it-en-nl-grpo-lora` | 31B base + LoRA | No disponible | LoRA con GRPO online | No disponible en la información | Hugging Face |
| `yhavinga/gemma-4-31b-it-en-nl-GGUF` | 31B cuantizado (Q4_K_M, Q8_0) | No disponible | Adaptador fusionado y cuantizado | No disponible en la información | Hugging Face |

## Limitaciones y advertencias
- Repositorio marcado como obsoleto por el autor: se recomienda migrar a `yhavinga/gemma-4-31b-translate-en-nl` o su variante GGUF, que eliminan calcos sintácticos del inglés y soportan modos con y sin razonamiento.
- Solo traduce en la dirección inglés → neerlandés; no se documenta soporte para neerlandés → inglés ni para otros pares de idiomas.
- Requiere instrucciones de prompt muy específicas (plantilla incluida en la model card) para obtener el comportamiento esperado; desviarse puede degradar la calidad.
- Riesgo de alucinación y de omisión de detalles en pasajes largos, inherente a modelos generativos; la model card insiste en preservar nombres, números y matices, lo que sugiere que no siempre se cumple.
- La evaluación de calidad se basa en MetricX-24 y en el propio modelo como juez, lo que introduce sesgo de auto-evaluación.
- Licencia Apache 2.0 del adaptador, pero el uso comercial está sujeto además a los términos del modelo base `google/gemma-4-31B-it`, que deben verificarse por separado.
- En bf16 requiere ~62 GB de memoria, lo que excluye su despliegue en GPU de consumo sin cuantización GGUF.
- El adaptador se entrenó con secuencias de hasta 4.096 tokens; entradas más largas pueden degradar la calidad aunque el base soporte más contexto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Sucesor recomendado (pesos completos): https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl
- Sucesor GGUF: https://huggingface.co/yhavinga/gemma-4-31b-translate-en-nl-GGUF
- Adaptador fusionado GGUF: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-GGUF
- Adaptador GRPO: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-lora
- Adaptador GRPO GGUF: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF
- Colección de traductores inglés→neerlandés: https://huggingface.co/collections/yhavinga/gemma-4-31b-englishdutch-translators-6b0953b29019075d9704f0a0
- Colección de datasets de back-translation: https://huggingface.co/collections/yhavinga/englishdutch-back-translation-datasets-gemma-4-6af71821b216382e74d50896
- Dataset FineWeb-2 back-translation: https://huggingface.co/datasets/yhavinga/fineweb-2-bt-en-nl-gemma4
- Dataset Tweede Kamer back-translation: https://huggingface.co/datasets/yhavinga/handelingen-tweede-kamer-bt-en-nl-gemma4
- Dataset OpenRaadsinformatie back-translation: https://huggingface.co/datasets/yhavinga/openraadsinformatie-bt-en-nl-gemma4
- Dataset Rijksoverheid back-translation: https://huggingface.co/datasets/yhavinga/rijksoverheid-websites-bt-en-nl-gemma4
- Dataset Rechtspraak back-translation: https://huggingface.co/datasets/yhavinga/rechtspraak-bt-en-nl-gemma4
- Dataset flan-nl: https://huggingface.co/datasets/yhavinga/flan-nl
