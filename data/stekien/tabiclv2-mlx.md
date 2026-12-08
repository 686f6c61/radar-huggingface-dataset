# stekien/TabICLv2-mlx

## Resumen

TabICLv2-mlx es una conversión no oficial a formato MLX de los pesos de TabICLv2, un modelo fundacional para datos tabulares desarrollado originalmente por el equipo Soda de Inria. Esta versión, publicada por el usuario stekien, empaqueta los checkpoints de clasificación y regresión en `.safetensors` nativos de MLX, optimizados para ejecución en Apple Silicon mediante Metal, eliminando la dependencia de PyTorch en inferencia.

El modelo resuelve tareas de clasificación y regresión tabular mediante aprendizaje en contexto (in-context learning): se le pasan ejemplos de entrenamiento y de test en la misma llamada y predice directamente, sin necesidad de ajuste fino por tarea. La conversión incorpora optimizaciones concretas como la separación de `in_proj_weight`/`in_proj_bias` en `q_proj`/`kv_proj` para evitar slicing en Metal, cuantización nativa int8/int4 y la omisión de buffers estáticos de RoPE para usar `mx.fast.rope`.

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y quieren evaluar modelos tabulares fundacionales sin montar un stack de PyTorch/CUDA. El tamaño es contenido (27,55M parámetros para clasificación, 28,54M para regresión) y la conversión reporta paridad numérica con los checkpoints oficiales en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con in-context learning (TabICLv2); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 27,55M (clasificador); 28,54M (regresor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del numero de filas y columnas de la tabla de entrada) |
| Tipos de cuantizacion | fp16 nativo; int8 e int4 nativos en MLX |
| Idiomas soportados | No aplica (modelo tabular, no linguistico) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

TabICLv2 es un modelo fundacional tabular basado en transformer que emplea aprendizaje en contexto: recibe un conjunto de ejemplos etiquetados (train) y un conjunto a predecir (test) y genera las predicciones en una sola pasada, sin entrenamiento especifico por dataset. El clasificador soporta hasta 10 clases de forma nativa y, por encima de ese numero, utiliza un esquema mixed-radix con clasificacion jerarquica. El regresor produce 999 cuantiles (q001..q999), lo que permite construir intervalos de prediccion.

La conversión a MLX preserva esta arquitectura pero reorganiza los pesos para ejecucion eficiente en Metal: separa las proyecciones de atencion fusionadas, elimina buffers estaticos de frecuencias RoPE para delegar en `mx.fast.rope` y anade soporte de cuantizacion int8/int4. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF/DPO; esos datos corresponden al modelo original jingang/TabICL y no se incluyen en la model card de esta conversion.

## Capacidades

- Clasificacion tabular con hasta 10 clases nativas y soporte de mas de 10 clases mediante mixed-radix y clasificacion jerarquica.
- Regresion tabular con salida de 999 cuantiles, util para prediccion puntual e intervalos.
- Aprendizaje en contexto: no requiere reentrenamiento por dataset, basta con pasar train y test en la misma llamada.
- Ejecucion nativa en Apple Silicon mediante MLX y Metal, sin PyTorch en inferencia.
- Cuantizacion int8 practicamente sin perdida (correlacion 0,99997 en clasificacion y 0,99939 en regresion) e int4 disponible.
- Modo de streaming para tablas grandes (`E=1`), que reduce el pico de memoria.
- Paridad numerica con los checkpoints oficiales en float32 (`max_abs_diff < 5e-4`).
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo exclusivamente tabular.

## Casos de uso

- Scoring de riesgo crediticio en local: con `GiveMeSomeCredit` (150K×10) el modelo corre en 18,44 s con 6,02 GB de pico en Metal, lo que permite prototipar modelos de riesgo en un Mac sin GPU dedicada.
- Prediccion de fallos en produccion: sobre `APSFailure` (76K×170) el modo streaming completa en 13,19 s con 11,98 GB de pico, adecuado para exploracion de datos de sensores en portatiles de gama alta.
- Clasificacion multiclase con muchas categorias: el esquema mixed-radix y jerarquico permite atacar problemas de 15 clases (validado en la conversion) sin reentrenar.
- Regresion con intervalos de confianza: los 999 cuantiles permiten entregar predicciones con bandas de incertidumbre en casos como estimacion de precios o demanda.
- Evaluacion rapida de datasets tabulares en investigacion: el flujo `fit_predict` en una linea y la paridad con PyTorch facilitan comparar resultados con la implementacion oficial.
- Despliegue en portatiles Apple para demos y pruebas de concepto: el paquete pesa 0,1 GB y no requiere CUDA ni PyTorch, lo que simplifica la distribucion.
- Benchmarks reproducibles en TabArena: el panel de 12 datasets de la conversion coincide con `TABICLV2 (default)` oficial, util para validar pipelines antes de lanzar evaluaciones completas.

