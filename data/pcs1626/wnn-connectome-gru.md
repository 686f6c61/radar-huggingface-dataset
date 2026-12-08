# PCS1626/wnn-connectome-gru

## Resumen

WNN Connectome GRU es un modelo recurrente de tipo GRU (Gated Recurrent Unit) disenado especificamente para la prediccion de series temporales de libros de ordenes limite (limit order book, LOB) en entornos de produccion con requisitos estrictos de latencia y memoria. Lo desarrolla el autor independiente PCS1626 y se publica bajo licencia MIT. A diferencia de los transformers habituales en modelado de series temporales, este modelo apuesta por una recurrencia causal pura con estado fijo, lo que le permite inferencia fila a fila con coste computacional y de memoria constante por paso.

El modelo resuelve el problema del forecasting en streaming sobre secuencias muy largas (del orden de decenas de millones de pasos) donde un transformer con atencion cuadratica resultaria inviable. Su arquitectura de dos capas GRU con estado oculto de 128 dimensiones y una cabeza MLP ligera procesa 113 caracteristicas por paso (112 de LOB mas una volatilidad rodante causal) y emite predicciones para dos horizontes temporales (t0 y t1).

Es relevante ahora porque demuestra un enfoque de ingenieria de produccion para modelos financieros: cuantizacion a ONNX, compilacion JIT de caracteristicas con Numba, reutilizacion de buffers de estado y verificacion de paridad entre entrenamiento e inferencia. El modelo alcanzo el puesto 1156 de 5837 en una competicion de prediccion de LOB, con un Weighted Pearson de 0,64747 en el leaderboard final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de dos capas (no bidireccional) con cabeza MLP |
| Parametros totales | no disponible (no declarado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; estado recurrente de 128 dimensiones por capa, sin ventana fija |
| Tipos de cuantizacion | no disponible (exportacion a ONNX float32) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX |
| Entrada | 113 caracteristicas por paso (112 LOB + 1 volatilidad rodante causal) |
| Salida | 2 valores (predicciones t0 y t1) |
| Tamano del repositorio | 0,0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente con dos capas GRU de 128 unidades ocultas cada una, sin bidireccionalidad para preservar la causalidad necesaria en streaming. La salida de la segunda capa pasa por una cabeza MLP compuesta por Linear(128 a 128), activacion GELU, dropout de 0,05 y Linear(128 a 2). El autor documenta que la cabeza MLP aporto +0,005 al score frente a una proyeccion lineal simple, y que el dropout solo se aplica en la cabeza, no entre capas GRU, porque el dropout inter-capa degradaba el flujo de estado temporal durante la inferencia en streaming.

El modelo se entreno sobre el dataset wnn-connectome con 113 caracteristicas de entrada por paso. No se detalla en la model card el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). La innovacion tecnica principal no esta en el entrenamiento sino en la optimizacion de inferencia: compilacion JIT con Numba para la caracteristica de volatilidad rodante, I/O binding de ONNX Runtime para minimizar copias de memoria, buffers de estado preasignados y reutilizados en cada paso, y modo de ejecucion secuencial con un solo hilo para evitar contencion. El autor documenta tambien un caso de discrepancia silenciosa entre entrenamiento e inferencia (orden de aplicacion del nan_to_num respecto a la normalizacion) que degradaba el score aproximadamente 0,003, lo que subraya la importancia de la verificacion de paridad.

## Capacidades

