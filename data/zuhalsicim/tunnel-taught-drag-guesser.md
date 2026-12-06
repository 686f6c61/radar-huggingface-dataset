# ZuhalSicim/tunnel-taught-drag-guesser

## Resumen

Tunnel-Taught drag guesser es un modelo neuronal convolucional de pequeno tamano publicado por ZuhalSicim como parte del proyecto de simulacion de tunel de viento Tunnel-Taught. Su funcion es predecir el coeficiente de resistencia aerodinamica (drag) de un cuerpo bidimensional antes de ejecutar la simulacion completa de lattice-Boltzmann, actuando como surrogate model o modelo sustituto de baja latencia. El modelo recibe como entrada una imagen binaria de 192x64 pixeles que representa el contorno del cuerpo y devuelve un unico valor escalar de drag.

El modelo es deliberadamente compacto: 36.737 parametros en total, distribuidos en cinco bloques convolucionales seguidos de una capa densa de 32 unidades. Predice el logaritmo del drag, lo que estabiliza el entrenamiento en un rango de valores que abarca varios ordenes de magnitud. Se distribuye en formato ONNX para inferencia portable, ademas de los pesos en PyTorch y un volcado binario float32 para consumo desde TypeScript en el navegador.

Su relevancia es acotada pero clara: demuestra que una red muy pequena puede aproximar el resultado de un solver fisico con un error mediano del 2,1 % en el conjunto de validacion, lo que permite filtrar o preordenar candidatos de diseno antes de lanzar la simulacion costosa. No es un modelo de lenguaje ni un modelo generativo general; es una herramienta de ingenieria especifica para un dominio concreto (aerodinamica 2D a Reynolds 100).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (5 bloques de convolucion 3x3 + ReLU + max pooling 2x2, seguidos de capa densa de 32 unidades) |
| Parametros totales | 36.737 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de imagen 1x64x192) |
| Tipos de cuantizacion | no disponible (pesos float32 en ONNX y binario little-endian float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`guesser.onnx`, `guesser.onnx.data`), PyTorch state dict (`guesser.pt`), binario float32 (`guesser.bin`), metadatos JSON (`guesser.json`) |

Canales por bloque convolucional: 8, 16, 32, 32, 32. Entrada: tensor `picture` de forma [batch, 1, 64, 192]. Salida: tensor `drag` de forma [batch]. Resolucion espacial: 16 pixeles por diametro de carga, caja de construccion x de -3 a 9, y de -2 a 2.

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial clasica: cinco bloques de convolucion 3x3 con activacion ReLU y max pooling 2x2, con un crecimiento de canales de 8 a 16 y luego a 32 en los tres ultimos bloques, seguida de una cabeza densa de 32 unidades que produce la prediccion escalar. La salida es el logaritmo del drag, decision que probablemente responde a la distribucion log-normal del coeficiente en el rango de formas evaluado. El modelo completo ocupa 36.737 numeros, lo que lo hace trivial de desplegar incluso en entornos con recursos minimos.

El entrenamiento se realizo sobre 7.349 contornos puntuados por el "practice judge" del proyecto en Kaggle, con la siguiente composicion: 3.000 formas muestreadas aleatoriamente de la familia de formas, 3.000 bucles libres, 800 intentos de un optimizador y 549 contornos distintos que los disenadores del examen habian ejecutado. De ellos, 7.068 produjeron un valor de drag valido. La particion fue: 5.650 ejemplos de entrenamiento, 706 de validacion (cada decimo contorno, solo medido) y 712 de test retenidos. Se uso el optimizador AdamW con un schedule one-cycle, 80 epocas y funcion de perdida de error cuadratico medio sobre el logaritmo del drag. La seleccion de la epoca final se hizo sobre el conjunto de validacion. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de regresion fisica.

## Capacidades

- Prediccion de coeficiente de drag para cuerpos 2D en el tunel estandar del proyecto (una carga, Reynolds 100, sin limites).
- Entrada basada en imagen binaria de contorno (regla even-odd del tunel) a 192x64 pixeles.
- Salida escalar unica (logaritmo del drag) con alta correlacion de rango con el solver fisico.
- Inferencia en navegador mediante ONNX y mediante el binario float32 consumido por TypeScript.
- Capacidad de ordenar o prefiltrar formas por drag estimado antes de la simulacion completa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.
- No dispone de modo thinking ni de generacion de texto.

## Casos de uso

