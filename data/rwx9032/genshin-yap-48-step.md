# rwx9032/Genshin-Yap-48-step

## Resumen

Genshin-Yap-48-step es un modelo OCR especializado en texto corto de una sola línea (entre 1 y 8 caracteres) procedente de la interfaz en chino simplificado de Genshin Impact, como nombres de objetos recogidos o avisos de interacción. Lo desarrolla el usuario rwx9032 como proyecto comunitario independiente, derivado del motor de reconocimiento Yap y de los pesos base de BetterGI 0.68.0. La entrada es un recorte de imagen (no una captura completa): la localización del texto la realiza la aplicación anfitriona.

El modelo combina una rama de reconocimiento convencional y otra para texto en fase de aparición (fade-in), con un clasificador de nitidez, un detector de presencia de texto y un validador de línea completa que filtran resultados poco fiables. La salida es una cadena de texto o una cadena vacía. La arquitectura es una red convolucional recurrente con decodificación CTC de 48 pasos sobre un vocabulario de 2.201 clases (incluido el índice 0 de CTC).

Es relevante porque ofrece una versión actualizada y ligera (repositorio de 0,2 GB) para automatización de lectura de pantalla en juegos, con métricas publicadas de precisión y un formato de despliegue sencillo: dos ficheros (`model_training.onnx` e `index_2_word.json`) más el diccionario `all_list.json` ya existente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional con decodificación CTC (imagen a texto), con ramas convencional y de texto en fase de aparición |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 32×384 píxeles y 48 pasos de decodificación (1–8 caracteres) |
| Tipos de cuantización | no disponible; pesos distribuidos en ONNX FP32 y PyTorch |
| Idiomas soportados | chino simplificado (zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`model_training.onnx`, `training_graph.onnx`) y PyTorch (`model.pt`, `fade_components.pt`) |

## Arquitectura y entrenamiento

La red procesa una entrada en escala de grises FP32 de forma `[N, 1, 32, 384]` con píxeles normalizados a 0–1. El recorte original se escala a 221×32 píxeles con relleno negro a la derecha hasta 384×32, replicando el preprocesado de BetterGI. La salida es tensor de probabilidades CTC de forma `[48, N, 2201]`; la decodificación toma el máximo por tiempo, colapsa repeticiones adyacentes y elimina el índice 0. Los 48 pasos y el límite recomendado de 1–8 caracteres definen la longitud efectiva.

En cuanto a entrenamiento, el modelo se apoya en los pesos base y el diccionario de BetterGI 0.68.0, así como en el motor Yap y en el código de ajuste fino `genshin-ocr-finetune` (rama Yap). Los datos provienen de los TextMap de chino de AnimeGameData, con recortes de interfaz sintéticos y algunas texturas de fondo capturadas en juego. No se especifica el número de tokens, la composición exacta del dataset ni el uso de RLHF/DPO. La innovación destacada es la combinación de ramas para una misma instancia de texto a distintos niveles de contraste, junto con filtros de presencia y validación de línea.

Los resultados de referencia se miden sobre datos sintéticos de un solo fotograma con ONNX Runtime en CPU, aislados por plantilla normalizada de los conjuntos de entrenamiento y calibración:

| Tipo de recorte | Imágenes | Con salida | Errores | Tasa de salida | Acierto sobre salida |
|---|---:|---:|---:|---:|---:|
| Convencional | 2.000 | 1.974 | 6 | 98,70 % | 99,70 % |
| Contraste débil (opacidad 12–24 %) | 2.000 | 1.099 | 3 | 54,95 % | 99,73 % |
| Contraste muy débil (opacidad 6,5–12 %) | 2.000 | 484 | 7 | 24,20 % | 98,55 % |
| Fondo sin texto | 200 | 0 | 0 | 0 % | — |

El acierto sobre salida exige coincidencia exacta de la línea, incluidos espacios y signos. En el grupo muy débil, 1.516 de las 2.000 imágenes no produjeron salida.

## Capacidades

- Reconocimiento OCR de líneas cortas en chino simplificado (orientado a 1–8 caracteres) sobre recortes previamente localizados.
- Rama secundaria para texto que aparece de forma progresiva (fade-in), lo que permite reconocer texto semitransparente en fotogramas tempranos.
- Clasificador de nitidez, detector de presencia de texto y validador de línea completa para descartar lecturas dudosas.
- Salida controlada: devuelve cadena vacía cuando no puede validar el contenido, en lugar de forzar una lectura.
- Diseño sin estado entre fotogramas: la reidentificación debe gestionarla la aplicación en fotogramas posteriores.
- Función de captura de objetos y prompts de interacción en pantalla, con el conjunto de nombres `all_list.json` de BetterGI.
- Integración con BetterGI y con el runtime OpenVINO en CPU a través del plugin correspondiente; también validado con ONNX Runtime CPU.
- No incluye localización de texto en pantalla completa, generación de lenguaje natural ni tool calling.

## Casos de uso

