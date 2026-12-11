# RozanskiT/exojax-intensity-v2-spectral-basis-mlp-medium

## Resumen

ExoJAX intensity v2 · Spectral basis MLP medium es un emulador neuronal de espectros de alta resolucion para atmosferas de exoplanetas, desarrollado por RozanskiT dentro del ecosistema ExoJAX. El modelo predice la intensidad especifica emergente absoluta en funcion del angulo de vision para cuatro chips de la banda K, devolviendo un canal de intensidad con lineas espectrales incluidas, en unidades erg s⁻¹ cm⁻² sr⁻¹ (cm⁻¹)⁻¹. Sustituye a calculos radiativos completos por una evaluacion directa en JAX, lo que permite acelerar la inferencia de parametros atmosfericos en pipelines de ajuste.

Tecnicamente es una red MLP de cuatro capas de 256 unidades con activacion SiLU que predice 128 coeficientes de una base espectral aprendida; junto con la media, esa base reconstruye el espectro completo de 18.000 pixeles. El modelo tiene 2.554.576 parametros, trabaja en precision float64 (JAX_ENABLE_X64) y esta empaquetado con la libreria astro-emulators-toolkit. La version v0.1.0 corresponde al checkpoint "medium" con ponderacion 2μ final.

Su relevancia actual radica en que reduce el coste computacional de la espectroscopia de transmision y emision de exoplanetas: en lugar de resolver la ecuacion de transferencia radiativa en cada paso de un muestreador MCMC, el emulador devuelve intensidades con un RMSE agrupado de 0,004110 dex en el conjunto de test, suficiente para muchos flujos de caracterizacion atmosferica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (4 capas de 256 unidades, activacion SiLU) con base espectral aprendida de 128 coeficientes |
| Parametros totales | 2.554.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 8 parametros fisicos y vector de longitudes de onda |
| Tipos de cuantizacion | no disponible (pesos en float64 para JAX) |
| Idiomas soportados | no disponible (modelo cientifico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | bundle de astro-emulators-toolkit (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa de cuatro capas de 256 unidades con activacion SiLU que mapea ocho parametros fisicos a 128 coeficientes de una base espectral. Esa base, inicializada mediante PCA sobre 8.192 espectros de entrenamiento, junto con la media, reconstruye el espectro completo de 18.000 pixeles. El modelo opera en float64 y esta disenado para integrarse en JAX con compilacion JIT del predictor.

El entrenamiento utilizo un millon de atmosferas con semilla 2 a log g = 4,86 fijo. El proceso consto de un ajuste inicial de coeficientes de 160.000 pasos seguido de 40.000 pasos de entrenamiento conjunto. La rama final minimizo el error cuadratico medio ponderado por 2μ en log10 de intensidad durante otro millon de actualizaciones SOAP, con lotes de 512 espectros completos, LR maximo de 0,00017320508, calentamiento lineal del 10% y decaimiento coseno hasta cero. La metrica de evaluacion es RMSE en dex sobre intensidades logaritmicas, con ponderacion por area proyectada proporcional a μ.

## Capacidades

- Prediccion de intensidad especifica emergente absoluta en cuatro chips de la banda K (aproximadamente 22866–23008, 23028–23166, 23183–23316 y 23332–23459 Å).
- Modelado de lineas espectrales de CO, H2O, CH4 y HF en funcion de sus cocientes de mezcla volumetricos.
- Parametrizacion de temperatura mediante ley de potencia T0 y exponente alpha, con nubles a presion configurable.
- Dependencia angular mediante μ = cos θ, permitiendo calcular intensidades para distintos angulos de vision.
- Evaluacion por lotes de formas (B, 8) con salida (B, Q) para un vector compartido de longitudes de onda.
- Integracion con JAX: predictor compilado con JIT que cierra sobre pesos y escalado.
- Interpolacion dentro de cada chip y devolucion de NaN en los huecos entre chips.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas; es un emulador cientifico numerico.

## Casos de uso

- Ajuste de parametros atmosfericos con MCMC: el emulador sustituye la resolucion completa de la transferencia radiativa en cada paso, reduciendo el coste por evaluacion a una pasada de MLP de 2,5 millones de parametros.
- Caracterizacion de espectros de emision en banda K: permite inferir T0, alpha, cocientes de mezcla y presion de nubes a partir de observaciones de alta resolucion en los cuatro chips.
- Estudios de dependencia angular: al aceptar μ como entrada, facilita el calculo de curvas de fase y variaciones de brillo con el angulo de vision.
- Generacion de espectros sinteticos para validacion de pipelines: util para crear conjuntos de entrenamiento o pruebas de recuperacion de parametros con verdad conocida.
- Analisis de sensibilidad de parametros: la evaluacion rapida por lotes permite barrer rangos de T0, alpha o cocientes de mezcla para estudiar degeneraciones.
- Integracion en modelos de observacion: el modelo devuelve intensidad por unidad de numero de onda y deja la integracion de disco y la respuesta instrumental al modelo de observacion, lo que facilita su acoplamiento a simuladores de instrumentos.
- Docencia y prototipado: el bundle incluye scripts midpoint.py y likelihood.py para verificar el emulador y explorar su comportamiento sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados de RMSE en dex sobre 10.000 espectros de test con semilla 1 (checkpoint final v0.1.0):

| Metrica | Valor |
|---|---:|
| RMSE agrupado (pooled) | 0,004110 dex |
| RMSE ponderado por area proyectada | 0,001706 dex |

Comparativa sobre el holdout original de semilla 0 (10.000 espectros, 18.000 longitudes de onda), RMSE en dex:

| Modelo | Global | Ponderado por area proyectada | Mediana por espectro | μ ≤ 0,05 |
|---|---:|---:|---:|---:|
| v1 medium | 0,007773 | 0,002042 | 0,001388 | 0,035523 |
| v2 v0.1.0 | 0,004260 | 0,001644 | 0,001299 | 0,018279 |

## Requisitos de hardware

- VRAM estimada: muy baja; con 2,55 millones de parametros en float64 el peso de los pesos ronda decenas de MB, y el cuello de botella es el vector de salida por lote, no el modelo.
- GPU recomendadas: cualquier GPU compatible con JAX (CUDA o ROCm); no requiere A100 ni H100. Una RTX 4090 o incluso una GPU de gama media es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con soporte JAX; tambien puede ejecutarse en CPU, aunque con mayor latencia por la compilacion JIT y el calculo en float64.
- Opciones de despliegue: JAX con astro-emulators-toolkit (Emulator.from_pretrained o Emulator.from_bundle), con JAX_ENABLE_X64=1 obligatorio antes de importar JAX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; el predictor es JIT-compilado y procesa lotes de espectros completos, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | RMSE (dex) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExoJAX intensity v2 medium (este) | 2.554.576 | 8 parametros fisicos → 18.000 pixeles | 0,004260 global; 0,001644 ponderado | MIT | Hugging Face, revision v0.1.0 |
| ExoJAX intensity v1 medium | no disponible | misma interfaz fisica | 0,007773 global; 0,002042 ponderado | no disponible | version anterior |
| Emuladores radiativos genericos (p. ej. redes sobre ExoJAX) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la revision anterior del mismo autor, ya que no se dispone de datos de otros emuladores equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio de validez restringido: T0 entre 1000 y 1700 K, alpha entre 0,05 y 0,20, log10 VMR de CO, H2O y CH4 entre −6 y −1, log10 VMR de HF entre −10 y −5, log10 de presion de nube entre −3 y 5 y μ en (0, 1]. Fuera de estos rangos la prediccion no esta garantizada.
- Solo cubre cuatro chips de la banda K; devuelve NaN en los huecos entre chips y no extrapola fuera de los intervalos.
- Asume log g = 4,86 fijo durante el entrenamiento; no modela variaciones de gravedad superficial.
- Requiere float64 (JAX_ENABLE_X64=1) para mantener la precision; en float32 los errores pueden crecer de forma no controlada.
- Riesgo de sesgo en regiones con μ muy bajo: el RMSE en μ ≤ 0,05 es de 0,018279 dex, notablemente peor que el global.
- No incluye integracion de disco ni respuesta instrumental; el usuario debe implementarlas en su modelo de observacion.
- No es un modelo linguistico: no genera texto, no soporta tool calling ni agentes; su uso esta acotado a inferencia numerica cientifica.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre precision fuera del dominio de entrenamiento; conviene validar con espectros de referencia antes de produccion.
- El repositorio tiene 0,0 GB declarados y 35 descargas, lo que sugiere un ecosistema pequeno; la revision debe fijarse explicitamente (revision="v0.1.0") para evitar cambios en main.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RozanskiT/exojax-intensity-v2-spectral-basis-mlp-medium
- Resultados de test con semilla 1: evaluation.json (referenciado en la model card)
- Resumen de entrenamiento: training_summary.json (referenciado en la model card)
- Licencia MIT: LICENSE (referenciado en la model card)
- Ecosistema ExoJAX: no disponible en la informacion proporcionada
- Libreria astro-emulators-toolkit: no disponible en la informacion proporcionada
