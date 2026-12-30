# violetakastreva/nanochat-d26-ds1_ms2

## Resumen

`violetakastreva/nanochat-d26-ds1_ms2` es un archivo publico de checkpoints de investigacion procedente del proyecto nanochat, en concreto la ejecucion con `data_seed=1` y `model_seed=2` de la suite `d26` dentro del perfil de entrenamiento `det2`. No es un modelo afinado para producto ni una release con evaluacion exhaustiva: es un volcado reproducible de los 27 checkpoints intermedios del entrenamiento de un transformer causal pequeno, guardados en su precision nativa de entrenamiento (matrices del transformer y `lm_head` en `float32`, embeddings de tokens en `bfloat16`).

La relevancia de este repositorio es metodologica. Forma parte de una copia de analisis de solo lectura con 243 checkpoints (nueve ejecuciones de 27 pasos cada una, rejilla 3 x 3 de `data_seed` y `model_seed`), pensada para estudiar la repetibilidad del entrenamiento, la varianza entre semillas y la evolucion de la perdida de validacion medida en bits por byte (BPB). Cada ejecucion emplea el mismo esquema de datos y solo cambia el orden de los fragmentos de ClimbMix y la inicializacion del modelo.

El modelo usa atencion causal completa, una ventana de contexto de 2.048 tokens y ninguna embedding de valores; fue entrenado con computo en `bfloat16` y 1.048.576 tokens por actualizacion hasta el paso 10.510, que es el checkpoint final. La licencia es MIT y el vocabulario del tokenizador tiene 32.768 entradas. El repositorio ocupa 102,1 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion completa (sin value embeddings), perfil d26 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No se distribuyen pesos cuantizados; precision nativa FP32 (matrices y `lm_head`) y BF16 (embeddings de tokens). El cargador local promociona los tensores BF16 a FP32 en memoria |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | State dictionaries de PyTorch (`.pt`), mas metadatos JSON por checkpoint (`meta_010510.json`); tokenizador en `tokenizer.pkl` y `token_bytes.pt`; manifiesto `SHA256SUMS` y `validation_bpb.csv` |
| Tamano del vocabulario | 32.768 tokens (segun la comprobacion de forma de logits de la model card) |
| Pasos guardados | 27 checkpoints por ejecucion: 0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1000, 1024, 2000, 2048, 3000, 3679, 4000, 4096, 5000, 6000, 7000, 8000, 8192, 9000, 10000, 10510 |
| Tamano del repositorio | 102,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo nanochat con atencion causal completa y una ventana de 2.048 tokens. La model card indica explicitamente que no emplea *value embeddings*, un componente presente en algunas variantes de nanochat, por lo que esta configuracion corresponde a un transformer mas convencional. Los pesos se conservan tal como estaban durante el entrenamiento: `float32` para las matrices del transformer y la cabeza de lenguaje, y `bfloat16` para las embeddings de tokens, lo que permite reproducir bit a bit los hashes del manifiesto `SHA256SUMS`.

El entrenamiento siguio el perfil `det2`, con computo en `bfloat16` y un tamano de lote de 1.048.576 tokens por actualizacion. El paso 0 corresponde a la inicializacion; el decaimiento de la tasa de aprendizaje comienza en el paso 3.679 y el paso 10.510 es el modelo final. Cada ejecucion se detiene durante la primera pasada sobre los datos, de modo que la semilla de datos influye tanto en el orden de los documentos de ClimbMix como en que documentos se llegan a ver. En la ejecucion de referencia `ds0_ms0`, el BPB de validacion registrado en el paso 10.510 es 0,696687; la media final de BPB de validacion en las nueve ejecuciones de la rejilla es 0,696914, calculada sobre 41.943.040 tokens de validacion.

No consta en la informacion disponible el detalle de la composicion del dataset de entrenamiento, ni si se aplicaron etapas de ajuste como SFT, RLHF o DPO. La distribucion del repositorio corresponde a checkpoints de pretrain base, no a un modelo conversacional ajustado.

## Capacidades

- Generacion de texto autoregresiva con vocabulario de 32.768 tokens.
- Modelado de lenguaje y evaluacion de perdida medible en bits por byte (BPB).
- Investigacion de dinamica de entrenamiento: puntos de control intermedios para trazar curvas de aprendizaje y comparar inicializaciones.
- Analisis de varianza entre semillas de datos y de modelo sobre una rejilla controlada 3 x 3.
- Verificacion de reproducibilidad bit a bit gracias a los checksums y a la precision nativa preservada.
- Ejecucion en CPU con el cargador nativo de `nanochat.checkpoint_manager`, util para comprobaciones de sanidad de forward pass.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (*thinking*), vision o audio: no disponible.

## Casos de uso

