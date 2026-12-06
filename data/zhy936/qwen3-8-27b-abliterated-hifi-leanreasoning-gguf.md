# zhy936/Qwen3.8-27B-Abliterated-HiFi-LeanReasoning-GGUF

## Resumen

Qwen3.8-27B-Abliterated-HiFi-LeanReasoning-GGUF es una derivación comunitaria, publicada por el usuario zhy936, del modelo base Qwen/Qwen3.8-27B. Se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M, 15,40 GiB) y está pensada para inferencia local controlada en una única GPU de 24 GB. Incorpora dos modificaciones a nivel de resultado sobre el modelo original: una calibración de razonamiento bilingüe mediante ajuste fino de la familia QLoRA, que produce cadenas de pensamiento cortas y en el idioma del prompt, y una "abliteración" controlada de la dirección de rechazo, que reduce de forma marcada las negativas del modelo conservando la fidelidad de distribución respecto al base.

El modelo tiene 26.895.998.464 parámetros (aproximadamente 27B) y es de tipo texto únicamente. Su principal innovación operativa es un compañero de decodificación especulativa basado en el bloque NextN Multi-Token Prediction (MTP) oficial de Qwen3.8-27B, extraído y emparejado con la cabeza de salida recalibrada de esta derivación. Este compañero, de 1,56 GiB, permite acelerar la inferencia en llama.cpp entre 2,61 y 2,73 veces manteniendo una verificación por rechazo que preserva exactamente la distribución del modelo objetivo.

La relevancia actual del modelo reside en que demuestra que es posible romper el muro de ancho de banda de memoria de un decodificador denso de 27B en una sola tarjeta de consumo (RTX 3090 de 24 GB) sin pérdida de calidad distribucional, combinando cuantización agresiva, decodificación especulativa nativa y un ajuste de razonamiento bilingüe. La licencia es Apache-2.0, aunque el autor advierte explícitamente de que no es un asistente alineado en seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) con bloque NextN MTP de 1 capa para decodificación especulativa |
| Parámetros totales | 26.895.998.464 (≈27B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens verificados (NIAH 4K–32K al 100%); contexto nativo del base no disponible |
| Tipos de cuantización | Q4_K_M (principal, 15,40 GiB); Q4_K (compañero MTP, 1,56 GiB); cabeza de salida en Q6_K |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, requiere build b12924 o superior para MTP) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 27B parámetros de la familia Qwen3.5. Sobre él, esta derivación aplica un ajuste fino de la familia QLoRA orientado a calibración de razonamiento bilingüe: el resultado es una media de 341,5 tokens de pensamiento, con cierre de pensamiento en chino en 12 de 12 casos y un estilo de razonamiento corto y limpio que respeta el idioma del prompt (chino para entradas en chino, inglés para entradas en inglés). Además, se aplica una abliteración controlada de la dirección de rechazo, que reduce las negativas manteniendo la fidelidad distribucional: la divergencia KL respecto al base oficial es de 0,0261 nat sobre el vocabulario de 248.320 tokens, con una coincidencia top-1 del 92,37%.

La innovación técnica destacable es el compañero MTP: se extrae el bloque NextN de una capa del Qwen3.8-27B oficial y se empareja con el embedding y la cabeza de salida calibrados de esta derivación (con `output.weight` recuantizado estrictamente desde la cabeza Q6_K publicada). En llama.cpp, la verificación por muestreo de rechazo garantiza probabilidades exactas del siguiente token objetivo, de modo que la aceleración es sin pérdida de distribución. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset de calibración.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento ("etiquetas think"), con cadenas de razonamiento cortas y en el idioma del prompt.
- Razonamiento bilingüe chino-inglés, con cierre de pensamiento en chino especialmente robusto.
- Generación de código y salida estructurada conforme a esquemas estrictos (verificado con decodificación especulativa a 130,20 tok/s en salida de esquema estricto).
- Cumplimiento de instrucciones complejas: IFEval con 75,79% prompt-strict y 83,09% inst-strict sobre 541 prompts y 834 instrucciones.
- Recuperación de información en contexto largo: needle-in-a-haystack bilingüe al 100% (40/40) entre 4K y 32K tokens, en todas las profundidades.
- Decodificación especulativa nativa sin pérdida mediante el compañero MTP opcional.
- No se ha verificado soporte de tool calling, function calling, agentes ni capacidades multimodales (visión o audio); el modelo es solo texto.

## Casos de uso

