# Tabimpute/MatrixFormer

## Resumen
MatrixFormer es una red neuronal preentrenada de 77.998.496 parametros disenada especificamente para la completacion de matrices numericas (matrix completion) y la imputacion de datos faltantes en datos tabulares. Lo desarrolla Tabimpute y se distribuye con licencia Apache 2.0. A diferencia de los modelos de lenguaje, su entrada es un array bidimensional de NumPy con valores `np.nan` en las celdas ausentes, y su salida es la misma matriz con las celdas completadas, preservando exactamente los valores observados. No requiere entrenamiento especifico por tarea ni ajuste fino.

La relevancia del modelo reside en que sustituye los pipelines clasicos de imputacion (media/mediana, KNN, MICE, modelos matriciales de factorizacion) por un unico checkpoint preentrenado que generaliza a multiples dominios: paneles cientificos, sistemas de recomendacion con ratings dispersos y paneles de puntuaciones. Su arquitectura combina atencion por filas y por columnas en ocho bloques, con anchura 768 y 16 cabezas de atencion, y produce predicciones puntuales mediante la media de una distribucion discreta de 5.000 bins de salida.

El modelo se publico en noviembre de 2026 y esta pensado para ejecutarse en CPU o GPU CUDA, con un checkpoint de aproximadamente 312 MB. La ventana de contexto por defecto cubre hasta 2.000 filas por 1.000 columnas, con ventanas solapadas para matrices mayores. Es una herramienta de infraestructura de datos mas que un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion alternada por filas y columnas (8 bloques) |
| Parametros totales | 77.998.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 2.000 filas x 1.000 columnas por ventana (configurable via `max_rows` y `max_cols`) |
| Tipos de cuantizacion | float32 y bfloat16 (BF16 en GPU CUDA con soporte); no se documentan GGUF ni INT8/INT4 |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en el Hub; checkpoint `.pth` (`best_validation_checkpoint.pth`) para uso offline |

## Arquitectura y entrenamiento
MatrixFormer es un transformer especializado en matrices, no en secuencias. La entrada se organiza como una rejilla bidimensional y el modelo aplica ocho bloques de atencion que alternan el eje de filas y el de columnas, con anchura 768, 16 cabezas de atencion y 12 tokens de contexto por eje. La salida se discretiza en 5.000 bins y la prediccion puntual se obtiene como la media de la distribucion resultante, no mediante muestreo aleatorio. La atencion, las operaciones feed-forward y la decodificacion se ejecutan en microbatches con streaming, sin acortar la atencion dentro de una ventana de contexto, lo que permite procesar matrices grandes a costa de memoria del dispositivo.

El entrenamiento es puramente sintetico y no emplea profesor ni ensemble: un unico modelo se entrena desde inicializacion aleatoria. El prior de entrenamiento combina cuatro dominios con pesos de perdida de 0,35 (paneles cientificos), 0,35 (tareas de imputacion espectral y de factores latentes con missingness estructurado), 0,20 (ratings dispersos) y 0,10 (paneles de puntuaciones). La funcion objetivo suma perdidas Huber, NLL de densidad de soporte completo y CDF. La receta por defecto ejecuta 250.000 actualizaciones del optimizador generando 1.000.000 de matrices, con validacion sintetica independiente, checkpoints atomicos reanudables y recomputacion de activaciones. La normalizacion es por columna usando solo valores observados, y la salida se devuelve en las unidades originales como array float64.

## Capacidades
- Completacion de matrices numericas 2D con valores faltantes marcados como `np.nan`, preservando intactos los valores observados.
- Imputacion sin entrenamiento por tarea ni ajuste fino: un unico checkpoint sirve para dominios distintos.
- Prediccion puntual mediante media distribucional sobre 5.000 bins.
- Procesamiento de matrices grandes mediante ventanas solapadas configurables (`max_rows`, `max_cols`).
- Ejecucion en CPU y en GPU CUDA (BF16 en GPUs compatibles, float32 en GPUs CUDA antiguas); MPS no esta soportado.
- Interfaz de linea de comandos (`python -m matrixformer`) para completar archivos `.npy` y para descarga offline con `--download-only` y `--local-dir`.
- Verificacion de integridad SHA-256 de pesos y configuracion al cargar desde el Hub.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas; no es un modelo de lenguaje.

