# nmit1309/federated-fraud-models

## Resumen

`nmit1309/federated-fraud-models` es un repositorio de investigacion que contiene 180 modelos finales de deteccion de fraude en tarjetas entrenados mediante aprendizaje federado con FedAvg, con y sin privacidad diferencial (DP-SGD). Lo publica el autor de GitHub nmit1309 como material de replicacion del articulo *Is Private Federated Fraud Detection Worth Joining?*. Cada artefacto es un perceptron multicapa (MLP) pequeno entrenado por cinco bancos simulados sobre dos conjuntos de datos tabulares: ULB (fraude en tarjetas europeas) y Sparkov (fraude sintetico).

El interes practico esta en la comparacion sistematica entre agregacion federada sin privacidad y con DP-SGD bajo distintos valores de epsilon y de parametro de heterogeneidad Dirichlet (alpha), lo que permite estudiar el coste de utilidad de la privacidad en clasificacion tabular desequilibrada. Los modelos son de tamano minimo (capas de 64 y 32 neuronas ocultas) y se distribuyen en formato `safetensors`, con un `index.csv` que documenta dataset, alpha, semilla, rondas, configuracion de privacidad y AUPRC en el conjunto de test global.

No obstante, el propio autor advierte que son modelos solo para investigacion: no deben usarse para decisiones sobre pagos reales, los modelos sin DP filtran informacion de pertenencia al conjunto de entrenamiento y las ejecuciones con ruido usan un generador con semilla fija, por lo que no constituyen una liberacion privada real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP): Linear(entrada, 64) + ReLU, Linear(64, 32) + ReLU, Linear(32, 1) con salida sigmoide |
| Parametros totales | No disponible de forma explicita; para ULB (30 entradas) equivale a 30*64+64 + 64*32+32 + 32*1+1 = 4.033 parametros; para Sparkov (23 entradas) 21.281 parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular por fila) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones; pesos en precision estandar de PyTorch) |
| Idiomas soportados | No disponible (entrada numerica tabular, sin texto) |
| Licencia | CC BY 4.0 para los pesos; MIT para el codigo del repositorio GitHub |
| Formato de pesos | `safetensors` (`load_file` de `safetensors.torch`) |
| Entradas | ULB: 30 features (`Time` como `(Time % 86400) / 86400`, `V1`–`V28`, `Amount` como `log1p(Amount) / 10`); Sparkov: 23 features ya preparadas en el repo de datasets |
| Salida | Probabilidad de fraude por fila mediante `torch.sigmoid` |
| Version de libreria | `pytorch` |
| Tamano del repositorio | 0.0 GB (180 ficheros de pesos pequenos) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de tres capas densas con activacion ReLU en las capas ocultas y salida escalar para clasificacion binaria. El entrenamiento es federado: cinco bancos simulados aplican FedAvg, con una epoca local por ronda, optimizador Adam con learning rate 1e-3 y batch de 512. El conjunto de configuraciones cubre dos datasets, distintos valores de alpha (100, 1 y 0.1) para modelar heterogeneidad entre clientes, dos horizontes (100 y 300 rondas) y entre 5 y 10 semillas segun combinacion.

En las variantes con privacidad se aplica DP-SGD con norma de recorte 3, muestreo de Poisson y delta = 1e-6, contabilizando la privacidad mediante un contador de Renyi por banco a lo largo de las 300 rondas. Los valores de epsilon cubiertos son 8, 4, 2, 1 y 0.5 dependiendo del dataset, ademas de una variante solo con recorte (clipping only) sin ruido. El epsilon protege una transaccion individual, no a un cliente completo. El ruido se genera con un generador con semilla fija para permitir repeticiones; por tanto los pesos resultantes ilustran el comportamiento del entrenamiento con DP pero no deben considerarse una liberacion genuinamente privada.

## Capacidades

- Clasificacion binaria tabular de fraude en tarjetas a partir de vectores de features numericas.
- Inferencia por lotes rapida: tres operaciones `Linear` sobre tensores `float32` de forma `(filas, n_in)`.
- Replicacion de resultados del articulo: 180 configuraciones que cubren datasets, alphas, rondas, semillas y niveles de privacidad.
- Analisis del compromiso utilidad-privacidad comparando variantes sin DP, con clipping y con DP-SGD a distintos epsilon.
- Entrenamiento federado con agregacion FedAvg y heterogeneidad Dirichlet parametrizada por alpha.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision ni audio.

## Casos de uso

