# zhiyi-ime/zhiyi-ime-translator-0.5B

## Resumen
El modelo zhiyi-ime-translator-0.5B es un modelo de traducción offline de 470 millones de parámetros desarrollado por zhiyi-ime para su teclado de entrada (IME) Zhiyi. Su función principal es traducir candidatos de entrada y oraciones mientras el usuario escribe, entre nueve idiomas: chino, inglés, japonés, coreano, francés, alemán, español, ruso y vietnamita. Además incorpora una cabeza de etiquetado gramatical (part-of-speech) para los candidatos.

Está construido sobre Qwen3ForCausalLM con 20 capas y tamaño oculto de 1024, derivado de NiuTrans/LMT-60-0.6B al que se eliminaron 8 de sus 28 capas. La versión V5-1226 sustituye a V5-1209 y mejora la traducción de oraciones completas (el juez prefiere sus traducciones en el 60 % de los pares con preferencia declarada). Su relevancia radica en ser un traductor local muy ligero, con licencia Apache 2.0, cuantificable a Q4_K_M en 322-332 MB y pensado para ejecutarse en el dispositivo del usuario sin conexión.

La característica diferencial es la traducción continuativa de candidatos: a partir del contexto anterior al cursor (últimos 80 caracteres) la traducción continúa la oración en lugar de traducir de forma aislada, ajustando sujeto, persona, número y tiempo verbal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (Qwen3ForCausalLM), 20 capas, hidden size 1024, embeddings de entrada atados con la capa de salida |
| Parametros totales | 470.202.368 (470M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la ventana de contexto explícita en el prompt se limita a los últimos 80 caracteres) |
| Tipos de cuantizacion | float32 (checkpoint original), Q4_K_M (GGUF, 322 MB y 332 MB con cabeza POS) |
| Idiomas soportados | chino, inglés, japonés, coreano, francés, alemán, español, ruso, vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q4_K_M), cabeza POS en safetensors |

## Arquitectura y entrenamiento
Modelo causal basado en la arquitectura Qwen3 con 20 capas, dimensión oculta de 1024 y embeddings de entrada atados con la capa de salida. Se deriva de NiuTrans/LMT-60-0.6B (base de 28 capas) al que se eliminaron 8 capas, manteniendo el tamaño y velocidad de versiones anteriores (v3, v4, v4-1026, v4-1113-RL, V5-1209).

El entrenamiento parte del modelo base preentrenado y se realiza de forma conjunta sobre varias tareas de traducción: oraciones, candidatos con y sin texto previo, y palabras ambiguas. Se emplearon modelos profesor: Hy-MT2-7B, Hy-MT2-30B-A3B, Hy-MT3-7B y Qwen3.8-27B. Las fuentes de texto incluyen SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba. No se especifican en la información disponible el número de tokens ni si hubo RLHF o DPO (aunque el historial de versiones cita una variante v4-1113-RL). La innovación técnica principal es la traducción continuativa condicionada por los 80 caracteres anteriores al cursor y una cabeza auxiliar de part-of-speech para candidatos.

## Capacidades
- Traducción entre 9 idiomas (chino, inglés, japonés, coreano, francés, alemán, español, ruso, vietnamita) en cualquier combinación de origen y destino.
- Traducción de candidatos de IME (palabras o fragmentos) con continuación coherente del contexto: ajusta sujeto, persona, número y tiempo verbal.
- Traducción de oraciones completas de forma independiente cuando se omite la línea de contexto.
- Etiquetado de categoría gramatical (part-of-speech) de los candidatos mediante cabeza auxiliar (disponible en transformers con `pos_head/` y en el GGUF `-pos.gguf` para el llama-server parcheado).
- Manejo de palabras ambiguas (por ejemplo "bank") eligiendo el significado según el contexto.
- Respeta la conversión literal cuando la entrada contiene caracteres erróneos por homofonía, sin corregir por inferencia del contexto.
- Soporte de TGI (`text-generation-inference`) y endpoints compatibles.
- Sin capacidades de tool calling, agentes, visión ni audio documentadas.

## Casos de uso
- Traducción de candidatos en teclados de entrada: el modelo traduce mientras el usuario escribe, ofreciendo traducción instantánea del candidato o palabra; su tamaño (470M, cuantificado a ~322 MB) permite ejecutarse en el propio dispositivo sin conexión.
- Traducción de oraciones completas en el IME: al introducir una frase, el modelo la traduce de forma independiente y con calidad mejorada en V5-1226 (preferido sobre V5-1209 en el 60 % de pares y con +0,3 COMET-22 en FLORES-200).
- Autocompletado bilingüe coherente: gracias al contexto de 80 caracteres, un usuario que escribe una frase mixta obtiene la continuación traducida con concordancia gramatical (por ejemplo "她昨天|买了一本书" → "bought a book").
- Asistencia a la escritura multilingüe en entornos sin red: dispositivos con conectividad limitada o requisitos de privacidad pueden ejecutar el modelo con llama.cpp (llama-server con temperature 0 y stop en la etiqueta de fin de turno del chat template).
- Etiquetado gramatical de candidatos para IME: la cabeza POS integrada permite mostrar la categoría gramatical del candidato seleccionado, útil en interfaces que ayudan al aprendizaje de idiomas.
- Traducción embebida en aplicaciones de escritorio y móviles: con solo 470M parámetros y cuantización Q4_K_M puede integrarse en clientes ligeros de correo, notas o chat para traducción al vuelo entre los nueve idiomas.
- Desambiguación contextual en traducción de palabras: el modelo resuelve términos polisémicos ("bank" tras "We sat on the grass by the river") usando el contexto como guía de significado en el prompt.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos en la información disponible. La model card reporta únicamente datos comparativos internos frente a V5-1209:

