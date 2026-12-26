# Yakimask/GlideDiffusion

## Resumen
GlideDiffusion es un proyecto de inferencia image-to-image desarrollado por Yakimask que acelera el pipeline StreamDiffusion mediante la reutilizacion de caracteristicas del U-Net alineadas por movimiento. Sobre una RTX 3060, el autor reporta 33,88 FPS frente a 21,54 FPS del StreamDiffusion original en un conjunto de 326 fotogramas, una mejora medida de 1,57x. El modelo base subyacente es SD-Turbo, ejecutado con TensorRT en FP16 a 512x512 y un paso de difusion.

La propuesta es una optimizacion de sistemas mas que un modelo nuevo: combina deteccion de movimiento, calculo parcial del U-Net, reutilizacion de caracteristicas, un buffer FIFO y CUDA Graphs para reducir el coste por fotograma sin eliminar fotogramas de entrada ni interpolar la salida. El repositorio publica codigo, mediciones y un video comparativo, pero no incluye pesos, videos de entrada ni motores TensorRT precompilados.

Es relevante ahora porque las tecnicas de aceleracion por reutilizacion temporal de caracteristicas estan ganando peso en pipelines de difusion en tiempo real, especialmente para filtros de camara y transformaciones de video en GPUs de gama media.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente basada en SD-Turbo (U-Net) con pipeline StreamDiffusion acelerado mediante TensorRT |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagenes, entrada 512x512 en las mediciones) |
| Tipos de cuantizacion | FP16 TensorRT en las mediciones; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles y japones (etiquetas de la model card; los prompts estan en ingles) |
| Licencia | No disponible |
| Formato de pesos | No se distribuyen pesos; el repositorio es codigo de inferencia en TensorRT (0,0 GB). El modelo base SD-Turbo se obtiene de su distribuidor |

## Arquitectura y entrenamiento
No se trata de un modelo entrenado por Yakimask, sino de un pipeline de inferencia sobre SD-Turbo. El sistema decide, para cada imagen entrante, si ejecuta el U-Net completo o reutiliza una parte de las caracteristicas del ultimo calculo completo. La deteccion de movimiento (flow.py) alinea la imagen del ultimo calculo completo con la actual y mide la diferencia residual mas 0,3 veces el desplazamiento; si supera el umbral 20, se vuelve al calculo completo. En el calculo parcial (delta4_plus.py) se desplazan las capas profundas y cinco puntos de caracteristicas superficiales, corrigiendo a partir de la diferencia con la salida actual del codificador; delta4_guard.py atenua la correccion donde la alineacion es incierta. Un FIFO solapa transferencia y calculo y CUDA Graphs reduce la sobrecarga de lanzamiento de kernels repetidos.

No se documentan datos de entrenamiento, tokens, dataset ni etapas de RLHF/DPO, porque no hay entrenamiento propio. Las mediciones se realizan con SD-Turbo, decodificador TAESD, 512x512, FP16 TensorRT, un solo paso (t=359), seed 2, sin CFG y sin filtro de imagenes similares.

## Capacidades
- Generacion image-to-image por difusion en tiempo real con SD-Turbo y un unico paso de inferencia.
- Aceleracion adaptativa basada en movimiento: calculo completo o parcial del U-Net segun la diferencia entre fotogramas.
- Procesamiento de todos los fotogramas de entrada sin decimacion ni interpolacion de la salida.
- Ejecucion en GPUs de gama media (medido en RTX 3060 de escritorio).
- Soporte de prompts en ingles (el video comparativo usa "anime illustration, cel shading, clean lines, vivid colors").
- Integracion con TensorRT, CUDA Graphs y un buffer FIFO para solapar transferencia y computo.
- No se documentan capacidades de texto, razonamiento, codigo, tool calling, agentes, vision por comprension ni audio.

## Casos de uso
- Filtros de camara en tiempo real: el pipeline transforma cada fotograma capturado a 512x512 con SD-Turbo y devuelve una imagen estilizada, manteniendo todos los fotogramas y usando el calculo parcial cuando el movimiento es bajo.
- Estilizado de video en local: con 33,88 FPS medidos en 326 fotogramas en una RTX 3060, permite procesar clips cortos mas rapido que el StreamDiffusion original en el mismo hardware.
- Prototipado de investigacion en difusion en tiempo real: el repositorio publica codigo, logs de medicion (benchmark-rtx3060.json) y hashes de entrada (inputs.sha256) para reproducir la comparativa.
- Evaluacion de tecnicas de reutilizacion de caracteristicas: util para estudiar el compromiso entre velocidad y error de pixel al variar el umbral de movimiento (S20 y otros criterios en motion_conv5.py).
- Demostraciones comparativas: el video sincronizado a 16 FPS permite inspeccionar diferencias visuales entre calculo completo y parcial en escenas de boxeo, aves, video general y tren.
- Investigacion local con control de privacidad: al ejecutarse en local con TensorRT, el procesamiento no requiere enviar imagenes a servicios externos, aunque no hay filtro de seguridad activo.

## Benchmarks y rendimiento
Mediciones del autor en Windows, RTX 3060 de escritorio, SD-Turbo, TAESD, 512x512, FP16 TensorRT, 1 paso (t=359), seed 2, sin CFG:

