# PinoCookie/argos-v53-halo-8b-s17

## Resumen

ARGOS v5.3 es un detector de texto generado por IA desarrollado por PinoCookie (equipo liderado por @pepijnfrenken) como participacion en la competicion White Circle Halo, en la pista `ft-hf` con pistas asociadas `modal` y `lovable`. A diferencia de los clasificadores binarios habituales, el modelo aborda el problema de la deteccion de ediciones: un documento humano que ha sido retocado ligeramente con un LLM sigue siendo mayoritariamente humano, por lo que un clasificador de generacion completa lo puntua bajo aunque parte del texto sea maquinal. ARGOS devuelve una probabilidad ordinal de que el documento haya sido tocado por un modelo en cualquier grado, desde una edicion de una sola frase hasta la generacion completa.

El modelo parte de `Qwen/Qwen3-8B-Base` (8 mil millones de parametros, transformer denso) y se post-entrena con LoRA de rango 16 sobre las proyecciones de atencion y MLP. El adaptador se fusiona en el backbone y tres cabezas de deteccion leen los estados ocultos congelados: una cabeza de pooling (media enmascarada mas pooling por atencion), una cabeza de estilo con anclas de registro humano y una cabeza ordinal CORAL. El checkpoint expone tres salidas: `ord_p_ai` (probabilidad de que el documento haya sido tocado por IA), `score` (probabilidad binaria de generacion) y `ordinal_score` (severidad media de edicion).