- Prediccion de series temporales financieras de libro de ordenes limite a partir de 113 caracteristicas por paso.
- Inferencia en streaming fila a fila con estado recurrente persistente y coste O(1) por paso.
- Prediccion multi-horizonte de dos pasos (t0 y t1) en una sola pasada.
- Exportacion a ONNX para despliegue en runtime optimizado.
- Procesamiento de secuencias muy largas (39,4 millones de pasos en 29 minutos) sin crecimiento de memoria.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No es un modelo linguistico: no genera texto ni tiene capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de microestructura de mercado en produccion: el modelo consume eventos de libro de ordenes en tiempo real y emite predicciones de retorno a dos horizontes con latencia sub-milisegundo, adecuado para alimentar motores de ejecucion algoritmica.
- Senalizacion para market making: gracias a su coste O(1) por paso y estado persistente, puede mantener senales actualizadas continuamente sobre un flujo de eventos sin necesidad de reventanar el contexto.
- Backtesting de alta frecuencia: el modelo procesa 39,4 millones de pasos en 29 minutos en CPU, lo que permite simular estrategias sobre historicos extensos con un presupuesto de computo reducido.
- Despliegue en infraestructura sin GPU: al ejecutarse en ONNX Runtime sobre CPU con un solo hilo, encaja en entornos de baja latencia donde no hay aceleradores disponibles.
- Deteccion de regimenes de volatilidad: la caracteristica de volatilidad rodante causal integrada en la entrada permite al modelo adaptar sus predicciones a cambios de regimen sin ingenieria de caracteristicas adicional.
- Investigacion en modelado de LOB: sirve como linea base reproducible (licencia MIT, exportacion ONNX) para comparar arquitecturas recurrentes frente a transformers en tareas de forecasting financiero.
- Integracion en pipelines de trading automatizado: la exportacion a ONNX y la gestion de estado por buffers permiten encapsular el modelo como componente de un sistema mayor de senalizacion.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Weighted Pearson (leaderboard final) | 0,64747 | Competicion, ranking global |
| Weighted Pearson (validacion local) | 0,6724 | Conjunto de validacion reservado |
| Ranking global | 1156 / 5837 | Top 20 % |
| Velocidad de inferencia | ~22.100 pasos/s | CPU estandar |
| Tiempo de ejecucion | 29 minutos | 39,4 millones de pasos secuenciales (50 % por debajo del limite de 60 minutos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo linguistico.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU.
- GPU recomendadas: no disponible; la model card no documenta despliegue en GPU.
- Cabe en GPU consumer: si, por el reducido tamano del estado oculto (128 dimensiones por capa), aunque no se documenta el uso en GPU.
- Opciones de despliegue: ONNX Runtime (con I/O binding y modo secuencial), PyTorch, y compilacion JIT de caracteristicas con Numba.
- Latencia y throughput: ~22.100 pasos/s en CPU estandar; 39,4 millones de pasos en 29 minutos con un solo hilo de ejecucion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WNN Connectome GRU | GRU 2 capas, 128 ocultas | Estado O(1), sin ventana fija | Weighted Pearson 0,64747 | MIT | Hugging Face |
| Transformers para LOB | Atencion, O(T^2) | Ventana limitada | no disponible | variable | no disponible |
| LSTM para series temporales | Recurrente | Estado O(1) | no disponible | variable | no disponible |

No se dispone de datos de benchmarks comparables de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo financiero, puede heredar sesgos del dataset wnn-connectome y del periodo historico cubierto.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las predicciones financieras pueden ser erroneas o no generalizables fuera del regimen de entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo linguistico; no procesa texto ni tiene capacidades multilingues. Su contexto es el estado recurrente, sin ventana explicita.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion.
- Caveat de produccion: el autor documenta un fallo de paridad entre entrenamiento e inferencia en el orden de aplicacion de nan_to_num y normalizacion que degrado el score ~0,003; es imprescindible verificar la paridad numerica antes de desplegar.
- El modelo depende de la ingenieria de caracteristicas (volatilidad rodante causal compilada con Numba) y de la configuracion de ONNX Runtime; cambios en el pipeline pueden alterar los resultados.
- No se documentan los parametros totales ni el tamano exacto del checkpoint, lo que dificulta estimar requisitos de memoria con precision.

## Enlaces

- Hugging Face: https://huggingface.co/PCS1626/wnn-connectome-gru
- Dataset wnn-connectome: no disponible (referenciado en la model card sin enlace directo)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
