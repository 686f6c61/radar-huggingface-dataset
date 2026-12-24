# wwangyyff/depth-anything-v2-small-lowbit

## Resumen

`wwangyyff/depth-anything-v2-small-lowbit` es una coleccion de cuantizaciones de terceros del modelo de estimacion de profundidad monocromatico Depth Anything V2 Small, publicada por el usuario wwangyyff en el marco del proyecto Extreme Quantize Anything. El modelo base, desarrollado por el equipo Depth Anything, resuelve el problema de estimar profundidad relativa a partir de una sola imagen; esta version comprime sus 48 matrices de atencion y MLP a 3, 2 y 1 bits (ternario) mediante cuantizacion post-entrenamiento.

La relevancia practica esta en la reduccion de tamano: el checkpoint original ocupa 99,2 MB en punto flotante y las variantes empaquetadas en formato NPZ ocupan entre 12,8 y 14,0 MB, es decir, aproximadamente una octava parte, manteniendo en el mejor caso (INT3 con grupos de 32) una precision del 94,29 % en DA-2K frente al 95,16 % del original. Esto permite desplegar estimacion de profundidad en dispositivos con memoria muy limitada, aunque con la contrapartida de requerir un cargador especifico y no ser compatible con `from_pretrained` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DPT (ViT-Small encoder + decoder DPT) con atencion y MLP cuantizados |
| Parametros totales | no disponible (el repo indica 48 matrices de atencion y MLP cuantizadas; el checkpoint original de referencia pesa 99,218 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no define ventana de contexto textual) |
| Tipos de cuantizacion | INT3 con grupos de 32 (G32), INT2 con G32, ternario con G32 y ternario GeoD con G32; empaquetado adicional en INT8 de tensores grandes y escalas de grupo comprimidas en la variante INT3 |
| Idiomas soportados | no disponibles (tarea de vision, sin idioma asociado) |
| Licencia | Apache-2.0 para los pesos modificados; el cargador tiene licencia MIT propia |
| Formato de pesos | NPZ personalizado (no compatible con safetensors ni con `from_pretrained` de Transformers) |

## Arquitectura y entrenamiento

El modelo base Depth Anything V2 Small es un encoder ViT-Small con cabecera decoder DPT que produce mapas de profundidad relativa inversa (valores mayores indican puntos mas cercanos). Sobre esa arquitectura, esta publicacion aplica cuantizacion post-entrenamiento a 48 matrices de atencion y MLP, con grupos de 32 pesos de entrada por fila. La calibracion utilizo 256 imagenes sin etiquetas de COCO val2017 y correccion de residuos; ademas se reajustaron cuatro proyecciones de entrada del DPT usando caracteristicas del estudiante.

La variante INT3 empaqueta ademas ciertos tensores grandes en INT8 y usa escalas de grupo comprimidas, lo que explica que su archivo (12,837 MB) sea mas pequeno que el de INT2 (14,023 MB). Las dos variantes ternarias emplean, respectivamente, un objetivo cuadratico y GeoD, un optimizador ternario desarrollado por el autor. El cargador expande los pesos a FP32 en tiempo de inferencia, de modo que los tamanos reportados miden solo el almacenamiento, no la memoria de ejecucion. No se documenta entrenamiento adicional con RLHF, DPO ni datos etiquetados.

## Capacidades

- Estimacion de profundidad monocromatica relativa por imagen (pipeline `depth-estimation`).
- Salida de profundidad inversa relativa: valores altos indican mayor cercania; no proporciona distancia en metros.
- Ejecucion en CPU y GPU mediante el cargador incluido (`depth_load.py`).
- Compatible con la definicion de red upstream de Depth Anything V2 (encoder ViT-Small + decoder DPT).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No ofrece capacidades multilingues ni de texto: es un modelo puramente visual.
- Capacidades adicionales (vision de segmentacion, deteccion, etc.): no disponibles.

## Casos de uso

