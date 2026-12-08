# thelamapi/Next-Ask

## Resumen

Next Ask es un modelo de clasificación tabular publicado por el usuario thelamapi en Hugging Face. No es un modelo de lenguaje: es un selector de active learning que decide qué ejemplo sin etiquetar debe anotar una persona a continuación, combinando incertidumbre del clasificador con diversidad respecto a lo ya etiquetado. El clasificador subyacente es una regresión logística multinomial implementada únicamente con NumPy sobre las 64 intensidades de píxel de dígitos manuscritos de 8x8.

El problema que aborda es el coste de las etiquetas: en lugar de anotar un conjunto de datos completo, el sistema prioriza los ejemplos que más información aportan al clasificador. Para ello puntúa el pool por el margen entre las dos clases más probables, preselecciona los 40 elementos menos seguros y aplica una selección farthest-first sobre esa lista corta, ponderando incertidumbre y distancia al conjunto ya etiquetado. El clasificador se reentrena tras cada lote.

Es relevante como referencia reproducible y ligera de una estrategia híbrida de active learning: incluye resultados sobre 10 semillas, comparación pareada contra selección aleatoria y solo por incertidumbre, y un port a JavaScript que se ejecuta en el navegador. El alcance es deliberadamente acotado: un benchmark de dígitos 8x8 equilibrado y de dificultad baja, con 53 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial (softmax) sobre 64 intensidades de pixel; selector de active learning con incertidumbre + diversidad |
| Parametros totales | no disponible (pesos en model.json; no se declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 64 valores enteros 0..16) |
| Tipos de cuantizacion | no disponible (pesos en JSON de NumPy; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | model.json (JSON con pesos NumPy); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El clasificador es una regresion logistica multinomial sobre las 64 intensidades de pixel, entrenada con descenso de gradiente full-batch partiendo de pesos a cero. Los hiperparametros declarados son 150 pasos, tasa de aprendizaje 1.0 y regularizacion L2 de 0.001, elegidos sobre una particion de validacion de 200 ejemplos y nunca sobre test. La incertidumbre se mide como el margen entre las dos clases mas probables; la diversidad se aplica con seleccion farthest-first sobre una lista corta de 40 candidatos, con puntuacion (1 - margen) multiplicada por la distancia al ejemplo etiquetado o ya elegido mas cercano.

Los datos proceden de Optical Recognition of Handwritten Digits (8x8) del repositorio UCI (id 80), cargados via sklearn.datasets.load_digits y con licencia CC BY 4.0. La particion es estratificada con semilla 73: 1237 ejemplos de pool, 200 de validacion y 360 de test. El entrenamiento se simula con un anotador perfecto (las etiquetas del propio dataset). El modelo final en model.json corresponde a la ejecucion hibrida de la semilla 0 con el presupuesto completo, conservada como demostracion. El entrenamiento registrado se ejecuto en una NVIDIA L4 con perfil full. El navegador ejecuta un port linea a linea a JavaScript, con paridad verificada en 4 casos fijos y una diferencia absoluta maxima de 1.1102230246251565e-16.

## Capacidades

- Clasificacion tabular de digitos manuscritos 8x8 en 10 clases a partir de 64 intensidades de pixel.
- Seleccion activa de ejemplos a etiquetar mediante estrategia hibrida de incertidumbre y diversidad.
- Estrategias alternativas de seleccion: solo incertidumbre y aleatoria, para comparacion.
- Reentrenamiento incremental del clasificador tras cada lote de etiquetas.
- Ejecucion en navegador mediante port a JavaScript con paridad numerica verificada frente a la implementacion NumPy.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Priorizacion de anotacion en proyectos de vision de bajo coste: dado un pool de imagenes de digitos ya vectorizadas a 8x8, el selector propone los siguientes lotes a etiquetar, reduciendo las etiquetas necesarias para alcanzar el 90 % de precision (70 de media frente a 115 con seleccion aleatoria en el benchmark declarado).
- Prototipado de pipelines de active learning: sirve como linea base reproducible con semillas fijas y script de autocomprobacion (`python inference.py --selftest`) antes de invertir en modelos mayores.
- Docencia y demostraciones interactivas: el Space permite etiquetar digitos en el navegador y ver como se reentrena el clasificador, util para explicar incertidumbre y diversidad en cursos de machine learning.
- Validacion de infraestructura de anotacion: el bucle de seleccion, lote y reentrenamiento se puede integrar en herramientas internas para probar flujos de trabajo antes de conectarlos a un modelo de produccion.
- Comparacion de estrategias de muestreo: permite medir de forma pareada por semilla si la diversidad aporta sobre la incertidumbre pura en un dataset concreto (en el benchmark, +0.0060 de AULC, mejor en 6 de 10 semillas).
- Referencia para portar inferencia a entornos sin Python: el port a JavaScript con paridad de 1.11e-16 sirve como ejemplo de verificacion numerica al reimplementar modelos ligeros en el cliente.

## Benchmarks y rendimiento

Resultados declarados por el autor: 10 semillas, 360 digitos de test retenidos, lotes de 10, presupuesto 200.

| Estrategia | Area bajo la curva de aprendizaje | Precision final | Etiquetas para llegar al 90 % (mediana) |
|---|---:|---:|---:|
| Incertidumbre + diversidad (Next Ask) | 0.8897 ± 0.0066 | 0.9583 | 70 (10/10 semillas) |
| Solo incertidumbre | 0.8837 ± 0.0135 | 0.9569 | 70 (10/10 semillas) |
| Aleatoria | 0.8508 ± 0.0115 | 0.9283 | 115 (10/10 semillas) |

Precision media en test segun numero de etiquetas:

| Etiquetas | Aleatoria | Incertidumbre | Incertidumbre + diversidad |
|---:|---:|---:|---:|
| 20 | 0.6508 | 0.6608 | 0.7036 |
| 50 | 0.8386 | 0.8650 | 0.8736 |
| 100 | 0.8864 | 0.9294 | 0.9314 |
| 150 | 0.9131 | 0.9447 | 0.9492 |
| 200 | 0.9283 | 0.9569 | 0.9583 |

Comparaciones pareadas por semilla: hibrido menos aleatoria, AULC +0.0388 ± 0.0113 (mejor en 10/10 semillas); hibrido menos solo incertidumbre, +0.0060 ± 0.0104 (mejor en 6/10 semillas).

## Requisitos de hardware

- Inferencia en CPU: el clasificador es una regresion logistica sobre 64 entradas y cabe holgadamente en cualquier maquina; no requiere GPU.
- VRAM estimada: practicamente nula; los pesos se cargan desde un JSON con NumPy.
- GPU recomendadas: ninguna imprescindible. El entrenamiento registrado se ejecuto en una NVIDIA L4 con perfil full, pero el modelo es viable en CPU.
- Cabe en cualquier GPU de consumo e incluso en el navegador mediante el port a JavaScript.
- Opciones de despliegue: script Python con NumPy (`inference.py`), port a JavaScript en el cliente y el Space de Hugging Face. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza del modelo (producto matricial de 64 entradas) la inferencia es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Next Ask (thelamapi) | Regresion logistica + selector active learning | no disponible | no aplica | cc-by-4.0 | Hugging Face (53 descargas, 1 like) |
| Clasificador softmax de referencia (sklearn LogisticRegression) | Regresion logistica | no disponible | no aplica | BSD-3-Clause (scikit-learn) | Ampliamente disponible |
| Estrategia de solo incertidumbre (linea base del propio autor) | Selector active learning | no disponible | no aplica | cc-by-4.0 | Incluida en el mismo repositorio |
| Seleccion aleatoria (linea base del propio autor) | Selector active learning | no disponible | no aplica | cc-by-4.0 | Incluida en el mismo repositorio |

No se dispone de comparaciones con otras librerias o modelos de active learning fuera de las lineas base incluidas por el autor.

## Limitaciones y advertencias

- El benchmark de digitos 8x8 es facil y equilibrado; las ganancias de active learning suelen ser menores en datos reales ruidosos y desbalanceados.
- La simulacion asume un anotador perfecto (etiquetas del dataset). El Space permite etiquetar manualmente, pero no se realizo ningun estudio con personas.
- El modelo final en model.json es la ejecucion hibrida de la semilla 0 con presupuesto completo, conservada como demostracion; falla en 17 de los 360 digitos de test.
- La ventaja de la diversidad sobre la incertidumbre pura es pequena (+0.0060 de AULC) y solo se manifiesta en 6 de 10 semillas, por lo que no es concluyente.
- No es un modelo de lenguaje ni procesa texto; no tiene capacidades multilingues, de codigo, de razonamiento general ni de tool calling.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el modelo solo es utilizable para la tarea concreta de clasificacion de digitos 8x8.
- No se documentan sesgos especificos ni riesgos de alucinacion, que no aplican a este tipo de clasificador; el riesgo principal es la extrapolacion a dominios distintos del benchmark.
- El recuento de parametros, las cuantizaciones y las metricas de latencia no estan disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/Next-Ask
- Demo (Space): https://huggingface.co/spaces/thelamapi/Next-Ask
- Dataset UCI Optical Recognition of Handwritten Digits: https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits
- Documentacion de sklearn.datasets.load_digits: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html
