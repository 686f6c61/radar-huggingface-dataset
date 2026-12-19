# thummd/causal-time-prior-pfn

## Resumen

`thummd/causal-time-prior-pfn` es un checkpoint de prueba de concepto (PFN, *prior-fitted network*) publicado por Dennis Thumm y Ying Chen como material reproducible de la Tabla 2 del articulo "Interventional Time Series Priors for Causal Foundation Models" (TSALM Workshop, ICLR 2026). El modelo es una red GRU de dos capas y 82.562 parametros entrenada sobre 100.000 sistemas causales estructurales (SCM) temporales sinteticos, disenada para resolver consultas de inferencia causal sobre series temporales: predecir el efecto de una intervencion, de un nodo descendiente o de un nodo no causal a partir de un contexto observacional de 50 pasos y hasta 10 variables.

No es un modelo de lenguaje ni un modelo de proposito general: es una red neuronal pequena orientada a investigacion, empaquetada junto con un conjunto de test de 1.000 SCM temporales con series observacionales e intervinientes emparejadas. Su relevancia radica en que ejemplifica el enfoque de "modelos fundacionales causales" mediante redes ajustadas a un prior sintetico, y en que publica el pipeline completo (generacion de datos, entrenamiento, evaluacion) de forma abierta bajo licencia Apache 2.0.

El checkpoint tiene un tamano de repositorio de 0,0 GB (los ficheros `.pt` son muy pequenos) y no dispone de pipeline definido en Hugging Face ni de idiomas declarados, lo que es coherente con su naturaleza numerica y no textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de 2 capas, hidden size 64 (`SimpleCausalPFNV2`) |
| Parametros totales | 82.562 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 50 pasos temporales de observacion, hasta 10 variables (zero-padded a 10) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo numerico sobre series temporales); no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (state_dict con `model_state_dict`, `optimizer_state_dict`, `config`, perdida de validacion y RMSE) |
| Entrada | Contexto observacional shape (50, 10), normalizado por su propia media y desviacion tipica |
| Entrenamiento | 15 epocas, batch 32, learning rate 1e-4, CPU, 100.000 SCM sinteticos |
| Entorno | Python 3.12, PyTorch 2.10.0, NumPy 2.4.2, NetworkX 3.6.1 |

## Arquitectura y entrenamiento

El modelo es un *prior-fitted network* (PFN) implementado como una GRU de dos capas con tamano oculto 64. La idea de los PFN es entrenar una red para que, dado un contexto de datos generado por un prior sintetico, emita directamente la prediccion bayesiana aproximada de una consulta, sin necesidad de reentrenar por tarea. Aqui el prior son sistemas causales estructurales temporales (SCM) simulados: grafos causales con hasta 10 nodos y series de 50 pasos, con una probabilidad de 0,7 de generar nodos descendientes.

El entrenamiento se realizo con `train_v2.py` usando sus valores por defecto: hidden size 64, 2 capas, batch 32, 15 epocas, learning rate 1e-4 y ejecucion en CPU. Los datos de entrenamiento se generaron con `generate_dataset_v2.py --n_scms 100000 --T 50 --max_nodes 10 --seed 777 --downstream_prob 0.7`, e incluyen aproximadamente un 15% de SCM con cambio de regimen (*regime switching*). El script de entrenamiento no fija semilla, por lo que reentrenar produce pesos distintos. La model card advierte de una discrepancia: el articulo indica hidden size 128, pero el checkpoint evaluado y publicado usa 64.

El conjunto de test (`test_set_threeway_1k.pt`) contiene 1.000 SCM retenidos con series observacionales e intervinientes emparejadas de forma (1000, 50, 10). Se genero con `--seed 99 --regime_switching_prob 0.0`, es decir, antes de anadir la familia de cambio de regimen al prior, por lo que no contiene SCM con cambio de regimen. Cada muestra tiene una consulta etiquetada como intervenida (573), descendiente (270) o no causal (157).

## Capacidades

