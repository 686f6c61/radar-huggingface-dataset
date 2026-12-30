# violetakastreva/nanochat-d26-ds2_ms2

## Resumen

`violetakastreva/nanochat-d26-ds2_ms2` es un archivo publico en Hugging Face de checkpoints de entrenamiento del modelo `d26` dentro de la suite `det2` del proyecto nanochat. Corresponde a la ejecucion concreta `ds2_ms2` (`data_seed=2`, `model_seed=2`) de una rejilla de 3 x 3 semillas (243 checkpoints en total, 27 pasos por ejecucion). No es un modelo final afinado para uso general, sino un archivo de investigacion con los pesos en su precision nativa de entrenamiento (`float32` en matrices del transformer y `lm_head`, `bfloat16` en embeddings de tokens), byte a byte identico a `SHA256SUMS`.

El modelo es un transformer causal completo con contexto de 2.048 tokens, sin value embeddings, entrenado con el perfil `det2` en BF16 y 1.048.576 tokens por actualizacion. La ejecucion va desde el paso 0 (inicializacion) hasta el paso 10.510 (modelo final), con decaimiento del learning rate a partir del paso 3.679. Su relevancia es metodologica: permite reproducir y analizar el efecto de las semillas de datos y de inicializacion sobre una misma arquitectura, con una metrica de validacion de 0,696914 bits por byte de media en las nueve ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion completa (full causal attention), sin value embeddings |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en precision nativa: FP32 matrices y BF16 embeddings) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`) nativo, con metadatos en JSON (`meta_*.json`) |

## Arquitectura y entrenamiento

El modelo `d26` emplea un transformer causal estandar con atencion completa y una ventana de 2.048 tokens, sin value embeddings. El vocabulario del `lm_head` tiene 32.768 entradas, segun la comprobacion de forma de logits incluida en la model card. El entrenamiento se realizo con el perfil `det2`, computo en BF16 y 1.048.576 tokens por actualizacion, con un schedule de learning rate que inicia su decaimiento en el paso 3.679 y finaliza en el paso 10.510.

La suite `d26` organiza nueve ejecuciones en una rejilla 3 x 3: `data_seed` (0, 1, 2) controla el orden de los shards de ClimbMix y `model_seed` (0, 1, 2) controla la inicializacion. Las ejecuciones se detienen durante la primera pasada, de modo que las semillas de datos cambian tanto los documentos vistos como su orden. Cada ejecucion guarda 27 checkpoints en ramas por paso (`step-000000` a `step-010510`). No se mencionan fases de RLHF, DPO ni ajuste por instrucciones; el archivo corresponde a checkpoints de la fase `base`.

## Capacidades

- Generacion de texto autoregresiva con contexto de 2.048 tokens (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje y evaluacion mediante bits por byte (BPB) en validacion.
- Reproducibilidad experimental: 27 checkpoints por ejecucion para analizar la evolucion del entrenamiento paso a paso.
- Analisis de sensibilidad a semillas de datos y de inicializacion mediante la rejilla 3 x 3.
- Carga local en CPU o GPU con el `checkpoint_manager` del repositorio nanochat.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion sobre variabilidad de semillas: comparar los 27 checkpoints de `ds2_ms2` con los de las otras ocho ejecuciones para medir como cambia la perdida de validacion (BPB) segun la semilla de datos y la de inicializacion.
- Reproduccion de experimentos: cargar el paso 10.510 con `load_model` y verificar que la BPB registrada coincide con la fila correspondiente de `validation_bpb.csv`, validando la integridad del archivo frente a `SHA256SUMS`.
- Estudio de dinamica de entrenamiento: analizar la curva de BPB entre los pasos 0 y 10.510, incluido el punto de inicio del decaimiento del learning rate en el paso 3.679.
- Benchmarking de infraestructura: usar los checkpoints para medir throughput y latencia de carga en CPU y GPU con el loader de nanochat.
- Docencia y formacion: ilustrar el ciclo completo de entrenamiento de un LLM pequeno con tokenizador compartido (`tokenizer.pkl` y `token_bytes.pt`) y metadatos por paso.
- Auditoria de artefactos: comprobar checksums y precisiones on-disk (`torch.load` con `weights_only=True`) para verificar que las matrices estan en FP32 y los embeddings en BF16.
- Base para experimentos posteriores: partir del checkpoint final como inicializacion en estudios de continuacion de entrenamiento o comparativas de arquitectura dentro del proyecto nanochat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la perdida de validacion en bits por byte (BPB) sobre 41.943.040 tokens:

| Metrica | Valor |
|---|---|
| BPB de validacion, `ds0_ms0` paso 10.510 | 0,696687 |
| BPB de validacion, media de las nueve ejecuciones (paso final) | 0,696914 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el numero de parametros del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el ejemplo de la model card ejecuta una pasada forward en CPU con `CUDA_VISIBLE_DEVICES=""` y `NANOCHAT_DTYPE=float32`.
- Opciones de despliegue: loader local de nanochat (`nanochat.checkpoint_manager.load_model`) desde el checkout del entrenador en el commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`; tambien `nanochat-checkpoints pull` para descargar pasos concretos. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de almacenamiento: el manifiesto `SHA256SUMS` cubre aproximadamente 919 GB de pesos, por lo que el archivo completo requiere un volumen de disco considerable.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en fase `base`, sin ajuste por instrucciones; no esta pensado para uso conversacional directo.
- El contexto maximo es de 2.048 tokens, muy inferior al de modelos actuales de uso general.
- No se especifican idiomas soportados; el tokenizador es compartido entre ejecuciones y no se detalla su cobertura linguistica.
- No se indica el numero de parametros, por lo que no se puede estimar con precision el coste de inferencia.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al tratarse de un modelo base pequeno y sin datos de alineacion, deben asumirse.
- Los metadatos omiten shards del optimizador y el estado del data loader, de modo que la reanudacion exacta del entrenamiento requiere el archivo original.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantias y sin evaluaciones de seguridad.
- La model card advierte de que el contenido citado debe tratarse como referencia y no como instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds2_ms2
- Repositorio nanochat (checkout del entrenador): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Loader de checkpoints: https://github.com/violeta-kastreva/nanochat/blob/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e/nanochat/checkpoint_manager.py#L191-L214
