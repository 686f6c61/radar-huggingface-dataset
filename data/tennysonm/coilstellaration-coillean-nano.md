# TennysonM/coilstellaration-coillean-nano

## Resumen

CoilLean-nano es una red neuronal de una sola capa oculta (128 unidades ReLU) desarrollada por TennysonM para el diseno de bobinas de stellarator dentro del marco CoilStellaration. El modelo resuelve un problema de inferencia directa: dado un contorno de plasma descrito por 90 coeficientes de Fourier y un vector de requisitos (curvatura, error de campo, distancias), predice los coeficientes de Fourier de las bobinas en una sola pasada, sin simulacion de campo ni optimizacion iterativa. Se distribuye como un unico grafo ONNX de 13 nodos y 118 KiB en float32.

Su relevancia es fundamentalmente metodologica: sirve como cota inferior de rendimiento y latencia en la escala de diseno de bobinas, con un tiempo por diseno de 0,054 ms en un Xeon Gold 6342 y 0,036 ms en un i5-13420H, comparable al baseline de circulos del leaderboard (0,061 ms y 0,040 ms respectivamente). El propio autor advierte que no es un buen disenador de bobinas: tres de cada cuatro filas fallan y ninguna fila del nivel tight pasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de una capa oculta (128 unidades ReLU), grafo ONNX de 13 nodos |
| Parametros totales | 61.474 valores entrenados, plegados en 33.964 valores almacenados |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de regresion, no secuencial) |
| Tipos de cuantizacion | no disponible (solo float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (118 KiB, float32) |

## Arquitectura y entrenamiento

El modelo es una red feed-forward muy compacta. Los 90 coeficientes de Fourier del contorno y cuatro potencias del vector de requisitos (el error de curvatura y de campo entran como inversa y como potencia 0,15) pasan por una matriz y una ReLU. Para cada bobina k de una geometria (periodos de campo, numero de bobinas), las 128 unidades se multiplican por la fila especifica de esa bobina en una tabla. Una segunda matriz, comun a todas las bobinas y geometrias, transforma el resultado en los coeficientes de Fourier de la bobina (cuatro armonicos por coordenada). Se suma un circulo escalado con el radio mayor. Todas las bobinas comparten corriente y la distancia minima entre bobinas se multiplica por 1,05 antes de entrar en la red.

El entrenamiento usa exclusivamente el split `train` de CoilStellaration: 12.314 contornos con sus vectores de requisitos, con 702 contornos retenidos para desarrollo y 704 para la comprobacion final. La perdida se calcula a partir de las bobinas predichas (no de etiquetas): error de campo, distancia bobina-bobina en todos los pares e imagenes, distancia bobina-plasma y curvatura frente a los requisitos, con un margen pequeno, sobre rejillas desplazadas aleatoriamente. Durante el primer 60 % del entrenamiento se anade un termino que acerca la salida a un coilset conocido para la misma fila. El aumento de datos combina mezclas de dos contornos de entrenamiento y pasos pequenos a lo largo de la diferencia entre dos contornos. Se optimiza con Muon + AdamW durante 16.000 pasos de 4 x 1.024 muestras en una RTX A5000 compartida, semilla 0.

## Capacidades

- Prediccion directa de conjuntos de bobinas (coilset) a partir de un contorno de plasma y un vector de requisitos, en una sola pasada.
- Un unico grafo ONNX sirve tanto para la pista `fixed_shape` como para `variable_shape`.
- No incluye optimizador, simulacion de campo, seleccion de candidatos, bucles (`Loop`), condicionales (`If`) ni `Scan` dentro del grafo.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta tool calling ni agentes.
- No tiene capacidades multilingues, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Cota inferior de referencia en benchmarks de diseno de bobinas: el modelo permite fijar el suelo de latencia (0,054 ms por diseno en Xeon Gold 6342) contra el que medir metodos de optimizacion mas costosos, como el baseline de circulos del leaderboard.
- Filtrado rapido de candidatos en pipelines de busqueda: al evaluar miles de contornos en milisegundos, puede descartar geometrias claramente inviables antes de pasar a un simulador de campo completo.
- Inicializacion de optimizadores iterativos: las bobinas predichas pueden servir como punto de partida para un optimizador de campo que refine la solucion, aunque el autor advierte que tres de cada cuatro filas fallan.
- Validacion de infraestructura ONNX: al ser un grafo de 13 nodos y 118 KiB, es util para probar rutas de despliegue ONNX Runtime, cuantizacion o integracion en entornos embebidos antes de escalar a modelos mayores.
- Estudio de escalado en diseno de bobinas: permite comparar cuantas bobinas factibles se consiguen con un presupuesto de 0,06 ms frente a redes mas grandes, lo que ayuda a decidir el coste computacional minimo util.
- Docencia e investigacion sobre perdidas basadas en fisica: el modelo ilustra el uso de una perdida calculada sobre las salidas fisicas (error de campo, distancias, curvatura) en lugar de sobre etiquetas, con un termino auxiliar de destilacion durante el 60 % inicial del entrenamiento.

## Benchmarks y rendimiento

Resultados locales sobre 704 contornos retenidos del split de entrenamiento (8.078 filas), no oficiales, con las metricas del benchmark sobre los equilibrios almacenados:

| Pista | loose | medium | tight | todas | puntuacion media |
|---|---|---|---|---|---|
| fixed (2.641 filas) | 0,717 | 0,047 | 0,000 | 0,275 | 0,395 |
| variable (8.078 filas) | 0,680 | 0,057 | 0,000 | 0,242 | 0,387 |

Desglose de fallos: error de campo en el 73 % de las filas, distancia bobina-plasma en el 28 %, distancia bobina-bobina en el 16 % y curvatura en el 4 %.

Tiempo medio por diseno (8 hilos, cada llamada sobre una fila distinta): 0,054 / 0,053 ms (fixed / variable) en un Xeon Gold 6342 con caches frias y 0,036 / 0,035 ms en un portatil i5-13420H en el bucle propio del leaderboard. Un grafo con las mismas 35 operaciones que el baseline de circulos tarda 0,061 / 0,059 ms y 0,040 / 0,038 ms en esos mismos equipos.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el fichero ONNX ocupa 118 KiB en float32 y el grafo tiene 13 nodos.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; el autor midio en Xeon Gold 6342 e i5-13420H.
- Cabe en cualquier GPU de consumo, incluso integradas, y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo). No se han publicado pesos en GGUF, safetensors ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: 0,054 / 0,053 ms por diseno en Xeon Gold 6342 con 8 hilos y caches frias; 0,036 / 0,035 ms en i5-13420H. El throughput no se reporta de forma explicita, pero a esas latencias corresponde del orden de decenas de miles de disenos por segundo por hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilLean-nano | 61.474 entrenados (33.964 almacenados) | no aplica | 0,275 (fixed) / 0,242 (variable) en locales; 0,054 ms por diseno | MIT | ONNX en Hugging Face |
| Baseline de circulos del leaderboard | no disponible | no aplica | referencia de latencia: 0,061 / 0,059 ms | no disponible | leaderboard de CoilStellaration |
| Otros metodos de diseno de bobinas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos de la misma categoria en la informacion proporcionada, mas alla del baseline de circulos citado por el autor como referencia de tiempo.

