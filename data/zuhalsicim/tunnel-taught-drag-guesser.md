# ZuhalSicim/tunnel-taught-drag-guesser

## Resumen

Tunnel-Taught drag guesser es una red neuronal convolucional pequena (36.737 parametros) desarrollada por ZuhalSicim que predice el coeficiente de resistencia aerodinamica (drag) de un cuerpo 2D antes de ejecutar una simulacion CFD completa. Forma parte del proyecto Tunnel-Taught, un entorno de simulacion de tunel de viento basado en lattice-Boltzmann con NVIDIA Warp, y actua como modelo surrogate para acelerar la evaluacion de formas durante busqueda y optimizacion.

El modelo recibe como entrada una imagen binaria de 192x64 pixeles que representa el contorno del cuerpo en una caja de construccion (x de -3 a 9, y de -2 a 2, con 16 pixeles por diametro de carga) y devuelve el logaritmo del drag en el tunel estandar (Reynolds 100, sin limites). Su relevancia radica en el contexto de AI-for-science: demuestra que un surrogate muy ligero, entrenado con recompensas verificables y tecnicas de GRPO/SFT sobre datos del simulador, puede ordenar formas con correlacion de rango 0.997 respecto al juez de practica, reduciendo el coste computacional de evaluar candidatos.

La arquitectura es deliberadamente minima: cinco bloques de convolucion 3x3, ReLU y max pooling 2x2 (canales 8, 16, 32, 32, 32) seguidos de 32 unidades ocultas. Se distribuye en ONNX, PyTorch y un formato binario float32 para consumo web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: 5 bloques conv 3x3 + ReLU + maxpool 2x2 (8, 16, 32, 32, 32 canales) + 32 unidades ocultas |
| Parametros totales | 36.737 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 192x64 px, 1 canal) |
| Tipos de cuantizacion | no disponible (pesos float32; exportacion ONNX) |
| Idiomas soportados | no aplica (modelo numerico, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`guesser.onnx`, `guesser.onnx.data`), PyTorch state dict (`guesser.pt`), binario float32 little-endian (`guesser.bin`) |

## Arquitectura y entrenamiento

El modelo es una CNN de regresion que transforma una mascara binaria del contorno del cuerpo en una estimacion escalar del logaritmo del drag. La entrada se dibuja mediante la regla even-odd del tunel sobre la caja de construccion, con 16 pixeles por diametro de carga. La salida es un unico valor por muestra (`drag` con shape [batch]).

El entrenamiento se realizo sobre 7.349 contornos puntuados por el juez de practica del proyecto en Kaggle: 3.000 muestreados aleatoriamente de la familia de formas, 3.000 bucles libres, 800 intentos de un optimizador y 549 contornos distintos de los disenadores del examen. De ellos, 7.068 produjeron un valor de drag. La particion fue: 5.650 para entrenamiento, 706 para seleccionar la epoca (cada decimo contorno) y 712 para evaluacion. Se uso AdamW con schedule one-cycle, 80 epocas y error cuadratico medio sobre el logaritmo del drag. El proyecto marco el modelo con etiquetas de recompensas verificables y GRPO, aunque la descripcion de entrenamiento de esta CNN concreta se limita a la regresion supervisada descrita.

## Capacidades

- Prediccion de drag para cuerpos 2D en el tunel estandar (Reynolds 100, una carga, sin limites).
- Regresion sobre imagenes binarias de 192x64 pixeles con 1 canal.
- Ordenacion de formas por drag con correlacion de rango 0.997 en el conjunto de evaluacion completo.
- Evaluacion rapida como surrogate previo a la simulacion CFD completa.
- Inferencia via ONNX Runtime y via implementacion TypeScript en WebGPU para la pagina interactiva.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de vision general fuera del dominio de contornos 2D.

## Casos de uso