- Estudio de repetibilidad de entrenamiento: cargar los 27 checkpoints de una ejecucion y comparar trayectorias de `val_bpb` con las de otras semillas para cuantificar la variabilidad atribuible a la inicializacion frente a la del orden de datos.
- Analisis de sensibilidad a la semilla de datos: dado que `d` controla el orden de fragmentos de ClimbMix y los datos vistos durante la primera pasada, estos checkpoints permiten medir cuanto cambia el modelo final al reordenar y seleccionar documentos distintos.
- Monitorizacion de puntos criticos del calendario de entrenamiento: el paso 3.679 marca el inicio del decaimiento de la tasa de aprendizaje, por lo que se pueden comparar checkpoints inmediatamente anteriores y posteriores (3.000, 3.679, 4.000) para evaluar el efecto de esa transicion.
- Validacion de tuberias de entrenamiento y carga: usar la comprobacion de forward pass con forma de logits (1, longitud, 32768) descrita en la model card para verificar que una instalacion de nanochat reproduce el entorno de origen.
- Auditoria de artefactos de investigacion: verificar la integridad del volcado con `sha256sum -c SHA256SUMS` y contrastar dtypes reales en disco con `torch.load(..., weights_only=True)`.
- Reproduccion de resultados academicos: regenerar el valor de BPB 0,696687 de `ds0_ms0` en el paso 10.510 como caso de prueba de regresion frente a cambios en el codigo del entrenador.
- Fine-tuning como linea base experimental: reanudar desde un checkpoint intermedio (por ejemplo el paso 10.510) para tareas de investigacion posteriores, siempre que se disponga de la configuracion y del tokenizador compartido del repositorio.
- Docencia y formacion practica: ilustrar el ciclo completo de entrenamiento de un LLM pequeno con checkpoints reales, manifiestos de integridad y metricas de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni evaluaciones similares). La unica metrica reportada es la perdida de validacion en bits por byte.

| Metrica | Valor | Condiciones |
|---|---|---|
| BPB de validacion, `ds0_ms0`, paso 10.510 | 0,696687 | Evaluacion en tiempo de entrenamiento sobre 41.943.040 tokens |
| BPB de validacion medio de la rejilla 3 x 3 | 0,696914 | Media de las nueve ejecuciones (`ds0`..`ds2`, `ms0`..`ms2`) |
| Dimension de logits verificada | (1, longitud, 32768) | Forward pass de comprobacion |

## Requisitos de hardware

- No se indican cifras de VRAM ni numero de parametros en la informacion disponible, por lo que no es posible dar una estimacion fiable de VRAM de inferencia.
- El ejemplo oficial de carga y forward pass se ejecuta en CPU (`CUDA_VISIBLE_DEVICES=""`), con lo que un forward pass de comprobacion con una secuencia corta cabe en memoria de sistema y no requiere GPU.
- El proceso de verificacion de integridad (`sha256sum -c SHA256SUMS`) lee aproximadamente 919 GB de pesos repartidos entre las nueve ejecuciones de la rejilla completa; para este repositorio concreto (102,1 GB) el espacio en disco es el requisito dominante.
- Repositorio de 102,1 GB: se necesita almacenamiento suficiente para clones o descargas parciales de los 27 checkpoints de la ejecucion `ds1_ms2`.
- Opciones de despliegue: no hay artefactos publicados para vLLM, llama.cpp, Ollama ni TGI; la ruta documentada es el cargador nativo de nanochat en el commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e` (`nanochat/checkpoint_manager.py`), con la variable de entorno `NANOCHAT_BASE_DIR` apuntando al directorio de checkpoints.
- GPU recomendadas, latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos. Dentro de la propia familia, las otras ocho ejecuciones de la rejilla (`ds{0..2}_ms{0..2}`) comparten huella, contexto de 2.048 tokens, tokenizador de 32.768 entradas, licencia MIT y los mismos 27 pasos guardados, y difieren unicamente en la semilla de datos y la semilla de modelo; la ejecucion de este repositorio es `ds1_ms2`.

| Modelo | Contexto | Vocabulario | Licencia | Pasos guardados | BPB de validacion |
|---|---|---|---|---|---|
| `ds1_ms2` (este repositorio) | 2.048 | 32.768 | MIT | 27 | no disponible individualmente; media de la rejilla 0,696914 |
| Resto de la rejilla `d26 det2` (8 ejecuciones) | 2.048 | 32.768 | MIT | 27 | media de la rejilla 0,696914 |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo conversacional afinado: el repositorio contiene checkpoints de pretrain base sin constancia de SFT, RLHF ni DPO, por lo que no se debe esperar un comportamiento fiable de asistente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de pretrain de este tipo tienden a producir texto plausible sin veracidad garantizada.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para tareas que requieran documentos extensos, conversaciones largas o razonamiento sobre codigo de gran tamano.
- Idiomas soportados no disponibles: no hay evidencia publicada del rendimiento multilingue, en particular en castellano.
- Sesgos conocidos: no medidos ni documentados en la model card.
- Los datos de entrenamiento provienen de ClimbMix y su composicion no se detalla, de modo que no puede evaluarse la presencia de datos licenciados o sensibles.
- No se puede reanudar el entrenamiento de forma exacta: los shards del optimizador y el estado del cargador de datos se omiten, por lo que se requiere el archivo de entrenamiento original.
- Los checkpoints conservan dtypes mixtos (FP32 y BF16); algunas tuberias de inferencia pueden comportarse de forma inesperada si no gestionan esa mezcla, y el cargador de entrenador promociona BF16 a FP32 en memoria, cambiando el consumo de memoria respecto al disco.
- Uso comercial: la licencia MIT lo permite tecnicamente, pero el valor practico de estos artefactos es de investigacion y no hay indicios de idoneidad para produccion.
- Repositorio muy pesado (102,1 GB) y sin pipeline asociado en Hugging Face; su descarga y verificacion completa tienen un coste de almacenamiento y tiempo considerable.
- 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad sobre estos pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/violetakastreva/nanochat-d26-ds1_ms2
- Checkout del entrenador nanochat (commit `d3c1f950bc4cb80c37f2f5bb5c346ce15907555e`): https://github.com/violeta-kastreva/nanochat/tree/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e
- Cargador local de checkpoints (`checkpoint_manager.py`, lineas 191-214): https://github.com/violeta-kastreva/nanochat/blob/d3c1f950bc4cb80c37f2f5bb5c346ce15907555e/nanochat/checkpoint_manager.py#L191-L214
