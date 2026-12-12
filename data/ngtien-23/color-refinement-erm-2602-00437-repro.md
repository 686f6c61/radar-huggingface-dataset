# ngtien-23/color-refinement-erm-2602-00437-repro

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una reproduccion independiente de un resultado empirico publicado en el articulo arXiv 2602.00437 (Zhu y Chen, "Exact Instance Compression for Convex Empirical Risk Minimization via Color Refinement", NeurIPS 2026). El autor, ngtien-23, implementa desde cero el metodo de compresion exacta de instancias basado en refinamiento de color (color refinement) y verifica la Tabla 3 del articulo, que afirma que la compresion reduce el conjunto de datos `skin_nonskin` de 245.057 a 51.444 muestras y el conjunto `Titanic` de 1309×378 a 1147×367, con una reduccion del tiempo de CPU de extremo a extremo de 1,22 s a 0,34 s y de 3,83 s a 0,61 s respectivamente.

El veredicto de la reproduccion es mixto: la exactitud del metodo se confirma (las soluciones del problema comprimido coinciden con las del original, con brechas objetivas iguales o mas ajustadas que las del articulo), pero la aceleracion no se reproduce en ningun configuracion de CPU probada. De hecho, el pipeline comprimido resulta entre un 180 % y un 324 % mas lento que el entrenamiento original, lo que sugiere que la aceleracion reportada en el articulo depende de una configuracion de hardware no declarada.

El interes de este repositorio es metodologico: documenta de forma transparente una discrepancia entre un resultado publicado y su reproduccion, e incluye el codigo, los datos de tiempos (50 ensayos por configuracion) y los registros de ejecucion. No es un artefacto para inferencia ni para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de reproduccion cientifica, no un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo con parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (el codigo y la documentacion estan en ingles) |
| Licencia | MIT |
| Formato de pesos | No aplica (scripts Python y ficheros JSON de resultados) |

## Arquitectura y entrenamiento

El repositorio implementa el metodo de compresion exacta de instancias descrito en el articulo, que combina refinamiento de color (una variante del algoritmo de Weisfeiler-Leman) con regresion logistica binaria sin regularizacion. El pipeline consta de seis pasos: inicializacion de la particion de muestras y de la particion de caracteristicas segun el producto Xᵀy; refinamiento iterativo hasta obtener la particion equitativa mas gruesa que refina las particiones iniciales; compresion de filas promediando las muestras de cada color y generando hasta dos muestras ponderadas por color (etiqueta 1 y etiqueta 0, con peso igual al tamano del color); entrenamiento con `LogisticRegression(penalty=None, max_iter=10000)` de scikit-learn sobre los datos comprimidos, con `StandardScaler` aplicado previamente; elevacion de la solucion al espacio original mediante desescalado y mapeo de coeficientes; y medicion de tiempos con 50 ensayos por configuracion.

La implementacion de la compresion esta escrita en Python y NumPy, no en el C++ de los autores originales (que no esta publicado), lo que segun el autor la hace entre 2 y 4 veces mas lenta que la de referencia. El autor senala que incluso acreditando los tiempos de compresion del articulo (0,152 s y 0,019 s), el pipeline de extremo a extremo sigue siendo mas lento que el entrenamiento original. Se probaron dos configuraciones de hilos (BLAS por defecto y un solo hilo con OpenBLAS/OMP/MKL) en maquinas de 2 vCPU clase Xeon 8375C, y se realizo una reejecucion de confirmacion en una segunda maquina.

## Capacidades

- Reproduccion verificable de la Tabla 3 del articulo arXiv 2602.00437, con codigo completo en `reproduce.py`.
- Implementacion del algoritmo de refinamiento de color por rondas (equivalente al algoritmo 1 del articulo basado en pila).
- Compresion exacta de instancias para regresion logistica binaria sin regularizacion.
- Medicion de tiempos con 50 ensayos, intervalos de media y desviacion tipica, en dos configuraciones de hilos.
- Comparacion de brechas objetivas absolutas y relativas, y de probabilidades predichas (`max |Δp̂|`).
- Generacion de ficheros de resumen (`summary_default.json`, `summary_single.json`) y registro de ejecucion en Hugging Face Jobs.
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Verificacion de resultados cientificos: un investigador puede ejecutar `python reproduce.py --trials 50` para contrastar de forma independiente las cifras de compresion y tiempos del articulo antes de construir sobre ellas.
- Auditoria de afirmaciones de aceleracion: el repositorio documenta como la aceleracion reportada depende de hardware no declarado, util para revisores o comites de conferencia que evaluen la reproducibilidad de un trabajo.
- Punto de partida para implementaciones en C++: dado que el codigo oficial de los autores no esta publicado, este repositorio sirve como referencia en Python para portar el metodo a un lenguaje de alto rendimiento.
- Docencia en metodos de compresion de datos: el pipeline es lo bastante compacto para usarse como ejemplo practico de refinamiento de color aplicado a problemas de minimizacion de riesgo empirico convexo.
- Estudio de metodologia de benchmarking: los datos de tiempos en dos configuraciones de BLAS y dos maquinas ilustran la sensibilidad de las comparaciones de rendimiento a la configuracion del entorno.
- Base para experimentos con otros conjuntos de datos: el codigo es modular y permite sustituir `skin_nonskin` o `Titanic` por otros problemas de regresion logistica binaria.

