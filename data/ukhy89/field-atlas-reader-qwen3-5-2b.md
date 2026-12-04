# ukhy89/field-atlas-reader-qwen3.5-2b

## Resumen

Field Atlas Reader es un ajuste fino de Qwen3.5-2B publicado por el usuario ukhy89 en Hugging Face, orientado a una tarea muy concreta: responder preguntas a partir de un conjunto acotado de pasajes numerados (hasta 8) y citar cada afirmacion con referencias del tipo `[S2]`, o abstenerse explicitamente cuando las fuentes no contienen la respuesta. El modelo se distribuye como cuantizacion GGUF Q4_K_M de 1,28 GB y esta pensado para ejecutarse con llama.cpp en un telefono Android de 6 GB de RAM, dentro de la aplicacion Field Atlas.

El modelo base es Qwen3.5-2B (2,27B parametros declarados, 1.881.825.088 parametros reales en safetensors), con licencia Apache-2.0. El ajuste se realizo mediante QLoRA (4-bit NF4, LoRA r=16, alpha=32) sobre las proyecciones del modelo de lenguaje, con el tower de vision congelado, seguido de una ronda de DPO. El objetivo no es aportar conocimiento nuevo, sino ensenar un formato de respuesta extractivo, con citas verificables y abstencion controlada.

Su relevancia actual radica en el nicho: lectura aumentada offline en dispositivos de gama baja, con requisitos estrictos de fidelidad (no inventar pasos de primeros auxilios, no citar mal, no rechazar cuando la respuesta esta presente). El autor reporta un 70,0% en un dev set de 60 preguntas frente al 36,7% del modelo base, aunque con un margen de ruido amplio declarado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B), ajuste con LoRA sobre proyecciones del LM |
| Parametros totales | 1.881.825.088 (safetensors); el autor declara 2,27B para el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia 2048) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`model-q4_k_m.gguf`, 1.285.207.712 bytes); scripts de entrenamiento en el repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, e incorpora un adaptador LoRA entrenado con QLoRA en 4-bit NF4, r=16, alpha=32, aplicado a las proyecciones del modelo de lenguaje con el tower de vision congelado. El entrenamiento usa perdida solo en la completacion, secuencia de 2048 tokens, 2 epocas y batch efectivo de 16. El dataset SFT consta de 2.528 ejemplos en el formato exacto de `reader_bench` (SYSTEM + INSTRUCTIONS + pasajes numerados + QUESTION), con 102 ejemplos reservados; la mezcla es 1.578 respondibles, 550 no respondibles y 400 parciales. Las fuentes son Wikipedia/Wikivoyage (CC BY-SA 4.0), abstracts de acceso abierto de Europe PMC (CC BY / CC0), EIPs de Ethereum (CC0) y las guias de emergencia de la propia app.

Tras el SFT se aplico una ronda de DPO (beta 0,3, lr 5e-6, 1 epoca, 63 pasos) sobre 1.000 pares de preferencia minados de las respuestas defectuosas del modelo SFT: la opcion elegida es la respuesta extractiva verificada y la rechazada es la respuesta del modelo cuando respondia en lugar de abstenerse o solapaba mal con la respuesta de referencia. El autor declara que las 2.630 filas de entrenamiento fueron verificadas de forma independiente (validez de citas, frase exacta de abstencion, ausencia de numeros no presentes en los pasajes, respuestas literales, maximo 150 palabras) con 0 filas defectuosas. El dev set de 60 preguntas nunca se uso en entrenamiento.

## Capacidades

- Generacion de texto extractiva: responde copiando literalmente frases de los pasajes proporcionados, sin parafrasear ni anadir contenido externo.
- Citacion por pasaje: cada afirmacion factual se marca con referencias `[S1]`...`[S8]`.
- Abstencion controlada: si los pasajes no contienen la respuesta, emite la frase exacta "The saved sources don't say." y se detiene.
- Question answering sobre contexto recuperado (RAG): disenado para el prompt SYSTEM + INSTRUCTIONS + pasajes numerados + QUESTION.
- Modo conversacional basico segun los tags del repo, aunque el uso previsto es de un solo turno por consulta.
- Capacidad multilingue: limitada al ingles segun el campo `language` de la model card.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso con agentes.
- Sin modo thinking documentado ni uso de etiquetas think en el prompt de referencia.

## Casos de uso

