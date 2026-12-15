# Neurips-2026-MLIntern-Repro/slingshot-guard

## Resumen

`slingshot-guard` es una herramienta de una sola clase en PyTorch publicada por el usuario Neurips-2026-MLIntern-Repro como parte de su reproducción del artículo arXiv 2605.06152. No es un modelo generativo ni un checkpoint de pesos: es un módulo de código (`slingshot_guard.py`) que implementa `TrueClassCrossEntropyLoss`, un reemplazo directo de `nn.CrossEntropyLoss`, y `rounding_report`, una función de diagnóstico que mide la saturación numérica de un lote. El problema que aborda son los picos de pérdida tardíos ("Slingshot loss spikes") observados en entrenamientos prolongados, causados por el redondeo a float32 de la probabilidad de la clase verdadera a exactamente 1.

La propuesta es relevante porque el valor de la función de pérdida no cambia (se verifica con `torch.equal` frente a `nn.CrossEntropyLoss`); solo se corrige el gradiente. En cada fila se resta de la entrada de la clase verdadera la suma en float32 del gradiente de logits, de modo que cada fila suma cero como ocurriría en aritmética exacta. El repositorio no declara arquitectura, parámetros, contexto ni idiomas porque no es un modelo de lenguaje, sino una utilidad de entrenamiento con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; utilidad de funcion de perdida en PyTorch (no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (codigo Python; no se publican pesos) |

## Arquitectura y entrenamiento

El componente principal, `TrueClassCrossEntropyLoss`, replica la interfaz de `nn.CrossEntropyLoss` y conserva el mismo valor de forward. La correccion se aplica unicamente al gradiente: cuando un clasificador ajusta un ejemplo, float32 redondea la probabilidad de la clase verdadera a 1, de modo que la entrada correspondiente del gradiente de logits pasa a ser 0 en lugar de −S (siendo S la probabilidad total sobre las demas clases). El error resultante, S·e_y, se descompone en una ruta media (S/C)·1, con peso 1/√C, y una ruta de clase S·(e_y − 1/C), con peso √(1 − 1/C), que supone el 94,9 % del error con C = 10 y el 99,5 % con C = 99.

La proyeccion de suma cero del articulo original elimina solo la ruta media, por lo que no basta en CIFAR-10. Esta herramienta devuelve la cantidad redondeada a la entrada de la clase verdadera, eliminando ambas rutas. Se incluye ademas `RouteCrossEntropyLoss(a, b)` para experimentar con fracciones arbitrarias de cada ruta: `a = b = 1` equivale a float32 plano, `a = 0, b = 1` a la proyeccion de suma cero y `a = b = 0` a la correccion. Soporta `ignore_index` (las filas afectadas no se tocan), entradas con forma `(N, C, d1, …)`, pesos de clase, `reduction` y `label_smoothing`; los objetivos de probabilidad pasan sin cambios porque no tienen una clase verdadera unica. El coste es una pasada adicional sobre el gradiente de logits y ninguna copia extra de los logits.

## Capacidades

- Reemplazo directo de `nn.CrossEntropyLoss` con valor de forward identico (comprobado con `torch.equal`).
- Correccion del gradiente en float32 para que cada fila sume cero, coincidiendo con el gradiente en float64 dentro del redondeo ordinario de float32 (mas de 1.000 veces mas cerca que float32 plano en las pruebas).
- Diagnostico de saturacion mediante `rounding_report`, que devuelve metricas como `saturated`, `row_sum_norm`, `mean_route`, `class_route` y `class_share`.
- Soporte de `ignore_index`, formas secuenciales `(N, C, d1, …)`, pesos de clase, `reduction='sum'` y `label_smoothing`.
- Modo experimental `RouteCrossEntropyLoss(a, b)` para aislar las rutas media y de clase.
- Suite de 11 pruebas en `test_guard.py` (unos 2 s en CPU) y demo `demo.py` con MLP de 5 capas y ancho 512 sobre 200 imagenes de CIFAR-10.
- No incluye capacidades de generacion de texto, vision, tool calling ni agentes.

## Casos de uso

- Entrenamiento de clasificadores pequenos en float32: sustituir `nn.CrossEntropyLoss` por `TrueClassCrossEntropyLoss` en MLPs y redes de vision para eliminar picos de perdida tardios sin cambiar la curva de perdida ni el valor de la funcion objetivo, como se demuestra en el MLP de CIFAR-10 con AdamW, lr 1e-3 y 1.200 epocas.
- Auditoria de estabilidad numerica en pipelines existentes: invocar `rounding_report` sobre lotes de logits para medir la proporcion de filas saturadas (`saturated`) y anticipar picos antes de que ocurran; en los experimentos, la proporcion sube a ~0,8 y cae a ~0 en cada pico con float32 plano, mientras que con la correccion se mantiene en 1,0.
- Reproduccion de resultados cientificos: replicar el script de division modular del articulo (p = 97, 100.000 pasos) con la regla de correccion registrada antes de ejecutar, reduciendo los picos aproximadamente diez veces respecto a float32 plano.
- Experimentacion con rutas de gradiente: usar `RouteCrossEntropyLoss(a, b)` para estudiar por separado el efecto de la ruta media y la ruta de clase en la aparicion de picos, por ejemplo comparando `a = 0, b = 1` (proyeccion de suma cero) con `a = b = 0` (correccion completa).
- Integracion en entrenamientos con etiquetas ignoradas o pesos de clase: aplicar la correccion en tareas con `ignore_index` o class weights manteniendo el mismo valor de perdida y la mejora en la suma nula de filas, segun las pruebas incluidas.
- Formacion y docencia: usar la demo (`python demo.py --seeds 42 43 44`) y las pruebas para ilustrar como el redondeo en float32 rompe la conservacion del gradiente en problemas de clasificacion saturados.

## Benchmarks y rendimiento

Resultados de la reproduccion del articulo con el `CIFAR10.py` de los autores, configuracion MLP del paper, semillas 42–46:

| Configuracion | Semillas con picos | Picos |
|---|---|---|
| Float32, tal cual | 5/5 | 79 |
| Proyeccion de suma cero (solucion del paper) | 5/5 | 33 |
| Correccion de clase verdadera (esta herramienta) | 0/5 | 0 |
| Perdida en float64 | 0/5 | 0 |

Demo propia (`demo.py`, torch 2.8, CPU, 200 imagenes CIFAR-10, MLP de 5 capas ReLU de ancho 512, AdamW full-batch, 1.200 epocas):

| Semilla | Picos con `nn.CrossEntropyLoss` (epocas) | Picos con `TrueClassCrossEntropyLoss` |
|---|---|---|
| 42 | 2 (578, 1090) | 0 |
| 43 | 2 (602, 1087) | 0 |
| 44 | 2 (668, 1177) | 0 |

En el script de division modular de los autores (p = 97, 100.000 pasos), la correccion y la perdida en float64 reducen los picos aproximadamente diez veces. Con 15 semillas, cada metodo presento 3 picos, mientras que la proyeccion de suma cero dio 25 picos en 5 semillas.

## Requisitos de hardware

- No requiere GPU: las pruebas y la demo estan pensadas para CPU (unos 2 s para la suite y aproximadamente 1 min por ejecucion de la demo en un portatil).
- Dependencias: `torch`, `pytest`, `numpy`, `pyarrow`, `pillow` y `huggingface_hub`.
- No hay estimacion de VRAM ni de throughput porque no se trata de un modelo de inferencia; el coste adicional es una pasada sobre el gradiente de logits sin copia extra de los logits.
- Compatible con cualquier entorno PyTorch; no se ha probado con precision mixta ni con modelos grandes.
- Opciones de despliegue: instalacion directa como modulo Python (`from slingshot_guard import TrueClassCrossEntropyLoss, rounding_report`); no aplica vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Alternativa | Tipo | Valor de forward | Gradiente | Coste | Licencia |
|---|---|---|---|---|---|
| `nn.CrossEntropyLoss` (float32) | Funcion de perdida estandar | Igual | Filas no suman cero al saturar | Minimo | Apache 2.0 (PyTorch) |
| Proyeccion de suma cero (paper) | Correccion de gradiente | Igual | Elimina solo la ruta media | Bajo | No disponible |
| Perdida en float64 | Precision extendida | Equivalente | Correcto en CIFAR-10; residual en division modular | Requiere upcasting de logits | Apache 2.0 (PyTorch) |
| `TrueClassCrossEntropyLoss` | Esta herramienta | Igual | Elimina ambas rutas | Una pasada extra sobre el gradiente | Apache 2.0 |

## Limitaciones y advertencias

- Configuraciones probadas: MLPs pequenos en CIFAR-10 con Adam o AdamW y el script de division modular de los autores. No se han probado modelos grandes ni precision mixta.
- En division modular la correccion no es completa: con 15 semillas, tanto esta correccion como float64 presentaron 3 picos cada una; el residual no proviene del redondeo de la perdida y la herramienta no puede eliminarlo.
- Los picos pueden ser utiles: el articulo relaciona cada pico con un salto en precision de test en aritmetica modular; eliminar los picos podria eliminar tambien ese efecto.
- La perdida en float64 funciona aproximadamente igual de bien en CIFAR-10, a cambio de convertir los logits a doble precision; esta herramienta mantiene float32.
- Con objetivos de probabilidad no se aplica correccion, porque no existe una clase verdadera unica; con `label_smoothing` el error apenas aparece.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay pipeline, idiomas declarados ni pesos publicados.
- Riesgo de alucinacion y sesgos: no aplica al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/slingshot-guard
- Articulo: https://arxiv.org/abs/2605.06152
- Space de reproduccion: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-slingshot-2605.06152
