# scratchery/GLM-4.7-Flash-OptiQ-2.5bit

## Resumen

GLM-4.7-Flash-OptiQ-2.5bit es una cuantizacion mixta en precision variable del modelo base zai-org/GLM-4.7-Flash (bf16), publicada por el usuario scratchery. El checkpoint emplea la herramienta mlx-optiq (version 0.8.6) para asignar, modulo a modulo, anchos de 2, 3, 4 u 8 bits con tamano de grupo 64, guiados por calibracion. El resultado promedia 3,10 bits por peso: 11,6 GB de cuerpo mas 362 MB de cabeza MTP, frente a los aproximadamente 62 GB del original en bf16.

El modelo conserva la arquitectura MoE ligera del base (`glm4_moe_lite`) y preserva la cabeza de prediccion multi-token (MTP, `model.layers.47`, `num_nextn_predict_layers: 1`) en un fichero sidecar `mtp.safetensors`, lo que permite decodificacion especulativa. El router MoE y las normas permanecen en bf16. Su relevancia practica es que reduce el modelo a un tamano ejecutable en Apple Silicon (MLX) manteniendo una calidad medida de 76,0% en GSM8K-50, muy cerca del 78,0% de la variante OptiQ de 3 bits y muy por encima del 46,0% de una cuantizacion uniforme de 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE ligera (`glm4_moe_lite`) con cabeza MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta OptiQ: 2/3/4/8 bits por modulo, grupo 64, media 3,10 bpw; router y normas en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato afín MLX, cabeceras alineadas a 16 bytes para mmap) + `mtp.safetensors` |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base zai-org/GLM-4.7-Flash en bf16, que no se ha reentrenado: la publicacion es exclusivamente una cuantizacion. La arquitectura es una mezcla de expertos ligera (`glm4_moe_lite`) con 47 capas de cuerpo y una capa adicional MTP. La asignacion de bits por modulo se obtiene con `optiq convert zai-org/GLM-4.7-Flash --target-bits 2.5 --candidate-bits 2,3,4,8 --group-size 64`, con busqueda de rango de baja precision activada por defecto. El mapa de bits por modulo queda registrado en el bloque `quantization` de `config.json` y los metadatos del asignador en `optiq/`.

La cabeza MTP se extrae del mismo base bf16 con la ruta de sanitize y quantize de mlx-lm, usando los anchos asignados a la capa 46 del cuerpo (todos 8 bits); `eh_proj` queda a 4 bits y el router y las normas en bf16. Se omiten `embed_tokens` y `shared_head.head` propios de la cabeza porque son identicos byte a byte a los del cuerpo. El censo de anchos muestra `embed_q`/`unembed_out` uniformes en 8 bits, `q_a_proj` en 8 bits con una capa atipica en 2 bits, `o_proj` mixto 8/4, bancos de expertos enrutados mayoritariamente en 2 bits con dispersos 3/4/8, y expertos compartidos y embeddings en 8 bits. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si el base uso RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva y razonamiento en modo conciso o de bajo razonamiento (segun la configuracion de chat empleada en las pruebas).
- Decodificacion especulativa mediante la cabeza MTP preservada, que puede acelerar la inferencia en MLX.
- Soporte de plantilla de chat (usada en las pruebas GSM8K con 3-shot).
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Tool calling, function calling y comportamiento de agente: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint ocupa 11,4 GB y alcanzo 11,7 GB de pico de memoria en una prueba greedy con mlx-lm, por lo que cabe en equipos con 16 GB o mas de memoria unificada. Es adecuado para ejecutar un modelo MoE grande en portatiles Mac sin GPU dedicada.
- Razonamiento matematico de baja latencia: con 76,0% en GSM8K-50 en modo conciso, sirve para tareas de aritmetica y problemas de varios pasos en entornos donde el modelo de 4 bits (68,0%) no aporta margen suficiente y el espacio es limitado.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP permite experimentar con prediccion multi-token en MLX para reducir latencia en generaciones largas.
- Evaluacion de tecnicas de cuantizacion mixta: es un caso de estudio reproducible (mapa de bits en `config.json`, metadatos en `optiq/`) para comparar asignacion guiada por calibracion frente a cuantizacion uniforme.
- Generacion de texto general en local: la prueba greedy de la secuencia de Fibonacci produjo texto de razonamiento coherente, lo que lo hace apto para asistentes de escritorio y tareas de redaccion sin conexion.
- Despliegue en memoria limitada de un modelo base de 62 GB: al reducirse a 11,4 GB, permite servir el modelo en una sola maquina de consumo, aunque con las advertencias de calidad de la seccion de limitaciones.

