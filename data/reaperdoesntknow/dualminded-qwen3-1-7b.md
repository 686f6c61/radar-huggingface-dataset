# reaperdoesntknow/DualMinded-Qwen3-1.7B

## Resumen

DualMinded-Qwen3-1.7B es un modelo de lenguaje de 1.700 millones de parametros (2.031.739.904 parametros totales segun los metadatos del Hub) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se construye sobre Qwen3-1.7B y propone una arquitectura de "doble cognicion": el mismo conjunto de pesos se condiciona mediante etiquetas estructurales para emitir primero un razonamiento libre, despues una autocrítica adversarial y finalmente una respuesta sintetizada.

La innovacion principal es el bucle cognitivo de tres fases (exploracion, examen y respuesta) implementado sin parametros adicionales ni enrutadores: se logra mediante generacion condicionada por rol sobre pesos compartidos. El entrenamiento combina destilacion de conocimiento multi-profesor desde Qwen3-30B-A3B (Instruct, Thinking y Coder), una fase de refinamiento DISC basada en calculo de discrepancia y una fase final de SFT supervisado con trazas de razonamiento de Opus 4.6.

Es relevante para desarrolladores e investigadores que trabajan en despliegues en el borde (edge) con presupuesto de VRAM reducido pero necesitan razonamiento estructurado y verificable. El modelo se distribuye con licencia Apache 2.0 y tiene versiones cuantizadas GGUF y paquete Ollama, lo que facilita su ejecucion en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (autoregresivo, decoder-only), con generacion condicionada por rol para el bucle explore/examine/response |
| Parametros totales | 2.031.739.904 (aproximadamente 1.7B nominales) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 2048) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (disponibles en la variante GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo cuantizado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B, un transformer autoregresivo estandar. Lo distintivo es su cascada de entrenamiento en cuatro etapas. La primera es una destilacion multi-profesor desde tres variantes de Qwen3-30B-A3B (Instruct, Thinking y Coder) hacia Qwen3-1.7B, con destilacion ponderada por pruebas y una amplificacion de 2.25x en la funcion de perdida aplicada a los tokens de razonamiento. La segunda etapa refina el estudiante mediante Discrepancy Calculus (DISC), detectando y preservando fronteras estructurales en la distribucion del profesor. La tercera es la destilacion topologica de conocimiento (TKD) a partir de Qwen3-30B-A3B-Thinking: destilacion en flujo continuo con ventaneado guiado por topologia, descomposicion en variacion acotada (componente suave mas saltos mas deriva), amplificacion de posiciones de salto a 3 sigma y un curriculo de cuatro fases ordenado de facil a dificil.

La cuarta etapa es un ajuste supervisado (SFT) sobre el dataset Opus-4.6-Reasoning-3000x-filtered, que representa el 50% de los datos de esta fase. La columna `thinking` del dataset se mapea directamente a la etiqueta `explore`; la columna `solution` se divide en `examine` y `response`. La configuracion de entrenamiento reportada incluye: checkpoint base TKD checkpoint-512, longitud maxima de secuencia 2048, tamano de batch 2 con 8 acumulaciones (16 efectivo), tasa de aprendizaje 5e-6 con calendario coseno, 32 pasos de warmup, 1024 pasos maximos, precision BF16 y hardware NVIDIA H100.

El autor describe el fenomeno de "ghost imprinting": la destilacion secuencial desde multiples profesores deja residuos en el espacio de pesos que producen capacidades emergentes ausentes en cualquier profesor individual. Las etiquetas de razonamiento internas se denominan `explore`, `examine` y `response` (el autor las denomina etiquetas think en su descripcion de la columna `thinking`).

## Capacidades

- Generacion de texto en ingles con modo de razonamiento extendido.
- Autocrítica adversarial integrada: el modelo detecta errores en su propio razonamiento durante la fase `examine` y los corrige antes de responder.
- Derivacion y especulacion creativa durante la fase `explore`.
- Razonamiento estructurado y pruebas formales (la variante DualMind, entrenada con LogicInference_OA, se orienta a logica formal; esta variante DualMinded se orienta a razonamiento extendido y derivacion creativa).
- Generacion de codigo heredada de la destilacion desde Qwen3-30B-A3B-Coder.
- Conversacion multi-turno (pipeline tag: conversational / text-generation).
- Capacidades emergentes documentadas por el autor de forma anecdótica (por ejemplo, contenido literario a partir de datos de fisica).
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.
- No se documenta soporte multilingue: solo ingles.

## Casos de uso

- Razonamiento matematico verificado: el bucle de tres fases permite que el modelo explore una derivacion, detecte errores en su propia exposicion y produzca una respuesta limpia, util en asistentes de algebra y calculo donde la trazabilidad del razonamiento importa.
- Generacion de codigo con revisión interna: al estar destilado desde Qwen3-30B-A3B-Coder, puede integrarse en flujos de generacion de codigo donde la fase `examine` actua como revision adversarial antes de emitir el parche final.
- Sistemas de soporte tecnico conversacional en ingles: el pipeline de text-generation lo hace apto para bots multi-turno simples, siempre que el contexto requerido no supere la ventana efectiva del modelo.
- Prototipado en hardware de consumo: con las cuantizaciones GGUF Q4_K_M y Q5_K_M y el paquete Ollama disponible, un desarrollador individual puede evaluar razonamiento estructurado en una GPU de consumo o incluso en CPU.
- Educacion y tutoria de logica y demostraciones: la separacion explicita entre exploracion y critica facilita mostrar al estudiante el proceso de pensamiento y sus correcciones.
- Investigacion en destilacion de conocimiento: el modelo sirve como caso de estudio reproducible de las tecnicas DISC y TKD descritas en los papers del autor.
- Generacion de contenido con razonamiento previo: la fase `explore` permite derivaciones largas antes de emitir una respuesta concisa, util en tareas de escritura analítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/F16: aproximadamente 4.1 GB solo de pesos (el repositorio pesa 4.1 GB), mas margen para la cache KV; con 8-12 GB de VRAM se opera con holgura en contexto corto.
- Cuantizacion GGUF Q4_K_M: reduce el peso a un rango aproximado de 1-1.2 GB, apto para GPU de 4-6 GB o inferencia en CPU.
- Cuantizacion GGUF Q8_0 y Q5_K_M: peso aproximado de 2 GB, adecuado para GPUs de consumo de 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para F16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante). En una RTX 4090, A100 o H100 se ejecuta con amplio margen y permite mayor longitud de contexto y batches mayores.
- Cabe en GPU de consumo: si, en todas las tarjetas con 6-8 GB o mas usando cuantizacion Q4_K_M o Q5_K_M.
- Opciones de despliegue: transformers (ejemplo en la model card con AutoModelForCausalLM y bfloat16), llama.cpp a traves de los GGUF, Ollama (`ollama run reaperdoesntrun/DualMinded-1.7B`), y cualquier servidor compatible con safetensors como vLLM o TGI (no se documenta su validacion en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B | 2.03B | No disponible | Razonamiento en tres fases via destilacion multi-profesor | Apache 2.0 | HF safetensors, GGUF, Ollama |
| Qwen3-1.7B (base original) | 1.7B nominales | No disponible | Modelo generalista con modos think/no-think | Apache 2.0 | HF oficial |
| DualMind (variante del mismo autor) | ~1.7B | No disponible | Razonamiento sobre LogicInference_OA, logica formal | Apache 2.0 | HF |

Comparado con Qwen3-1.7B original, DualMinded anade el bucle explicito de autocrítica y la destilacion desde modelos de 30B, a costa de un enfoque mas especializado en trazas de razonamiento de Opus 4.6 y sin evaluación publica de benchmarks. Frente a DualMind, la diferencia es el dataset de SFT (Opus-4.6-Reasoning frente a LogicInference_OA) y el checkpoint de partida (TKD checkpoint-512 frente al TKD final). No se dispone de datos de rendimiento cuantitativos para establecer comparaciones numericas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay declaracion de capacidades multilingues.
- No se han publicado benchmarks; no es posible validar el rendimiento frente a Qwen3-1.7B ni medir la alucinacion de forma objetiva.
- Riesgo de alucinacion inherente a modelos de 1.7B parametros, agravado por la fase de exploracion libre que puede "especular" sin anclaje.
- El contexto efectivo de entrenamiento es 2048 tokens; las aplicaciones que requieran ventanas largas deben verificarse empiricamente.
- El fenomeno de "ghost imprinting" descrito por el autor es anecdótico y no esta correlacionado con evaluaciones controladas; no debe asumirse como garantia de capacidades emergentes.
- Los papers citados (DOI 10.57967/hf/8184 y 10.57967/hf/8165) son de la propia entidad; algunos (CIx, 2026) son prepublicaciones sin revisión externa disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validar comportamiento en produccion es del desplegador.
- El ejemplo de uso no especifica manejo de errores ni truncamiento de la fase `examine`, lo que puede producir respuestas incompletas si el presupuesto de tokens es insuficiente.

## Enlaces

- Modelo Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Version GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Metodologia (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy — DOI https://doi.org/10.57967/hf/8184
- Paper 1 "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset de SFT: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset auxiliar: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Ollama: `ollama run reaperdoesntrun/DualMinded-1.7B`
