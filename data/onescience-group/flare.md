# OneScience-Group/FLARE

## Resumen

FLARE (Fast Low-rank Attention Routing Engine) es un operador neuronal diseñado para resolver problemas de dinámica de fluidos computacional (CFD) sobre geometrías complejas. Este repositorio en concreto, publicado por OneScience-Group, reproduce el experimento bidimensional de flujo en tubería curva (Pipe) descrito en el artículo original de FLARE (arXiv:2508.12594). El modelo predice la velocidad horizontal del fluido a partir de las coordenadas de una tubería curva discretizada en una malla de 129x129 puntos.

A diferencia de los modelos de lenguaje, FLARE es un operador neuronal especializado: aprende un mapeo entre campos definidos sobre geometrías (coordenadas de entrada) y campos de solución (flujo de salida), lo que lo sitúa en la familia de los neural operators aplicados a simulación física. La arquitectura emplea bloques de enrutamiento con atención de bajo rango, ocho bloques, anchura 64, ocho cabezas de atención y 128 consultas latentes por cabeza.

El interés de esta ficha es doble: por un lado, documenta una reproducción reproducible de un resultado publicado (con una diferencia de error relativo L2 del 13,94% respecto al paper); por otro, sirve como referencia práctica para quien quiera evaluar operadores neuronales en problemas de CFD con geometrías no triviales. El repositorio ocupa 0,1 GB e incluye pesos y scripts de inferencia y entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal con bloques de enrutamiento y atencion de bajo rango (FLARE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; malla de 129x129 puntos por muestra |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no aplica (modelo de simulacion fisica, no linguistico) |
| Licencia | other (consultar terminos en el repositorio) |
| Formato de pesos | checkpoint PyTorch `.pth` (`weight/best_model.pth`) |
| Numero de bloques de enrutamiento | 8 |
| Anchura (width) | 64 |
| Cabezas de atencion | 8 |
| Consultas latentes por cabeza | 128 |
| Entrada | Coordenadas de tuberia curva en malla 129x129 (canal Q, indice 0) |
| Salida | Campo de velocidad horizontal del flujo |
| Framework | PyTorch (Python 3.10) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

FLARE es un operador neuronal que combina bloques de enrutamiento con mecanismos de atención de bajo rango. La configuración publicada consta de ocho bloques de enrutamiento, anchura de 64 canales, ocho cabezas de atención y 128 consultas latentes por cabeza. La entrada son las coordenadas de la tubería curva sobre una malla regular de 129x129, y la salida es el campo de velocidad horizontal. El modelo no procesa texto ni secuencias lingüísticas: opera sobre campos discretizados en mallas.

El entrenamiento se realizó sobre 1.000 casos del dataset Geo-FNO Pipe, con una única ejecución completa de 500 épocas. Los 200 casos siguientes se reservaron para test. La model card indica que el mejor checkpoint se seleccionó usando el mismo conjunto de test, y que la implementación emplea normalización identidad donde el paper no es explícito; ambas circunstancias limitan la comparabilidad directa con los resultados originales. No se documenta el número total de tokens ni composición de dataset en el sentido habitual de los modelos de lenguaje, ya que no aplica.

## Capacidades

- Predicción de campos de velocidad horizontal en flujos bidimensionales sobre tuberías curvas.
- Aprendizaje de mapeos coordenada-a-campo sobre mallas regulares de 129x129.
- Reproducción de un experimento CFD publicado (Pipe) con métricas verificables.
- Inferencia sobre lotes de casos mediante `scripts/inference.py`.
- Evaluación de resultados y generación de métricas mediante `scripts/result.py`.
- Reentrenamiento completo desde cero mediante `scripts/train.py` (previa reubicación de `weight/` y `results/`).
- Soporte de ejecución en GPU y DCU (aceleradores AMD) mediante los extras `onescience[cfd-gpu]` y `onescience[cfd-dcu]`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por su naturaleza de operador físico.

## Casos de uso

- Validación de reproducibilidad de operadores neuronales: sirve para contrastar la implementación propia frente al resultado del paper (L2 relativo 0,00324737 frente a 0,00285), un caso práctico para grupos que replican experimentos de CFD con IA.
- Simulación rápida de flujo en tuberías curvas: dado que el modelo sustituye una simulación numérica costosa por una inferencia directa sobre la malla, es útil para exploraciones paramétricas de geometría de tubería en fase de diseño.
- Generación de campos de velocidad para condiciones de contorno en códigos CFD: el campo predicho puede emplearse como inicialización o condición de entrada en solvers tradicionales, reduciendo iteraciones de convergencia.
- Docencia e investigación en neural operators: el paquete incluye scripts de entrenamiento e inferencia y un dataset público (OneScience/HO-FNO-Pipe), lo que facilita su uso como ejemplo didáctico reproducible.
- Benchmark interno de infraestructura GPU/DCU: al ser un modelo pequeño (repo de 0,1 GB) con flujo de entrenamiento e inferencia definido, resulta adecuado para probar pipelines en aceleradores AMD o NVIDIA.
- Prototipado de gemelos digitales de redes de tuberías: la predicción de velocidad sobre geometrías curvas puede integrarse en modelos de mayor escala que necesiten estimaciones rápidas de flujo por segmento.
- Estudio de atención de bajo rango en operadores: comparar el comportamiento de los bloques de enrutamiento con otras arquitecturas de neural operators en el mismo dataset.

## Benchmarks y rendimiento

La model card proporciona un único resultado cuantitativo: el error relativo L2 sobre 200 casos de test.

| Metrica | FLARE (esta reproduccion) | FLARE (paper) | Diferencia |
|---|---|---|---|
| Error relativo L2 (200 casos) | 0,00324737 | 0,00285 | +13,94% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no es lingüístico. Tampoco se documentan métricas adicionales (MAE, RMSE, tiempos de inferencia) más allá del L2 relativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la anchura 64 con ocho bloques, la huella de pesos es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte PyTorch; la model card menciona ejecución en GPU y DCU (aceleradores AMD) mediante los extras de OneScience.
- GPU de consumo: previsiblemente compatible con RTX 3060, RTX 4090 y similares, dado el reducido tamaño del modelo; no se especifica VRAM mínima.
- Opciones de despliegue: scripts propios (`scripts/inference.py`, `scripts/result.py`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno: Python 3.10, PyTorch, `onescience[cfd-gpu]` o `onescience[cfd-dcu]`, y `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/malla | Resultado Pipe (L2 rel.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FLARE (esta reproduccion) | Neural operator con atencion de bajo rango | no disponible | 129x129 | 0,00324737 | other | Hugging Face |
| FLARE (paper original) | Neural operator con atencion de bajo rango | no disponible | 129x129 | 0,00285 | no disponible | arXiv |
| Geo-FNO | Fourier neural operator sobre geometria | no disponible | 129x129 | no disponible en esta ficha | no disponible | GitHub (neuraloperator/Geo-FNO) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas como DeepONet, FNO estándar u otros operadores en el mismo benchmark. La comparación más directa posible es con el resultado del paper original, que se incluye arriba.

## Limitaciones y advertencias

- El mejor checkpoint se seleccionó usando el mismo conjunto de test, lo que introduce un sesgo optimista en la métrica reportada.
- La implementación usa normalización identidad donde el paper no es explícito, lo que limita la comparabilidad directa con el resultado original.
- El error relativo L2 es un 13,94% superior al del paper (0,00324737 frente a 0,00285).
- Solo se completó una ejecución de entrenamiento de 500 épocas; no hay evidencia de variabilidad entre semillas ni de robustez estadística.
- El modelo está especializado en un único problema (Pipe 2D) y no generaliza a otras geometrías o condiciones sin reentrenamiento.
- La licencia es "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial o redistribución.
- Los datos originales provienen de Geo-FNO y su redistribución está sujeta a los términos de dicho proyecto; la model card advierte de verificar las condiciones antes de redistribuir.
- No es un modelo de lenguaje: no soporta generación de texto, código, tool calling ni agentes; cualquier uso en esos ámbitos es inadecuado.
- No se documentan sesgos, riesgos de alucinación en el sentido lingüístico ni limitaciones idiomáticas, por no aplicar a su naturaleza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/FLARE
- Paper FLARE: https://arxiv.org/pdf/2508.12594
- Dataset OneScience/HO-FNO-Pipe en ModelScope: https://www.modelscope.cn/datasets/OneScience/HO-FNO-Pipe
- Repositorio Geo-FNO (origen de los datos): https://github.com/neuraloperator/Geo-FNO
