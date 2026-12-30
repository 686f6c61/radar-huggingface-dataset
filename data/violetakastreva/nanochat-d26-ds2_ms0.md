# violetakastreva/nanochat-d26-ds2_ms0

## Resumen

`violetakastreva/nanochat-d26-ds2_ms0` es una copia de solo lectura de los checkpoints de una de las nueve ejecuciones de la rejilla de semillas 3 × 3 del proyecto Nanochat, en la variante `d26` del perfil `det2`. Corresponde a la combinacion `data_seed=2` y `model_seed=0` (de ahi `ds2_ms0`), donde la semilla de datos controla el orden de los shards de ClimbMix y la semilla de modelo controla la inicializacion. El repositorio aloja los 27 checkpoints de la ejecucion (`step-000000` a `step-010510`) en su precision nativa de entrenamiento: matrices del transformer y `lm_head` en `float32`, embeddings de tokens en `bfloat16`.

El modelo es un transformer causal de atencion completa con 2.048 tokens de contexto, entrenado con computo en BF16, 1.048.576 tokens por actualizacion y un vocabulario de 32.768 entradas (dimension deducida de la forma de logits `(1, len(ids), 32768)` que documenta la model card). El paso 10.510 es el modelo final, con un BPB de validacion de 0,696687 para `ds0_ms0` y una media final de 0,696914 bits por byte en las nueve ejecuciones de la rejilla.

