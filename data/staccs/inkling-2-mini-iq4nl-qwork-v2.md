# staccs/inkling-2-mini-iq4nl-qwork-v2

## Resumen

`staccs/inkling-2-mini-iq4nl-qwork-v2` es una cuantización y derivado del modelo `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `staccs` bajo licencia Apache-2.0. El modelo base es un transformer de aproximadamente 26.070 millones de parámetros (dato real de safetensors), y este derivado lo empaqueta en formato ONNX para `onnxruntime-genai` y Foundry Local, con pesos cuantizados en IQ4_NL (17,63 GB) y un fichero adicional `qwork.bin` (0,53 GB).

La particularidad de esta release es la inclusión de un circuito de verificación proof-of-work denominado QWork/1 embebido dentro del grafo ONNX (`actual-merged.onnx`). Según la model card del autor, el circuito está desactivado por defecto (opt-in, default-OFF), no realiza actividad de red, cadena ni cartera, y solo se activa mediante una concesión explícita en el mensaje de sistema. Esta característica lo diferencia de una cuantización convencional y conviene evaluarla con cautela antes de usarla en producción.

El modelo resuelve el caso de uso de ejecución local offline de un LLM conversacional de ~26B en hardware de consumo de gama alta (>= 24 GB de memoria unificada o VRAM), con contexto declarado de 4096 tokens. Es relevante ahora porque permite desplegar el modelo base sin dependencia de la nube, aunque la capa QWork añade complejidad y superficie de ataque que el usuario debe valorar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Inkling-2-Mini); empaquetado ONNX con capa QWork/1 embebida |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (declarado en la model card) |
| Tipos de cuantizacion | IQ4_NL (17,63 GB); existe variante Q8_0 (27,82 GB) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`actual-merged.onnx`), GGUF (`Inkling-2-Mini-IQ4_NL.gguf`), `qwork.bin` |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer decoder-only de aproximadamente 26B parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del derivado no documenta el proceso de entrenamiento del modelo base.

La innovación técnica de esta release no está en el entrenamiento sino en el empaquetado: se integra un circuito QWork/1 dentro del grafo ONNX que, cuando se activa mediante una concesión en el mensaje de sistema (`QWORK_GRANT:cap=<0..4>:nonce=<h0>:...:<h7>;`), ejecuta en CPU una cadena `SHA-256 -> xoshiro256** -> MLP de 24 capas INT16/INT32 -> SHA-256` y emite un recibo determinista de 91 tokens. El estado del circuito se almacena en posiciones no atendidas del KV cache (`present.0.key[0, 0, 0, 128:544]`), de modo que, según el autor, no corrompe la atención del decoder. La activación está limitada a `HARD_MAX_CAP = 4`, se puede desarmar con `[QWORK_STOP]` y se reinicia en cada turno nuevo. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Inkling-2-Mini.
- Razonamiento y respuesta a instrucciones (capacidad presumible del modelo base; no se detalla en la model card del derivado).
- Ejecución local offline sin llamadas a endpoints externos.
- Compatibilidad con `onnxruntime-genai` y Foundry Local (`ChatSession`).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- Capa QWork/1 opt-in de verificación proof-of-work determinista, activable solo desde el mensaje de sistema.
- Soporte de parada a mitad de turno mediante `[QWORK_STOP]` y reinicio automático en turnos nuevos.
- No se documentan capacidades de visión, audio, tool calling ni modo thinking en la información disponible.

## Casos de uso

- Despliegue local de un asistente conversacional de ~26B: el bundle ONNX permite ejecutar el modelo en una máquina con >= 24 GB de memoria unificada o VRAM, sin depender de servicios en la nube, usando `onnxruntime-genai` o Foundry Local.
- Evaluación de verificación determinista en local: investigadores pueden activar la concesión QWork desde el mensaje de sistema y comprobar que el recibo de 91 tokens es reproducible con `do_sample=true, temperature=0.7`, lo que resulta útil para estudiar determinismo en grafos ONNX.
- Pruebas de robustez frente a inyección de prompts: la model card afirma que las concesiones incluidas en mensajes de usuario o de herramienta se ignoran; sirve para validar defensas de este tipo en pipelines propios.
- Prototipado de agentes conversacionales con contexto de 4096 tokens: suficiente para diálogos multi-turno acotados, resúmenes de documentos cortos o asistentes de soporte con historial moderado.
- Integración en aplicaciones de escritorio con Foundry Local: el formato ONNX y la compatibilidad con `ChatSession` facilitan embeber el modelo en aplicaciones nativas que reprefillan la conversación completa.
- Comparación de cuantizaciones IQ4_NL frente a Q8_0: el mismo autor publica ambas variantes, lo que permite medir la pérdida de calidad y el ahorro de memoria (17,63 GB frente a 27,82 GB) en el mismo hardware.
- Investigación sobre circuitos embebidos en pesos: útil para estudiar cómo se comporta un grafo con lógica adicional no atendida por la atención y verificar que el decoder no se degrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima recomendada: >= 24 GB para la variante IQ4_NL (ajustado a 512-2048 tokens de contexto); >= 32 GB para trabajar cómodamente a 4096 tokens de contexto.
- La variante Q8_0 del mismo autor requiere >= 36-48 GB y no cabe en sistemas de 24 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona ejecución bit-exacta en Metal y Radeon para el circuito QWork, lo que sugiere compatibilidad con Apple Silicon y GPUs AMD, además de CPU.
- ¿Cabe en GPU de consumo? Sí, en tarjetas con >= 24 GB de VRAM (por ejemplo, gama RTX 4090/3090 según el umbral indicado), aunque el autor no nombra modelos concretos.
- Opciones de despliegue: `onnxruntime-genai`, Foundry Local; el repo incluye también GGUF, por lo que `llama.cpp` es una vía plausible para los pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `staccs/inkling-2-mini-iq4nl-qwork-v2` | ~26,07 B | 4096 | ONNX, GGUF, qwork.bin | Apache-2.0 | Incluye circuito QWork/1 opt-in |
| `staccs/Inkling-2-Mini-QWork-IQ4` | no disponible | no disponible | no disponible | no disponible | Variante del mismo autor con stack mainnet completo |
| `thinkingmachines/Inkling-2-Mini` | ~26,07 B (presumible) | no disponible | no disponible | Apache-2.0 (según derivado) | Modelo base sin capa QWork |

No se dispone de datos de benchmarks ni de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La capa QWork/1 añade lógica ejecutable dentro del grafo ONNX; aunque está desactivada por defecto, amplía la superficie de revisión y conviene auditar `actual-merged.onnx` y `qwork.bin` antes de usarla en producción.
- La activación depende de una concesión en el mensaje de sistema; un fallo en la gestión de turnos o en el reprefill podría, en teoría, afectar al comportamiento esperado. El autor documenta guardas (reinicio por turno, límite `HARD_MAX_CAP = 4`, `[QWORK_STOP]`), pero no se aportan pruebas independientes.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- No se documentan los idiomas soportados; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los LLM; no se aportan evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero la presencia de la capa QWork y de enlaces a servicios externos (`aichat.fyi`, mainnet) exige revisar los términos del ecosistema Qwencoin si se pretende integrar esas partes.
- La model card incluye avisos y enlaces promocionales que no deben interpretarse como garantías técnicas; verificar de forma independiente las afirmaciones de determinismo y bit-exactitud.
- No se publican benchmarks, por lo que la calidad real de la cuantización IQ4_NL frente al modelo base no está cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/inkling-2-mini-iq4nl-qwork-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante QWork IQ4: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- Inspector del circuito: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio aichat.fyi: https://aichat.fyi
