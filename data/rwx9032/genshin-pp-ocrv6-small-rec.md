# rwx9032/Genshin-PP-OCRv6-small-rec

## Resumen

Genshin PP-OCRv6 Small Rec es un modelo de reconocimiento de texto en linea (line-text recognition) especializado en la interfaz en chino simplificado del videojuego Genshin Impact. Lo desarrolla el usuario rwx9032 como proyecto comunitario independiente, mediante un ajuste fino (fine-tuning) del modelo PP-OCRv6_small_rec de PaddleOCR. Resuelve el problema de leer recortes de una sola linea ya localizados, como avisos de recogida de objetos, nombres de items, personajes u opciones de interaccion, con especial atencion a textos con efecto de aparicion gradual (fade-in), brillo y bajo contraste.

Se distribuye en dos formatos: pesos nativos de PaddlePaddle (`model.pdparams`) para investigacion y reentrenamiento, y un modelo ONNX FP32 (`slim.onnx`) compatible con BetterGI, la herramienta de automatizacion de Genshin Impact, ademas de la configuracion de preprocesado y decodificacion CTC (`inference.yml`). Conserva el diccionario de 18,708 caracteres de PP-OCRv6 y la estructura de reconocimiento CTC, con soporte de anchos de imagen dinamicos.

Es relevante ahora porque los modelos OCR genericos pierden precision con los estilos tipograficos y animaciones propias de la interfaz del juego; este ajuste eleva la exactitud en esos casos concretos sin aumentar el tamano del modelo, y su empaquetado ONNX permite sustitucion directa en BetterGI el 21 de diciembre de 2026, fecha de la ultima actualizacion del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto tipo PP-OCRv6 small con cabeza CTC (fine-tuning de PaddleOCR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR); acepta imagenes de ancho dinamico con altura fija de 48 px |
| Tipos de cuantizacion | no disponible; se publica el modelo ONNX en FP32 |
| Idiomas soportados | chino simplificado (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | PaddlePaddle (`.pdparams`) y ONNX (`slim.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `PP-OCRv6_small_rec` de PaddleOCR v3.7.0 y mantiene su arquitectura y su vocabulario original de 18,708 caracteres. La entrada del ONNX es una imagen FP32 en formato BGR con forma `[N, 3, 48, W]`, con lote y ancho dinamicos, y la salida es un tensor `[N, T, 18710]` decodificado mediante CTC voraz (greedy decoding). El preprocesado y el mapeo a caracteres se definen en `inference.yml`.

El ajuste fino se realizo con imagenes sinteticas simulando fuentes, fondos y efectos de aparicion gradual de la interfaz de Genshin Impact, generadas a partir del corpus de texto en chino simplificado de AnimeGameData. No se indica en la informacion disponible el numero de pasos de entrenamiento, el tamano del conjunto de datos ni si hubo etapas de refuerzo (RLHF/DPO), que en cualquier caso no son habituales en un modelo discriminativo de OCR. El repositorio incluye `training_config.yml` y el codigo del proceso en el proyecto `genshin-ocr-finetune`.

## Capacidades

- Reconocimiento de texto en una sola linea sobre recortes ya localizados, devolviendo texto plano.
- Especializacion en textos con efecto fade-in, brillo y bajo contraste de la interfaz de Genshin Impact.
- Mejor cobertura de caracteres chinos de baja frecuencia mediante el ajuste fino.
- Soporte de imagenes de ancho dinamico y lote dinamico en la version ONNX.
- No realiza deteccion de texto: la localizacion del recorte, la captura de pantalla y la logica de interaccion recaen en la aplicacion anfitriona (BetterGI u otra).

## Casos de uso

- Automatizacion de Genshin Impact con BetterGI: el modelo ONNX se coloca en el directorio del backend de reconocimiento de BetterGI y sustituye al modelo por defecto para leer avisos de recogida e interacciones.
- Lectura de avisos de recogida (pickup prompts): reconoce textos cortos con efecto de desvanecimiento que los OCR genericos suelen perder, gracias al ajuste sobre ese tipo de imagenes.
- Identificacion de nombres de items y personajes: los nombres raros o de baja frecuencia se reconocen mejor con el diccionario completo de 18,708 caracteres y el ajuste especifico.
- Extraccion de datos de la interfaz para analisis: un pipeline propio puede capturar recortes de linea y volcar nombres de items u opciones de dialogo a una base de datos para investigacion o estadisticas.
- Investigacion sobre OCR en escenarios de baja calidad visual: sirve como punto de partida para experimentar con datos sinteticos, con el codigo de generacion en `genshin-ocr-finetune`.
- Reentrenamiento y adaptacion a otros idiomas o juegos: al partir de pesos PaddlePaddle nativos con configuracion de entrenamiento, es adecuado como base para un nuevo ajuste con imagenes etiquetadas.
- Integracion en aplicaciones de accesibilidad o herramientas de terceros: su interfaz ONNX sencilla (`[N, 3, 48, W]` a texto) permite incrustarlo con ONNX Runtime en aplicaciones de escritorio.

## Benchmarks y rendimiento

Evaluacion en recortes sinteticos que simulan fuentes, fondos y efectos fade-in de la interfaz de Genshin Impact. La precision de linea completa se calcula por coincidencia exacta de la cadena entera; el CER es la suma de distancias de edicion de caracteres dividida por el total de caracteres de referencia.

| Tipo de muestra | Precision de linea completa | CER | Muestras |
|---|---:|---:|---:|
| Texto con aparicion gradual (fade-in) | 98,83 % | 0,202 % | 1.200 |
| Texto corto con caracteres chinos de baja frecuencia | 96,70 % | 0,463 % | 1.000 |

Son resultados de evaluacion de desarrollo, y el conjunto de evaluacion participo en la seleccion del modelo. El propio autor indica que la precision sobre capturas reales de juego no esta medida y depende de la resolucion, el encuadre del recorte, la opacidad del texto, el fondo y la cobertura del diccionario. No se han publicado resultados comparativos con otros modelos OCR en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 4,9 GB en total, lo que incluye pesos PaddlePaddle, ONNX, metricas y checkpoints historicos; el modelo `slim.onnx` en FP32 es sustancialmente menor, aunque el tamano exacto no esta disponible.
- VRAM estimada: no disponible en la informacion proporcionada; las redes PP-OCR small suelen funcionar con muy poca memoria en tarjetas de consumo, pero no se publican cifras.
- GPU recomendadas: no disponibles; funciona en CPU con ONNX Runtime y en GPUs de consumo (por ejemplo, RTX 4090) mediante el backend CUDA de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime como backend de BetterGI; carga nativa con PaddleOCR v3.7.0 usando `training_config.yml`, `model.pdparams` y `ppocrv6_dict.txt`; conversiones a llama.cpp, vLLM, Ollama o TGI no aplican o no estan disponibles por tratarse de un modelo de OCR y no de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto / entrada | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Genshin-PP-OCRv6-small-rec | PP-OCRv6 small rec | no disponible | Linea de texto, ancho dinamico, altura 48 px | 98,83 % exactitud en fade-in sintetico; 96,70 % con caracteres raros | Apache-2.0 | Hugging Face, ONNX y PaddlePaddle |
| PP-OCRv6_small_rec (PaddleOCR) | PaddleOCR | no disponible | Linea de texto, ancho dinamico | no disponible en la informacion; es el modelo base | Apache-2.0 | Repositorio PaddleOCR |
| Genshin Yap 48-step | Yap (BetterGI) | no disponible | Texto de recogida corto | no disponible | no disponible | Hugging Face, del mismo autor |

La comparacion con `PP-OCRv6_small_rec` no permite cuantificar la mejora porque no se dispone de sus metricas en el mismo conjunto sintetico; el autor solo afirma que el ajuste se centra en fade-in y caracteres poco frecuentes dentro de la interfaz de Genshin. El modelo Genshin Yap 48-step es una alternativa del mismo autor orientada a avisos de recogida cortos con el motor Yap de BetterGI.

## Limitaciones y advertencias

- Dominio muy restringido: solo chino simplificado y solo recortes de linea ya localizados de la interfaz de Genshin Impact; no hace deteccion de texto ni reconoce otros idiomas o fuentes ajenas al juego.
- Evaluacion sobre imagenes sinteticas: la precision en capturas reales de juego no esta determinada y puede degradarse con resolucion, encuadre, transparencia o fondos distintos a los simulados.
- El conjunto de evaluacion intervino en la seleccion del modelo, por lo que las cifras reportadas pueden ser optimistas.
- Riesgo de confusion con caracteres fuera del diccionario de 18,708 caracteres o con textos muy degradados; no se describen sesgos sistematicos en la informacion disponible.
- Requisitos operativos: la version ONNX esta pensada para el backend ONNX Runtime de BetterGI; el backend ncnn de BetterGI utiliza archivos de modelo distintos y no es compatible.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe conservar avisos de licencia y atribucion; el modelo base y el codigo derivado tambien son Apache-2.0.
- Proyecto comunitario sin publicaciones ni descargas al momento de la ficha (0 descargas, 0 likes en el repositorio), por lo que no hay evidencia externa de uso en produccion.
- El uso del modelo para automatizar un videojuego debe cumplir las condiciones de servicio de Genshin Impact; el autor no asume responsabilidad alguna al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec
- Modelo ONNX: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec/resolve/main/slim.onnx
- Configuracion de inferencia: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec/resolve/main/inference.yml
- Pesos PaddlePaddle: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec/resolve/main/model.pdparams
- Configuracion de entrenamiento: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec/resolve/main/training_config.yml
- Diccionario: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec/resolve/main/ppocrv6_dict.txt
- Metricas: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec/blob/main/metrics.json
- Checkpoints: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec/blob/main/CHECKPOINTS.md
- Licencia: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec/blob/main/LICENSE
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Codigo de ajuste y exportacion ONNX: https://github.com/rwx9032/genshin-ocr-finetune
- Corpus de texto: https://gitlab.com/Dimbreath/AnimeGameData
- BetterGI: https://github.com/babalae/better-genshin-impact
- Modelo alternativo del autor: https://huggingface.co/rwx9032/Genshin-Yap-48-step
