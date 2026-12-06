# tarunn011/qwen3-8-2-4t-a95b-int4

## Resumen

Qwen3.8-2.4T-A95B-int4 es una cuantizacion a 4 bits de los expertos enrutados del modelo Qwen3.8-2.4T-A95B, publicado originalmente por Qwen en formato FP8. La ha producido el usuario tarunn011 y su proposito no es servir como checkpoint listo para `from_pretrained`, sino permitir la inspeccion capa a capa del modelo en GPUs pequenas, por ejemplo para puntuar verosimilitudes de texto en una maquina Kaggle con dos T4. El modelo base es un transformer MoE de 92 capas, hidden 8192, con 512 expertos enrutados por capa (10 activos) mas un experto compartido, y un vocabulario de 248.320 tokens.

El repositorio ocupa 1.597 GB repartidos en 492 ficheros safetensors, frente a los 2.496 GB de la release FP8. Solo se comprimen las matrices de los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`); el resto de tensores (embeddings, `lm_head`, atencion, bloques de atencion lineal, normas, router y experto compartido) se conservan en el BF16 oficial. El numero de parametros declarado en safetensors es de 235.752.011.648, aunque la nomenclatura del modelo (2.4T-A95B) sugiere un total mucho mayor y 95B activos; la discrepancia no se aclara en la informacion disponible.

La relevancia de esta ficha es doble: por un lado, documenta un formato de cuantizacion asimetrica propio (`int4-g64-asym-f32s-v1`) con escalas en float32 para evitar la perdida de precision en grupos cercanos a cero; por otro, advierte de que el checkpoint no es directamente consumible por Transformers, ya que el `config.json` sigue declarando la configuracion de cuantizacion FP8 y el indice de safetensors corresponde a la release original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y bloques de atencion lineal (92 capas, hidden 8192) |
| Parametros totales | 235.752.011.648 (segun safetensors; la nomenclatura indica 2.4T, discrepancia no aclarada) |
| Parametros activos | 95B nominales (A95B); 10 expertos enrutados activos de 512 por capa mas 1 compartido |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4-g64-asym-f32s-v1 (expertos enrutados); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen3.8-Max License (license: other, license_name: qwen3.8-max) |
| Formato de pesos | safetensors (492 ficheros, troceados en piezas de maximo 4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 92 capas con dimension oculta 8192 y vocabulario de 248.320 tokens. Cada capa contiene 512 expertos enrutados, de los que se activan 10 por token, mas un experto compartido. La arquitectura combina bloques de atencion clasica con bloques de atencion lineal, segun se deduce de la lista de tensores no comprimidos que menciona la model card. Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, fases de RLHF o DPO) no se incluyen en la informacion proporcionada.

La innovacion tecnica de esta version es el formato de cuantizacion. Cada matriz de experto se almacena en tres tensores: `qweight` (int32, ocho codigos de 4 bits por palabra a lo largo de la dimension de entrada, nibble bajo primero), `scales` (float32, un paso por grupo de 64 entradas) y `mins` (float32, minimo por grupo). La reconstruccion es `weight = code * scale + min` con codigos de 0 a 15, cuantizacion asimetrica y redondeo al mas cercano. Las escalas se guardan en float32 porque float16 fallaba en los numerosos grupos cercanos a cero de la release (valores de 1e-7 a 1e-6). El proceso de creacion consistio en descargar la release FP8 fichero a fichero verificando SHA-256, descomprimir cada experto con sus escalas de bloque y recuantizarlo a 4 bits en GPU.

## Capacidades

- Generacion de texto y puntuacion de verosimilitud (log-likelihood scoring), que es el uso principal para el que se construyo esta cuantizacion.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.8, aunque no se detallan capacidades especificas en la informacion disponible.
- Capacidad de discriminacion de texto entre modelos: la model card reporta un AUC de 0,8698 al distinguir texto de Qwen3.8-max frente a texto de GLM-5.3 usando la diferencia de log-probabilidades.
- Inspeccion capa a capa: permite cargar los pesos no-experto de una capa, ejecutar la atencion y descomprimir solo los expertos seleccionados por el router para el lote actual.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Puntuacion de verosimilitud de texto en hardware modesto: el modelo permite calcular log-probabilidades sobre secuencias de texto en una maquina Kaggle con dos T4, leyendo unos 1,6 TB desde los inputs adjuntos por pasada y descomprimiendo solo los expertos necesarios en cada capa.
- Deteccion de texto generado por modelos: la diferencia de log-probabilidades entre dos modelos permite clasificar el origen de un texto; la model card documenta un AUC de 0,87 para distinguir Qwen3.8-max de GLM-5.3, lo que sirve como base para sistemas de atribucion de texto.
- Investigacion sobre cuantizacion: el formato `int4-g64-asym-f32s-v1` y los datos de fidelidad frente a FP8 (correlacion media de log-p de 0,9992 por pasaje, error RMS relativo medio de 0,084) lo convierten en un caso de estudio para evaluar el impacto de la cuantizacion asimetrica en modelos MoE de gran tamano.
- Analisis capa a capa de modelos MoE: la estructura de ficheros troceados y el script de construccion de indice permiten estudiar el comportamiento de expertos individuales sin necesidad de cargar el modelo completo en memoria.
- Evaluacion de calidad de cuantizaciones: sirve como referencia para comparar tecnicas de cuantizacion, ya que la model card documenta verificaciones de SHA-256 de cada fichero y comprobacion de los 429.967 tensores implicados por el weight map de la release.
- Docencia y experimentacion en GPUs de consumo: al no requerir que el modelo completo quepa en memoria, permite demostrar el funcionamiento interno de un MoE de gran escala en entornos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | FP8 (base) | int4 (esta version) |
|---|---|---|
| Correlacion de log-p por token | referencia | 0,9975 |
| Diferencia media absoluta por token (nats) | referencia | 0,100 |
| Acuerdo top-1 | 0,5275 | 0,5276 |
| Correlacion media de log-p por pasaje | referencia | 0,9992 |
| Diferencia media absoluta por pasaje | referencia | 0,016 |
| AUC Qwen3.8-max vs GLM-5.3 | 0,8692 | 0,8698 |
| Error RMS relativo medio de pesos | referencia | 0,084 |

Las pruebas se realizaron sobre 530 secuencias de texto (67.647 tokens) en una maquina Kaggle con dos T4, usando la version con pasos en float16; la release final con pasos en float32 es estrictamente mas fiel a FP8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no es posible estimar una VRAM unica porque el modelo no se carga completo; el diseno exige carga capa a capa. Cada capa requiere los pesos no-experto en BF16 mas los expertos descomprimidos del lote actual.
- GPU recomendadas: el caso documentado usa dos NVIDIA T4 (16 GB cada una) en Kaggle. Para mayor comodidad, se recomiendan GPUs con al menos 24 GB (RTX 3090, RTX 4090, A10G) que permitan mantener varias capas o expertos en memoria.
- Cabe en GPU de consumo: si, en el sentido de que el modelo nunca necesita residir completo en memoria; el cuello de botella es el almacenamiento (1.597 GB) y el ancho de banda de lectura, no la VRAM.
- Opciones de despliegue: no es compatible con `from_pretrained` de Transformers, vLLM, TGI ni llama.cpp sin un loader propio. La model card proporciona un script de ejemplo en Python con `safetensors` y `torch` para construir el indice y descomprimir expertos.
- Latencia y throughput: no disponibles. La model card indica que una pasada completa implica leer unos 1,6 TB desde disco, lo que domina el tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-2.4T-A95B-int4 (este) | 235,7B declarados (2.4T nominal) | no disponible | int4 en expertos, BF16 resto | Qwen3.8-Max | Hugging Face y Kaggle |
| Qwen/Qwen3.8-2.4T-A95B-FP8 (base) | 2.4T (95B activos) | no disponible | FP8 con escalas de bloque 128x128 | Qwen3.8-Max | Hugging Face |
| GLM-5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con GLM-5.3 solo se puede establecer a traves de la prueba de discriminacion de texto reportada (AUC 0,8698), no mediante benchmarks estandar. No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un checkpoint listo para `from_pretrained`: el `config.json` declara la configuracion de cuantizacion FP8 y Transformers buscaria `.weight` y `.weight_scale_inv` en los expertos, lo que provocaria un error. Es necesario un loader propio.
- El fichero `model.safetensors.index.json` corresponde a la release FP8 y no coincide con los nombres ni la lista de ficheros de este repositorio; hay que construir el indice real leyendo las cabeceras.
- Los shards estan troceados en piezas de maximo 4 GB (`model-00001s2-of-00213.safetensors`, etc.), lo que complica la carga directa con herramientas estandar.
- Riesgo de alucinacion: inherente al modelo base; no se documentan evaluaciones especificas de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la Qwen3.8-Max License es una licencia "other" cuyo texto completo esta en el fichero `LICENSE`; no se detallan en la informacion disponible las condiciones para uso comercial.
- El uso previsto es la inspeccion capa a capa y la puntuacion de verosimilitud, no el despliegue en produccion como modelo generativo.
- La discrepancia entre los 235,7B parametros declarados en safetensors y la nomenclatura 2.4T-A95B del modelo base no se aclara en la model card y conviene verificarla antes de cualquier uso que dependa del recuento de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/tarunn011/qwen3-8-2-4t-a95b-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B-FP8
- Kaggle (misma cuantizacion en 11 variaciones de hasta 156 GB): https://www.kaggle.com/models/tarunnn123/qwen3-8-2-4t-a95b-int4
- Licencia: fichero `LICENSE` dentro del repositorio de Hugging Face (https://huggingface.co/tarunn011/qwen3-8-2-4t-a95b-int4/blob/main/LICENSE)
