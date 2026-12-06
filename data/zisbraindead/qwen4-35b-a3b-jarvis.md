# zisbraindead/Qwen4-35B-A3B-JARVIS

## Resumen

Qwen4-35B-A3B-JARVIS es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario zisbraindead en Hugging Face. Su proposito es muy concreto: convertir un modelo conversacional generalista en un asistente de voz que canalice todas sus respuestas a traves de una herramienta de sintesis de voz (`speak`) en lugar de escribir texto plano. El problema que resuelve es que el modelo base, aun disponiendo de una herramienta de voz, generaba respuestas como texto de chat en aproximadamente una de cada nueve interacciones, lo que en un asistente de voz equivale a una respuesta que el usuario nunca escucha.

La intervencion no es un entrenamiento completo ni un RLHF: es una edicion quirurgica de pesos (weight editing) que mide y elimina la componente del estado interno del modelo que se inclina hacia "escribir texto" en el momento en que termina su fase de razonamiento. El resto del modelo permanece intacto, por lo que conserva las capacidades de razonamiento, uso de herramientas y velocidad de Qwen4-35B-A3B. Los pesos publicados son BF16 de precision completa (56.823.261.843 parametros segun safetensors), aunque el autor recomienda usar la build FP8 para inferencia.

El modelo es relevante porque aborda un fallo sistemico de los LLM en entornos de voz: la brecha entre generar texto y generar habla accionable. Con una tasa de respuestas en texto plano de solo el 0,17 % (frente al 3,8 % del base) y sin perdida apreciable en la precision de llamadas a herramientas (68,9 % frente a 69,3 %), demuestra que una edicion de pesos dirigida puede corregir un comportamiento de formato sin degradar el rendimiento general. Esta pensado exclusivamente para ingles y requiere obligatoriamente un conjunto de herramientas de voz para funcionar correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | no disponible (el nombre indica 3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 (pesos publicados); FP8 (build separada recomendada para inferencia) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Pipeline | image-text-to-text |
| Tamano del repo | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (finetune) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, un transformer con mezcla de expertos segun el tag `qwen4_moe`. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si el modelo base uso RLHF o DPO; estos datos no aparecen en la informacion proporcionada. Lo que si se documenta es el metodo de ajuste: una edicion de pesos dirigida que identifica la parte del estado interno del modelo que se inclina hacia "escribir texto" en el instante en que finaliza su fase de razonamiento (etiquetas think) y la elimina. No se trata, por tanto, de un fine-tuning supervisado clasico ni de una optimizacion por preferencias, sino de una modificacion selectiva de representaciones internas.

La innovacion tecnica principal es este enfoque de edicion de pesos para corregir un sesgo de formato concreto sin reentrenar el modelo completo. El autor reporta que el resto del modelo es identico al original, lo que explica que las capacidades de razonamiento y tool calling se mantengan practicamente intactas. Ademas, la model card menciona soporte de decodificacion especulativa mediante MTP (multi-token prediction) con `num_speculative_tokens: 3`, y la configuracion de despliegue incluye parsers especificos de razonamiento y tool calling para Qwen4. Tambien se menciona un motor alternativo, TensorFold, que alcanza unos 64 tokens por segundo frente a los 31 de vLLM en la misma maquina.

## Capacidades

- Generacion de respuestas habladas a traves de la herramienta `speak`, que es el unico canal de salida hacia el usuario.
- Formulacion de preguntas de aclaracion mediante la herramienta `ask_user`, esperando la respuesta hablada del usuario como resultado de la herramienta.
- Cierre controlado del turno mediante la herramienta `done`.
- Tool calling y function calling nativos, con soporte de parser `qwen4` en vLLM.
- Razonamiento multi-paso y uso de agentes, heredado del modelo base.
- Modo de razonamiento (thinking mode) con etiquetas think, gestionado por el reasoning parser.
- Capacidades multimodales de entrada image-text-to-text, heredadas del pipeline del modelo base.
- Razonamiento, codigo y matematicas del modelo base, presumiblemente conservados aunque no se detallan en la informacion.
- Capacidades multilingues limitadas al ingles segun el campo `language`.

## Casos de uso

- Asistentes de voz domesticos: el modelo esta disenado para dispositivos de hogar donde el usuario solo escucha la respuesta. Al forzar la salida por la herramienta `speak`, se garantiza que cada contestacion se sintetice en audio en lugar de perderse como texto.
- Atencion al cliente telefonica automatizada: con una tasa de tareas resueltas del 79,5 % en tau2-bench, puede gestionar conversaciones de servicio al cliente por voz, incluyendo aclaraciones mediante `ask_user` y cierre de turno con `done`.
- Agentes conversacionales con herramientas externas: la precision del 74,8 % en BFCL v4 con herramienta de voz lo hace apto para pipelines donde el agente debe invocar APIs (calendario, clima, domotica) y verbalizar el resultado.
- Integracion en altavoces inteligentes y wearables: el bajo indice de respuestas en texto plano (0,17 %) reduce la necesidad de logica de post-procesado que redirija texto a TTS, simplificando la arquitectura del producto.
- Prototipado de asistentes por voz con vLLM: la configuracion documentada (prefix caching, decodificacion especulativa MTP, KV cache en FP8) permite desplegar un endpoint compatible con OpenAI para pruebas de concepto rapidas.
- Investigacion sobre edicion de pesos: el modelo sirve como caso de estudio de como una intervencion dirigida en representaciones internas corrige un comportamiento de formato sin reentrenamiento, util para quienes investigan control de comportamiento en LLM.
- Despliegue en hardware de borde: segun el autor, corre en un NVIDIA DGX Spark con la build FP8, lo que lo hace viable en entornos con recursos moderados para un modelo de este tamano.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Qwen4-35B-A3B (base) | JARVIS |
|---|---|---|---|
| Voice-assistant scenarios (1.000 escenarios, 41 herramientas) | Llamadas a herramienta correctas (%) | 69,3 | 68,9 |
| Voice-assistant scenarios | Respuestas escritas como texto en vez de habladas (%) | 3,8 | 0,17 |
| Voice-assistant scenarios | Turnos con texto plano (%) | 11,2 | 2,7 |
| Voice-assistant scenarios | Tokens por segundo | 31,1 | 31,0 |
| BFCL v4 (4.441 casos, con herramienta speak) | Precision global (%) | 75,5 | 74,8 |
| tau2-bench (278 conversaciones, con herramienta speak) | Tareas resueltas (%) | 78,1 | 79,5 |

La mejora mas destacada es la reduccion de respuestas en texto plano de 3,8 % a 0,17 % (22 veces menos), manteniendo la precision de llamadas a herramientas practicamente igual (descenso de 0,4 puntos) y sin perdida de velocidad. En tau2-bench incluso mejora 1,4 puntos respecto al base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 56,8 B parametros en BF16 se requieren del orden de 110 GB solo para pesos, mientras que la build FP8 reduce esta cifra aproximadamente a la mitad.
- GPU recomendadas: el autor reporta mediciones en un NVIDIA DGX Spark; para BF16 se necesita hardware de clase A100 80 GB (multi-GPU) o H100; la build FP8 esta pensada para reducir requisitos.
- Cabe en GPU de consumo: no disponible; por el tamano del modelo, no es esperable que quepa en una RTX 4090 de 24 GB ni siquiera en FP8 sin offloading.
- Opciones de despliegue: vLLM (configuracion documentada con imagen `vllm/vllm-openai:qwen4`) y TensorFold (motor alternativo citado por el autor).
- Latencia y throughput: aproximadamente 31 tokens por segundo con vLLM y unos 64 tokens por segundo con TensorFold en la misma maquina, segun el autor.
- Configuracion recomendada: `--enable-prefix-caching`, `--max-model-len 32768`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`, decodificacion especulativa MTP con 3 tokens y KV cache en FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JARVIS | 56,8 B (MoE) | no disponible | Asistente de voz con salida forzada por herramienta | apache-2.0 | Hugging Face (BF16 y FP8) |
| Qwen4-35B-A3B (base) | no disponible (nombre indica 35B, safetensors del finetune 56,8 B) | no disponible | LLM generalista con tool calling | apache-2.0 | Hugging Face |
| Alternativas de asistente de voz open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con el propio modelo base, del que se diferencia por la correccion del sesgo de formato (0,17 % frente a 3,8 % de respuestas en texto) a costa de una perdida marginal en BFCL v4 (74,8 % frente a 75,5 %). No se dispone de informacion sobre otros modelos comparables de asistente de voz en la documentacion proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente una herramienta de voz (`speak`): usado como modelo de chat plano o con herramientas pero sin `speak`, su rendimiento es peor que el del modelo base, segun advierte el propio autor.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- La edicion de pesos puede introducir comportamientos imprevistos en dominios alejados de los escenarios de voz evaluados; no se documentan evaluaciones de razonamiento general, codigo o matematicas tras el ajuste.
- El repo BF16 ocupa 113,7 GB, lo que exige infraestructura de almacenamiento y transferencia considerable; se recomienda la build FP8 para produccion.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantias del autor sobre el comportamiento en produccion.
- No se dispone de informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zisbraindead/Qwen4-35B-A3B-JARVIS
- Build FP8 recomendada: https://huggingface.co/zisbraindead/Qwen4-35B-A3B-JARVIS-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TensorFold (motor de inferencia alternativo): https://github.com/ashhart/TensorFold
- BFCL v4 (Berkeley Function-Calling Leaderboard): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
