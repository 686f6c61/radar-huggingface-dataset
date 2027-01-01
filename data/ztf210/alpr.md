# ztf210/alpr

## Resumen

ALPR v4 es un sistema de detección y lectura automática de matrículas (ALPR) publicado por el usuario ztf210 en Hugging Face. Se compone de dos modelos ONNX que forman un pipeline de una sola pasada: un detector de 384×640 píxeles con cabeza de cuadrilátero de 4 esquinas para rectificación de perspectiva, y un lector de 96×192 píxeles con un transformer de slots condicionado por región. El objetivo es leer matrículas de fotografías, vídeos y flujos de cámara en distintos países y condiciones de iluminación.

La relevancia del lanzamiento reside en su orientación a dispositivos de borde: los modelos se distribuyen en ONNX para CPU (ONNX Runtime), con soporte opcional para OpenVINO y compilados `.dxnn` para el NPU DEEPX DX-M1, un chip pensado para Raspberry Pi 5 y sistemas embebidos. El repositorio ocupa 0,2 GB y no requiere GPU para funcionar.

Las cifras publicadas por el autor muestran mejoras consistentes frente a las versiones anteriores (V2, V3.1, V3.2) en la lectura exacta a nivel de matrícula completa sobre conjuntos de hasta 75 países.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos modelos: detector con cabeza de cuadrilátero de 4 esquinas y lector con transformer de slots condicionado por región |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen artefactos ONNX sin detallar cuantización) |
| Idiomas soportados | no disponible como lista; el lector está entrenado con recortes multilingües de 75 países |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`.onnx`) para CPU y DXNN (`.dxnn`) para NPU DX-M1 |
| Resolución de entrada | Detector 384×640; lector 96×192 |
| Repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El pipeline mantiene el diseño de dos modelos en una sola pasada. El detector, de 384×640 píxeles, fue reentrenado de red completa sobre 42.906 escenas que incluyen entornos multinacionales, visión nocturna/infrarroja, placas inclinadas y escenas negativas sin matrícula. Su cabeza de cuadrilátero a 3 escalas devuelve las cuatro esquinas `[TL, TR, BR, BL]`, lo que permite una rectificación de perspectiva directa desde el fotograma a resolución completa. El lector, de 96×192 píxeles, incorpora un transformer de slots interno condicionado por región, entrenado sin anclas sobre 857.405 recortes multilingües a resolución nativa, más escenas CCPD e internacionales rectificadas por sus 4 esquinas. Ambos modelos comparten el alfabeto definido en `alpr-v4-alphabet.json`.

El autor indica que las pruebas de evaluación sirvieron para la selección de modelos. El detector base original se entrenó con las fotos de OpenALPR, aunque OpenALPR quedó excluido del reentrenamiento de V4.

## Capacidades

- Detección de matrículas en fotografías, vídeos y flujos de cámara.
- Lectura del texto completo de la matrícula con coincidencia exacta como métrica principal.
- Rectificación de perspectiva mediante las 4 esquinas detectadas.
- Funcionamiento en escenas nocturnas y con iluminación infrarroja.
- Procesamiento de escenas sin matrícula (clases negativas puras).
- Cobertura multinacional: recortes de 75 países y escenas de 29 países en las pruebas publicadas.
- Procesamiento de vídeo con muestreo configurable (`--every 3`).
- Ejecución en CPU con ONNX Runtime, en GPU/CPU con OpenVINO y en NPU DEEPX DX-M1.
- No dispone de capacidades de generación de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Control de accesos en parkings y recintos privados: el pipeline detecta y lee la matrícula en un único paso por fotograma, lo que permite integrarlo en una Raspberry Pi 5 con DX-M1 junto a la cámara sin depender de la nube.
- Procesamiento de vídeo de vigilancia: con `--every 3`, el muestreo cada tres fotogramas reduce el coste computacional manteniendo la cobertura de vehículos en movimiento.
- Auditoría de flotas: análisis por lotes de fotografías de vehículos de una empresa para extraer matrículas y cruzarlas con bases de datos internas.
- Sistemas de aparcamiento en cámaras nocturnas o con IR: el detector se entrenó explícitamente con escenas de noche e infrarrojo, lo que lo hace adecuado para parkings exteriores sin iluminación visible.
- Proyectos de borde con presupuesto de cómputo nulo de GPU: los `.onnx` permiten ejecutar en CPU con ONNX Runtime y los `.dxnn` aprovechan el NPU DX-M1 en Raspberry Pi 5.
- Investigación y prototipado en ALPR: la licencia AGPL y la publicación de métricas detalladas por país y condición de iluminación facilitan la comparación con otros sistemas como OpenALPR.

## Benchmarks y rendimiento

El autor publica resultados de exactitud de lectura en CPU, contando coincidencias exactas del texto completo de la matrícula:

