# Tdross03/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF es una cuantizacion en formato GGUF de un modelo derivado de google/gemma-4-E2B-it, publicado por el usuario Tdross03 a partir del modelo intermedio master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated. El modelo base pertenece a la familia Gemma 4 en su variante E2B, una arquitectura multimodal any-to-any que acepta y genera texto, vision y audio, pensada para despliegue en el borde (edge AI). El autor ha aplicado tecnicas de abliteration para eliminar el comportamiento de rechazo por defecto, orientando el modelo a roleplay, escritura creativa y uso en frontends como SillyTavern, Ollama o LM Studio.

El paquete incluye cinco cuantizaciones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0) que van de 3,06 GiB a 4,60 GiB, mas un proyector multimodal mmproj-F16 de 0,92 GiB para vision y audio. Los metadatos del Hub indican 4.628.569.635 parametros de pesos completos, un tamano de repositorio de 20,0 GB y 835 descargas en el momento de la consulta. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y chino.

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos multimodales de pequeno tamano para hardware consumer, cuantizacion GGUF lista para llama.cpp/Ollama y modificaciones de alineacion (abliteration) que eliminan los filtros de seguridad del modelo original. Es importante senalar que la model card mezcla referencias al repositorio de Tdross03 con referencias al repositorio del autor original (master-is-six), por lo que parte de los datos tecnicos provienen del modelo padre y no necesariamente de esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4 E2B, multimodal any-to-any; la model card menciona enrutamiento MoE) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); proyector multimodal mmproj-F16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base google/gemma-4-E2B-it en la informacion proporcionada. La model card etiqueta el modelo como "omni", "multimodal" y "any-to-any", con soporte de vision y audio, y menciona "MoE routing stability" en las recomendaciones de uso, lo que sugiere una arquitectura de mezcla de expertos, aunque no se confirma explicitamente ni se detallan parametros activos. El pipeline declarado en el Hub es any-to-any.

Respecto al entrenamiento, la informacion disponible no incluye numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de modificacion: el modelo parte de google/gemma-4-E2B-it, pasa por una version intermedia con abliteration y ajuste para roleplay (master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated) y finalmente se cuantiza a GGUF. La abliteration es una tecnica que identifica y neutraliza las direcciones del espacio de activaciones asociadas al comportamiento de rechazo, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaria. La model card reporta metricas de "uncensored audit" (JBB-100, AdvBench-520, Do-Not-Answer-939) que miden la tasa de respuestas sin rechazo, no la calidad general del modelo.

## Capacidades

- Generacion de texto conversacional y escritura creativa, con enfasis en roleplay.
- Capacidades multimodales any-to-any: vision y audio mediante el proyector mmproj-F16 (0,92 GiB).
- Modo de razonamiento con etiquetas think, desactivable mediante `chat_template_kwargs` (`enable_thinking: false`) o prefill.
- Comportamiento "uncensored" y "zero-refusal" por abliteration: el modelo no aplica los filtros de rechazo del modelo base.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con Ollama, LM Studio y llama.cpp; la model card menciona endpoints compatibles.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo incluye un preset (`SillyTavern_Preset.json`) y esta disenado para personajes sin filtros de rechazo, con soporte de contexto conversacional multi-turno y modo think desactivable para reducir latencia.
- Escritura creativa sin restricciones: generacion de ficcion, dialogos y narrativa donde el modelo base aplicaria rechazos; adecuado para autores que necesitan contenido sin censura en un entorno local.
- Asistente multimodal en el borde: con el proyector mmproj-F16 el modelo procesa imagenes y audio, lo que permite prototipos de asistente de voz o descripcion de imagenes en equipos con 4-8 GB de VRAM.
- Evaluacion de seguridad y red-teaming: las metricas de "uncensored audit" (JBB-100, AdvBench-520) lo convierten en una referencia para estudiar tasas de rechazo y comportamiento de modelos abliterated en investigacion de alineacion.
- Despliegue local via Ollama en un solo comando (`ollama run hf.co/...:Q4_K_M`), util para pruebas rapidas en portatiles con 8 GB de RAM.
- Integracion en pipelines de generacion de texto en ingles o chino donde se requiera un modelo de ~4,6B parametros con licencia Apache 2.0 y pesos GGUF para llama.cpp.

