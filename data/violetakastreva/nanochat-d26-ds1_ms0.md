# violetakastreva/nanochat-d26-ds1_ms0

## Resumen

`violetakastreva/nanochat-d26-ds1_ms0` es un archivo publico de checkpoints de entrenamiento del modelo `d26` (perfil `det2`) de la suite nanochat, publicado por la usuaria violetakastreva. No es un modelo listo para produccion, sino una copia de analisis de solo lectura que contiene los 27 checkpoints guardados durante el entrenamiento de una de las nueve ejecuciones de una rejilla 3x3 de semillas (`data_seed=1`, `model_seed=0`), en precision nativa de entrenamiento: matrices del transformer y `lm_head` en `float32`, embeddings de tokens en `bfloat16`.

El modelo es un transformer causal de 26 capas con atencion completa, contexto de 2.048 tokens y sin value embeddings, entrenado con el perfil `det2` en BF16 con 1.048.576 tokens por actualizacion hasta el paso 10.510. El vocabulario es de 32.768 tokens. La relevancia de este repositorio es metodologica: permite reproducir y auditar el efecto de las semillas de datos y de inicializacion sobre la curva de validacion (BPB), con un valor final medio de 0,696914 bits por byte en las nueve ejecuciones.

El repositorio ocupa 102,1 GB (el manifiesto completo de las nueve ejecuciones ronda los 919 GB) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion completa, 26 capas, sin value embeddings |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en precision nativa: float32 y bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch state dictionary (`.pt`) y metadatos JSON (`meta_*.json`) |

## Arquitectura y entrenamiento

El modelo `d26` emplea un transformer causal estandar con atencion completa, 26 capas, ventana de contexto de 2.048 tokens y sin value embeddings. El vocabulario tiene 32.768 tokens, compartido entre todas las ejecuciones mediante `tokenizer/tokenizer.pkl` y `token_bytes.pt`. El entrenamiento se realizo con el perfil `det2`, computo en BF16 y 1.048.576 tokens por actualizacion. El paso 0 corresponde a la inicializacion, el decaimiento de la tasa de aprendizaje comienza en el paso 3.679 y el paso 10.510 es el modelo final.

La rejilla experimental completa comprende 243 checkpoints: nueve ejecuciones (semillas de datos y de modelo en {0, 1, 2}) con 27 pasos guardados cada una (0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1000, 1024, 2000, 2048, 3000, 3679, 4000, 4096, 5000, 6000, 7000, 8000, 8192, 9000, 10000 y 10510). La semilla de datos controla el orden de los shards de ClimbMix; como las ejecuciones se detienen en la primera pasada, tambien cambia que documentos se ven. Los checkpoints de este repositorio conservan la precision nativa de entrenamiento (matrices y `lm_head` en float32, embeddings en bfloat16), byte a byte identicos al manifiesto `SHA256SUMS`. No se incluyen shards de optimizador ni estado del data loader, por lo que la reanudacion exacta del entrenamiento requiere el archivo original.

## Capacidades

- Generacion de texto autoregresiva con modelo de lenguaje base (sin ajuste de instrucciones documentado).
- Razonamiento y continuacion de texto a partir de un prompt, con ventana de 2.048 tokens.
- Evaluacion reproducible mediante perplejidad en bits por byte (BPB) sobre 41.943.040 tokens de validacion.
- Carga local en CPU o GPU mediante el loader del repositorio nanochat (`checkpoint_manager.load_model`).
- Capacidades de codigo, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.

## Casos de uso

- Auditoria de reproducibilidad de entrenamiento: cargar cualquiera de los 27 checkpoints de `ds1_ms0` y comparar su `val_bpb` con la fila correspondiente de `validation_bpb.csv` para verificar que el pipeline de entrenamiento reproduce los resultados declarados.
- Estudio del efecto de la semilla de datos: comparar la curva de BPB de `ds1_ms0` con las de `ds0_ms0` y `ds2_ms0` en los mismos pasos para cuantificar la varianza introducida por el orden y la composicion de los shards de ClimbMix.
- Estudio del efecto de la inicializacion: contrastar `ds1_ms0` con `ds1_ms1` y `ds1_ms2` para aislar la varianza debida a la semilla del modelo frente a la de los datos.
- Analisis de dinamica de entrenamiento: inspeccionar checkpoints intermedios (por ejemplo, pasos 3.679, 4.096 o 8.192) para estudiar la transicion durante el decaimiento de la tasa de aprendizaje.
- Investigacion de escalado y recetas de preentrenamiento: usar el modelo final (paso 10.510, BPB 0,696687 en `ds0_ms0`) como referencia de una receta concreta (26 capas, contexto 2.048, 1.048.576 tokens por paso) en experimentos comparativos.
- Validacion de infraestructura de carga de checkpoints: el ejemplo de forward pass en CPU con comprobacion de forma `(1, len(ids), 32768)` y finitud de logits sirve como test de integracion del loader y del tokenizador.
- Docencia y formacion: el repositorio permite mostrar de forma tangible como se almacenan pesos en precision mixta (FP32/BF16) y como se verifica su integridad con `SHA256SUMS`.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los valores de validacion en bits por byte (BPB) del entrenamiento:

| Metrica | Valor |
|---|---|
| BPB de validacion, `ds0_ms0`, paso 10.510 | 0,696687 |
| BPB de validacion, media final de las nueve ejecuciones | 0,696914 |
| Tokens de validacion usados | 41.943.040 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio completo ocupa 102,1 GB y el manifiesto de las nueve ejecuciones ronda los 919 GB; un unico checkpoint en precision nativa (FP32/BF16) sera del orden de varios GB, pero el numero exacto de parametros no se declara.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo oficial de carga y forward pass se ejecuta en CPU con `CUDA_VISIBLE_DEVICES=""` y `NANOCHAT_DTYPE=float32`.
- Opciones de despliegue: loader local del repositorio nanochat (`nanochat.checkpoint_manager.load_model`) y la herramienta `nanochat-checkpoints pull` para descargar pasos concretos desde Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Las unicas referencias dentro del propio repositorio son las otras ocho ejecuciones de la rejilla 3x3 (`ds{0,1,2}_ms{0,1,2}`), que comparten arquitectura, tokenizador y pasos guardados, y difieren unicamente en las semillas de datos y de modelo.

## Limitaciones y advertencias

- Es un archivo de checkpoints de investigacion, no un modelo ajustado para instrucciones ni para uso en produccion; no consta pipeline ni tarea declarada.
- El contexto maximo es de 2.048 tokens, muy inferior al de modelos actuales, lo que limita tareas de contexto largo.
- No se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- No se incluyen shards de optimizador ni estado del data loader, por lo que no es posible reanudar el entrenamiento exacto solo con este repositorio.
- Los pesos estan en precision nativa de entrenamiento (FP32/BF16), lo que implica un coste de almacenamiento y de memoria elevado; no se ofrecen versiones cuantizadas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo base de 26 capas y contexto corto, cabe esperar las limitaciones tipicas de modelos de este tamano, pero no hay datos publicados.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, al tratarse de un artefacto de investigacion, la idoneidad para produccion no esta avalada por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds1_ms0
- Checkout del entrenador nanochat (commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Loader local de checkpoints: https://github.com/violeta-kastreva/nanochat/blob/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e/nanochat/checkpoint_manager.py#L191-L214
