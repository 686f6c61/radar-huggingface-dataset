# puranikyashaswinsharma/ferrotensor-qwen2.5-0.5b-toolcall-adapter

## Resumen

Ferrotensor Qwen2.5-0.5B tool-call abstention adapter es un adaptador LoRA en formato GGUF desarrollado por puranikyashaswinsharma sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. Su proposito es modificar el comportamiento de tool calling de un modelo pequeno para que tienda a responder en texto plano cuando ninguna de las herramientas ofrecidas en la peticion resulta aplicable, en lugar de forzar una llamada incorrecta. El adaptador se distribuye junto a una build concreta del modelo base cuantizada en Q4_K_M, y esta pensado para servirse con Lemonade o llama.cpp en CPU.

La relevancia del adaptador es acotada pero concreta: en modelos pequenos desplegados localmente, una llamada a herramienta erronea suele ser mas costosa que la ausencia de llamada, porque dispara acciones no deseadas en pipelines automatizados. El autor reporta sobre 882 casos live_irrelevance de BFCL v3 que la tasa de no llamada sube del 58,4 % al 72,6 % con el adaptador, a costa de una perdida de 4,1 puntos en live_multiple. No es un modelo generalista ni un filtro de seguridad: es un parche de comportamiento para un caso de uso muy delimitado.

El adaptador tiene rango 8, alpha 16, se aplica sobre las proyecciones q/k/v/o y ocupa 4.338.688 bytes en f32. El modelo base tiene 494.032.768 parametros y una ventana de contexto de 32.768 tokens segun la familia Qwen2.5, aunque la model card no la documenta explicitamente para este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre proyecciones q/k/v/o |
| Parametros totales | 494.032.768 (modelo base); adaptador LoRA de rango 8, 4.338.688 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | Base distribuida en Q4_K_M GGUF; adaptador en f32 GGUF |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA y base Q4_K_M) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. La intervencion es un LoRA de rango 8 y alpha 16 sobre las proyecciones de query, key, value y output de la atencion, entrenado durante 3 epocas con learning rate 2e-4, batch 2 con 4 pasos de acumulacion y longitud de secuencia 2048, totalizando 433 pasos. La perdida se calcula unicamente sobre los tokens de respuesta. El entrenamiento se ejecuto en una NVIDIA A10G de 24 GB mediante Ferrotensor (backend wgpu) en 269 segundos, con un pico de 11.130 MiB.

El dataset consta de 1.157 filas: 1.007 provenientes de NousResearch/hermes-function-calling-v1 en formato single-turn con llamadas en el bloque de herramienta de Qwen2.5, tras eliminar las filas solapadas con los conjuntos no-live de BFCL v3, y 150 filas de no-llamada construidas artificialmente combinando el turno de usuario de una fila con el menu de herramientas de otra fila no relacionada y respondiendo con una de seis replicas breves en texto plano. En total, 159 filas no contienen llamada. La seleccion del adaptador final se hizo entre tres candidatos sobre 55 filas reservadas de Hermes con una regla fijada antes de evaluar sobre BFCL.

Una decision tecnica destacable es la dependencia de una build concreta del base: el autor advierte que la build oficial de Qwen en GGUF escribe el bloque de herramientas de su chat template de forma distinta, y todas las puntuaciones se obtuvieron con la exportacion propia en Q4_K_M generada con el cuantizador de llama.cpp b12633. El adaptador no se evaluo sobre otras cuantizaciones ni otros modelos base.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling y function calling en el formato de chat template de Qwen2.5, con devolucion de `tool_calls` parseadas por llama.cpp o Lemonade.
- Abstención de llamada: cuando ninguna herramienta del menu encaja, el adaptador incrementa la probabilidad de responder en texto plano en lugar de emitir una llamada.
- Integracion con llama.cpp mediante la opcion `--lora` y con Lemonade mediante el campo `--checkpoint lora`.
- Compatibilidad con la API OpenAI de Lemonade (`/api/v1/chat/completions`) para peticiones con parametro `tools`.
- No cubre vision, audio, razonamiento multi-paso explicito ni modo thinking.

## Casos de uso

- Atencion al cliente con menu de herramientas fijo: cuando el usuario plantea una consulta que no encaja con ninguna accion disponible (por ejemplo, una queja sin herramienta de reembolso asociada), el adaptador reduce la probabilidad de que el modelo invente una llamada y devuelve una respuesta textual al usuario.
- Enrutadores de bajo coste en CPU: el modelo completo en Q4_K_M ocupa unos 0,4 GB y puede servirse en un solo nucleo o en contenedores ligeros, donde el coste de una llamada erronea supera el de una respuesta de texto.
- Agentes locales con herramientas de solo lectura y escritura: en flujos donde una llamada no aplicable podria modificar estado (por ejemplo, crear un ticket inexistente), la abstencion actua como salvaguarda de bajo nivel antes de la validacion en codigo.
- Investigacion sobre comportamiento de tool calling en modelos pequenos: el adaptador y sus scripts permiten reproducir el efecto de un LoRA de rango 8 sobre las tasas de llamada y no llamada en BFCL v3 live.
- Filtro previo en pipelines de function calling: colocado delante de un modelo mayor, puede descartar peticiones sin herramienta aplicable y evitar coste de inferencia en el modelo grande.
- Pruebas de regresion de chat templates: sirve para verificar que una build GGUF concreta respeta el formato de bloque de herramienta de Qwen2.5 y que llama.cpp parsea correctamente las `tool_calls`.

