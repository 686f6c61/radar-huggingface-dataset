# TennysonM/coilstellaration-coilnewton

## Resumen

CoilNewton es un modelo ONNX "in-graph optimizer" para el diseno de bobinas de stellarators dentro del marco CoilStellaration. A diferencia de un modelo de un solo pase, combina una red pequena que propone un conjunto de bobinas con un solucionador Gauss-Newton de region de confianza incrustado en el propio grafo (nodos `Loop` e `If` de ONNX), que corrige la propuesta solo cuando no cumple los cuatro requisitos fisicos del benchmark. Lo desarrolla TennysonM y se distribuye en un unico archivo de 9.99 MiB bajo licencia MIT.

La version 4 del modelo (la 3 nunca se publico) mejora la version 2, que obtuvo 1.0 en ambas pistas, reduciendo el tiempo de resolucion a entre el 35 % y el 41 % del tiempo anterior. La red de partida sola satisface los cuatro requisitos en el 72 % de las filas retenidas, frente al 62 % de la version 2. El modelo declara 4.573.067 valores almacenados en total: 4.333.324 de la red (float16, 61 nodos de grafo) y 239.743 constantes del solucionador.

Su relevancia radica en que incrusta la verificacion fisica y la optimizacion dentro de un unico archivo ejecutable con ONNX Runtime, compartido por las pistas `fixed_shape` y `variable_shape`, y en que es una de las primeras implementaciones independientes de solucionadores Gauss-Newton o Levenberg-Marquardt en grafo para este benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena (capa lineal + cuatro bloques residuales de 512 de ancho por bobina) con solucionador Gauss-Newton de region de confianza incrustado en el grafo ONNX (`Loop` / `If`) |
| Parametros totales | 4.573.067 valores almacenados en total (4.333.324 de red en float16 + 239.743 constantes del solucionador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos de red en float16; el solucionador usa constantes y tablas calculadas al cargar el archivo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (un unico archivo de 9.99 MiB; SHA-256 `24f269c9d6b8f15beffbdedac9b674555c12ecaefc857896bdcb3ffd97b6ca53`) |

## Arquitectura y entrenamiento

El modelo es un optimizador en grafo con cuatro fases. Primero, una red de arranque lee la frontera del plasma, los objetivos y la forma de la bobina en una capa lineal; cada bobina pasa ese vector por sus propias compuertas y cuatro bloques residuales de 512 de ancho, y una ultima capa lineal devuelve los coeficientes de Fourier. Segundo, se comprueba el error de campo magnetico en los 81 x 161 nodos del benchmark, la curvatura en los 401 puntos por bobina y las distancias bobina-plasma y bobina-bobina; si los cuatro requisitos se cumplen con un margen pequeno, se devuelve el conjunto de bobinas (aproximadamente 7 de cada 10 filas terminan aqui). Tercero, si falla, se calculan derivadas de 432 nodos de campo (frente a 600 en la version 2) y de los puntos mas cercanos o mas curvos respecto a desplazamientos normales de las bobinas (13 modos de Fourier cada una) y a las corrientes, se resuelve un pequeno programa convexo con gradientes conjugados en las rondas posteriores y se repite la comprobacion. Cuarto, si un intento se estanca (entre el 0,2 % y el 0,3 % de las filas), se reinicia con rejillas mas finas, escalando el conjunto de la red o calculando contornos de una corriente superficial regularizada (idea de NESCOIL y REGCOIL) dentro del grafo.

El entrenamiento de la red uso solo las 12.314 fronteras del split `train`, con una funcion de perdida calculada sobre las bobinas predichas (error de campo, distancias y curvatura frente a los requisitos). Durante el 60 % inicial del entrenamiento un segundo termino acerco las bobinas a un conjunto conocido bueno para la misma entrada, generado por modelos propios (CoilNewton version 2 para filas de `train` y CoilTok-C para fronteras mezcladas y perturbadas). El solucionador no tiene parte entrenada. Se retuvieron 702 fronteras de `train` para desarrollo (ajuste del solucionador y orden de reinicios) y otras 704 para las pruebas finales. No se uso ninguna frontera, conjunto de bobinas, requisito ni puntuacion del split de evaluacion en entrenamiento, ajuste o seleccion.

## Capacidades

- Propuesta de conjuntos de bobinas de stellarator a partir de la frontera del plasma y vectores de requisitos, en un solo pase de red.
- Verificacion autonoma de cuatro requisitos fisicos: error de campo magnetico (81 x 161 nodos), curvatura (401 puntos por bobina), distancia bobina-plasma y distancia bobina-bobina.
- Correccion mediante pasos Gauss-Newton de region de confianza con derivadas respecto a 13 modos de Fourier por bobina y a las corrientes.
- Reinicio adaptativo con rejillas mas finas, escalado del conjunto o contornos de corriente superficial regularizada (tipo NESCOIL/REGCOIL) calculados dentro del grafo.
- Soporte de las pistas `fixed_shape` y `variable_shape` en un unico archivo ONNX.
- Aceptacion rapida basada en un mapa de campo con la mitad de los puntos de la bobina cuando la cota superior medida del maximo error, multiplicada por 1,15, cumple el requisito.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; su dominio es exclusivamente la optimizacion fisica de bobinas.
- No dispone de soporte multilingue ni de modo de razonamiento con etiquetas think.

## Casos de uso

- Evaluacion de disenos de stellarator en pipelines de fusion: integrar el ONNX en un flujo que recibe fronteras de plasma y vectores de requisitos y devuelve conjuntos de bobinas verificados fisicamente, gracias a que la comprobacion de los cuatro requisitos esta dentro del propio grafo.
- Generacion rapida de candidatos en exploracion de espacio de diseno: la red produce una propuesta en un solo pase y el solucionador solo interviene en el ~28 % de los casos que no cumplen, lo que reduce el coste frente a optimizar cada diseno desde cero.
- Validacion automatizada en servidores de computo sin GPU especializada: al ser un archivo ONNX de 9.99 MiB ejecutable con ONNX Runtime, puede desplegarse en entornos heterogeneos con baja latencia (la version 2 scored 2.771 filas a 18,1 ms y 8.058 a 18,8 ms; la version 4 requiere entre el 35 % y el 41 % de ese tiempo).
- Benchmark y comparacion de metodos: servir como linea base reproducible en la pista `fixed_shape` y `variable_shape` de CoilStellaration, con hash SHA-256 verificable del archivo.
- Generacion de conjuntos de bobinas para estudios de sensibilidad: usar las variantes de reinicio (rejillas finas, escalado, contornos de corriente superficial) para obtener soluciones en regimenes donde el arranque de la red no basta.
- Investigacion academica en control de plasma: reproducir el algoritmo completo (red de arranque, comprobacion, Gauss-Newton, reinicio) a partir del grafo ONNX y de la descripcion detallada de la model card.
- Uso como componente dentro de un optimizador mayor: el conjunto de bobinas devuelto, con sus corrientes y coeficientes de Fourier, puede alimentar simuladores de equilibrio o de estabilidad posteriores.

## Benchmarks y rendimiento

La model card indica que la version 2 fue puntuada con 1.0 en ambas pistas (2.771 de 2.771 filas a 18,1 ms y 8.058 de 8.058 a 18,8 ms). Para la version 4 no se publican resultados oficiales de leaderboard, pero si resultados locales sobre fronteras de `train`, no oficiales, evaluados con el scorer exacto:

| Prueba | Filas | Resultado |
|---|---|---|
| 704 fronteras retenidas, scorer exacto | 8.078 | 8.078 estrictas, puntuacion media 1,000000; fixed shape 2.641 de 2.641 |

No se han publicado resultados de benchmarks de leaderboard para la version 4 en la informacion disponible. El resto de la tabla local quedaba truncado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ocupa 9.99 MiB y almacena 4,57 millones de valores; cabe en cualquier GPU consumer y tambien en CPU, aunque los calculos internos (sumas de campo sobre hasta 13.122 nodos, tablas calculadas al cargar) dominan el coste de computo.
- GPU recomendadas: no se especifican en la model card; al ser un grafo ONNX, puede ejecutarse con ONNX Runtime en CPUs y en GPU consumer o de centro de datos (A100, H100, RTX 4090, etc.) sin requisitos particulares documentados.
- Cabe en GPU consumer: si, por el tamano del archivo; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (unico componente necesario); no hay soporte listado para vLLM, llama.cpp, Ollama ni TGI, que son incompatibles con este tipo de grafo.
- Latencia y throughput estimados: la version 2 obtuvo 18,1 ms por fila (2.771 filas) y 18,8 ms por fila (8.058 filas); la version 4 resuelve con el mismo tipo de pasos en el 35 % al 41 % de ese tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoilNewton v4 (TennysonM) | Red + solucionador Gauss-Newton en grafo ONNX | 4.573.067 valores almacenados (red 4.333.324 en float16) | MIT | Hugging Face, archivo ONNX unico |
| CoilNewton v2 | Red + solucionador Gauss-Newton en grafo ONNX | no disponible | MIT (heredada, no confirmado en la model card) | Version anterior, commit 20eddf9 |
| CoilLean-L | Red de arranque (liberada por separado del mismo autor) | 4.333.324 valores en float16, 61 nodos de grafo | no disponible | no disponible |
| Entradas previas del leaderboard con solucionadores en grafo (a-hernandez, NannaQin123, Carbon787, noemacee, phanerozoic) | Gauss-Newton o Levenberg-Marquardt en grafo | no disponible | no disponible | Leaderboard publico de CoilStellaration |

La model card indica que la implementacion de CoilNewton v4 es independiente y no usa codigo, pesos ni salidas de esas entradas previas.

## Limitaciones y advertencias

- No es un modelo de proposito general: no genera texto, codigo, vision ni responde a instrucciones; cualquier uso fuera del diseno de bobinas de stellarator carece de sentido.
- No hay datos publicados de sesgos demograficos o linguisticos porque no procesa lenguaje natural; en cambio, su rendimiento depende de que las entradas respeten el formato de frontera y requisitos de CoilStellaration.
- Riesgo de falsos positivos: la model card documenta que dos compilaciones previas de la version 4 pasaron su propia comprobacion en todas las filas, pero al recalcular con codigo separado se encontraron uno y luego dos conjuntos de bobinas entre el 2 % y el 6 % por encima del limite de error de campo. Las causas (cota de error tomada solo de los nodos mas altos y rejillas insuficientes en bobinas muy largas en imagenes de simetria lejanas) se corrigieron, pero persiste la advertencia de verificar externamente cualquier salida antes de usarla en produccion.
- El 0,2 % al 0,3 % de las filas requieren reinicios; en esos casos la latencia puede crecer sensiblemente respecto a la media.
- La comprobacion rapida acepta el arranque usando la mitad de los puntos de la bobina y una cota medida multiplicada por 1,15; la cota no es una garantia matematica sino una estimacion empírica.
- La licencia MIT permite uso comercial y modificacion sin restricciones documentadas; no obstante, el dato del repositorio indica 0 descargas y 0 likes, por lo que no hay evidencia externa de uso en produccion.
- No se han publicado resultados oficiales de la version 4 en el leaderboard; los resultados locales son sobre fronteras de `train` y no sustituyen a una evaluacion independiente.
- Las tablas de nodos, numeros de modo y pesos del solucionador se calculan al cargar el archivo, por lo que el tiempo de carga puede ser relevante en despliegues de baja latencia.

## Enlaces

- Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coilnewton
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Version 2 del modelo: commit 20eddf9 (hash parcial `a4029010...`), no disponible como URL directa en la informacion proporcionada.
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
