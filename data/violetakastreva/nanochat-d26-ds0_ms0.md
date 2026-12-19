# violetakastreva/nanochat-d26-ds0_ms0

## Resumen

`violetakastreva/nanochat-d26-ds0_ms0` es una copia de archivo publicada en Hugging Face de un unico punto de la rejilla de experimentos `d26 det2` del proyecto Nanochat, concretamente la ejecucion con `data_seed=0` y `model_seed=0` (`ds0_ms0`). El repositorio contiene los 27 checkpoints intermedios de esa ejecucion (pasos 0 a 10.510) en su precision nativa de entrenamiento: matrices del transformer y `lm_head` en `float32`, y embeddings de tokens en `bfloat16`, byte a byte identicos a los hashes de `SHA256SUMS`. El tamano del repositorio es de 53,0 GB.

No es un modelo listo para produccion ni una release oficial: es un archivo de investigacion para reproducir y analizar la dinamica de entrenamiento de Nanochat. El modelo usa atencion causal completa, una ventana de contexto de 2.048 tokens, sin value embeddings, y un vocabulario de 32.768 tokens. El checkpoint final (paso 10.510) alcanza un `val_bpb` de 0,696687 bits por byte en validacion de entrenamiento sobre 41.943.040 tokens; la media final de las nueve ejecuciones de la rejilla es de 0,696914 bits por byte.

Su relevancia es metodologica: permite estudiar el efecto de la semilla de datos y de inicializacion sobre la curva de perdida, y sirve como referencia reproducible frente a los demas puntos de la rejilla 3x3 (243 checkpoints en total en la copia de analisis completa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion completa (sin value embeddings) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en precision nativa: FP32 y BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`) + metadatos JSON; tokenizador en `.pkl` y `.pt` |
| Vocabulario | 32.768 tokens |
| Precision de entrenamiento | BF16 compute; matrices FP32, embeddings BF16 |
| Tamano del repositorio | 53,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal estandar con atencion completa y una ventana de contexto de 2.048 tokens. No emplea value embeddings ni mecanismos de atencion lineal o hibridos. El perfil de entrenamiento es `det2`, con computo en BF16 y 1.048.576 tokens por actualizacion (un millon de tokens por paso). El paso 0 corresponde a la inicializacion, el decaimiento de la tasa de aprendizaje comienza en el paso 3.679 y el paso 10.510 es el modelo final.

Los checkpoints se guardan en los pasos 0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1.000, 1.024, 2.000, 2.048, 3.000, 3.679, 4.000, 4.096, 5.000, 6.000, 7.000, 8.000, 8.192, 9.000, 10.000 y 10.510. En la rejilla `ds{d}_ms{m}`, `d` controla el orden de los shards de ClimbMix y `m` la inicializacion del modelo; las ejecuciones se detienen durante la primera pasada, por lo que la semilla de datos cambia tanto los documentos vistos como su orden. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica con contexto de 2.048 tokens.
- Modelo base (`base`), sin ajuste de instrucciones ni modo de razonamiento explicito.
- Capacidad de codigo y matematicas: no documentada en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (vision, audio, thinking): no disponibles.

## Casos de uso

- Reproduccion de experimentos de escalado: cargar el checkpoint del paso 10.510 con el loader local de Nanochat y verificar que el `val_bpb` impreso coincide con 0,696687, validando la integridad del archivo frente a `SHA256SUMS`.
- Analisis de dinamica de entrenamiento: comparar la curva de `validation_bpb.csv` entre pasos (por ejemplo, 3.679 frente a 10.510) para estudiar el efecto del decaimiento de la tasa de aprendizaje.
- Estudio de sensibilidad a semillas: contrastar `ds0_ms0` con los otros ocho puntos de la rejilla 3x3 para cuantificar la varianza debida a la semilla de datos y de inicializacion.
- Investigacion de tokenizacion: el tokenizador compartido (`tokenizer.pkl`, `token_bytes.pt`) permite analizar la compresion en bytes por token sobre ClimbMix.
- Docencia y formacion: servir como ejemplo minimo y reproducible de un pipeline completo de preentrenamiento de un LLM desde cero, con checkpoints intermedios accesibles.
- Verificacion de integridad de artefactos: usar `SHA256SUMS` y la lectura directa con `torch.load(..., weights_only=True)` para auditar dtypes en disco (BF16 en embeddings, FP32 en matrices).
- Pruebas de forward pass en CPU: el ejemplo de la model card ejecuta una pasada corta en CPU con `NANOCHAT_DTYPE=float32` para comprobar que el modelo carga y produce logits finitos de forma `(1, len(ids), 32768)`.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| `val_bpb` (ds0_ms0, paso 10.510) | 0,696687 | Validacion de entrenamiento sobre 41.943.040 tokens |
| `val_bpb` medio final (9 ejecuciones) | 0,696914 | Media de la rejilla 3x3 al paso final |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es bits por byte en validacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta, ya que no se indica el numero de parametros. El repositorio completo ocupa 53,0 GB (27 checkpoints); un checkpoint individual es una fraccion de ese total.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo oficial de carga usa CPU con `CUDA_VISIBLE_DEVICES=""`.
- Cabe en GPU consumer: no confirmado; depende del numero de parametros, que no se documenta.
- Opciones de despliegue: loader local de Nanochat (`nanochat.checkpoint_manager.load_model`) desde el checkout del trainer en el commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de memoria: el loader de CPU promueve los tensores BF16 a FP32 en memoria, lo que incrementa el consumo respecto al almacenamiento en disco.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no esta pensado para uso conversacional ni de produccion.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para tareas que requieran contexto largo.
- No se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- Riesgo de alucinacion no evaluado; no hay benchmarks de fidelidad ni de seguridad.
- Sesgos conocidos: no documentados, pero al ser un modelo preentrenado sobre ClimbMix sin filtrado declarado, cabe esperar sesgos del corpus.
- Licencia MIT: permite uso comercial, pero el modelo no incluye garantias ni evaluaciones de seguridad.
- Los checkpoints omiten shards del optimizador y el estado del data loader, por lo que la reanudacion exacta del entrenamiento requiere el archivo original.
- El repositorio es una copia de analisis de solo lectura; no se indica que sea una release oficial del proyecto Nanochat.
- El ejemplo de la model card hace referencia a rutas locales (`NANOCHAT_BASE_DIR`) y a un commit concreto del trainer; fuera de ese entorno la carga puede requerir adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds0_ms0
- Repositorio Nanochat (commit del trainer): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Loader de checkpoints: https://github.com/violeta-kastreva/nanochat/blob/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e/nanochat/checkpoint_manager.py#L191-L214
