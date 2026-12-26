# Yakimask/GlidDiffusion

## Resumen

GlideDiffusion es una implementacion optimizada de inferencia image-to-image basada en StreamDiffusion y SD-Turbo, desarrollada por el usuario Yakimask. Su objetivo es acelerar la conversion de video a estilizacion anime en tiempo real sobre hardware consumer, concretamente una RTX 3060 de escritorio. El metodo reutiliza caracteristicas del U-Net alineadas por movimiento: cuando la diferencia entre frames es pequena, ejecuta solo una parte del U-Net en lugar de la red completa, manteniendo una salida por cada frame de entrada sin interpolacion.

En la medicion publicada por el autor sobre 326 frames de cuatro videos, el sistema pasa de 21,54 FPS (StreamDiffusion original) a 33,88 FPS, una mejora de 1,57x. La arquitectura subyacente es la del modelo SD-Turbo (difusion de un solo paso, 512x512, FP16 con TensorRT), con TAESD como decodificador. El repositorio no distribuye pesos ni motores TensorRT: contiene codigo, mediciones y un video comparativo.

El interes practico esta en que demuestra una tecnica de aceleracion por reutilizacion de features que reduce el coste de inferencia en GPUs de gama media sin sacrificar el numero de frames procesados, algo relevante para pipelines de video en tiempo real con presupuesto de computo limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (U-Net) sobre SD-Turbo con reutilizacion parcial de caracteristicas alineadas por movimiento |
| Parametros totales | No disponible (depende del modelo base SD-Turbo, no se indica en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen/video, no de texto) |
| Tipos de cuantizacion | FP16 en TensorRT (unico modo medido) |
| Idiomas soportados | Japones, ingles (prompts) |
| Licencia | No disponible |
| Formato de pesos | No incluido en el repositorio; motores TensorRT generados localmente |

## Arquitectura y entrenamiento

GlideDiffusion no es un modelo entrenado desde cero, sino un sistema de inferencia que envuelve a SD-Turbo y StreamDiffusion. La idea central es clasificar cada frame entrante frente al ultimo frame procesado con calculo completo: si la diferencia de imagen mas 0,3 veces el desplazamiento estimado supera el umbral 20, se ejecuta el U-Net completo; en caso contrario se entra en un modo de calculo parcial donde se reutilizan caracteristicas de las capas profundas y cinco puntos superficiales, reubicandolas segun el flujo y corrigiendolas frente a la salida actual del encoder. Una etapa de guarda (`delta4_guard.py`) debilita la correccion en zonas donde la alineacion es incierta.

El pipeline incluye gestion asincrona con una cola FIFO para solapar transferencia y computo, y CUDA Graph para reducir la sobrecarga de lanzamiento de kernels repetidos. La medicion se realizo en un entorno concreto: Windows, RTX 3060, SD-Turbo, TAESD, 512x512, FP16 TensorRT, un paso de difusion (t=359), seed 2 y sin CFG. No se mencionan datos de entrenamiento propios ni procesos de RLHF/DPO, ya que el sistema reutiliza los pesos del modelo base.

## Capacidades

- Generacion image-to-image de un solo paso de difusion sobre frames de video a 512x512.
- Conversión estilizada en tiempo real, con salida por cada frame de entrada (sin interpolacion ni descarte de frames).
- Seleccion adaptativa entre U-Net completo y U-Net parcial segun el movimiento detectado.
- Inferencia acelerada con TensorRT en FP16.
- Prompts en japones e ingles.
- Ejecucion en tiempo real mediante un script de captura de pantalla en Windows (`Start-GlideDiffusion.cmd`).
- Sin filtros de seguridad en la generacion (el autor lo advierte explicitamente).

## Casos de uso

- Estilizacion de video en vivo: capturar la pantalla o una camara y aplicar un estilo anime fijo a 512x512 en tiempo real, usando el modo parcial en segmentos con poco movimiento para ganar FPS.
- Prototipado de pipelines de difusion acelerada: servir de referencia para implementar reutilizacion de features con TensorRT y CUDA Graphs sobre un modelo de difusion de un paso.
- Investigacion sobre ahorro de computo adaptativo: comparar modos de calculo parcial frente a U-Net completo con el benchmark publico incluido y los videos de muestra.
- Evaluacion de latencia en GPUs de gama media: reproducir la medicion de 326 frames de la RVX 3060 y contrastar el throughput con la implementacion original de StreamDiffusion.
- Aplicaciones de streaming con presupuesto de GPU ajustado: desplegar sobre una sola tarjeta consumer cuando la alternativa requeriria hardware de gama superior.
- Demos artisticas y filtros interactivos: la salida por frame y el modo de captura de pantalla hacen viable una demo de escritorio sobre cualquier aplicacion.
- Benchmark de comparacion entre implementations: usar los JSON de medicion y el video comparativo como base para estudios de trade-off velocidad/calidad.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una RTX 3060 de escritorio, Windows, SD-Turbo, TAESD, 512x512, FP16 TensorRT, 1 paso:

