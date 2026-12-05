# netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16

## Resumen

Qwen3.8-27B-hermes-adapted-MLX-bf16 es una conversion al framework MLX de Apple Silicon del modelo Qwen3.8-27B (revision 3756181) fusionado con el adaptador LoRA `harness-hub/Qwen3.8-27B-hermes-adapted` (revision 09fb741). Lo publica el usuario `netprojects` y esta pensado para ejecutarse de forma nativa en Macs con chip Apple (M1/M2/M3/M4), incluyendo el codificador de vision y la capa MTP de Qwen. El resultado es un modelo multimodal image-text-to-text de 27.781 millones de parametros en precision bf16, con un repositorio de 55,6 GB.

El interes del modelo reside en el adaptador: `harness-hub` entreno ese LoRA con aprendizaje por refuerzo (AsyncGRPO sobre TRL, rango 32, alpha 64, checkpoint en el paso 160 de 1000) para convertirlo en el motor detras de Hermes Agent en tareas de ingenieria de software y terminal. Segun los datos publicados por el autor del adaptador, con el modo thinking desactivado, SWE-bench Pro (hard 51) sube del 29,4 % al 43,1 % y Terminal-Bench 2.1 del 44,7 % al 58,8 % respecto al modelo base, usando menos del 40 % de los turnos y aproximadamente la mitad de tokens generados.

Esta build concreta es la referencia bf16 de una familia de cuantizaciones MLX (2.5, 3, 4, 6 y 8 bits, mas un adaptador LoRA suelto). Esta pensada para Macs de 96 GB o mas de memoria unificada; para equipos mas modestos el autor recomienda la variante de 6 bits (23,1 GB). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capa MTP (multi-token prediction), base Qwen3.8-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; Hermes Agent requiere al menos 64.000 tokens |
| Tipos de cuantizacion | bf16 (esta build); familia completa: 2.5, 3, 4, 6 y 8 bits MLX, mas adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-vlm) |
| Tamano del repositorio | 55,6 GB |
| Memoria pico (prompt de 8K tokens) | 53,4 GB |
| Memoria de Mac sugerida | 96 GB o mas |
| Modelo base | harness-hub/Qwen3.8-27B-hermes-adapted (sobre Qwen/Qwen3.8-27B) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer multimodal que procesa texto e imagen (pipeline image-text-to-text) e incluye una capa MTP de prediccion multi-token, preservada en la conversion a MLX. Sobre ese modelo base, `harness-hub` entreno un adaptador LoRA de rango 32 y alpha 64 mediante aprendizaje por refuerzo con AsyncGRPO integrado en TRL, con un total de 1000 pasos planificados y checkpoint publicado en el paso 160. El objetivo del entrenamiento era optimizar el comportamiento como agente de terminal y de ingenieria de software dentro de Hermes Agent. La fusion del adaptador con el modelo base y la conversion a MLX (incluido el codificador de vision) las realiza `netprojects` con mlx-vlm.

El detalle de la composicion del dataset de entrenamiento, el numero de tokens vistos o si hubo fases adicionales de RLHF/DPO no esta disponible en la informacion proporcionada; el autor remite a la model card del adaptador original para el metodo y los datos completos. La innovacion practica mas relevante es el ajuste por refuerzo orientado a eficiencia agentica: segun los resultados publicados, el modelo resuelve las mismas tareas que el base con muchos menos turnos y tokens, y con thinking desactivado iguala al base con thinking a maximo esfuerzo (xhigh) generando entre 3,5 y 4,4 veces menos tokens.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text, codificador de vision incluido en la conversion MLX).
- Agente de codigo y terminal: entrenado especificamente para tareas de ingenieria de software (SWE-bench Pro, Terminal-Bench).
- Ejecucion de tareas agente multi-paso dentro de Hermes Agent (inspeccion de repositorios, diagnostico de fallos de tests, aplicacion de parches).
- Modo thinking configurable mediante parametros de plantilla de chat (`enable_thinking`); el adaptador fue entrenado y evaluado con thinking desactivado.
- Prediccion multi-token (capa MTP) heredada del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada, aunque el uso como agente en Hermes Agent implica interaccion con herramientas.

## Casos de uso