## Benchmarks y rendimiento

Rendimiento de inferencia reportado en la model card (M5 Pro, tabla 10K×20 salvo indicacion):

| Escenario | Tiempo | Aceleracion vs PyTorch | Memoria pico | Notas |
|---|---|---|---|---|
| Clasificador 10K×20 | 2,21 s | 18,4× vs CPU / 3,9× vs MPS | 3,48 GB | corr=0,99997 |
| Regresor 10K×20 | 2,32 s | 17,0× vs CPU / 3,5× vs MPS | 3,55 GB | corr=0,99939 |
| Tabla media 2K×30 (E=8) | 0,52 s | 9,1×–13,7× vs CPU / 3,6×–3,9× vs MPS | No disponible | — |
| Tabla ancha 2K×200 (E=8) | 3,30 s | 6,2× vs CPU / 45,7× vs MPS (150,75 s) | No disponible | — |
| APSFailure 76K×170 (E=1) | 13,19 s | No disponible | 11,98 GB | streaming |
| GiveMeSomeCredit 150K×10 (E=1) | 18,44 s | No disponible | 6,02 GB | streaming |

No se han publicado en la informacion disponible resultados de benchmarks de calidad predictiva (accuracy, AUC, RMSE) frente a otros modelos tabulares; solo se indica que el panel de 12 datasets de TabArena coincide con la version oficial y que la evaluacion completa de 51 datasets esta pendiente.

## Requisitos de hardware

- Inferencia en Apple Silicon exclusivamente (MLX); no hay soporte CUDA ni CPU generica en esta conversion.
- VRAM unificada estimada: unos 3,5 GB para tablas de 10K×20 en fp16; hasta 12 GB de pico en modo streaming para tablas de 76K×170.
- Cabe en cualquier Mac con Apple Silicon y memoria unificada de 16 GB o superior; para tablas grandes se recomienda 24-32 GB.
- GPUs recomendadas: chips M-series (M1 en adelante); las cifras de rendimiento publicadas corresponden a M5 Pro.
- Despliegue mediante el paquete `mlx-tabularfm` (`pip install mlx-tabularfm`), que carga el repo de Hugging Face con `TabularFM("tabicl-v2", hf_repo="stekien/TabICLv2-mlx")`.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: ver tabla de benchmarks; el modelo es de un solo paso por llamada, sin decodificacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabICLv2-mlx (esta ficha) | 27,55M clf / 28,54M reg | No disponible | 18,4× vs CPU en M5 Pro (10K×20) | BSD 3-Clause | Hugging Face (MLX) |
| jingang/TabICL (original) | Mismos pesos | No disponible | Referencia PyTorch float32 | BSD 3-Clause | Hugging Face (PyTorch) |
| TabPFN | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| XGBoost / LightGBM | No aplica (GBDT) | No aplica | No disponible | Apache 2.0 / MIT | Amplia |

La comparacion de calidad predictiva con TabPFN, XGBoost o LightGBM no esta disponible en la informacion proporcionada; solo se confirma la equivalencia numerica con el TabICLv2 oficial.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por Inria ni por el equipo Soda; para produccion critica conviene validar contra los checkpoints oficiales.
- Solo Apple Silicon: no funciona en CUDA, ROCm ni CPU convencional, lo que limita su uso en servidores.
- El clasificador nativo cubre hasta 10 clases; por encima se activa un esquema mixed-radix y jerarquico con mayor complejidad y coste.
- El regresor devuelve 999 cuantiles, lo que aumenta el coste de postproceso frente a una regresion puntual.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones poco calibradas en datasets fuera de la distribucion de entrenamiento del modelo original.
- No hay datos publicados sobre sesgos por subgrupos ni sobre robustez ante valores faltantes o categoricos de alta cardinalidad.
- La licencia BSD 3-Clause permite uso comercial con atribucion; debe conservarse el aviso de copyright del equipo Soda de Inria.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- La evaluacion completa de TabArena (51 datasets) esta pendiente segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/stekien/TabICLv2-mlx
- Modelo base: https://huggingface.co/jingang/TabICL
- Repositorio oficial: https://github.com/soda-inria/tabicl
- Paquete de inferencia: https://pypi.org/project/mlx-tabularfm/