- Prediccion de efectos de intervencion sobre series temporales simuladas a partir de un contexto observacional.
- Distincion entre consultas de tipo intervenido, descendiente y no causal (clasificacion de tres vias implicita en la evaluacion).
- Inferencia causal en un solo paso hacia adelante (amortized inference), sin optimizacion por muestra.
- Manejo de sistemas con hasta 10 variables mediante zero-padding.
- Normalizacion interna por media y desviacion tipica del contexto, tal como hace `evaluate_with_nmse.py`.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues: es un modelo puramente numerico.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Reproduccion de resultados academicos: cargar el checkpoint y el test set con `torch.load(..., weights_only=True)` y ejecutar `evaluate_with_nmse.py` para replicar la Tabla 2 del articulo; es el uso principal declarado por los autores.
- Linea base para investigacion en modelos fundacionales causales: sirve como referencia de PFN pequeno contra el que comparar arquitecturas mayores o priors mas ricos en series temporales.
- Prototipado de pipelines de inferencia causal sobre datos sinteticos: permite validar el flujo completo (generacion de SCM, entrenamiento, evaluacion con NMSE y Pred/GT) antes de escalar a modelos mayores.
- Estudio de estimacion de efectos bajo cambio de regimen: aunque el test set no contiene SCM con cambio de regimen, el prior de entrenamiento si incluye un 15%, lo que permite disenar experimentos de generalizacion fuera de distribucion.
- Docencia y formacion en inferencia causal: el modelo es lo bastante pequeno (82.562 parametros) para entrenarse en CPU en minutos, lo que facilita demostraciones practicas en aula o talleres.
- Analisis de sensibilidad de metricas: la model card documenta que el Pred/GT es una estadistica ruidosa (NMSE global entre 0,77 y 1,06 en cuatro reejecuciones), por lo que el checkpoint sirve para estudiar la variabilidad de las metricas de evaluacion causal.
- Integracion como modulo de referencia en frameworks de series temporales: al cargarse como `SimpleCausalPFNV2` de PyTorch, puede envolverse en un servicio interno de investigacion para consultas sinteticas, aunque no se recomienda su uso en produccion con datos reales.

## Benchmarks y rendimiento

Resultados declarados en la model card para la Tabla 2 (test set `test_set_threeway_1k.pt`, 1.000 muestras):

| Tipo de consulta | N | RMSE | NMSE | Pred/GT |
|---|---|---|---|---|
| Intervened | 573 | 226,39 | 1,41 | 0,95 |
| Downstream | 270 | 231,31 | 0,67 | 0,85 |
| Non-causal | 157 | 143,15 | 0,66 | 0,46 |
| Overall | 1000 | 216,87 | 0,99 | 0,85 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (82.562 parametros en precision float32 son aproximadamente 330 KB), mas el estado de la GRU y los tensores de entrada; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(..., weights_only=True)` y `SimpleCausalPFNV2(**ckpt["config"])`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los PFN causales para series temporales son una linea de investigacion reciente y la model card no incluye comparativas con otros checkpoints. Se puede senalar, a modo de referencia interna, que el propio articulo evalua el modelo frente a la linea base trivial de predecir la media (NMSE = 1), y que el NMSE global de 0,99 esta practicamente al nivel de esa linea base.

| Modelo | Parametros | Contexto | NMSE global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thummd/causal-time-prior-pfn` | 82.562 | 50 pasos x 10 variables | 0,99 | Apache 2.0 | Hugging Face |
| Linea base (prediccion de la media) | no aplica | no aplica | 1,00 | no aplica | no aplica |
| Otros PFN causales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Prueba de concepto: el NMSE global (0,99) esta cerca de 1, el valor de predecir la media. El checkpoint demuestra el pipeline, no es un estimador calibrado y no ha sido validado con datos reales.
- Los sistemas saturados dominan las metricas: los valores simulados se recortan a [-1000, 1000] y la trayectoria se conserva; alrededor del 29% de los SCM de entrenamiento y el 33% de los de test alcanzan el recorte, y concentran casi todo el error cuadratico sumado.
- El estadistico Pred/GT es ruidoso: en cuatro reejecuciones con los mismos datos de entrenamiento, el NMSE global en este test set vario entre 0,77 y 1,06, aunque el orden entre tipos de consulta se mantuvo estable; el ratio Pred/GT no causal fue de 0,72 a 0,90 frente al 0,46 de este checkpoint.
- Desajuste entre articulo y checkpoint: el texto del paper indica hidden size 128, pero el modelo publicado y evaluado usa 64.
- El test set no contiene SCM con cambio de regimen (se genero antes de anadir esa familia al prior), mientras que el entrenamiento incluye aproximadamente un 15%; la evaluacion no mide generalizacion a ese regimen.
- El script de entrenamiento no fija semilla, por lo que los resultados no son exactamente reproducibles bit a bit.
- Sin soporte para texto, vision, audio, tool calling ni agentes; no es adecuado para tareas de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un prototipo no validado en datos reales no se recomienda su despliegue en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/thummd/causal-time-prior-pfn
- Codigo: https://github.com/thummd/CausalTimePrior
- Articulo (OpenReview): https://openreview.net/forum?id=JbTgx2L9Z2
- Cita BibTeX (en la model card): `thumm2026interventional`, 1st ICLR Workshop on Time Series in the Age of Large Models, 2026.