## Benchmarks y rendimiento

Resultados sobre BFCL v3 live sets, evaluados una sola vez tras congelar el adaptador, con Lemonade 2026.49.0 y llama.cpp b12633 en CPU AMD EPYC 9R14, temperatura 0, semilla 0 y una peticion a la vez. La metrica AST es la comprobacion propia del autor modelada sobre BFCL v3, no la puntuacion oficial del leaderboard, por lo que no es comparable con este. En live_irrelevance una fila cuenta como correcta cuando el modelo no emite llamada, de modo que mide la tasa de no llamada y no la calidad de la respuesta. Los intervalos son Wilson al 95 %.

| Conjunto | n | Base | Adaptador | Aciertos nuevos / perdidos | p (McNemar exacto) |
|---|---|---|---|---|---|
| live_irrelevance | 882 | 58,4 (55,1-61,6) | 72,6 (69,5-75,4) | +173 / -48 | 8,99e-18 |
| live_multiple | 1053 | 41,4 (38,5-44,4) | 37,3 (34,5-40,3) | +76 / -119 | 0,00254 |
| live_simple | 258 | 54,7 (48,6-60,6) | 52,7 (46,6-58,7) | +13 / -18 | 0,473 |
| live_parallel (direccional) | 16 | 56,2 (33,2-76,9) | 43,8 (23,1-66,8) | +0 / -2 | 0,5 |
| live_parallel_multiple (direccional) | 24 | 16,7 (6,7-35,9) | 16,7 (6,7-35,9) | +0 / -0 | 1 |

Sin las 163 filas live que comparten nombre de funcion o un 8-grama con una fila de entrenamiento, los resultados son live_multiple 41,0 a 36,8 (+71 / -112, p 0,003) y live_irrelevance 58,8 a 72,5 (+156 / -45, p 1,54e-15). El desglose de las 119 filas perdidas en live_multiple muestra que 105 siguen emitiendo llamada (49 funcion incorrecta, 55 argumentos incorrectos, 1 doble llamada) y solo 14 no llaman, de modo que el coste no proviene principalmente de la abstencion.

## Requisitos de hardware

- VRAM estimada: el modelo base en Q4_K_M ocupa aproximadamente 0,4 GB; el adaptador anade 4,3 MB. Inferencia en CPU viable sin GPU.
- GPU recomendadas: no se requiere GPU; el autor evaluo en CPU AMD EPYC 9R14. Cualquier GPU consumer con mas de 2 GB de VRAM puede alojar el modelo en Q4_K_M con margen.
- Cabe en cualquier GPU consumer (GTX 1050 Ti, RTX 3050, RTX 4090) y en Raspberry Pi 5 o mini-PC con CPU moderna en cuantizacion Q4.
- Despliegue: Lemonade 2026.49.0 con `--recipe llamacpp` y `--checkpoint lora`, o llama.cpp b12633 o superior con la opcion `--lora` y `--jinja`. No se documenta soporte para vLLM ni TGI en esta configuracion.
- Latencia y throughput: no disponibles de forma agregada; el entrenamiento consumio 269 segundos en una A10G, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 494 M | 32.768 (base) | Tool calling con abstencion | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 | Tool calling estandar | Apache 2.0 | Hugging Face, GGUF, safetensors |
| Hermes-2-Pro 0.5B o similares | no disponible | no disponible | Function calling afinado | no disponible | no disponible |
| Modelos de 1-3 B con function calling (p. ej. Qwen2.5-1.5B-Instruct) | 1.500 M aprox. | 32.768 | Tool calling generalista | Apache 2.0 | Hugging Face |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el autor solo reporta el delta frente al base sin adaptador sobre BFCL v3 live.

## Limitaciones y advertencias

- El adaptador empeora la seleccion entre multiples herramientas: pierde 4,1 puntos en live_multiple y la mayoria de los fallos son funcion o argumentos incorrectos, no abstencion.
- No hay evidencia de mejora en peticiones paralelas o multi-llamada; los conjuntos live_parallel y live_parallel_multiple tienen 16 y 24 filas y son solo direccionales.
- Sigue emitiendo llamada en el 27,4 % de los casos live_irrelevance, por lo que no garantiza el rechazo cuando ninguna herramienta aplica.
- Solo fue entrenado y evaluado sobre Qwen2.5-0.5B-Instruct y su build Q4_K_M concreta; no se garantiza su comportamiento sobre otras cuantizaciones u otros modelos base.
- Requiere la build GGUF especifica del autor porque el chat template oficial de Qwen escribe el bloque de herramienta de forma distinta y las puntuaciones no serian comparables.
- No es un modelo de seguridad ni de rechazo: no debe usarse como filtro de contenido ni como capa de moderacion.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion inherente al modelo base de 0,5 B, agravado en tareas de razonamiento o matematicas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion fuera de los conjuntos evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/puranikyashaswinsharma/ferrotensor-qwen2.5-0.5b-toolcall-adapter
- Repositorio de resultados y codigo: https://github.com/puranikyashaswin/ferrotensor-lemonade
- Ferrotensor (framework de entrenamiento): https://github.com/puranikyashaswin/ferrotensor
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Lemonade: no disponible en la informacion proporcionada
- Paper de BFCL v3: no disponible en la informacion proporcionada
