# TennysonM/coilstellaration-coiltok-xs

## Resumen

CoilTok-XS es un modelo neuronal muy pequeno (1,87 M de parametros entrenados) desarrollado por TennysonM para generar configuraciones de bobinas de stellarator a partir de la frontera del plasma y un vector de requisitos. Resuelve el problema de diseno de bobinas en el reto CoilStellaration: dado un contorno de plasma y unas restricciones de campo magnetico, distancia bobina-bobina, distancia bobina-plasma y curvatura, produce las bobinas y sus corrientes en una sola pasada hacia delante. Su relevancia radica en que sustituye un bucle de optimizacion numerica por una inferencia ONNX de unos 0,23 ms por diseno, lo que permite explorar miles de configuraciones en segundos.

La arquitectura es un conjunto de bloques MLP residuales (anchura 384) sin atencion entre bobinas: cada bobina se calcula de forma independiente a partir de la frontera del plasma vista desde su angulo toroidal. El grafo ONNX tiene 56 nodos y 7,81 MiB en float32, y un unico fichero sirve tanto para la pista `fixed_shape` como para `variable_shape`. Entrenado solo con el split `train` del dataset CoilStellaration (12.314 fronteras), alcanza una tasa de factibilidad estricta de en torno al 59 % en fronteras retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual (3 bloques, anchura 384) + capa lineal de salida; sin atencion entre bobinas |
| Parametros totales | 1,87 M entrenados (2,05 M valores almacenados contando tablas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de coeficientes de Fourier y requisitos) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan otras precisiones) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero unico de 7,81 MiB, 56 nodos) |

## Arquitectura y entrenamiento

Cada bobina se calcula de forma independiente por la misma red. La entrada es la frontera del plasma tal como se ve desde el angulo toroidal de esa bobina (coeficientes de Fourier con el desfase correspondiente), los cuatro requisitos, el numero de periodos de campo y el numero de bobinas. El grafo multiplica los objetivos (distancia bobina-bobina, distancia bobina-plasma, curvatura y error de campo) por las constantes 1,15, 1, 0,93 y 1 antes de que la red los vea. Tras tres bloques MLP residuales de anchura 384, una capa lineal emite la bobina como deformacion de un circulo en su propio marco, junto con su corriente. El grafo se escribio a mano y todo lo que depende solo de la bobina, el numero de bobinas y el numero de periodos de campo se almacena en una tabla. No hay operadores `Loop`, `If` ni `Scan`: solo operadores ONNX estandar.

El entrenamiento uso exclusivamente el split `train` de CoilStellaration: 12.314 fronteras con sus vectores de requisitos, con 702 fronteras adicionales retenidas para desarrollo y el resto para una comprobacion final. La perdida se calcula a partir de las bobinas predichas (no de etiquetas): error de campo, distancia bobina-bobina entre todos los pares e imagenes, distancia bobina-plasma y curvatura frente a los requisitos, con un margen pequeno y sobre rejillas desplazadas aleatoriamente. Durante el primer 60 % del entrenamiento un segundo termino acerca la salida de muestras sin modificar al coilset propio del split de entrenamiento. Se reescriben las fronteras con el angulo poloidal invertido (17 % del dataset) antes de entrar en la red. Aumento de datos con mezclas de dos fronteras, pasos pequenos a lo largo de la diferencia de dos fronteras y la simetria exacta de desplazamiento de medio periodo en el 5 % de las muestras. Optimizadores Muon + AdamW, 28.926 pasos de 4 x 1.024 muestras, 1,5 h en una RTX A5000 compartida, semilla 0. Los pesos son la media movil del ultimo paso, sin seleccion de checkpoint.

## Capacidades

- Generacion de conjuntos de bobinas de stellarator en una sola pasada hacia delante (sin optimizador, sin simulacion de campo ni seleccion de candidatos).
- Soporte de las 17 formas del reto y de las dos pistas (`fixed_shape` y `variable_shape`) con el mismo fichero ONNX.
- Cumplimiento de cuatro requisitos simultaneos: error de campo, distancia bobina-bobina, distancia bobina-plasma y curvatura.
- Manejo de fronteras con el angulo poloidal invertido mediante reescritura interna en el grafo.
- Inferencia muy rapida: mediana de unos 0,23 ms por diseno en 8 hilos de un Xeon Gold 6342.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues: es un modelo numerico especifico de dominio.

## Casos de uso