- Lectura offline en Android: integrado en la app Field Atlas con llama.cpp sobre un telefono de 6 GB de RAM, responde consultas del usuario usando solo los pasajes guardados, sin conexion a red.
- Primeros auxilios y guias de emergencia: responde exclusivamente con frases literales de las guias incluidas como pasajes, evitando inventar pasos clinicos no documentados.
- Asistente de documentacion tecnica curada: sobre un corpus de EIPs o manuales internos, cita la seccion exacta que respalda cada afirmacion, lo que facilita la auditoria.
- Verificacion de respuestas en RAG: al abstenerse cuando la evidencia es insuficiente, sirve como capa de control para evitar respuestas no fundamentadas en pipelines de recuperacion.
- Resumenes extractivos de abstracts cientificos: con abstracts de Europe PMC como pasajes, extrae frases literales sobre resultados y limita la respuesta a 150 palabras.
- Evaluacion de calidad de recuperacion: la metrica de citas invalidas (0,0% reportado en dev) permite usar el modelo para detectar pasajes irrelevantes en un sistema de retrieval.
- Prototipado rapido en local: al caber en 1,28 GB, permite probar flujos de QA con citas en portatiles modestos o en CI sin GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por el autor sobre el dev set de 60 preguntas (`reader_bench.py`), evaluado el 30 de noviembre de 2026 con llama-server sobre el GGUF Q4_K_M y re-verificado localmente:

| Metrica | Field Atlas Reader | Qwen3.5-2B base |
|---|---|---|
| Dev score (60 preguntas) | 70,0% (42/60) | 36,7% |
| Recall de hechos clave | 81,0% | no disponible |
| Huecos admitidos correctamente | 83,3% | no disponible |
| Falsos rechazos | 0,0% | no disponible |
| Citas invalidas | 0,0% | no disponible |
| Longitud mediana de respuesta | 148 palabras | no disponible |
| Held-out (123 preguntas) | 97,6% | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El propio autor advierte que el dev set de 60 preguntas tiene un ruido aproximado de mas o menos 12 puntos porcentuales y que el conjunto de test sellado consta de 68 preguntas distintas, por lo que la puntuacion de dev no garantiza la del test sellado.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1,3 GB para el archivo Q4_K_M; con overhead de llama.cpp se recomienda al menos 2 GB libres.
- Dispositivos objetivo: telefonos Android con 6 GB de RAM, segun declara el autor.
- GPU de escritorio: cabe holgadamente en cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.); tambien en A100/H100 sin aprovechar su capacidad.
- CPU: viable en inferencia solo-CPU con llama.cpp dado el tamano reducido.
- Opciones de despliegue: llama.cpp (`llama-server -m model-q4_k_m.gguf --temp 0`); no se documentan otros runners (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Field Atlas Reader (este) | 1,88B (2,27B base) | no disponible (entreno 2048) | QA extractivo con citas y abstencion, GGUF para Android | Apache-2.0 | Hugging Face (GGUF) |
| Qwen3.5-2B base | 2,27B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Otros ajustes de QA con citas de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente al modelo base, con 70,0% frente a 36,7% en el dev set del autor. No se dispone de comparaciones con otros modelos de QA extractivo de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Las preguntas de entrenamiento son generadas por plantilla a partir de fuentes enciclopedicas, mas rigidas que las preguntas humanas del dev set; el SFT ensena principalmente el formato (citar cada frase, no rechazar en falso, abstenerse de forma exacta) y no conocimiento nuevo del mundo.
- El dev set tiene solo 60 preguntas (ruido aproximado de mas o menos 12 puntos porcentuales) y el test sellado son 68 preguntas distintas; la puntuacion de dev no garantiza la del test sellado.
- Las respuestas de primeros auxilios son copias literales de las guias incluidas en los pasajes; el modelo no aporta criterio clinico propio y no debe usarse como sustituto de atencion medica.
- Riesgo de alucinacion mitigado por diseno (respuesta extractiva y abstencion), pero no eliminado: el modelo puede fallar al seleccionar el pasaje correcto o citar de forma ambigua.
- Idioma limitado al ingles; no se declara soporte de castellano ni de otros idiomas.
- Uso comercial permitido por Apache-2.0, sin restricciones adicionales declaradas por el autor; conviene verificar la licencia del modelo base Qwen3.5-2B.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones en safetensors del modelo ajustado ni otras precisiones.
- No hay soporte documentado de tool calling ni de razonamiento multi-paso, por lo que no es adecuado como motor de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukhy89/field-atlas-reader-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de la app Field Atlas: https://github.com/0x94t3z/field-atlas
- Bounty de origen (poidh, creador 0x94t3z.eth): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