- Optimizacion de formas aerodinamicas: el modelo permite filtrar rapidamente candidatos generados por un optimizador (CMA-ES, busqueda aleatoria) antes de lanzar la simulacion lattice-Boltzmann, reduciendo el numero de ejecuciones CFD necesarias.
- Tunel de viento interactivo en navegador: integrado en la demo WebGPU de Tunnel-Taught, ofrece una prediccion instantanea junto al drag medido, mostrando el error de la estimacion al usuario.
- Educacion en mecanica de fluidos: permite a estudiantes comparar la intuicion del modelo con la simulacion real y entender el concepto de surrogate y de error de aproximacion.
- Benchmark de metodos AI-for-science: sirve como caso de estudio de un surrogate ligero entrenado con recompensas verificables y GRPO, reproducible con codigo y datos publicos.
- Prototipado de pipelines de diseno generativo: al ser un modelo de 36.737 parametros y formato ONNX, se puede incrustar en scripts de generacion de formas para puntuar candidatos en milisegundos.
- Validacion de tecnicas de reward hacking: el proyecto lo emplea junto a pruebas pre-registradas para detectar si un agente explota el juez de practica en lugar de mejorar el drag real.
- Filtrado previo en estudios parametricos: para barridos de parametros geometricos, permite descartar configuraciones con drag alto antes de simulaciones costosas.

## Benchmarks y rendimiento

Resultados sobre contornos retenidos, segun `guesser.json`:

| Conjunto retenido | Numero | Error mediano | 90 % de errores por debajo | Correlacion de rango |
|---|---|---|---|---|
| Todos, frente al juez de practica | 712 | 2,1 % | 9,7 % | 0,997 |
| Contornos de los disenadores del examen | 53 | 1,2 % | 4,0 % | 0,979 |
| Familia de formas | 280 | 2,3 % | 9,1 % | 0,997 |
| Bucles libres | 299 | 3,5 % | 12,5 % | 0,992 |
| Intentos del optimizador | 80 | 0,6 % | 1,7 % | 0,945 |
| Frente al juez oficial, todos los tipos | 263 | 2,3 % | 8,3 % | 0,996 |

Nota del autor: en esos 263 contornos, el propio juez de practica se desvia un 2,1 % del juez oficial (mediana; 5,3 % para el peor decimo), por lo que buena parte del error del guesser frente a la puntuacion oficial proviene del juez de practica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (36.737 parametros en float32, aproximadamente 147 KB), mas el buffer de entrada de 192x64 pixeles por batch.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime o WebGPU; no requiere GPU de datacenter.
- Cabe en cualquier GPU consumer, incluida integrada, y tambien ejecuta en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS), implementacion TypeScript en WebGPU (`web/src/school.ts`), PyTorch para el state dict.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en el orden de milisegundos o inferior en CPU y sub-milisegundo en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros surrogates de drag en la informacion disponible. Como referencia interna del proyecto Tunnel-Taught, el autor reporta resultados de modelos de lenguaje evaluados en la tarea de diseno (no comparables directamente con este surrogate):

| Modelo | Resultado en el tablero de 42 disenadores | Notas |
|---|---|---|
| LFM3-1.7B con SFT y GRPO sobre el simulador | Drag mediano 1,103 en 1,2 min por intento (USD 5,82 de computo) | Especializacion en la tarea |
| LFM3-1.7B con reentrenamiento sin tareas del examen | Reduce un 26 % el drag (mediano 1,118) | Prueba de no contaminacion |
| Claude Fable | 1,105 | Modelo frontier sin ajuste |
| Gemini 4 Neon | 1,105 | Modelo frontier sin ajuste |
| GPT-6.2 Astra | 1,117 | Modelo frontier sin ajuste |
| Busqueda aleatoria | 1,237 | Baseline |
| LFM3-1.7B sin ajuste | 1,523 | Baseline |
| Qwen3.5-4B sin ajuste | 2,021 | Baseline |

## Limitaciones y advertencias

- Solo conoce el tunel estandar (una carga, Reynolds 100, sin limites); no dice nada sobre otras tareas o regimenes.
- Ordena bien formas muy distintas, pero una carrera reñida entre formas casi iguales requiere ejecutar el tunel.
- Una prediccion no es una puntuacion: la pagina siempre ejecuta la simulacion para obtener el valor medido.
- El error frente al juez oficial incluye el sesgo del propio juez de practica (2,1 % mediano), por lo que no debe interpretarse como error puro del modelo.
- No dispone de capacidades linguisticas, de codigo ni de agentes; su uso esta restringido a regresion sobre imagenes de contornos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el proyecto no ofrece soporte ni mantenimiento declarado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo reciente y poco validado por la comunidad.
- La documentacion menciona un preprint pendiente de identificador arXiv, por lo que la revision por pares no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-drag-guesser
- Demo interactiva WebGPU: https://zuhalsicimkaradavut.com/tunnel-taught/
- Codigo, datos y PDF del paper: https://github.com/zuhalsicim/tunnel-taught
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24893080