- Estimacion de profundidad en dispositivos embebidos: con archivos de 12,8 MB y carga en FP32 bajo demanda, es adecuado para Raspberry Pi, moviles o drones donde el checkpoint original de 99 MB no cabe comodamente.
- Prototipado rapido de percepcion 3D: permite generar mapas de profundidad relativa en local sin depender de un servidor GPU, usando la variante INT3 como punto de partida recomendado por el autor.
- Preprocesado para reconstruccion o robotica de bajo coste: la profundidad relativa sirve para ordenar obstaculos por proximidad en pipelines de navegacion sencillos.
- Aplicaciones de realidad aumentada con presupuesto de memoria estricto: el modelo cabe en memoria de aplicacion junto al resto del pipeline de camara.
- Evaluacion academica de tecnicas de cuantizacion extrema: las cuatro variantes permiten comparar INT3, INT2 y ternario en la misma tarea y con el mismo benchmark (DA-2K).
- Generacion de efectos de desenfoque o bokeh sintetico en postprocesado de imagen: la profundidad relativa es suficiente para separar primer plano y fondo sin necesitar metricas absolutas.
- Filtrado de imagenes en pipelines de datos: deteccion de imagenes con poca estructura de profundidad o planos vacios antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre DA-2K (1.033 imagenes y 2.068 comparaciones de puntos mas cercanos; los empates cuentan como errores). El autor advierte que el benchmark se consulto durante el desarrollo y que los resultados son exploratorios.

| Modelo | Tamano (MB) | Pares correctos / 2.068 | Precision DA-2K (%) |
|---|---:|---:|---:|
| Original (solo referencia) | 99,218 | 1968 | 95,16 |
| INT3 G32 | 12,837 | 1950 | 94,29 |
| INT2 G32 | 14,023 | 1831 | 88,54 |
| Ternario G32 | 12,780 | 1712 | 82,79 |
| Ternario GeoD G32 | 12,780 | 1675 | 81,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el cargador expande los pesos a FP32, por lo que el consumo en ejecucion se aproxima al del modelo original (checkpoint de referencia de 99,218 MB), no al tamano en disco del NPZ.
- GPU recomendadas: no se especifican; el ejemplo oficial usa `--device cpu`, lo que indica que el modelo cabe y funciona en CPU.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo base ViT-Small; no se publican cifras de memoria concretas por GPU.
- Opciones de despliegue: cargador propio `depth_load.py` junto con la arquitectura upstream de Depth Anything V2 (clonada desde GitHub). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con `from_pretrained` de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Precision DA-2K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V2 Small (original) | 99,218 MB en disco | no aplica (vision) | 95,16 % | Apache-2.0 | Hugging Face, `from_pretrained` |
| Este modelo, INT3 G32 | 12,837 MB en disco | no aplica | 94,29 % | Apache-2.0 (pesos) + MIT (cargador) | NPZ con cargador propio |
| Este modelo, INT2 G32 | 14,023 MB en disco | no aplica | 88,54 % | Apache-2.0 (pesos) + MIT (cargador) | NPZ con cargador propio |
| Este modelo, ternario G32 | 12,780 MB en disco | no aplica | 82,79 % | Apache-2.0 (pesos) + MIT (cargador) | NPZ con cargador propio |

## Limitaciones y advertencias

- La salida es profundidad relativa inversa; no mide distancias en metros y no debe usarse para metrologia.
- El formato NPZ es personalizado: `from_pretrained` de Transformers no puede cargarlo; es obligatorio usar `depth_load.py` y la definicion de red upstream.
- El cargador expande los pesos a FP32; los tamanos de 12-14 MB describen solo el almacenamiento, no la huella en memoria ni la latencia.
- Los resultados de DA-2K son exploratorios porque el benchmark se consulto durante el desarrollo; puede haber sobreajuste al conjunto de evaluacion.
- Las variantes ternarias degradan la precision en 12-14 puntos porcentuales respecto al original; no se recomiendan para aplicaciones sensibles a la precision.
- El modelo procede de un autor individual con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las variantes publicadas.
- No se informa de sesgos, datos de entrenamiento del modelo base ni evaluaciones fuera de DA-2K.
- La licencia Apache-2.0 se aplica a los pesos modificados; el cargador tiene su propia licencia MIT y hay terminos upstream adicionales que deben revisarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwangyyff/depth-anything-v2-small-lowbit
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- Repositorio Extreme Quantize Anything: https://github.com/WWangyyff/Extreme-Quantize-Anything
- Repositorio Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
- Paper Depth Anything V2 (arXiv:2406.09414): https://arxiv.org/abs/2406.09414
- Paper Qronos (arXiv:2505.11695): https://arxiv.org/abs/2505.11695
- Dataset DA-2K: https://huggingface.co/datasets/depth-anything/DA-2K
- Dataset COCO val2017: https://cocodataset.org/#download