| Video | Fotogramas | FPS original | FPS S20 | Factor | Fotogramas con calculo parcial | Error medio de pixel | Peor error medio de un fotograma |
|---|---:|---:|---:|---:|---:|---:|---:|
| boxing | 90 | 21,39 | 26,91 | 1,26x | 1 | 0,2143 | 4,4663 |
| bird | 90 | 21,61 | 49,04 | 2,27x | 67 | 3,3831 | 7,1606 |
| original | 81 | 21,48 | 39,91 | 1,86x | 44 | 2,7241 | 8,1330 |
| train | 65 | 21,72 | 26,93 | 1,24x | 0 | 0,2787 | 0,3930 |
| Total | 326 | 21,54 | 33,88 | 1,57x | 112 | 1,7256 | 8,1330 |

El error medio de pixel es la diferencia absoluta RGB media (0-255) frente al mismo fotograma del StreamDiffusion original. Cada metodo se midio 3 veces por video y se sumo la mediana de tiempos. La comparacion es local frente a StreamDiffusion con motor TensorRT local, no frente a valores publicados en el paper. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval u otros benchmarks estandar, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware
- GPU medida: RTX 3060 de escritorio (Windows), con 33,88 FPS en 326 fotogramas a 512x512, FP16 TensorRT, 1 paso.
- VRAM estimada: no disponible; el autor no publica consumo de memoria. Al usar SD-Turbo con decodificador TAESD en FP16 a 512x512, cabe en GPUs consumer de gama media como la RTX 3060 segun las mediciones.
- GPUs recomendadas: no disponible en la informacion proporcionada; las mediciones solo cubren RTX 3060.
- Despliegue: TensorRT con motores construidos localmente, CUDA Graphs y buffer FIFO; en Windows el lanzador es Start-GlideDiffusion.cmd. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,88 FPS de media (21,54 FPS en el original) en el conjunto de 326 fotogramas; el rango por video va de 26,91 a 49,04 FPS en S20.
- Exclusiones de la medicion: no incluye captura de pantalla, visualizacion, E/S de ficheros, inicializacion ni calentamiento.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GlideDiffusion S20 | Pipeline image-to-image sobre SD-Turbo | No disponible | No aplica (512x512) | 33,88 FPS en RTX 3060 (326 fotogramas) | No disponible | Codigo en Hugging Face; pesos no incluidos |
| StreamDiffusion original | Pipeline image-to-image sobre SD-Turbo | No disponible | No aplica (512x512) | 21,54 FPS en RTX 3060 (326 fotogramas) | Segun el repositorio upstream | Codigo abierto en GitHub |
| SD-Turbo | Modelo de difusion | No disponible en la informacion proporcionada | No aplica | No medido de forma aislada en esta ficha | Segun su distribuidor | Pesos en Hugging Face |
| StreamDiffusionV2 | Pipeline de difusion en tiempo real | No disponible | No aplica | No disponible | Segun el repositorio upstream | Ejemplos publicados en GitHub |

## Limitaciones y advertencias
- La licencia no esta disponible; antes de cualquier uso comercial hay que confirmar los terminos del repositorio y de SD-Turbo.
- No se distribuyen pesos, videos de entrada, repositorios upstream ni motores TensorRT; el usuario debe obtenerlos y construir los motores por su cuenta.
- Las mediciones son solo en RTX 3060 de escritorio con Windows; no hay datos para otras GPUs ni para Linux.
- El error de pixel aumenta cuando hay mas calculo parcial: el peor fotograma llega a 8,1330 de error medio RGB en el video "original" y a 7,1606 en "bird".
- No se evalua la calidad subjetiva ni la coherencia temporal; el autor indica que no se valora la preferencia de imagen ni la naturalidad temporal.
- La aceleracion depende del movimiento: en "train" no se activo ningun calculo parcial (0 de 65 fotogramas) y el factor fue de 1,24x; en "boxing" solo 1 de 90.
- El filtro de seguridad de generacion esta desactivado en el modo local de investigacion; hay que vigilar el area de captura y el contenido mostrado.
- La ficha se publica el 26-12-2026, con 0 descargas y 0 likes; no hay validacion comunitaria independiente.
- Aunque las etiquetas incluyen japones e ingles, la entrada textual documentada son prompts en ingles.

## Enlaces
- Hugging Face: https://huggingface.co/Yakimask/GlideDiffusion
- Video comparativo: https://huggingface.co/Yakimask/GlideDiffusion/resolve/main/media/comparison.mp4
- Repositorio StreamDiffusion (commit referenciado): https://github.com/cumulo-autumn/StreamDiffusion/tree/b623251dc055e1fd858d53509aa43e09dfc5cdc0
- Ejemplos StreamDiffusionV2 (videos de entrada): https://github.com/chenfengxu714/StreamDiffusionV2/tree/6961a5cf2045d1dda05a04ef229698bdc04e873a/examples
- Ficheros referenciados en el repositorio: flow.py, s20.py, motion_conv5.py, delta4_plus.py, delta4_guard.py, glide_fifo.py, glide_graph_trial.py, model.py, benchmark.py, benchmark-rtx3060.json, inputs.sha256, SETUP.md, Start-GlideDiffusion.cmd