## Benchmarks y rendimiento

Los datos medidos por el autor (50 ensayos, media ± desviacion tipica en segundos) se comparan con las cifras del articulo:

| Conjunto y configuracion | Original | Compresion | Reducido | Extremo a extremo | e2e / original | e2e / original (articulo) |
|---|---|---|---|---|---|---|
| skin, BLAS por defecto | 0,2265 ± 0,0527 | 0,3457 ± 0,0268 | 0,0615 ± 0,0265 | 0,4072 ± 0,0399 | 179,8 % | 28 % |
| skin, un hilo | 0,1282 ± 0,0105 | 0,2606 ± 0,0201 | 0,0349 ± 0,0038 | 0,2956 ± 0,0206 | 230,6 % | 28 % |
| Titanic, BLAS por defecto | 0,0651 ± 0,0199 | 0,0879 ± 0,0159 | 0,0591 ± 0,0275 | 0,1470 ± 0,0339 | 225,9 % | 16 % |
| Titanic, un hilo | 0,0307 ± 0,0037 | 0,0639 ± 0,0051 | 0,0294 ± 0,0033 | 0,0932 ± 0,0059 | 303,6 % | 16 % |

Brechas objetivas:

| Conjunto | Brecha absoluta | Brecha relativa | max abs(Δp̂) | Brecha del articulo (abs / rel) |
|---|---|---|---|---|
| skin_nonskin | 0,0 | 0,0 % | 3,1×10⁻¹⁴ | 6,4958×10⁻⁴ / 1,0764×10⁻⁶ % |
| Titanic | 1,595×10⁻⁵ | 4,225×10⁻⁶ % | 1,431×10⁻³ | 4,9659×10⁻³ / 1,3156×10⁻³ % |

La reejecucion en una segunda maquina confirmo los conteos y dio para skin en un hilo: original 0,0325 ± 0,0022 s, compresion 0,0724 ± 0,0055 s, reducido 0,0327 ± 0,0034 s, extremo a extremo 0,1051 ± 0,0076 s (323,4 % del original).

## Requisitos de hardware

- Entorno probado: 2 vCPU clase Xeon 8375C (sandbox `cpu-basic` de Hugging Face), sin GPU.
- Python 3.12, NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, scikit-learn 1.10.0.
- No requiere GPU; el cuello de botella es la compresion en Python/NumPy y el entrenamiento de regresion logistica en CPU.
- Los tiempos absolutos son dependientes del hardware; el autor senala que la conclusion cualitativa (el pipeline comprimido es mas lento) se mantiene en las dos maquinas y configuraciones probadas.
- Opciones de despliegue: no aplica (no es un modelo servible); se ejecuta como script local con `python reproduce.py --trials 50`.

## Comparativa con modelos similares

No disponible. No existen repositorios comparables identificados en la informacion proporcionada; el unico punto de comparacion es el articulo original arXiv 2602.00437, cuyas cifras de tiempos y conteos se contrastan en las secciones anteriores.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un artefacto de inferencia: no puede usarse para generacion de texto, codigo, vision ni ninguna tarea de IA generativa.
- La compresion esta implementada en Python, no en C++, por lo que sus tiempos no son directamente comparables con los del articulo; el autor argumenta que esta diferencia no invalida la conclusion sobre la aceleracion.
- El articulo no declara la maquina ni la configuracion de BLAS/hilos empleadas, lo que impide una comparacion exacta y es la causa probable de la discrepancia observada.
- El conteo de filas reducidas para Titanic (1.162) difiere del reportado en el articulo (1.147) en un 1,3 %, atribuido a una inconsistencia interna de la Tabla 1 del articulo respecto a su propia eleccion de etiquetas binarias.
- Los tiempos absolutos dependen del hardware y no deben extrapolarse a otras maquinas sin reejecutar el pipeline.
- La licencia MIT permite uso comercial y modificacion, pero el contenido es un experimento de verificacion, no un producto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ngtien-23/color-refinement-erm-2602-00437-repro
- Articulo original: https://arxiv.org/abs/2602.00437
- Registro de ejecucion (Hugging Face Jobs): https://huggingface.co/jobs/ngtien-23/6b1d7b6bcc12545d6565cc79
- Conjunto de datos LIBSVM skin_nonskin: https://www.csie.ntu.edu.tw/~cjlin/libsvmtools/datasets/binary/skin_nonskin
- Conjunto de datos OpenML Titanic v1: https://www.openml.org/d/40945