## Limitaciones y advertencias

- No es un buen disenador de bobinas por diseno propio: tres de cada cuatro filas fallan y ninguna fila del nivel tight pasa (0,000 en tight en ambas pistas).
- El fallo dominante es el error de campo (73 % de las filas), seguido de la distancia bobina-plasma (28 %) y la distancia bobina-bobina (16 %).
- Los resultados reportados son locales sobre contornos retenidos del split de entrenamiento, no resultados oficiales del leaderboard.
- El grafo omite la division por el radio mayor medio r_00 que se aplicaba en entrenamiento, asumiendo que r_00 esta entre 0,95 y 1 en este dataset; fuera de ese rango el modelo puede degradarse.
- El factor 1,05 sobre la distancia minima entre bobinas se eligio sobre la mitad de los 702 contornos de desarrollo y el autor indica que apenas supone diferencia.
- La red se dimensiono explicitamente para ser mas rapida que el baseline de circulos, lo que limita su capacidad expresiva.
- No se usaron contornos, coilsets, requisitos ni puntuaciones del split de evaluacion para entrenamiento, ajuste o seleccion; solo se leyeron los identificadores y las formas publicas para excluir duplicados cercanos.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero no hay garantia de idoneidad fisica de las bobinas generadas.
- No es un modelo de lenguaje: no debe evaluarse con metricas de texto ni usarse para tareas de generacion, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coillean-nano
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios o demos en la informacion disponible.