| Benchmark | Tipo de métrica | Resultado V5-1226 |
|---|---|---|
| FLORES-200 | COMET-22 | +0,3 respecto a V5-1209 |
| WMT24++ | COMET-22 | +0,2 respecto a V5-1209 |
| Juicio ciego de oraciones | Preferencia | Preferido en el 60 % de pares con preferencia declarada |
| Candidatos en contexto | Juicio ciego | Sin diferencia observable |
| 100 casos escritos a mano | Acierto exacto | 67 (V5-1209: 72) |

No se proporcionan valores absolutos de MMLU, HumanEval ni GSM8K (no aplicables al modelo).

## Requisitos de hardware
- VRAM estimada: el checkpoint float32 completo requiere aproximadamente 1,9-2 GB (pesos de 470M parámetros + overhead); la cuantización Q4_K_M ocupa 322-332 MB en disco y puede ejecutarse con ese nivel de memoria más overhead.
- GPU recomendadas: no se especifican en la información; con este tamaño cabe en cualquier GPU consumer reciente (RTX 3060, RTX 4070, RTX 4090) y en aceleradores de datacenter como A100 o H100 sin aprovechar toda su capacidad.
- Cabe en GPU consumer y también en CPU (por ejemplo portátiles), dado que el GGUF Q4_K_M es de ~322 MB.
- Opciones de despliegue: transformers (4.56 o superior para `dtype=`), llama.cpp / llama-server (b11480 para la cuantización reportada), TGI (text-generation-inference) y endpoints compatibles.
- Latencia y throughput: no disponible; se recomienda decodificación greedy con parada en la etiqueta de fin de turno del chat template.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ime-translator-0.5B (V5-1226) | 470M | no disponible (contexto explícito de 80 caracteres en prompt) | Apache 2.0 | 9 (zh, en, ja, ko, fr, de, es, ru, vi) | Hugging Face, GGUF local |
| NiuTrans/LMT-60-0.6B (base) | 0.6B | no disponible | no disponible en la información | no disponible en la información | Hugging Face |
| Hy-MT3-7B (profesor) | 7B | no disponible | no disponible en la información | no disponible | Hugging Face |
| Qwen3.8-27B (profesor) | 27B | no disponible | no disponible | no disponible | Hugging Face |

Los modelos profesor (Hy-MT3-7B, Qwen3.8-27B) son sustancialmente mayores (7B y 27B frente a 0,5B) y se utilizaron como supervisores durante el entrenamiento; no hay datos de rendimiento comparativo público en la información disponible.

## Limitaciones y advertencias
- El modelo está entrenado únicamente con un prompt muy concreto (system + user con `Context:` opcional y línea `{Source}: {text}`); otros formatos degradan notablemente el resultado. La plantilla de chat incluida genera ese prompt exacto.
- La ventana de contexto explícita se limita a los últimos 80 caracteres previos al cursor (así durante el entrenamiento); no se documenta la longitud de contexto máxima del stack Qwen3 subyacente.
- El contexto no solo ayuda a elegir el significado, sino que además determina la forma (persona, número, tiempo); si el contexto no coincide con la intención, la traducción cambia.
- Los cacofonemas o caracteres erróneos por homofonía se traducen tal cual se escriben, sin corrección automática, lo que puede producir resultados que parecen erróneos.
- Sesgos conocidos: no se documentan en la información disponible; al derivarse de corpora web (SkyPile-150B, C4, mC4, FineWeb-2, etc.) es previsible que herede sesgos típicos de textos web.
- Riesgo de alucinación: no cuantificado en la información; al ser un traductor de frases cortas y candidatos, el riesgo principal es la elección de traducción no deseada en contextos ambiguos.
- La cabeza POS solo está disponible en `pos_head/` (transformers) o en el GGUF `-pos.gguf` para el llama-server parcheado; el GGUF Q4_K_M estándar no la incluye.
- La versión V5-1226 pierde un poco de precisión en los 100 casos escritos a mano (67 aciertos frente a 72 en V5-1209), aunque mejora la traducción de oraciones completas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base NiuTrans/LMT-60-0.6B, que no se documenta en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-0.5B
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Modelo profesor Hy-MT3-7B: https://huggingface.co/tencent/Hy-MT3-7B
- Modelo profesor Qwen3.8-27B: https://huggingface.co/Qwen
- Revisión previa V5-1209: revisión `53ff773` del repositorio del modelo (según la model card)
