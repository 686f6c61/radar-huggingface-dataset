# violetakastreva/nanochat-d26-ds0_ms1

## Resumen
`violetakastreva/nanochat-d26-ds0_ms1` es un archivo publico de puntos de control (checkpoints) de un modelo de lenguaje de la familia nanochat, concretamente la ejecucion `ds0_ms1` (`data_seed=0`, `model_seed=1`) del conjunto `d26` en perfil `det2`. No es un modelo afinado para instrucciones ni un asistente: es un modelo base entrenado desde cero con fines de investigacion sobre el efecto de las semillas de datos y de inicializacion.

El repositorio contiene los 27 checkpoints de la ejecucion (pasos `step-000000` a `step-010510`) en su precision nativa de entrenamiento: matrices del transformer y `lm_head` en `float32` y embeddings de tokens en `bfloat16`. El modelo usa atencion causal completa, una longitud de contexto de 2.048 tokens, sin value embeddings, y un vocabulario de 32.768 tokens. El paso final es 10.510, tras 1.048.576 tokens por actualizacion.

Su relevancia es metodologica: forma parte de una rejilla de 3 x 3 semillas (243 checkpoints en total) que permite estudiar la variabilidad del entrenamiento y seleccionar checkpoints intermedios por bits por byte (BPB) de validacion, con una media final de 0,696914 BPB en las nueve ejecuciones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion completa (nanochat, perfil `det2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en `float32` y `bfloat16` nativos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`) y metadatos `.json`; tokenizador en `.pkl` y `.pt` |

## Arquitectura y entrenamiento
El modelo emplea un transformer causal estandar con atencion completa, sin value embeddings, y un vocabulario de 32.768 tokens (la forma de logits verificada es `(1, len(ids), 32768)`). El entrenamiento usa el perfil `det2` con computo en BF16 y 1.048.576 tokens por actualizacion. El paso 0 corresponde a la inicializacion, el decaimiento de la tasa de aprendizaje comienza en el paso 3.679 y el paso 10.510 es el modelo final.

Los datos provienen de ClimbMix, donde la semilla de datos (`d`) controla el orden de los fragmentos (shards) y, dado que las ejecuciones se detienen durante la primera pasada, tambien que documentos se ven. La semilla de modelo (`m`) controla la inicializacion. No se indica en la informacion disponible si hubo RLHF, DPO u otra fase de alineamiento, ni el numero total de tokens de entrenamiento. Los checkpoints se guardan en precision nativa: matrices y `lm_head` en `float32`, embeddings en `bfloat16`, byte a byte identicos a `SHA256SUMS`.

## Capacidades
- Generacion de texto autoregresiva como modelo base (no afinado para instrucciones).
- Razonamiento y continuacion de texto en el dominio de los datos de entrenamiento; no hay evaluacion publicada de tareas especificas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidad especial: ninguno de los modos de razonamiento extendido o vision; el modelo es solo texto.

## Casos de uso
- Investigacion sobre semillas de entrenamiento: comparar `ds0_ms1` con las otras ocho ejecuciones de la rejilla 3 x 3 para cuantificar la varianza entre inicializaciones y ordenes de datos.
- Seleccion de checkpoints intermedios: usar `validation_bpb.csv` para elegir el paso con menor BPB de validacion en lugar del paso final.
- Estudios de escalado y curvas de aprendizaje: los 27 pasos guardados permiten trazar la evolucion de la perdida a lo largo del entrenamiento.
- Verificacion de reproducibilidad: comprobar integridad con `SHA256SUMS` y validar el forward pass con el loader local de nanochat.
- Analisis de precision numerica: estudiar el efecto de mantener embeddings en BF16 y matrices en FP32 frente a otras configuraciones.
- Docencia y prototipado de bajo coste: ejecutar el modelo en CPU con `NANOCHAT_DTYPE=float32` para inspeccionar logits y comportamiento del tokenizador compartido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento es el BPB de validacion:

| Metrica | Valor |
|---|---|
| BPB de validacion, `ds0_ms0` paso 10.510 | 0,696687 (sobre 41.943.040 tokens) |
| Media final de BPB en las nueve ejecuciones | 0,696914 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el numero de parametros no se indica. El repositorio completo ocupa 83,2 GB y el manifiesto completo de la rejilla ronda 919 GB de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo de la model card se ejecuta en CPU.
- Opciones de despliegue: loader local de nanochat (`nanochat.checkpoint_manager.load_model`) y `nanochat-checkpoints pull`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible: no se han proporcionado datos de parametros ni benchmarks de modelos comparables en la misma categoria.

## Limitaciones y advertencias
- Es un modelo base, no un asistente: no esta afinado para instrucciones ni para conversacion.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinacion propio de un modelo base pequeno; no hay evaluaciones de fidelidad publicadas.
- Idiomas soportados no declarados; no se garantiza un buen rendimiento multilingue.
- Licencia MIT: permite uso comercial, pero sin garantias ni soporte del autor.
- Los checkpoints omiten shards del optimizador y el estado del data loader, por lo que no permiten reanudar el entrenamiento exacto.
- El repositorio es una copia de solo lectura para analisis; no incluye pipeline declarado en Hugging Face.
- El modelo no dispone de datos de parametros, por lo que el dimensionamiento de despliegue en produccion no puede estimarse con fiabilidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds0_ms1
- Checkout del entrenador nanochat: https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Loader local de checkpoints: https://github.com/violeta-kastreva/nanochat/blob/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e/nanochat/checkpoint_manager.py#L191-L214
