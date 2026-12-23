# TimGasch/saccade-1.1-6m

## Resumen

Saccade-1.1-6M es un modelo de grounding de interfaz grafica (gui-grounding) desarrollado por TimGasch, publicado como vista previa de investigacion (research preview) bajo licencia Apache 2.0. Su tarea consiste en predecir un punto de clic (coordenadas x, y) a partir de una captura de pantalla y una instruccion corta en lenguaje natural, orientado a agentes de IA locales que necesitan "ver" y operar interfaces de escritorio.

Con aproximadamente 6,3 millones de parametros (6.328.483), es un modelo muy pequeno dentro de la categoria de vision-language, disenado para ejecutarse en CPU o en GPU de consumo. Combina caracteristicas visuales, OCR y, opcionalmente, estructura de interfaz; un ranker puntua cinco puntos candidatos y una cabeza espacial resuelve relaciones explicitas. El repositorio ocupa unos 0,1 GB y se distribuye en formatos ONNX y safetensors.

Su relevancia actual radica en que propone una alternativa ligera y de codigo abierto para el componente de localizacion visual de agentes GUI, un area dominada por modelos mucho mayores. No obstante, el propio autor advierte de que el modelo queda muy por debajo de sus objetivos de fiabilidad y que las puntuaciones de confianza no estan calibradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de grounding GUI: caracteristicas visuales + OCR + estructura de interfaz opcional, con ranker de 5 candidatos y cabeza espacial |
| Parametros totales | 6.328.483 (~6,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se detallan cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo combina tres fuentes de informacion: caracteristicas visuales extraidas de la captura, OCR del texto presente en pantalla y, de forma opcional, estructura de la interfaz (por ejemplo, el arbol de elementos de la UI). Sobre esa representacion, un ranker puntua cinco puntos candidatos y una cabeza espacial (spatial head) gestiona relaciones explicitas entre elementos. El campo de generacion interno identifica la implementacion concreta.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. El modelo se asocia al dataset TimGasch/foveabench-real, utilizado como banco de evaluacion publico. El autor indica que la serie Saccade-1 se cierra con esta revision y que los experimentos recientes sugieren rendimientos decrecientes del diseno actual, por lo que la siguiente iteracion (Saccade-2) explorara una arquitectura nueva.

## Capacidades

- Prediccion de un punto de clic (coordenadas x, y) a partir de una captura de pantalla y una instruccion corta en ingles.
- Localizacion de elementos de interfaz mediante vision, OCR y estructura opcional.
- Ranking de cinco puntos candidatos con una puntuacion de tipo heatmap (no calibrada como probabilidad).
- Manejo de relaciones espaciales explicitas mediante la cabeza espacial.
- Ejecucion en CPU o GPU de consumo gracias a su tamano reducido (~6,3 M de parametros).
- Soporte de carga desde Hugging Face o desde un directorio local mediante la libreria Fovea.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes multi-paso ni otros idiomas distintos del ingles.

## Casos de uso

- Automatizacion de escritorio local: un agente recibe una instruccion como "Save" y una captura, y el modelo devuelve las coordenadas del boton correspondiente para que el agente ejecute el clic. Su tamano de 6,3 M permite integrarlo en entornos sin GPU dedicada.
- Testing de interfaces guiadas por lenguaje natural: generar scripts de prueba que localicen controles a partir de descripciones textuales, reduciendo el mantenimiento de selectores fragiles.
- Asistentes de accesibilidad: traducir ordenes habladas o escritas a acciones sobre la pantalla en equipos de bajos recursos, con la advertencia de revisar las predicciones antes de actuar.
- RPA (automatizacion robotica de procesos) ligera: sustituir o complementar selectores DOM en aplicaciones donde la estructura no es accesible, usando OCR y vision para localizar el objetivo.
- Investigacion en grounding GUI: servir como linea base reproducible y ligera frente a modelos multimodales de mayor escala, con evaluacion en FoveaBench-Real.
- Prototipado de agentes de navegador o escritorio en CPU: validar pipelines completos de percepcion-accion antes de escalar a modelos mayores, aceptando la tasa de acierto limitada (~59,6 % en vision sola).
- Filtrado previo de candidatos: usar el ranking de cinco puntos como primera etapa y delegar en un modelo mayor solo los casos ambiguos, aprovechando su bajo coste computacional.

## Benchmarks y rendimiento

Evaluacion en el split publico de desarrollo de FoveaBench-Real, solo vision, modelos exportados y backend por defecto (399 instrucciones en 42 capturas):

| Modelo | Aciertos | Precision |
|---|---:|---:|
| Saccade-1-6M | 222/399 | 55,6 % |
| Saccade-1-29M | 220/399 | 55,1 % |
| Saccade-1.1-6M | 238/399 | 59,6 % |

En el benchmark interno rb_dev del ranker (619 instrucciones, 63 capturas), RC2 obtuvo 368/619 con estructura y 347/619 solo con vision. El autor senala que este split se solapa con datos publicos de desarrollo y que las decisiones de desarrollo se tomaron sobre el, por lo que las cifras pueden ser optimistas.

Desglose por tipo de instruccion para Saccade-1.1-6M en la misma ejecucion: 22,8 % en iconos (92 instrucciones), 32,3 % en prompts funcionales (62) y 27,0 % en prompts posicionales (37). En 91 de 399 casos ninguno de los cinco candidatos superiores contenia la respuesta correcta.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; con ~6,3 M de parametros, los pesos en fp32 ocupan del orden de 25 MB, y el repositorio completo 0,1 GB incluyendo ONNX.
- GPU recomendadas: no requiere GPU; cualquier GPU de consumo (por ejemplo, RTX 3060 o superior) es mas que suficiente, y el ejemplo oficial usa `device="cpu"`.
- Cabe en GPU de consumo: si, en practicamente cualquier modelo, e incluso en CPU.
- Opciones de despliegue: paquete Python Fovea (`pip install .` desde el repositorio GitHub), carga via `Saccade.from_pretrained` con backend ONNX o safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (FoveaBench-Real, vision) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saccade-1.1-6M | ~6,3 M | no disponible | 59,6 % (238/399) | Apache 2.0 | Hugging Face + GitHub |
| Saccade-1-6M | ~6 M | no disponible | 55,6 % (222/399) | Apache 2.0 | Hugging Face |
| Saccade-1-29M | ~29 M | no disponible | 55,1 % (220/399) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de grounding GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Vista previa de investigacion: el autor indica explicitamente que el modelo queda muy por debajo de sus objetivos de fiabilidad y que las predicciones deben revisarse antes de actuar.
- La puntuacion de confianza es un valor de heatmap sin calibrar, por lo que no debe interpretarse como probabilidad.
- Rendimiento bajo en categorias concretas: 22,8 % en iconos, 32,3 % en prompts funcionales y 27,0 % en prompts posicionales.
- En 91 de 399 casos el conjunto de cinco candidatos no contenia la respuesta correcta, lo que limita el techo de acierto del pipeline.
- Las cifras de evaluacion pueden ser optimistas porque el split de desarrollo se uso para tomar decisiones de diseno y se solapa con datos publicos de desarrollo.
- Los cambios de backend pueden alterar los resultados.
- Solo soporta ingles; no se documentan otros idiomas.
- La precision end-to-end con estructura (Assist) no esta verificada.
- Uso comercial permitido por Apache 2.0, pero se recomienda revisar LICENSE y NOTICE por creditos de OCR de terceros.
- No apta para acciones autonomas sin supervision en entornos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimGasch/saccade-1.1-6m
- Coleccion Saccade en Hugging Face: https://huggingface.co/collections/TimGasch/saccade-1
- Codigo de inferencia (GitHub, Fovea): https://github.com/TimGasch/fovea
- Dataset FoveaBench-Real: https://huggingface.co/datasets/TimGasch/foveabench-real
- Modelo Saccade-1-6M: https://huggingface.co/TimGasch/saccade-1-6m
- Modelo Saccade-1-29M: https://huggingface.co/TimGasch/saccade-1-29m