## Benchmarks y rendimiento

Prueba GSM8K-50 (50 muestras, 3-shot, plantilla de chat, greedy, modo conciso/bajo razonamiento), ejecutada de forma identica en todos los checkpoints en un M5 Max:

| Checkpoint | ~bpw | Tamano | GSM8K-50 |
|---|---|---|---|
| zai-org/GLM-4.7-Flash (bf16 base) | 16 | ~62 GB | no ejecutado (no cabe) |
| mlx-community/GLM-4.7-Flash-4bit | ~4,5 | ~16 GB | 68,0% |
| scratchery/GLM-4.7-Flash-3bit (uniforme, eliminado) | ~3,4 | 12,4 GB | 46,0% |
| scratchery/GLM-4.7-Flash-OptiQ-3bit | 3,99 | 14,2 GB | 78,0% |
| este repositorio | 3,10 | 11,4 GB | 76,0% |
| scratchery GLM-4.7-Flash-OptiQ-2bit (no publicado) | ~2,5 | 9,0 GB | 4,0% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: 11,4 GB de pesos (11,6 GB de cuerpo mas 362 MB de cabeza); pico medido de 11,7 GB en mlx-lm con una generacion greedy.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (la prueba se ejecuto en un M5 Max); no hay datos para GPU NVIDIA.
- Cabe en GPU de consumo: en Apple Silicon con memoria unificada de 16 GB o superior; no hay datos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: mlx-lm y el ecosistema MLX (mlx-optiq para la conversion); vLLM, llama.cpp, Ollama y TGI no estan indicados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | ~bpw | Tamano | GSM8K-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zai-org/GLM-4.7-Flash (bf16) | 16 | ~62 GB | no ejecutado | no disponible en esta ficha | Hugging Face |
| mlx-community/GLM-4.7-Flash-4bit | ~4,5 | ~16 GB | 68,0% | no disponible en esta ficha | Hugging Face |
| scratchery/GLM-4.7-Flash-OptiQ-3bit | 3,99 | 14,2 GB | 78,0% | MIT (mismo autor) | Hugging Face |
| este repositorio | 3,10 | 11,4 GB | 76,0% | MIT | Hugging Face |

Frente a la variante de 4 bits, este checkpoint es aproximadamente un 29% mas pequeno y obtiene 8 puntos mas en GSM8K-50. Frente a la OptiQ de 3 bits, ahorra 2,8 GB con una perdida de 2 puntos. La cuantizacion uniforme de 3 bits queda muy por debajo (46,0%).

## Limitaciones y advertencias

- La cuantizacion de 2 bits en la mayoria de los bancos de expertos enrutados degrada el modelo: la variante OptiQ-2bit no publicada cae a 4,0% en GSM8K-50, lo que indica que este checkpoint opera cerca del limite de calidad aceptable.
- El benchmark GSM8K-50 usa solo 50 muestras, 3-shot y modo conciso; no es representativo de tareas abiertas, codigo o razonamiento largo.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.
- Idiomas soportados no informados; no se garantiza cobertura multilingue.
- Licencia MIT, sin restricciones de uso comercial conocidas, pero el modelo base no tiene licencia detallada en esta ficha y conviene verificarla antes de produccion.
- Formato MLX: no es directamente compatible con vLLM, llama.cpp u Ollama; requiere conversion adicional para otros runtimes.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM; los 11,7 GB de pico medidos son la referencia practica.
- El checkpoint se creo en 2026-11-29 y se actualizo en 2026-12-16; con 217 descargas y 0 likes, el soporte de la comunidad es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-2.5bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante 4 bits: https://huggingface.co/mlx-community/GLM-4.7-Flash-4bit
- Variante OptiQ 3 bits: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-3bit