| Test | V2 | V3.1 | V3.2 | V4 |
|---|---:|---:|---:|---:|
| Lector sobre recortes de 75 países | 52.777 / 54.084 | 52.781 / 54.084 | 52.783 / 54.084 | 52.820 / 54.084 |
| Lector sobre recortes nativos 96×192 (75 países) | — | — | 52.917 / 54.215 | 52.950 / 54.215 |
| Lecturas exactas agrupadas (4.700 matrículas, 4.698 fotos) | — | 4.364 / 4.700 | 4.367 / 4.700 | 4.372 / 4.700 |
| Fotogramas limpios agrupados (4.698 fotos) | — | 3.921 / 4.698 | 3.924 / 4.698 | 3.958 / 4.698 |
| Fotos completas de 29 países | 2.822 / 3.073 | 2.842 / 3.073 | 2.841 / 3.073 | 2.842 / 3.073 |
| OpenALPR (todas las fotos) | 358 / 444 | 397 / 444 | 401 / 444 | 404 / 444 |
| Fotos de EE. UU. (OpenALPR) | 148 / 222 | 189 / 222 | 192 / 222 | 194 / 222 |
| Iluminación mixta (CCPD DB) | 255 / 311 | 263 / 311 | 266 / 311 | 282 / 311 |
| Subconjunto con poca luz de CCPD DB | 186 / 215 | 191 / 215 | 194 / 215 | 204 / 215 |

El autor indica que la precisión de V4 en DX-M1 no se ha medido en hardware. El subconjunto con poca luz contiene matrículas chinas.

## Requisitos de hardware

- No requiere GPU: la ruta principal es CPU con ONNX Runtime.
- Aceleración opcional con OpenVINO (`--device openvino`) tras instalar el paquete `openvino`.
- Aceleración con NPU DEEPX DX-M1 en Raspberry Pi 5, instalando el wheel `dx_engine` correspondiente a la versión de Python en `/usr/share/libdxrt-bin/python/`.
- Con `dx_engine` instalado, el script usa el NPU por defecto; `--device cpu` fuerza la CPU.
- Tamaño de los artefactos: detector 384×640 y lector 96×192, dentro de un repositorio de 0,2 GB.
- VRAM estimada, latencia y throughput no disponibles.
- Opciones de despliegue: ONNX Runtime (CPU), OpenVINO y DEEPX DX-M1. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALPR v4 (ztf210) | Detector + lector ONNX/DXNN | 384×640 + 96×192 | AGPL-3.0 | Hugging Face, CPU/OpenVINO/DX-M1 |
| OpenALPR | Sistema ALPR de referencia | no aplica | no disponible en esta ficha | Usado por el autor como referencia comparativa |
| Versiones previas V2, V3.1, V3.2 | Detector + lector | no disponible | no disponible | Referenciadas en la model card |

No se dispone de comparativas con otros modelos de detección y lectura de matrículas en la información proporcionada.

## Limitaciones y advertencias

- Exactitud perfectible: en el conjunto de fotos completas de 29 países, V4 acierta 2.842 de 3.073, lo que implica una tasa de error aproximada del 7,5 %.
- En el subconjunto con poca luz de CCPD DB, V4 acierta 204 de 215, con 11 fallos.
- Sesgos geográficos no cuantificados: los resultados por país muestran diferencias, por ejemplo las fotos de EE. UU. de OpenALPR rinden 194 / 222 frente al 2.842 / 3.073 global.
- El rendimiento en el NPU DX-M1 no ha sido medido en hardware, por lo que las cifras de borde son una incógnita.
- El autor no detalla la composición exacta del alfabeto por país ni los idiomas soportados fuera de los recortes de 75 países.
- Licencia AGPL-3.0: obliga a distribuir el código que modifique o que se combine con el modelo en redes, lo que condiciona su uso en productos comerciales cerrados.
- Riesgo de falsos positivos y negativos en escenas complejas (placas inclinadas, oclusiones, iluminación mixta), mitigado parcialmente por las 42.906 escenas negativas del entrenamiento pero no cuantificado.
- No hay información sobre el número de parámetros, cuantización ni tiempos de inferencia, lo que dificulta estimar el coste de cómputo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ztf210/alpr
- Script de inferencia referenciado en la model card: `plates.py`
- Alfabeto compartido: `alpr-v4-alphabet.json`
- Artefactos ONNX: `alpr-v4-detector-384x640.onnx` y `alpr-v4-reader-96x192.onnx`
- Artefactos DXNN: `alpr-v4-detector-384x640-dxm1.dxnn` y `alpr-v4-reader-96x192-dxm1.dxnn`
- No se han encontrado enlaces adicionales (papers, blogs, demos o repositorios) en la información proporcionada.