| Video | Frames | FPS original | FPS S20 | Factor | Frames en calculo parcial | Error medio de pixel | Peor error medio de frame |
|---|---:|---:|---:|---:|---:|---:|---:|
| boxing | 90 | 21,39 | 26,91 | 1,26x | 1 | 0,2143 | 4,4663 |
| bird | 90 | 21,61 | 49,04 | 2,27x | 67 | 3,3831 | 7,1606 |
| original | 81 | 21,48 | 39,91 | 1,86x | 44 | 2,7241 | 8,1330 |
| train | 65 | 21,72 | 26,93 | 1,24x | 0 | 0,2787 | 0,3930 |
| Total | 326 | 21,54 | 33,88 | 1,57x | 112 | 1,7256 | 8,1330 |

El error se define como la diferencia absoluta media en escala RGB 0-255 frente al mismo frame de StreamDiffusion original. El autor aclara que no se evalua la preferencia subjetiva de calidad ni la naturalidad temporal. En el video de aves, con 67 frames en calculo parcial, la mejora de FPS es la mayor (2,27x) pero tambien el error de imagen es el mas alto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base usa SD-Turbo a 512x512 en FP16, lo que situa el requisito tipico en torno a 4-6 GB con TensorRT.
- GPU de referencia: RTX 3060 de escritorio, donde se obtienen los 33,88 FPS medios.
- GPU рекомендadas: no se especifican之外的 pruebas; por la naturaleza del sistema, GPUs con soporte TensorRT y al menos 6 GB de VRAM.
- Cabe en GPU consumer: si, demostrado en RTX 3060.
- Opciones de despliegue: TensorRT con motores generados localmente; CUDA Graph; cola FIFO interna. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput: 33,88 FPS medios sobre 326 frames; rango por video de 26,91 a 49,04 FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Aceleracion | Hardware medido | Contexto/Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GlideDiffusion S20 | Inferencia acelerada sobre SD-Turbo | 1,57x medio | RTX 3060 | 512x512 | No disponible | Repositorio HF con codigo |
| StreamDiffusion original | Inferencia image-to-image | Referencia (1x) | RTX 3060 | 512x512 | No disponible en la informacion | GitHub cumulo-autumn |
| StreamDiffusionV2 | Framework de difusion en streaming | No disponible | No disponible | No disponible | No disponible en la informacion | GitHub chenfengxu714 |

La comparativa directa disponible es solo con StreamDiffusion original, que sirve de referencia dentro del propio benchmark. No se dispone de datos comparativos con otras soluciones de aceleracion en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos ni motores TensorRT; es necesario descargarlos y compilarlos localmente siguiendo `SETUP.md`.
- La licencia no esta declarada; se recomienda revisar las condiciones de SD-Turbo, StreamDiffusion y los repositorios upstream antes de usarlo en produccion o con fines comerciales.
- El filtro de seguridad de generacion esta desactivado: el autor advierte que es una herramienta de investigacion local y que la salida puede contener contenido no filtrado.
- La calidad de la salida degrada de forma medible frente al original en segmentos con movimiento: hasta 8,1330 de error medio de frame en el peor caso del video "original".
- No se ha evaluado la naturalidad temporal ni la preferencia humana de calidad; solo metricas de diferencia de pixel.
- La medicion excluye captura de pantalla, visualizacion, entrada/salida de archivos e inicializacion, por lo que el FPS real en una aplicacion de escritorio sera inferior.
- No es un modelo de texto ni multimodal con razonamiento; su utilidad se limita a image-to-image de un paso sobre SD-Turbo.
- Compatibilidad de prompts limitada a japones e ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Yakimask/GlideDiffusion
- Video comparativo: https://huggingface.co/Yakimask/GlideDiffusion/resolve/main/media/comparison.mp4
- StreamDiffusion (upstream): https://github.com/cumulo-autumn/StreamDiffusion/tree/b623251dc055e1fd858d53509aa43e09dfc5cdc0
- StreamDiffusionV2 (videos de muestra): https://github.com/chenfengxu714/StreamDiffusionV2/tree/6961a5cf2045d1dda05a04ef229698bdc04e873a/examples