Es relevante ahora porque la deteccion de IA en entornos reales se enfrenta a documentos mixtos, parafraseados o atacados con homoglifos, y ARGOS reporta resultados especificos en esos escenarios: 0,9817 AUROC en RAID-v4 recortado, 0,9999 AUROC en EditLens y una caida de solo 0,0014 AUROC bajo ataques de homoglifos y parafrasis. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines de moderacion de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B-Base) con adaptador LoRA fusionado y tres cabezas de deteccion (AttentionMeanPool, MeldV2Head, CORAL ordinal) |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B-Base); tamano del adaptador LoRA: rango 16, alpha 32 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens de entrada (rechaza entradas superiores); ventana de entrenamiento de 1.024 tokens con estrategia de chunking a stride 512 y duplicacion repeat2 hasta 2.048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (la model card no especifica idiomas; el entrenamiento usa corpus publicos y once modelos generadores, sin detalle de cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un post-entrenamiento de `Qwen/Qwen3-8B-Base` mediante LoRA de rango 16 (alpha 32) aplicado a las proyecciones query, key, value, output y a las proyecciones gate, up y down del MLP. Tras el entrenamiento, el adaptador se fusiona en el backbone y los estados ocultos quedan congelados; tres cabezas de deteccion leen esos estados en lugar de los logits de siguiente token. La primera cabeza, `AttentionMeanPool`, concatena una media enmascarada sobre los tokens supervisados con un pooling ponderado por atencion y proyecta de vuelta al ancho oculto: la media preserva registros poco frecuentes y el pooling por atencion permite enfocar los tramos editados. La segunda, `MeldV2Head`, proyecta cada token a un espacio de estilo de 256 dimensiones normalizado, lo puntua contra ocho anclas de registro humano aprendidas y una ancla de IA, y selecciona el ancla humana mas cercana mediante un soft-min LogSumExp; los contrastes por token se acotan con un clip `tanh` a 30,0 y se agregan con una media del cuantil superior (`rho=0.25`) para que un documento ligeramente editado puntue alto cuando solo un tramo destaca. La tercera es una cabeza ordinal CORAL con tres logits acumulativos sobre nivel de edicion.

El entrenamiento se realizo sobre 15.041 pares humano/IA (12.511 filas de `pairs_v53_expanded.jsonl` y 2.530 de `paired_hn_r1r2_vllm.jsonl`) en seis procedimientos (`light_edit`, `formalise`, `rewrite`, `continue`, `antislop`, `brief_expand`) con niveles de edicion de 1 a 3. Las fuentes humanas provienen de corpus publicos y la mitad de IA fue escrita por once modelos a traves de dos pasarelas de servicio y vLLM autoalojado en Modal. Cada par supero una auditoria de fuga contra los conjuntos de evaluacion con precision de regla trivial en el peor caso por debajo de 0,85. El entrenamiento anade tres componentes: balanceo de procedimientos (peso maximo 3,0), un empuje de cola (peso 0,5, tamano de banco 128, `beta=2,0`) para reducir falsos positivos humanos y consistencia KL (peso 0,25 a probabilidad 0,5) con un 15% de aumento de ataques por homoglifos y parafrasis. Se ejecutaron 2 epocas (2.764 pasos, tamano de lote efectivo 5) en una H200 durante 25.794 segundos (7,16 horas GPU).

## Capacidades

- Deteccion de texto generado por IA con granularidad ordinal: devuelve `ord_p_ai` (probabilidad de que el documento haya sido tocado por un modelo), `score` (probabilidad binaria de generacion) y `ordinal_score` (severidad media de edicion).
- Deteccion de ediciones parciales: identifica documentos mayoritariamente humanos que han sido retocados con un LLM, un escenario que los clasificadores de generacion completa no capturan.
- Robustez ante ataques de homoglifos y parafrasis: el aumento de datos con perturbaciones y la normalizacion `canonicalise_v2` con NFKC mitigan la evasion.
- Procesamiento de documentos largos: ventana de 1.024 tokens duplicada a 2.048 y chunking a stride 512 para documentos de hasta 8.192 tokens.
- Abstencion controlada: entradas por debajo de 60 tokens se abstienen y las superiores a 8.192 tokens se rechazan en lugar de truncarse silenciosamente.
- Normalizacion de texto de produccion: elimina marcado y caracteres invisibles, pliega puntuacion antes de la tokenizacion sin tokens especiales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de deteccion, no un modelo generativo de proposito general.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el detector puede puntuar articulos, resenas o comentarios para estimar si han sido asistidos por IA, usando `ord_p_ai` como senal de triaje y `ordinal_score` para priorizar revisiones humanas segun la severidad de la edicion.
- Verificacion academica de trabajos mixtos: en lugar de un veredicto binario, el modelo permite distinguir entre un ensayo escrito por una persona con retoques puntuales y una generacion completa, lo que encaja con la ventana de 2.048 tokens y el chunking a stride 512 para documentos extensos.
- Deteccion en pipelines de publicacion automatizada: integrado como paso previo a la publicacion, el modelo puede marcar contenido generado por IA con una tasa de falsos positivos medida del 2,24% en el pool `human_v2_canon` y del 0,90% en `hardpool2_eval_canon2`, util para calibrar el umbral de negocio.
- Analisis forense de documentos historicos o periodisticos: el modelo incluye una referencia de distribucion humana sobre un corpus sellado anterior a 2020 (36.225 documentos puntuados), lo que permite comparar la puntuacion de un documento nuevo contra cuantiles empiricos de texto humano.
- Filtrado de datasets para entrenamiento: al detectar ediciones parciales, el modelo puede limpiar corpus que mezclan texto humano con parafrasis generadas por LLM antes de usarlos en el entrenamiento de otros modelos.
- Defensa frente a evasion adversarial: la robustez medida bajo ataques de homoglifos y parafrasis (deteccion de homoglifos elevada de 84/200 a 179/200) lo hace adecuado para entornos donde los usuarios intentan disfrazar texto generado.
- Investigacion en deteccion de IA: la exposicion de tres cabezas con diferencias de hasta 0,002 AUROC entre ellas permite estudiar el comportamiento de distintas formulaciones del problema de deteccion sobre el mismo backbone congelado.

## Benchmarks y rendimiento

Todos los valores corresponden a la cabeza primaria declarada `ord_p_ai` salvo que se indique lo contrario. Los pools recortados usan el umbral `human_v2_canon` (`n=6.015`).

| Evaluacion | n | AUROC | T@1% FPR | T@0,1% FPR |
|---|---:|---:|---:|---:|
| RAID-v4 (recortado, `ord_p_ai`) | 1.121 | 0,9817 | 0,8858 | 0,7940 |
| EditLens (`ord_p_ai`) | 4.016 | 0,9999 | 0,9985 | 0,9832 |
| Pipeline, 5 procedimientos (`ord_p_ai`) | 1.562 | 0,9895 | 0,9206 | 0,7286 |
| RAID-v4 (pool completo, binario `score`) | 1.170 | 0,9840 | 0,8759 | 0,7832 |

En generadores excluidos del entrenamiento (cabeza binaria `score`), ARGOS alcanza 0,999937 AUROC en Gemma-2 (T@1% 1,0000) y 0,955189 AUROC en Phi-4 (224/300 con umbral congelado al 0,1%). En `eval_raid_attacks_canon` (`n=2.000`: 1.000 IA y 1.000 humanos), la cabeza binaria cae 0,0014 AUROC bajo ataques de homoglifos y parafrasis (0,998574 frente a 1,000000 en limpio), detectando 999 de 1.000 textos IA atacados con umbral 0,5 y elevando la deteccion de homoglifos de 84/200 a 179/200 respecto a la ronda anterior. La cabeza ordinal obtiene 0,993582 AUROC en el mismo conjunto atacado.

En pools solo humanos con umbral 0,5 (`ord_p_ai`), la tasa de marcado es del 2,24% en `human_v2_canon` (`n=6.015`) y del 0,90% en `hardpool2_eval_canon2` (`n=2.000`). En un corpus de referencia sellado anterior a 2020 de 40.000 documentos humanos, 3.775 se abstienen por el minimo de 60 tokens; de los 36.225 puntuados, `ord_p_ai` marca 5 con su propio umbral de 0,981175 (0,0125%, cota superior del 95%: 0,0263%; FineWeb 3/20.016, Gutenberg 0/9.992, StackExchange 2/9.992). Las otras dos cabezas tambien se mantienen dentro del presupuesto (`ordinal_score` 6/40.000; `score` binario 8/40.000).

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone es un modelo de 8 mil millones de parametros; en precision completa (fp16/bf16) requiere aproximadamente 16 GB solo para los pesos, mas memoria para activaciones y las tres cabezas. En cuantizacion de 8 bits se reduce a unos 8 GB y en 4 bits a unos 4-5 GB, aunque no se han publicado cuantizaciones oficiales en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H200. Para inferencia, una A100 (40/80 GB) o H100 ofrecen margen amplio; una RTX 4090 (24 GB) es suficiente en fp16 para una sola peticion.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en fp16 (RTX 4080/4090, RTX 3090) y en tarjetas de 8 GB con cuantizacion de 8 bits, siempre que se disponga de una version cuantizada que no se publica en la informacion disponible.
- Opciones de despliegue: vLLM (usado por el autor para generar los datos de entrenamiento), llama.cpp u Ollama si se generan pesos GGUF (no disponibles en la informacion proporcionada), y TGI. El modelo se distribuye en safetensors, por lo que el despliegue directo requiere transformers o vLLM.
- Latencia y throughput: no disponible en la informacion proporcionada. El coste de entrenamiento fue de 7,16 horas GPU en una H200 para 2.764 pasos con lote efectivo 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARGOS v5.3 (este modelo) | 8 MM (Qwen3-8B-Base) | 8.192 tokens de entrada | Deteccion ordinal de edicion con tres cabezas | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Clasificadores binarios de texto IA (familia generica) | Variable (tipicamente 0,1-1 MM) | Variable | Deteccion de generacion completa | Variable | Amplia |
| Detectores basados en perplexity o watermarking | No aplica (metodo estadistico) | Limitado al modelo de referencia | Heuristico | Variable | Amplia |

No se dispone de datos publicados de benchmarks de modelos comparables directos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento entre ARGOS y alternativas concretas no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con corpus publicos y once modelos generadores; su comportamiento puede degradarse en generos, registros o idiomas poco representados en el corpus de entrenamiento. La model card no documenta sesgos especificos por idioma o dominio.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero existe riesgo de falsos positivos (marcar texto humano como editado por IA) y falsos negativos (no detectar ediciones). La tasa de marcado en pools humanos es del 2,24% y del 0,90% segun el pool, con 5 falsos positivos sobre 36.225 documentos en el corpus sellado.
- Limitaciones de contexto: las entradas inferiores a 60 tokens se abstienen y las superiores a 8.192 tokens se rechazan. La ventana efectiva de entrenamiento es de 1.024 tokens duplicada a 2.048, con chunking a stride 512 para documentos largos, lo que puede fragmentar la senal en documentos muy extensos.
- Limitaciones de idioma: la model card no especifica los idiomas soportados; el entrenamiento usa corpus publicos sin detalle de cobertura linguistica, por lo que el rendimiento fuera del ingles no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B-Base tiene su propia licencia que debe verificarse por separado. El modelo se distribuye como checkpoint de deteccion, no como generador.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face, fue creado y actualizado el 13 de diciembre de 2026 y no cuenta con validacion independiente. La model card esta truncada en la seccion de distribucion de referencia humana (la tabla de cuantiles queda incompleta). El repositorio ocupa 0,5 GB, lo que sugiere que podria contener solo el adaptador o una parte de los pesos; conviene verificar la integridad del checkpoint antes de desplegarlo. No se han publicado cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PinoCookie/argos-v53-halo-8b-s17
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Competicion White Circle Halo: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo publica: mencionada en la model card (reporta puntuaciones crudas y cuantiles empiricos), sin URL disponible en la informacion proporcionada