- Automatización de recogida de objetos en Genshin Impact: el modelo lee el nombre del objeto en el aviso de la esquina de la pantalla y devuelve la línea; combinado con `all_list.json`, la aplicación puede decidir si conviene o no pulsar el botón de interacción.
- Asistentes de inventario y registro: al procesar fotogramas durante el juego, se pueden contabilizar los objetos recogidos y exportar estadísticas, gracias a una tasa de salida del 98,70 % en texto convencional.
- Integración en BetterGI como motor alternativo de OCR Yap: sustituyendo dos ficheros (`model_training.onnx` e `index_2_word.json`) en `Assets/Model/Yap/`, sin cambios en el diccionario de objetos.
- Filtrado de falsos positivos en pantallas sin texto: en el conjunto de 200 fondos sin texto la tasa de salida fue 0 %, lo que evita interacciones erróneas sobre fondos vacíos o texturas del juego.
- Reconocimiento en transiciones de aparición de avisos: la rama fade-in puede reconocer texto con opacidad del 12–24 % con una tasa de salida del 54,95 % y acierto superior al 99,7 % sobre salida, útil en automatismos que deben reaccionar rápido.
- Detección de avisos de interacción en flujos de exploración guiada: el modelo lee los prompts de acción y un script decide el siguiente paso sin recurrir a plantillas de píxeles.
- Evaluación y ajuste de pipelines OCR en CPU: la ejecución en ONNX Runtime y OpenVINO CPU permite desplegar en máquinas sin GPU y comparar el rendimiento frente a los datos sintéticos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible relativos a conjuntos estándar como MMLU, HumanEval o GSM8K. Los únicos datos de rendimiento son las métricas de OCR sintético mostradas en la sección de arquitectura y entrenamiento, extraídas de la model card y del fichero `metrics.json`. Para ampliar, se cita `metrics.json` como fuente primaria sin reproducir cifras adicionales.

## Requisitos de hardware

- No se han publicado requisitos de VRAM; al ser una red de entrada fija 32×384 con 48 pasos y pesos en ONNX, el tamaño del repositorio es de 0,2 GB y cabe en memoria de CPU.
- Ejecución verificada en CPU mediante ONNX Runtime y OpenVINO CPU (plugin de BetterGI); no se han validado otras configuraciones ni otras versiones.
- GPU: no disponible.
- Despliegue: recomendado ONNX Runtime; los autores indican que otras backends y versiones no han sido probadas.
- Inferencia en PyTorch para ajuste fino: requiere Python, PyTorch, `onnx` y `onnx2torch`, junto con `model.pt`, `training_graph.onnx`, `fade_components.pt` y los scripts `load_native.py` y `load_adaptive.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| Genshin-Yap-48-step (este modelo) | OCR de línea corta en recortes | 32×384 en escala de grises | zh | GPL-3.0 | 48 pasos CTC, ramas normal y fade-in |
| Yap (upstream) | OCR para automatización de juegos | Variable según instalación | no disponible | no disponible | Origen del código y los pesos base |
| Genshin PP-OCRv6 Small Rec | OCR de líneas con ancho dinámico | Variable | no disponible | no disponible | Recomendado por el mismo autor cuando se necesita anchura variable |
| OCR generalista de código abierto (por ejemplo, motores tipo PP-OCR) | OCR de página/línea en varios idiomas | Imagen completa | Multi-idioma | no disponible | No aporta el filtrado por presencia y la rama fade-in del modelo aquí descrito |

Los datos de los modelos de la comparativa no están detallados en la información disponible; solo se indica la relación con Yap y con Genshin PP-OCRv6 Small Rec en la model card.

## Limitaciones y advertencias

- Solo reconoce chino simplificado y texto corto (1–8 caracteres); no cubre textos largos, multilínea ni otros idiomas.
- No localiza texto en capturas completas: la aplicación anfitriona debe aportar recortes ya alineados según el preprocesado de BetterGI (221×32 escalado y relleno a 384×32).
- Puede devolver cadena vacía con texto apenas visible, parcialmente tapado o sobreexpuesto; la aplicación debe reintentar en fotogramas posteriores porque el modelo no guarda estado.
- Las métricas se obtuvieron con datos sintéticos de un solo fotograma; en escenas reales con fondos complejos puede haber falsos positivos no medidos.
- En texto muy débil la tasa de salida cae al 24,20 %, y puede perderse el signo de puntuación al final de la línea.
- La licencia GPL-3.0 impone obligaciones de licencia copyleft para la redistribución y el uso derivado; es necesario evaluar la compatibilidad con productos propietarios.
- Los recortes de prueba comparten plantillas normalizadas con datos de entrenamiento y calibración solo en el conjuntos de validación; no hay métricas publicadas sobre dominios no sintéticos.
- El modelo no ha sido validado con backends distintos de ONNX Runtime CPU y OpenVINO CPU en BetterGI.
- Existe riesgo de error en la coincidencia exacta de línea si aparecen espacios o caracteres no presentes en el diccionario `index_2_word.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rwx9032/Genshin-Yap-48-step
- Pesos ONNX de despliegue: https://huggingface.co/rwx9032/Genshin-Yap-48-step/resolve/main/model_training.onnx
- Diccionario de índices: https://huggingface.co/rwx9032/Genshin-Yap-48-step/resolve/main/index_2_word.json
- Métricas: https://huggingface.co/rwx9032/Genshin-Yap-48-step/blob/main/metrics.json
- Checkpoints históricos: https://huggingface.co/rwx9032/Genshin-Yap-48-step/blob/main/CHECKPOINTS.md
- Licencia: https://huggingface.co/rwx9032/Genshin-Yap-48-step/blob/main/LICENSE
- Repositorio de ajuste fino: https://github.com/rwx9032/genshin-ocr-finetune/tree/Yap
- Yap (proyecto original): https://github.com/Alex-Beng/Yap
- BetterGI: https://github.com/babalae/better-genshin-impact
- Pesos base de BetterGI 0.68.0: https://github.com/babalae/better-genshin-impact/tree/0.68.0
- TextMap de AnimeGameData: https://gitlab.com/Dimbreath/AnimeGameData
- Alternativa recomendada para texto de ancho dinámico: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec
