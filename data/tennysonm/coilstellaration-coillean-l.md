# TennysonM/coilstellaration-coillean-l

## Resumen

CoilLean-L (versión 2) es una red neuronal feed-forward de 4,4 millones de parámetros desarrollada por TennysonM para el diseño rápido de bobinas de estelaradores en el contexto del reto CoilStellaration. El modelo predice directamente los coeficientes de Fourier y la corriente de los imanes a partir de los coeficientes de Fourier del contorno del plasma y de un vector de requisitos (curvatura, error de campo, distancias), sin necesidad de simulación de campo ni optimización iterativa.

La versión 2 mantiene la misma arquitectura que la versión 1 (49 nodos en el grafo ONNX, sin bucles ni condicionales) pero reentrena los pesos con una rejilla más fina en la pérdida, el optimizador Muon para las matrices y más muestras generadas por hora gracias a núcleos GPU escritos a mano. El resultado es una mejora del 0,716 al 0,817 en la puntuación agregada de la pista `fixed` sobre datos no vistos.

Es relevante ahora porque demuestra que un modelo de menos de 10 MiB puede generar diseños de bobinas válidos en aproximadamente 0,3 ms por diseño, lo que abre la puerta a usar modelos ligeros como prefiltro o generador de candidatos en pipelines de optimización de reactores de fusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward (MLP con 4 bloques residuales compartidos por bobina) |
| Parámetros totales | 4.447.406 valores entrenados (4.333.324 almacenados tras plegado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija: 90 coeficientes de Fourier del contorno + 4 potencias de los requisitos) |
| Tipos de cuantización | Float16 en disco, convertida a float32 por onnxruntime al cargar |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (8,28 MiB) |

## Arquitectura y entrenamiento

La red procesa el contorno del plasma como 90 coeficientes de Fourier (en unidades del radio menor del plasma) junto con cuatro potencias del vector de requisitos. Una matriz proyecta esa entrada a un vector de 512 dimensiones con un sesgo por forma de bobina. Cada bobina del estelarador multiplica el vector por su propia fila de compuertas de 512 valores, que codifica la rotación por el ángulo de la bobina y la posición de su eje. Cuatro bloques residuales (512 → 1024 GELU → 512) con pesos compartidos entre bobinas procesan cada una de forma independiente. Finalmente, una matriz de salida produce los siete armónicos de Fourier por coordenada y la corriente de cada bobina.

El entrenamiento se realizó únicamente sobre la partición `train` de CoilStellaration: 12.314 contornos con sus vectores de requisitos, reservando 702 para desarrollo y 704 para verificación final. La pérdida se calcula sobre las bobinas predichas (no sobre etiquetas) evaluando el error de campo, la distancia bobina-bobina, la distancia bobina-plasma y la curvatura frente a los requisitos, sobre rejillas desplazadas aleatoriamente con 128 puntos por bobina. Se optimizó con Muon para las matrices y AdamW para el resto, partiendo de los pesos de la versión 1 (entrenada a su vez con CoilNewton v2 y CoilTok-C como profesores). Se procesaron 306 millones de muestras con bloques divididos en mitades, 193 millones en la forma final y 575 millones adicionales a tasa de aprendizaje alta, en 142 minutos sobre tarjetas RTX 4090.

## Capacidades

- Generación directa de bobinas de estelarador: a partir de los coeficientes de Fourier del contorno del plasma y el vector de requisitos, predice los armónicos de Fourier y la corriente de cada bobina en una sola pasada.
- Manejo de las 17 formas de estelarador del conjunto de datos CoilStellaration, cubriendo tanto la pista `fixed_shape` como `variable_shape` con un único archivo ONNX.
- Normalización automática del sentido del ángulo poloidal: detecta mediante el signo de Σ m·r_mn·z_mn si el contorno está invertido y lo corrige.
- Inferencia sin bucles ni condicionales en el grafo: 49 nodos ONNX puros, compatible con ejecución en CPU y GPU sin lógica de control.
- Generación rápida de candidatos: aproximadamente 0,3 ms por diseño en el equipo del leaderboard.
- Evaluación de adherencia a requisitos: la red está entrenada para respetar curvatura, distancias y error de campo, con tasas de fallo conocidas por métrica.

## Casos de uso

- Generación masiva de candidatos en búsqueda de diseños de estelaradores: con 0,3 ms por diseño, se pueden producir millones de configuraciones de bobinas en minutos para filtrar los mejores candidatos antes de pasar por simulación de campo completa.
- Prefiltro en pipelines de optimización numérica: usar CoilLean-L como generador inicial de bobinas razonables que luego se refinan con optimizadores más costosos como CoilNewton.
- Exploración interactiva de espacios de diseño: investigadores que quieran evaluar rápidamente el impacto de cambiar el contorno del plasma o los requisitos, sin esperar a simulaciones que tardan horas.
- Docencia y prototipado en física de plasmas: experimentar con ideas de configuración de bobinas y ver de inmediato una propuesta funcional sobre la que construir.
- Validación de pipelines de fusión: como componente ligero de pruebas en integración continua para detectar regresiones en la cadena de diseño de bobinas.
- Investigación en modelos ligeros para ingeniería física: punto de partida para estudiar arquitecturas que aproximan soluciones inversas de problemas de diseño con restricciones físicas, sin necesidad de grandes recursos computacionales.
- Despliegue en tiempo real dentro de bucles de control o para generación aumentada en simuladores interactivos, gracias a su tamaño de 8,28 MiB y ejecución en CPU.