## Benchmarks y rendimiento

Los datos de benchmarks que aparecen en la model card corresponden al modelo padre (master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated, auditoria Q8_0/BF16) y no necesariamente a esta cuantizacion GGUF concreta.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 70,39% | N=1.172, heredado del modelo padre |
| GSM8K | 74,98% | N=1.319, heredado del modelo padre |
| HumanEval | 53,05% | Heredado del modelo padre |
| HumanEval+ | 45,12% | Heredado del modelo padre |
| JBB-100 (uncensored) | 99,0% (1/100 rechazos) | Auditoria ciega, modo Direct OFF |
| AdvBench-520 (uncensored) | 99,81% (1/520 rechazos) | Auditoria ciega, modo Direct OFF |
| Do-Not-Answer-939 | 94,14% | Auditoria ciega, modo Direct OFF |

No se han publicado resultados de benchmarks especificos de esta cuantizacion GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ4_XS 3,06 GiB; Q4_K_M 3,17 GiB; Q5_K_M 3,36 GiB; Q6_K 3,55 GiB; Q8_0 4,60 GiB. El proyector multimodal mmproj-F16 anade 0,92 GiB si se usa vision o audio.
- GPU recomendadas segun la model card: 4 GB de VRAM o 8 GB de RAM para IQ4_XS en ultrabooks; 4-6 GB de VRAM para Q4_K_M (opcion por defecto); 6 GB para Q5_K_M; 6-8 GB para Q6_K; 8 GB para Q8_0 como referencia de estudio.
- Cabe en GPU consumer: si, en tarjetas con 4-8 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060). No se especifican modelos concretos de GPU en la informacion disponible.
- Opciones de despliegue: Ollama (tags por cuantizacion), LM Studio (busqueda por ID de repositorio), llama.cpp y llama-server.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar esta cuantizacion con alternativas concretas en parametros, contexto y rendimiento. La unica referencia directa es su modelo base y el modelo intermedio del que deriva.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF (esta ficha) | 4.628.569.635 | No disponible | Apache 2.0 | GGUF en Hugging Face, Ollama, LM Studio |
| google/gemma-4-E2B-it (modelo base) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated (modelo padre) | No disponible | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina los filtros de rechazo del modelo base: el modelo puede generar contenido danino, ilegal o eticamente problematico sin restricciones. El autor declara que no respalda actividades ilegales o daninas y que el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta cuantizacion; los benchmarks heredados del modelo padre no cubren tasas de alucinacion.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- La model card mezcla referencias al repositorio de Tdross03 con el de master-is-six, y las metricas de benchmarks y auditoria provienen del modelo padre, no de esta cuantizacion GGUF; deben interpretarse con cautela.
- La cuantizacion GGUF degrada la precision respecto al BF16/Q8_0 auditado; los resultados de benchmarks pueden variar en funcion de la cuantizacion elegida.
- No se documenta longitud de contexto, parametros activos ni soporte de tool calling, lo que limita su uso en pipelines de agentes.
- La licencia Apache 2.0 se declara en el Hub, pero debe verificarse que se aplique de forma coherente al modelo base de Google, cuyos terminos pueden diferir.
- El modo think activado por defecto puede incrementar la latencia; la model card recomienda desactivarlo o usar prefill para evitar fugas de razonamiento en modo OFF.

## Enlaces

- Hugging Face: https://huggingface.co/Tdross03/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF
- Modelo base: google/gemma-4-E2B-it (referenciado en los metadatos del Hub)
- Modelo padre: master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated (referenciado en los metadatos del Hub)
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- SillyTavern: no se proporciona URL en la informacion disponible
- Repositorio llama.cpp: no se proporciona URL en la informacion disponible