- Reparacion de tests fallidos en local: con `hermes chat -q` el modelo inspecciona el repositorio, localiza la causa de un fallo en un fichero de tests y aplica el parche, que es exactamente el escenario para el que se entreno el adaptador (mejora publicada de 29,4 % a 43,1 % en SWE-bench Pro hard 51).
- Automatizacion de tareas de terminal: el modelo puede encadenar comandos y diagnosticar salidas de shell en un Mac, aprovechando su ajuste sobre Terminal-Bench 2.1 (44,7 % a 58,8 %) y su menor consumo de turnos frente al base.
- Desarrollo asistido en estaciones de trabajo Apple Silicon: servir el modelo con `mlx_lm.server` en el puerto 8000 y conectarlo como proveedor OpenAI-compatible a editores o clientes locales, sin depender de la nube.
- Analisis de capturas y diagramas tecnicos: al ser image-text-to-text, puede recibir imagenes (capturas de errores, diagramas de arquitectura) junto al texto en flujos de depuracion.
- Agente de codigo con presupuesto de tokens ajustado: gracias a la eficiencia medida (aproximadamente 2 veces menos tokens generados y 3,5-4,4 veces menos con thinking off frente al base con xhigh), es adecuado para sesiones largas donde el coste por token importa.
- Evaluacion e investigacion de RL para agentes: el checkpoint intermedio (paso 160 de 1000) y el adaptador LoRA publicado permiten reproducir y comparar el efecto del entrenamiento por refuerzo sobre un Qwen3.8-27B.
- Despliegue de referencia para validar cuantizaciones: esta build bf16 sirve como linea base para medir la fidelidad de las variantes de 2,5 a 8 bits (por ejemplo, 98,5 % de mismo siguiente token en 6 bits).

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (bajo Hermes Agent, thinking desactivado), comparando el modelo adaptado con el base:

| Benchmark | Modelo base | Adaptado (hermes) |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 43,1 % |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % |

Fidelidad de las cuantizaciones de la familia (frente a esta build bf16):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt 8K | Mac sugerido |
|---|---|---|---|---|---|---|
| 6 bits (recomendada) | 23,1 GB | 98,5 % | 0,0015 | 46/50 | 23,4 GB | 36 GB+ |
| 8 bits | 30,0 GB | 99,2 % | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| 4 bits | 16,3 GB | 96,1 % | 0,0192 | 43/50 | 17,1 GB | 32 GB+ |
| 3 bits | 13,8 GB | 91,7 % | 0,0824 | 45/50 | 14,6 GB | 24 GB+ |
| 2,5 bits | 11,8 GB | 85,4 % | 0,2461 | 44/50 | 13,8 GB | 24 GB+ |
| bf16 (esta build) | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks generales para esta build.

## Requisitos de hardware

- Memoria unificada: 96 GB o mas para esta build bf16; memoria pico medida de 53,4 GB con un prompt de 8K tokens.
- Hardware: exclusivamente Apple Silicon (M1/M2/M3/M4); no es utilizable en GPU NVIDIA ni en CPU x86 con este formato.
- No cabe en Macs de 16, 24, 32, 48 o 64 GB; para esos equipos el autor ofrece variantes de 2,5 a 8 bits (de 11,8 a 30,0 GB) y equivalentes GGUF (IQ2_M a Q8_0).
- Despliegue: `mlx-lm` (servidor OpenAI-compatible con `mlx_lm.server`, version >= 0.32.2), `mlx-vlm` para la parte multimodal y LM Studio con backend MLX. No aplica vLLM, TGI ni llama.cpp para este repositorio concreto (existe una familia GGUF aparte para llama.cpp/Ollama).
- Contexto minimo para Hermes Agent: 64.000 tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (bf16 MLX) | 27,78 B | no disponible (>= 64K para Hermes Agent) | Agente de codigo/terminal + vision, RL | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B (base) | 27,78 B (mismo tamano) | no disponible | Modelo general multimodal | no disponible en la informacion | Hugging Face |
| Variantes MLX de 6 bits / GGUF Q4_K_M de la misma familia | 27,78 B | no disponible | Misma tarea, menor memoria | Apache 2.0 | Hugging Face |

La comparacion mas directa es con el modelo base sin adaptar: mismo tamano y arquitectura, pero peor rendimiento agentico segun los datos del autor (29,4 % frente a 43,1 % en SWE-bench Pro hard 51). No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA sin reconversion.
- El adaptador se entreno y evaluo con thinking desactivado; el autor recomienda mantenerlo apagado. Usarlo con thinking activado puede degradar el comportamiento esperado.
- El checkpoint del LoRA corresponde al paso 160 de 1000 planificados: es un ajuste parcial, no el resultado de un entrenamiento completo.
- Los benchmarks publicados (SWE-bench Pro, Terminal-Bench) los reporta el autor del adaptador; no se han verificado de forma independiente en la informacion disponible.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; cabe esperar los del modelo base Qwen3.8-27B, no documentados aqui.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingue optimo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador original antes de desplegarlo en produccion.
- El modelo requiere al menos 64.000 tokens de contexto para Hermes Agent, lo que limita su uso en Macs con menos memoria incluso en cuantizaciones bajas.
- Repositorio de 55,6 GB: la descarga y el almacenamiento son costosos; para la mayoria de usos la variante de 6 bits ofrece mejor relacion tamano/fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MLX 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Variante MLX 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Variante MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Variante MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- Variante MLX 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Familia GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Repositorio de Hermes Agent: https://github.com/NousResearch/hermes-agent
- Perfil del autor: https://huggingface.co/netprojects