- Prefiltrado de candidatos en optimizacion de formas: dado un lote de contornos generados por un optimizador, el modelo estima el drag de cada uno en milisegundos y permite descartar los peores antes de lanzar el solver de lattice-Boltzmann, reduciendo el coste computacional del bucle de optimizacion.
- Estimacion interactiva en el navegador: la pagina del proyecto dibuja la misma imagen en TypeScript y ejecuta el modelo ONNX para mostrar al usuario una prediccion inmediata junto al valor medido por el tunel, sirviendo como herramienta educativa o de exploracion.
- Generacion de datasets sinteticos etiquetados de forma aproximada: para entrenar modelos mayores o heuristicas de busqueda, el guesser puede etiquetar grandes volumenes de contornos a un coste marginal casi nulo.
- Deteccion de formas anomalas: contornos cuyo drag predicho se desvia mucho del esperado para su familia pueden senalar errores en la generacion geometrica o en la construccion de la imagen de entrada.
- Clasificacion y ranking de disenos en concursos o demos: el modelo ordena formas por resistencia estimada, util para visualizar tendencias sin ejecutar el tunel en cada iteracion.
- Integracion en pipelines de CI para validacion geometrica: comprobar que una forma propuesta produce un drag dentro de un rango aceptable antes de aprobar un cambio en el diseno.
- Ensenanza de surrogate modeling: por su tamano (36.737 parametros) y su licencia MIT, sirve como ejemplo reproducible de como aproximar un solver fisico con una CNN pequena.

## Benchmarks y rendimiento

Resultados sobre contornos retenidos, segun `guesser.json`:

| Conjunto retenido | Numero | Error mediano | 90 % de errores por debajo de | Correlacion de rango |
|---|---|---|---|---|
| Todos, frente al practice judge | 712 | 2,1 % | 9,7 % | 0,997 |
| Contornos de los disenadores del examen | 53 | 1,2 % | 4,0 % | 0,979 |
| Familia de formas | 280 | 2,3 % | 9,1 % | 0,997 |
| Bucles libres | 299 | 3,5 % | 12,5 % | 0,992 |
| Intentos del optimizador | 80 | 0,6 % | 1,7 % | 0,945 |
| Frente al juez oficial (formas de la familia) | 97 | 3,5 % | 9,8 % | 0,996 |

Nota del autor: en esos 97 contornos, el propio practice judge se desvia un 2,9 % (mediana) del juez oficial, por lo que parte de la distancia del guesser al score oficial corresponde al error del practice judge. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en float32 (36.737 parametros x 4 bytes ~ 147 KB), mas el buffer de activaciones de la imagen de entrada; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera, incluida una GTX 1050 o integrada; el modelo no requiere aceleracion dedicada. En CPU la inferencia es del orden de milisegundos.
- Cabe en GPU consumer y en dispositivos embebidos; tambien puede ejecutarse en el navegador via ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), PyTorch (cargando `guesser.pt` con la clase `Guesser` de `school/train_guesser.py`), o cualquier runtime que lea el binario float32 con el orden de `web/src/school.ts`.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera latencia sub-milisegundo en GPU y de pocos milisegundos en CPU para lotes pequenos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un surrogate model especifico de un proyecto concreto, sin benchmarks publicos frente a alternativas de la misma categoria (por ejemplo, otras CNN de prediccion de drag o modelos de operadores neuronales). No disponible.

## Limitaciones y advertencias

- Solo conoce el tunel estandar del proyecto: una carga, Reynolds 100 y sin limites. No generaliza a otras condiciones de flujo, numeros de Reynolds ni configuraciones.
- No dice nada sobre otras tareas del proyecto ni sobre magnitudes distintas del drag.
- El modelo ordena bien formas que difieren mucho, pero una carrera reñida entre formas casi iguales requiere el tunel real.
- Una prediccion no es una puntuacion oficial: la pagina del proyecto siempre ejecuta el tunel; el guesser es solo una estimacion previa.
- Parte del error frente al juez oficial se debe al error del propio practice judge (2,9 % mediano), no al modelo.
- Riesgo de alucinacion en sentido estricto no aplica (es regresion, no generacion), pero si puede producir predicciones con error alto en contornos fuera de la distribucion de entrenamiento (formas muy alejadas de la familia, bucles libres atipicos).
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; el autor no ofrece soporte ni mantenimiento.
- No hay informacion sobre sesgos de genero, etnicos o culturales porque el modelo no procesa lenguaje ni datos personales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que el modelo es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-drag-guesser
- Repositorio del proyecto: https://github.com/zuhalsicim/tunnel-taught
- Decisiones de diseno (entrada 22 de DECISIONS.md): https://github.com/zuhalsicim/tunnel-taught/blob/main/DECISIONS.md
- Codigo de entrenamiento (`school/train_guesser.py`): dentro del repositorio del proyecto
- Codigo de inferencia web (`web/src/school.ts`): dentro del repositorio del proyecto