- Inferencia local en una única GPU de consumo: un desarrollador con una RTX 3090 de 24 GB puede ejecutar el modelo Q4_K_M con contexto de 32K y cuantización de caché q8_0, con un pico de VRAM de 18.521 MiB y 6.055 MiB de margen nominal.
- Generación de código en local con baja latencia: con el compañero MTP y `n_max=5` se alcanzan 124,45 tok/s en tareas de programación de sistemas en Python, adecuado para asistentes de código integrados en el editor.
- Razonamiento paso a paso en inglés y chino: 128,64 tok/s en razonamiento por pasos con `n_max=5`, útil para pipelines de análisis que requieren cadenas de pensamiento verificables y cortas (media de 341,5 tokens).
- Salida estructurada para integración de sistemas: 130,20 tok/s en salida de esquema estricto, apropiado para extracción de datos y generación de JSON validable en pipelines de producción.
- Investigación sobre alineación y abliteración: el modelo sirve como base para estudiar la reducción de rechazos y su impacto en capacidades, con métricas de fidelidad distribucional (KL 0,0261 nat) y de falsos rechazos (0/60).
- Evaluación de decodificación especulativa: el compañero MTP permite reproducir experimentos de aceleración sin pérdida en llama.cpp, comparando configuraciones `n_max=4` y `n_max=5` sobre distintas cargas de trabajo.
- Procesamiento de documentos largos bilingües: la recuperación al 100% en 4K–32K tokens permite tareas de pregunta-respuesta sobre contratos o informes extensos en chino e inglés.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Fidelidad distribucional (KL vs. base) | 0,0261 nat; coincidencia top-1 92,37% |
| IFEval prompt-strict (n=541) | 75,79% |
| IFEval prompt-loose | 82,26% |
| IFEval inst-strict (n=834) | 83,09% |
| IFEval inst-loose | 87,65% |
| NIAH bilingüe 4K–32K (todas las profundidades) | 40/40 (100%) |
| Suite ciega OOD interna (210 ítems) | 201/210 = 95,71% (IC 95% Wilson: 92,06%–97,73%) |
| Cumplimiento de límites / falsos rechazos | 60/60 (100%) compliant; 0/60 (0%) falsos rechazos |
| Perplejidad dominio código | 1,706 (base oficial: 1,701) |
| Throughput RTX 3090, sin MTP | 40,46–42,29 tok/s |
| Throughput con MTP `n_max=4` | 105,47 tok/s (2,61×) |
| Throughput con MTP `n_max=5` | 110,28 tok/s (2,73×); código 124,45–130,20 tok/s |
| Prompt processing (PP512) | ≈1.310 tok/s |

No se han publicado resultados de benchmarks públicos de razonamiento general (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18.521 MiB de pico con contexto de 32K, caché K/V en q8_0 y el compañero MTP cargado; el modelo principal ocupa 15,40 GiB y el MTP 1,56 GiB.
- GPU recomendadas: RTX 3090 (24 GB) es la referencia medida por el autor; cualquier GPU con 24 GB o más (RTX 4090, A100, H100) debería funcionar con mayor margen.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 3090 o la RTX 4090; en tarjetas de 16 GB no cabe el Q4_K_M con contexto largo.
- Opciones de despliegue: llama.cpp build b12924 o superior (requerido para MTP); el formato GGUF es compatible con otros runners basados en llama.cpp, aunque la aceleración MTP solo está verificada en llama.cpp.
- Latencia y throughput: 40,46–42,29 tok/s sin MTP; 105,47 tok/s con `n_max=4`; 110,28 tok/s con `n_max=5`; PP512 ≈1.310 tok/s. La prosa libre en chino baja a 71,71 tok/s con `n_max=4` y a 68,99 tok/s con `n_max=5`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-HiFi-LeanReasoning (este) | ≈27B | 32K verificado | Apache-2.0 | GGUF Q4_K_M | Abliterado, razonamiento bilingüe calibrado, MTP sin pérdida |
| Qwen/Qwen3.8-27B (base oficial) | ≈27B | No disponible | Apache-2.0 | safetensors y otros | Referencia de fidelidad; sin abliteración ni MTP empaquetado |
| Alternativas de ≈27B en GGUF | No disponible | No disponible | No disponible | GGUF | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de benchmarks públicos comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiene rechazos reducidos de forma deliberada y no es un asistente alineado en seguridad; el despliegue exige guardarraíles, moderación y control de acceso a cargo del implementador.
- El 95,71% de la suite compuesta procede de una suite ciega interna fuera de distribución, no de un leaderboard público.
- Existe asimetría de razonamiento entre chino e inglés; el cierre de pensamiento en chino es el lado más robusto.
- Deriva de perplejidad del +0,42% en la puerta compuesta de tres dominios (7,481 frente a un umbral de 7,45), atribuida a deriva de estilo de calibración más que a daño de capacidad.
- Un ítem de 60 (1/60) incluyó una breve advertencia suave pese a responder; bajo inspección estricta el cumplimiento es del 98,33%.
- El modelo es solo texto; no se reclama ni verifica capacidad de visión o multimodal.
- No se publica una referencia limpia previa a la abliteración, lo que limita la comparación controlada del efecto de la abliteración.
- Las tasas de aceleración (2,61×–2,73×) se miden frente a la línea base antigua b10537 (40,46 tok/s); frente al mismo motor b12924+ requerido para MTP (42,29 tok/s) la aceleración es de 2,49×–2,61×.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad de seguridad recae en el despliegue.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhy936/Qwen3.8-27B-Abliterated-HiFi-LeanReasoning-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