- Exploracion masiva de disenos de bobinas: al costar unas 0,23 ms por diseno, se pueden evaluar cientos de miles de combinaciones de requisitos en minutos para mapear la region factible antes de lanzar optimizaciones caras.
- Filtrado previo en pipelines de optimizacion: usar CoilTok-XS como generador inicial y pasar solo los candidatos factibles a un optimizador de campo magnetico completo, reduciendo el coste computacional.
- Prototipado rapido de configuraciones de stellarator: obtener un conjunto de bobinas viable para una frontera de plasma dada en milisegundos para iterar sobre requisitos de diseno.
- Integracion en herramientas interactivas de diseno: al ser un ONNX de 7,81 MiB con operadores estandar, puede ejecutarse en el navegador o en entornos con recursos limitados para dar retroalimentacion inmediata.
- Generacion de datos sinteticos: producir bobinas candidatas etiquetadas con su factibilidad para entrenar o validar otros modelos del dominio.
- Evaluacion comparativa de requisitos: barrer sistematicamente los niveles loose, medium y tight para caracterizar el compromiso entre factibilidad y exigencia de diseno.
- Despliegue en entornos de computo modesto: un unico fichero ONNX de 7,81 MiB en float32 cabe en cualquier GPU consumer o incluso en CPU, sin necesidad de infraestructura de inferencia de LLM.

## Benchmarks y rendimiento

Resultados locales sobre fronteras retenidas del split de entrenamiento (no oficiales). Factibilidad estricta con scorer en float32 y distancia bobina-plasma a la frontera de entrada:

| Pista | loose | medium | tight | all | filas |
|---|---|---|---|---|---|
| fixed | 90,5 % | 52,6 % | 40,5 % | 60,8 % | 1.328 |
| variable | 92,5 % | 57,6 % | 32,3 % | 61,4 % | 4.058 |

Comprobacion final del fichero terminado sobre una segunda parte retenida del split de entrenamiento (704 fronteras, 8.078 filas), evaluada con las metricas del benchmark sobre los equilibrios almacenados:

| Pista | loose | medium | tight | all | puntuacion media |
|---|---|---|---|---|---|
| fixed | 93,1 % | 44,8 % | 34,0 % | 58,9 % | 0,852 |
| variable | 94,1 % | 55,3 % | 29,4 % | 59,3 % | 0,843 |

La mayoria de los fallos restantes se deben a error de campo en requisitos medium y tight. No se han publicado resultados oficiales de leaderboard en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB (fichero ONNX de 7,81 MiB en float32 mas buffers de activacion; el modelo tiene 1,87 M de parametros).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; el entrenamiento se hizo en una RTX A5000 compartida, pero la inferencia es viable en GPU consumer de gama baja.
- Cabe en GPU consumer: si, en cualquier modelo actual (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: mediana de aproximadamente 0,23 ms por diseno en 8 hilos de un Xeon Gold 6342 bajo carga; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilTok-XS | 1,87 M | no aplica | 58,9-59,3 % factibilidad estricta (retenido) | MIT | ONNX en Hugging Face |
| CoilTok-S | no disponible | no aplica | no disponible | no disponible | mencionado como hermano mayor con atencion entre bobinas |
| Otros modelos pequenos del reto | no disponible | no aplica | no disponible | no disponible | el autor indica que se eligio entre cinco redes pequenas |

No se dispone de datos detallados de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de factibilidad estricta en torno al 59 %: aproximadamente cuatro de cada diez disenos no cumplen todos los requisitos, con fallos concentrados en error de campo para requisitos medium y tight.
- No hay atencion entre bobinas: cada bobina se predice de forma independiente, lo que limita la coherencia global del conjunto frente a modelos con atencion como CoilTok-S.
- Entrenado solo con el split `train` de CoilStellaration (12.314 fronteras): el rendimiento fuera de esa distribucion no esta caracterizado.
- Resultados no oficiales: las cifras proceden de fronteras retenidas del propio split de entrenamiento, no de la evaluacion oficial del reto.
- Sin seleccion de checkpoint: los pesos son la media movil del ultimo paso, lo que puede no ser el punto optimo.
- Es un modelo numerico de dominio especifico: no soporta texto, codigo, vision ni conversacion; no tiene sentido usarlo fuera de la generacion de bobinas de stellarator.
- Licencia MIT: permisiva para uso comercial, pero el modelo no incluye garantias sobre la validez fisica de los disenos generados; cualquier bobina producida debe validarse con un simulador de campo magnetico antes de su uso real.
- Riesgo de alucinacion en sentido figurado: el modelo puede emitir bobinas que parecen plausibles pero incumplen los requisitos fisicos, por lo que se requiere verificacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coiltok-xs
- Dataset: proxima-fusion/coilstellaration (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
