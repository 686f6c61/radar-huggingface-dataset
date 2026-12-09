# onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Gyro-Abliterated-GGUF es una variante del modelo Qwen4-35B-A3B en formato GGUF, publicada por el usuario onemunanoyo. Se trata de una edicion "abliterated" del modelo Gyro de AgentionAI, es decir, una version en la que se ha eliminado la direccion de rechazo (refusal direction) mediante una transferencia de edicion BF16 sobre las rejillas de cuantizacion existentes. El modelo base declarado es agentionai/Qwen4-35B-A3B-Gyro-GGUF.

El modelo conserva la arquitectura del Qwen4-35B-A3B original, con 35.896.231.808 parametros totales (segun los datos de safetensors), lo que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parametros activos, deducible del sufijo "A3B" en el nombre. La licencia es Apache 2.0 y el repositorio ocupa 29,1 GB, distribuyendose en dos variantes de cuantizacion: Gyro-M (11,36 GiB) y Gyro-L (15,73 GiB).

La relevancia de esta publicacion es limitada y muy especifica: se dirige a usuarios que ya trabajan con el ecosistema Gyro de AgentionAI y necesitan una version sin rechazo en formato GGUF. El autor advierte explicitamente de que no se ha realizado ninguna evaluacion de comportamiento (incluido XSTest) y de que la perplejidad reportada se midio sobre una muestra corta de WikiText-2, por lo que las garantias de calidad son escasas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deducida del nombre A3B; no confirmada en la model card) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | aproximadamente 3.000 millones (deducido del sufijo A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Gyro-M (11,36 GiB), Gyro-L (15,73 GiB); requiere runtime con soporte de tipos de tensor Gyro y transformada Prism Hadamard |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo, mas alla de indicar que se trata de una edicion "abliterated" transferida sobre las rejillas de cuantizacion del modelo Gyro de AgentionAI. El proceso de abliteracion consiste en identificar la direccion de activacion asociada al rechazo y restarla de los pesos, de modo que el modelo deja de negarse a responder ciertas peticiones. En este caso, la edicion BF16 se transfirio directamente sobre los tensores cuantizados existentes, y los tensores MTP (multi-token prediction) incluidos conservan sus bytes originales del modelo upstream.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El autor indica que la edicion se aplico sobre las cuantizaciones Gyro-M y Gyro-L y que ambos archivos requieren un runtime que soporte los tipos de tensor Gyro y la transformada Prism Hadamard, ademas de una tabla n-gram separada (PLE) como la Q8_0 del repositorio upstream. La evaluacion de perplejidad se realizo con una build de CPU de llama.cpp b12977 con decodificacion Gyro anadida, sobre los primeros cuatro fragmentos de 256 tokens del split de test raw de WikiText-2, puntuando 508 posiciones por modelo y con MTP desactivado.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Al ser una variante abliterated, se espera que genere respuestas sin los rechazos tipicos del modelo alineado original, aunque no se ha verificado con evaluaciones de comportamiento.
- No se documentan capacidades especificas de codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion sobre el comportamiento de un modelo de 35B en formato GGUF, comparando sus respuestas con las del modelo Gyro original.
- Evaluacion de tecnicas de cuantizacion: sirve para analizar como se transfiere una edicion BF16 sobre rejillas de cuantizacion Gyro-M y Gyro-L, midiendo el impacto en perplejidad (+7,09% y +9,79% respectivamente sobre la muestra evaluada).
- Despliegue local en hardware de consumo: con 11,36 GiB (Gyro-M) o 15,73 GiB (Gyro-L), el modelo puede cargarse en GPUs consumer de gama alta con suficiente VRAM, usando llama.cpp con soporte Gyro.
- Experimentacion con decodificacion MTP: los tensores MTP se conservan intactos, lo que permite probar la prediccion multi-token en un runtime compatible.
- Pruebas de robustez conversacional: util para medir como cambia la tasa de rechazo y la calidad de respuesta tras la abliteracion en un modelo conversacional.
- Benchmarking de perplejidad en entornos CPU: el autor documento una metodologia reproducible con llama.cpp b12977 en CPU, util para replicar y comparar resultados.

## Benchmarks y rendimiento

| Variante | PPL upstream | PPL abliterated | Cambio relativo |
|---|---:|---:|---:|
| Gyro-M | 6,8772 | 7,3651 | +7,09% |
| Gyro-L | 6,0486 | 6,6407 | +9,79% |

Medido sobre los primeros cuatro fragmentos de 256 tokens del split de test raw de WikiText-2 (508 posiciones por modelo), con PLE IQ4_NL externo, MTP desactivado y llama.cpp b12977 en CPU. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,4 GiB para Gyro-M y 15,8 GiB para Gyro-L, mas la tabla PLE externa y el overhead del runtime.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPUs consumer de gama alta con 16 GB o mas de VRAM para Gyro-M; Gyro-L requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp con soporte de tipos de tensor Gyro y transformada Prism Hadamard (build b12977 o superior con decodificacion Gyro). No se confirma compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gyro-Abliterated (este) | 35,9B | no disponible | Apache 2.0 | GGUF | Abliterated, requiere runtime Gyro |
| agentionai/Qwen4-35B-A3B-Gyro-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo base, sin abliterar |
| Qwen4-35B-A3B (original) | 35,9B (deducido) | no disponible | no disponible | no disponible | Modelo de referencia sin ediciones |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la perplejidad reportada.

## Limitaciones y advertencias

- El autor advierte de que no se ha ejecutado ninguna evaluacion de comportamiento, incluido XSTest, por lo que no hay garantias sobre la calidad o seguridad de las respuestas.
- La perplejidad se midio sobre una muestra muy corta (508 posiciones), lo que limita la fiabilidad de la comparacion.
- La abliteracion puede degradar la coherencia y aumentar respuestas problematicas o no deseadas; no hay evaluaciones que lo cuantifiquen.
- Requiere un runtime especifico con soporte Gyro y Prism Hadamard, lo que reduce la portabilidad frente a GGUF estandar.
- Necesita una tabla PLE externa (Q8_0 o IQ4_NL) para funcionar correctamente.
- Idiomas soportados y longitud de contexto no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base upstream podria tener condiciones adicionales no reflejadas en esta ficha.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Gyro-Abliterated-GGUF
- Modelo base: https://huggingface.co/agentionai/Qwen4-35B-A3B-Gyro-GGUF
- Repositorio PLE upstream: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