## Casos de uso
- Limpieza de datasets tabulares en produccion: se pasa la matriz numerica con `np.nan` en las celdas ausentes y el modelo devuelve la matriz completa en las unidades originales, sustituyendo pipelines de MICE o KNN con un unico paso.
- Paneles cientificos con missingness estructurado: series de medidas experimentales donde faltan bloques enteros por fallo de instrumentacion; el prior de paneles cientificos del entrenamiento esta disenado para este patron.
- Sistemas de recomendacion con ratings dispersos: matrices usuario-item mayoritariamente vacias se completan para generar recomendaciones iniciales o rellenar la matriz de utilidad antes de un modelo de ranking.
- Imputacion previa a modelos supervisados: completar features numericas antes de entrenar un clasificador o regresor, evitando descartar filas con valores ausentes.
- Analisis de encuestas y paneles de puntuaciones: completar respuestas faltantes en cuestionarios o evaluaciones con escala numerica, donde el modelo tiene un dominio de entrenamiento especifico con peso 0,10.
- Procesamiento por lotes en pipelines de datos: uso via CLI (`--input matrix.npy --output completed.npy`) dentro de un job programado, con checkpoint local offline para entornos sin red.
- Investigacion metodologica en imputacion: el repositorio incluye un entrenador sintetico reproducible para comparar recetas y estudiar el efecto de ventanas y pesos de perdida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper (arXiv:2610.06751) pero no incluye cifras de error de imputacion (RMSE, MAE) ni comparaciones numericas con metodos alternativos.

## Requisitos de hardware
- Checkpoint de aproximadamente 312 MB; el repo completo ocupa 0,6 GB.
- VRAM estimada para inferencia: no disponible de forma exacta; depende del tamano de la rejilla oculta, que ocupa memoria del dispositivo. Contextos mayores (hasta 2.000 x 1.000 por defecto) pueden requerir "memoria GPU sustancial" segun el autor.
- GPU recomendadas: cualquier NVIDIA con soporte BF16 para `precision` por defecto en CUDA; GPUs CUDA mas antiguas deben usar `precision="float32"`.
- Cabe en GPU consumer: si, para matrices de tamano moderado; el modelo es pequeno (78 M de parametros) y el cuello de botella es la rejilla de activaciones, no los pesos.
- Despliegue: runtime propio instalado desde GitHub (`pip install git+https://github.com/jacobf18/MatrixFormer.git`), CLI `python -m matrixformer`, uso offline con `--local-dir`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Dependencias: Python 3.10+, PyTorch 2.4+, NumPy y `huggingface-hub`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatrixFormer | 78 M | 2.000 x 1.000 por ventana | Transformer fila/columna preentrenado | Apache 2.0 | Hugging Face + GitHub |
| MICE (statsmodels/sklearn) | no aplica | no aplica | Imputacion iterativa por modelo | BSD | Bibliotecas estandar |
| KNN Imputer (scikit-learn) | no aplica | no aplica | Vecinos mas cercanos | BSD | scikit-learn |
| Factorizacion matricial (p. ej. SoftImpute) | no aplica | no aplica | Baja ranura con regularizacion | variable | Implementaciones academicas |

No se dispone de comparaciones numericas de rendimiento entre MatrixFormer y estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- Solo acepta matrices numericas 2D; no admite cadenas, texto libre, infinitos ni matrices completamente vacias. Las variables categoricas deben preprocesarse por separado y los IDs eliminarse.
- Ceros y valores centinela se tratan como observaciones reales, no como ausentes; una codificacion incorrecta de los faltantes degrada la imputacion.
- La orientacion fila/columna debe mantenerse; invertirla cambia el resultado.
- Las ventanas mas pequenas que el tamano por defecto pueden alterar las predicciones; el autor advierte explicitamente de este efecto.
- No soporta MPS (Apple Silicon); solo CPU y CUDA.
- Riesgo de imputaciones poco fiables en dominios alejados del prior sintetico de entrenamiento (paneles cientificos, factores latentes, ratings, puntuaciones); no hay validacion publicada fuera de esos dominios.
- El entrenamiento es sintetico: no se documenta el uso de datos reales, lo que limita las garantias de calibracion en produccion.
- La receta de entrenamiento publicada no garantiza reproducir las puntuaciones del benchmark del paper.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias (PyTorch, NumPy) y citar el paper.
- No es un modelo de lenguaje: no genera texto, no razona de forma general y no debe evaluarse con benchmarks tipo MMLU o HumanEval.

## Enlaces
- Hugging Face: https://huggingface.co/Tabimpute/MatrixFormer
- Codigo y guia de instalacion: https://github.com/jacobf18/MatrixFormer
- Pagina del proyecto: https://jacobf18.github.io/MatrixFormer/
- Paper: https://arxiv.org/abs/2610.06751
- Guia de entrenamiento sintetico: https://github.com/jacobf18/MatrixFormer/blob/main/TRAINING.md
- Selector de instalacion de PyTorch: https://pytorch.org/get-started/locally/