- Investigacion academica sobre privacidad diferencial en aprendizaje federado: el repositorio ofrece pesos comparables entre configuraciones, lo que permite reproducir curvas de AUPRC frente a epsilon sin reentrenar.
- Estudio de heterogeneidad de clientes (no-IID): los modelos con alpha = 100, 1 y 0.1 permiten analizar como la particion de los datos entre cinco bancos afecta la convergencia de FedAvg.
- Analisis de ataques de inferencia de pertenencia: el autor senala que los modelos sin DP filtran pertenencia al conjunto de entrenamiento, por lo que sirven como caso de estudio para evaluar ataques MIA.
- Docencia en sistemas distribuidos y seguridad: los MLP son lo bastante pequenos para inspeccionar pesos y ejecutar en CPU en segundos, lo que facilita laboratorios sobre federacion y DP-SGD.
- Prototipado de pipelines de scoring de fraude tabular: la codificacion de features de ULB y Sparkov y la carga en PyTorch actuan como plantilla minima para un clasificador de referencia.
- Comparacion de utilitarios de contabilidad de privacidad: las variantes con epsilon = 8, 4, 2, 1 y 0.5 en Sparkov y hasta 0.5 en ULB permiten contrastar el efecto del contador de Renyi por banco.
- Analisis de fallos en privacidad extrema: el autor incluye modelos con epsilon pequeno que no llegaron a aprender, utiles para estudiar el umbral de colapso de utilidad bajo ruido.

## Benchmarks y rendimiento

| Escenario (ULB, alpha = 1, 300 rondas) | AUPRC |
|---|---|
| FedAvg sin DP | 0,766 |
| FedAvg con DP-SGD, epsilon = 8 | 0,719 |
| FedAvg con DP-SGD, epsilon = 4 | 0,701 |
| FedAvg con DP-SGD, epsilon = 2 | 0,683 |
| MLP local (referencia) | 0,716 |
| XGBoost local (referencia) | 0,754 |

Los valores con DP corresponden a la media de 5 semillas. El autor indica que algunos modelos con epsilon pequeno no llegaron a aprender y aun asi se incluyen en el repositorio porque el articulo los contabiliza. No se publican resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable, ya que cada modelo tiene unos pocos miles de parametros y ocupa del orden de decenas de kilobytes en `float32`.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna ejecuta inferencia por lotes en milisegundos.
- Cabe en cualquier GPU de consumidor (RTX 4090, RTX 3060, incluso iGPU) y en entornos sin GPU.
- Opciones de despliegue: PyTorch en Python (`load_file` de `safetensors` y `torch.nn.Sequential`), exportacion a TorchScript u ONNX, y ejecucion en un Space de Hugging Face (el autor publica una demo en vivo).
- Latencia y throughput estimados: no disponibles de forma explicita; por el tamano de la red, la inferencia sobre lotes medianos esta limitada por la carga y serializacion de datos, no por el calculo.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Privacidad | Datos | Licencia |
|---|---|---|---|---|---|
| nmit1309/federated-fraud-models | FedAvg con MLP | ~4.033 (ULB) / ~21.281 (Sparkov) | DP-SGD opcional (epsilon 0.5–8), clipping | ULB y Sparkov | CC BY 4.0 (pesos), MIT (codigo) |
| MLP local ULB (referencia del articulo) | Entrenamiento central/local | No disponible | Ninguna | ULB | No aplica |
| XGBoost local ULB (referencia del articulo) | Arboles potenciados | No disponible | Ninguna | ULB | No aplica |
| Modelos de deteccion de fraude tabular publicados en HF | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de parametros, contexto ni resultados de benchmarks detallados para los clasificadores de referencia del articulo, solo los AUPRC mostrados en la seccion anterior.

## Limitaciones y advertencias

- Solo para investigacion: el autor indica explicitamente que los modelos no deben usarse para decisiones reales sobre pagos.
- Fuida de privacidad sin DP: los modelos sin privacidad diferencial filtran informacion de pertenencia y los ataques descritos en el articulo la detectan. Los datos de entrenamiento son publicos, por lo que publicar los pesos no expone registros privados reales, pero si ilustra el riesgo.
- Las ejecuciones con ruido usan un generador con semilla fija, por lo que no son una liberacion privada genuina.
- epsilon protege una sola transaccion, no a un cliente; no asegura privacidad a nivel de usuario.
- Algunos modelos con epsilon pequeno no aprendieron, por lo que su rendimiento no es representativo de un uso en produccion.
- Rendimiento modesto: AUPRC de 0,683–0,766 frente a 0,754 de XGBoost local, con el descenso adicional que impone la privacidad diferencial.
- Requiere ingenieria de features especifica (transformacion de `Time` y `Amount` en ULB, 23 features de Sparkov); una entrada fuera de ese esquema produce predicciones invalidas.
- No hay soporte multilingue ni de texto: es exclusivamente clasificacion tabular.
- Licencia CC BY 4.0 en los pesos (permite uso comercial con atribucion) y MIT en el codigo, pero la advertencia de "solo investigacion" del autor limita de facto su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nmit1309/federated-fraud-models
- Dataset de particiones: https://huggingface.co/datasets/nmit1309/federated-fraud-partitions
- Demo en vivo: https://huggingface.co/spaces/nmit1309/federated-fraud-demo
- Codigo del articulo: https://github.com/nmit1309/fraud-detection
- PDF del articulo: https://github.com/nmit1309/fraud-detection/blob/master/paper_en/main.pdf
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