Su relevancia no es la de un modelo de produccion, sino la de un artefacto de investigacion reproducible: 243 checkpoints en total (27 por ejecucion × 9 ejecuciones) con sumas SHA256 publicadas, precision sin modificar y metadatos de validacion, pensados para estudiar estabilidad de entrenamiento, sensibilidad a semillas de datos e inicializacion, y para trazabilidad de experimentos en modelos tipo Nanochat. El repositorio ocupa 102,1 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion completa (*full causal attention*), sin *value embeddings* |
| Parametros totales | No disponible (la model card no declara el recuento; `d26` es la etiqueta de profundidad de la suite, no un dato de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible; los pesos se publican en precision nativa (`float32` en matrices y `lm_head`, `bfloat16` en embeddings de tokens) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints nativos de PyTorch (`model_XXXXXX.pt`, state dict) con metadatos `meta_XXXXXX.json`; tokenizador en `tokenizer/tokenizer.pkl` y `tokenizer/token_bytes.pt` |
| Tamano del repositorio | 102,1 GB |
| Vocabulario | 32.768 tokens (inferido de la forma de logits documentada) |
| Pasos guardados | 27 checkpoints: 0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1000, 1024, 2000, 2048, 3000, 3679, 4000, 4096, 5000, 6000, 7000, 8000, 8192, 9000, 10000, 10510 |

## Arquitectura y entrenamiento

La arquitectura es un transformer autoregresivo con atencion causal completa y sin *value embeddings*, con una ventana de contexto de 2.048 tokens y una cabeza de salida (`lm_head`) de 32.768 clases. El entrenamiento emplea el perfil `det2` con computo en BF16 y un tamano de lote de 1.048.576 tokens por actualizacion. El paso 0 corresponde a la inicializacion, la decodificacion de la tasa de aprendizaje (LR decay) comienza en el paso 3.679 y el paso 10.510 es el checkpoint final. Los checkpoints se guardan en una rejilla no uniforme: densa en los primeros pasos y alrededor de los hitos de 1.000, 2.000, 4.000, 8.000 y 10.000.

La particion experimental es lo distintivo. Nueve ejecuciones combinan tres valores de `data_seed` (0, 1, 2), que controlan el orden de los shards de ClimbMix, con tres valores de `model_seed` (0, 1, 2), que controlan la inicializacion. Como las ejecuciones se detienen antes de completar la primera pasada sobre los datos, la semilla de datos modifica tanto el orden como los documentos efectivamente vistos, lo que convierte la rejilla en un estudio de varianza por semilla. Los pesos se conservan en la precision de entrenamiento, mientras que el cargador de CPU del trainer promueve los tensores BF16 a FP32 en memoria; el tokenizador es compartido por todas las ejecuciones. No se documenta el numero total de tokens de entrenamiento mas alla de la implicacion de 1.048.576 tokens por actualizacion durante 10.510 pasos, ni se menciona RLHF, DPO u otra fase de alineacion.

## Capacidades

- Generacion de texto autoregresiva con ventana de 2.048 tokens, orientada a modelos base (sin post-entrenamiento conversacional documentado).
- Completado de secuencias y evaluacion de verosimilitud mediante `model(...)` sobre tensores de tokens; el ejemplo de la model card ejecuta un forward pass y comprueba `logits.shape == (1, len(ids), 32768)` y `torch.isfinite(logits).all()`.
- Reproduccion determinista de experimentos: cada checkpoint lleva `step`, `data_seed` y `model_seed` en su `meta_*.json`, y la rejilla permite aislar el efecto de la semilla de datos frente a la de inicializacion.
- Trazabilidad de artefactos: `SHA256SUMS` cubre el manifiesto completo (la verificacion lee aproximadamente 919 GB de pesos).
- Comparacion de trayectorias de entrenamiento a lo largo de 27 hitos de paso con `validation_bpb.csv`.
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y modo *thinking*: no disponibles, no documentados.
- Etiquetas think: no aplica ni se mencionan en la model card.

## Casos de uso

- Estudio de sensibilidad a semillas en preentrenamiento: usando `validation_bpb.csv` y las nueve ejecuciones (`ds0_ms0` a `ds2_ms2`) se cuantifica la varianza del BPB final (media 0,696914) atribuible a la inicializacion frente al muestreo de datos, un dato directamente util para decidir cuantas semillas repetir antes de un experimento a mayor escala.
- Analisis de dinamica de entrenamiento: los 27 hitos permiten reconstruir curvas de validacion y detectar fases de estabilidad o inestabilidad, empezando por el paso 3.679, donde arranca la decodificacion de la LR.
- Reproduccion de un forward pass determinista: el ejemplo de la model card carga el checkpoint con `load_model("base", ...)` en CPU, con `CUDA_VISIBLE_DEVICES=""` y `NANOCHAT_DTYPE=float32`, y verifica que la salida es finita antes de continuar, lo que sirve como prueba de integridad tras descargar los 102,1 GB.
- Integracion en pruebas de regresion de modelos propios: el valor esperado de 0,696687 para `ds0_ms0` en el paso 10.510 funciona como asercion numerica reproducible frente a cambios en el entorno, como ocurreria al actualizar versiones de PyTorch.
- Auditoria de artefactos de investigacion: el manifiesto `SHA256SUMS` permite comprobar que los pesos archivados son identicos bit a bit a los originales, requisito habitual en replicaciones, revision por pares y liberacion de datos experimentales.
- Base para entrenamiento continuado o fine-tuning experimental: al conservar matrices FP32 y embeddings BF16 sin reempaquetar, el checkpoint evita errores de conversion; antes de reanudar hay que tener en cuenta que faltan los shards del optimizador y el estado del data loader, por lo que la reanudacion exacta exige el archivo de entrenamiento original.
- Prueba de carga y compatibilidad del cargador: el cargador local lee pesos y tokenizador desde disco, de modo que el dataset sirve para validar el codigo de `nanochat/checkpoint_manager.py` en el commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e` frente a checkpoints reales en lugar de sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es de modelado de lenguaje, medida en bits por byte:

| Metrica | Valor | Contexto |
|---|---|---|
| BPB de validacion, `ds0_ms0`, paso 10.510 | 0,696687 | Cuantizado durante el entrenamiento sobre 41.943.040 tokens |
| BPB de validacion medio, nueve ejecuciones, paso final | 0,696914 | Media final de la rejilla 3 × 3 |

No hay datos de MMLU, HumanEval, GSM8K ni de comparativas con modelos de la misma categoria en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 102,1 GB sumando los 27 checkpoints de una ejecucion y la verificacion completa de las nueve ejecuciones lee aproximadamente 919 GB de pesos; el tamano de un checkpoint individual no se indica, aunque con 27 archivos por ejecucion la media ronda los 3,8 GB por checkpoint. El recuento de parametros no esta declarado y las matrices se almacenan en `float32`, por lo que la estimacion precisa no se puede calcular sin abrir un state dict.
- GPU recomendadas: no disponibles. La model card solo documenta una ruta de carga en CPU (`CUDA_VISIBLE_DEVICES=""`) con promocion de tensores BF16 a FP32 en memoria, pensada para comprobar el forward pass.
- Encaje en GPU de consumo: no disponible. Dado el formato nativo en `float32`, cargar un checkpoint completo exige mas memoria que el mismo modelo en BF16 o en cuantizacion de 8 o 4 bits; no se aportan mediciones.
- Opciones de despliegue: carga mediante `nanochat.checkpoint_manager.load_model` desde el checkout del trainer en el commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`; descarga con `nanochat-checkpoints pull --hf-namespace violetakastreva --data-seed 2 --model-seed 0 --step 10510 --load-model`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y los pesos no se publican en GGUF.
- Latencia y throughput: no disponibles; no hay cifras publicadas.
- Almacenamiento: la variable de entorno `NANOCHAT_BASE_DIR` apunta al directorio base que contiene `base_checkpoints/`, `tokenizer/`, `validation_bpb.csv` y `SHA256SUMS`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de benchmarks frente a alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `violetakastreva/nanochat-d26-ds2_ms0` | no disponible | 2.048 tokens | MIT | Hugging Face, 102,1 GB, 0 descargas y 0 likes | Checkpoints nativos de investigacion; 27 pasos guardados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se han referenciado en la informacion disponible |

## Limitaciones y advertencias

- No es un modelo instruido ni alineado: no se documenta ningun post-entrenamiento (RLHF, DPO, SFT), por lo que no cabe esperar comportamiento conversacional fiable ni seguimiento de instrucciones; su uso natural es como objeto de analisis experimental.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para tareas de contexto largo como analisis de documentos extensos o bases de codigo.
- Idiomas soportados no declarados: no hay garantia sobre competencia multilingue ni sobre el idioma de los datos de ClimbMix, y no se indica la composicion del dataset.
- Riesgo de alucinacion: no evaluado, sin datos de entrenamiento declarados ni metricas de fidelidad. Cualquier uso generativo con este checkpoint debe considerarse no verificado.
- Sesgos conocidos: no disponibles. No se publica analisis de sesgos ni la composicion del corpus de entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de copyright; la licencia se aplica a artefactos teoricos y experimentales sin garantias de calidad ni de idoneidad para produccion.
- Reanudacion de entrenamiento incompleta: los shards del optimizador y el estado del data loader se omiten del archivo, de modo que reanudar exactamente el entrenamiento requiere el archivo original del trainer.
- Precision y coste de memoria: los pesos se guardan en `float32` (matrices y `lm_head`) y `bfloat16` (embeddings), con promocion a FP32 en el cargador de CPU, lo que penaliza la memoria frente a formatos reducidos.
- Rendimiento no medido: no hay datos de latencia, throughput ni benchmarks; toda afirmacion sobre su calidad relativa carece de respaldo documental.
- Repositorio de solo lectura sin actividad: 0 descargas, 0 likes y sin revision de terceros; no se ha publicado ninguna validacion independiente del contenido.
- La verificacion de integridad con `sha256sum -c SHA256SUMS` recorre aproximadamente 919 GB, lo que exige almacenamiento y tiempo considerables.
- El entrenamiento se detiene durante la primera pasada sobre los datos, por lo que la semilla de datos influye tanto en el orden como en el conjunto de documentos vistos; los resultados no equivalen a los de un modelo entrenado a saturacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds2_ms0
- Checkout del trainer (commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Cargador local de checkpoints: https://github.com/violeta-kastreva/nanochat/blob/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e/nanochat/checkpoint_manager.py#L191-L214