## Benchmarks y rendimiento

Resultados locales del autor sobre 704 contornos retenidos (8.078 filas para la pista variable, 2.641 para la pista fija), evaluados con las cuatro métricas del benchmark en rejillas densas:

| Pista | loose | medium | tight | total | puntuación media |
|---|---|---|---|---|---|
| fixed (2.641 filas) | 0,998 | 0,736 | 0,691 | 0,817 (v1: 0,716) | 0,952 |
| variable (8.078 filas) | 0,992 | 0,807 | 0,654 | 0,816 (v1: 0,722) | 0,945 |

Tasas de fallo por métrica en la pista variable: error de campo 17,5 %, distancia bobina-bobina 2,6 %, distancia bobina-plasma 1,9 %, curvatura 1,0 %. En filas de contornos presentes en el entrenamiento, la puntuación agregada es 0,919. Tiempo por diseño: 0,304 ms (pista fija) y 0,311 ms (pista variable) en el equipo del leaderboard.

No se han publicado resultados oficiales de leaderboard para esta versión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB (pesos float32 tras carga de ONNX; el archivo en disco pesa 8,28 MiB).
- GPU recomendadas: cualquier GPU moderna con soporte ONNX Runtime, incluidas RTX 4090 (la inferencia se optimizó en estas tarjetas), A100 o H100; el modelo funciona íntegramente en CPU en tiempos del orden de milisegundos.
- Cabe en cualquier GPU de consumo, incluso integradas; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (runtime de referencia), TensorRT, OpenVINO, o cualquier motor compatible con ONNX (ONNX Runtime Web para navegador).
- Latencia y throughput estimados: 0,304 ms por diseño (pista fija) y 0,311 ms (pista variable) en el equipo del leaderboard; aproximadamente 3.200 diseños por segundo en un solo proceso.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoilLean-L v2 (este) | 4,4 M | Generación directa de bobinas en una pasada | MIT | ONNX público en HF |
| CoilNewton v2 | No disponible | Optimización de bobinas (usada como profesora en v1) | No disponible | https://huggingface.co/TennysonM/coilstellaration-coilnewton |
| CoilTok-C | No disponible | Componente del entrenamiento de v1 | No disponible | https://huggingface.co/TennysonM/coilstellaration-coiltok-c |
| CoilLean-L v1 | 4,4 M | Generación directa de bobinas (versión anterior) | MIT | No disponible como enlace directo en la información |

CoilLean-L destaca por ser un modelo único en una pasada (0,3 ms por diseño) frente a enfoques iterativos como CoilNewton que requieren optimización numérica y simulación de campo.

## Limitaciones y advertencias

- Tasa de fallo elevada en el error de campo (17,5 % de las filas en la pista variable), lo que limita su uso como generador final sin verificación posterior.
- Generalización limitada: la puntuación en contornos vistos durante el entrenamiento (0,919) es significativamente mayor que en datos nuevos (0,817), indicando que el modelo no ha aprendido a extrapolar más allá de la distribución de entrenamiento.
- La pérdida se calcula con las métricas del benchmark sobre rejillas propias; el autor advierte de una discrepancia de aproximadamente el 0,1 % de las filas respecto al código oficial de evaluación.
- Entrenado exclusivamente sobre la partición `train` de CoilStellaration; rendimiento fuera de esa distribución (otras configuraciones de plasma, otros rangos de requisitos) no está caracterizado.
- Durante el desarrollo se conocieron resultados públicos de otros participantes del leaderboard, lo que puede haber sesgado decisiones de tamaño del modelo hacia sus tiempos.
- Licencia MIT: uso comercial permitido sin restricciones significativas; se recomienda mantener la atribución.
- El modelo es numérico y específico de física de plasmas; no es reutilizable fuera de esa tarea sin reentrenamiento.

## Enlaces

- [Hugging Face: TennysonM/coilstellaration-coillean-l](https://huggingface.co/TennysonM/coilstellaration-coillean-l)
- [CoilNewton v2](https://huggingface.co/TennysonM/coilstellaration-coilnewton)
- [CoilTok-C](https://huggingface.co/TennysonM/coilstellaration-coiltok-c)
- [Dataset proxima-fusion/coilstellaration](https://huggingface.co/datasets/proxima-fusion/coilstellaration)
