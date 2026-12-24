# Siro0202/fast-sam-3d-body-p150a

## Resumen

Fast SAM 3D Body on one Tenstorrent p150a es un port a TTNN de Fast SAM 3D Body, un modelo de recuperacion de malla corporal 3D (reconstruccion de cuerpo humano en 3D a partir de una imagen RGB) que originalmente se ejecuta sobre GPUs NVIDIA. El modelo base es facebook/sam-3d-body-dinov3, un modelo de Meta que predice una malla completa de 18.439 vertices y parametros SMPL (orientacion, pose y forma) a partir de una unica imagen o de fotogramas de video.

El port, desarrollado por el usuario Siro0202, ejecuta todo el pipeline (detector, modelo de profundidad, codificador, ambos decodificadores y modelo corporal) en una sola tarjeta Tenstorrent Blackhole p150a, con los pesos originales en BF16. El resultado reportado es de 63,2 ms por fotograma en configuracion recomendada (u65-ht35-seq2-moge-compact), comparable a los ~65 ms reportados por los autores de Fast SAM 3D Body en una RTX 5090.

Es relevante porque demuestra la viabilidad de ejecutar modelos de vision 3D de gran tamano en aceleradores no-GPU (Tenstorrent), abriendo una alternativa de hardware para inferencia en tiempo real de reconstruccion corporal. El repositorio tiene 0 descargas y 0 likes, y el propio autor advierte que el bundle no ha sido aun ejecutado en una tarjeta real (los numeros provienen de su arbol de desarrollo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (DINOv3 como backbone), port a TTNN para Tenstorrent Blackhole p150a |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa imagenes RGB individuales y fotogramas de video; no es un modelo de texto con ventana de contexto) |
| Tipos de cuantizacion | BF16 (el port usa BF16 en lugar de BFP8); FP32 disponible para la ruta de referencia en CPU |
| Idiomas soportados | no disponibles (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | sam-license (otra, con enlace a https://github.com/facebookresearch/sam-3d-body/blob/main/LICENSE) |
| Formato de pesos | no disponible (bundle con scripts y pesos publicos descargados via setup_p150a.sh); pesos gated de facebook/sam-3d-body-dinov3 |

## Arquitectura y entrenamiento

El modelo es un port del modelo base facebook/sam-3d-body-dinov3, que emplea un backbone DINOv3 para extraccion de caracteristicas visuales y decodificadores que predicen parametros SMPL (76 valores: orientacion 3, pose 63, forma 10) y una malla de 18.439 vertices con 70 keypoints 3D. El pipeline completo incluye un detector de personas, un modelo de profundidad (MoGe-2), un codificador, dos decodificadores y el modelo corporal.

El port a TTNN introduce varias optimizaciones: comparticion de tiles entre matrices de articulaciones y skinning, movimiento de valores en menos paginas/tiles/llamadas, activaciones del codificador mantenidas en L1 entre operaciones, atencion sin mascara densa, productos matriciales que fusionan bias, residual y SwiGLU en una pasada, y operaciones C++ personalizadas que colapsan cadenas de ~370, ~830 y ~1.750 operaciones. Ademas aplica aproximaciones: las convoluciones de MoGe arrancan desde 6x6 en lugar de 35x35, desde el bloque 8 de 32 los crops de manos comparten secuencia y los parches en bordes se fusionan de cuatro en cuatro, y desde el bloque 12 los parches del crop corporal fuera del centro se fusionan de cuatro en cuatro. El decodificador de manos omite dos capas (texto truncado en la model card).

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO para el modelo base en la informacion proporcionada.

## Capacidades

- Reconstruccion de malla corporal 3D completa (18.439 vertices) a partir de una imagen RGB.
- Prediccion de parametros SMPL: orientacion (3), pose (63) y forma (10).
- Prediccion de 70 keypoints 3D.
- Estimacion de profundidad y longitud focal integrada en el pipeline.
- Procesamiento de imagenes individuales y de video (fotograma a fotograma, sin dependencia entre frames).
- Deteccion de personas (campo "people" en la salida; el autor recomienda confiar solo en filas con 1 persona).
- Ejecucion en tiempo real: 63,2 ms por fotograma en p150a (batch 1, una persona).
- Salida en metros con ejes de camara (x derecha, y abajo, z al frente).
- No soporta tool calling, agentes ni capacidades multilingues (es un modelo de vision puro).
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Captura de movimiento en tiempo real: el modelo reconstruye la malla corporal y los parametros SMPL a 63,2 ms por fotograma en una p150a, lo que permite animar avatares o personajes virtuales desde una camara RGB en directo, sin GPU NVIDIA.
- Analisis de video deportivo: procesando clips fotograma a fotograma (por ejemplo, 396 frames a 1280x720 con 60,3 ms de media), se obtienen poses 3D y keypoints para biomecanica o correccion tecnica.
- Realidad aumentada y filtros: la reconstruccion de malla completa con 18.439 vertices y orientacion SMPL permite superponer ropa, accesorios o efectos sobre el cuerpo en aplicaciones moviles o de escritorio.
- Telepresencia y avatares: los parametros SMPL (orientacion, pose, forma) son directamente compatibles con pipelines de animacion de avatares y sistemas de telepresencia.
- Evaluacion ergonomica y postural: los 70 keypoints 3D y la malla permiten medir angulos articulares y posturas en entornos industriales o medicos, con la ventaja de ejecutarse en hardware Tenstorrent de bajo consumo.
- Investigacion en vision 3D sin GPU: el port permite experimentar con reconstruccion corporal 3D en infraestructura basada en aceleradores Tenstorrent Blackhole, util para laboratorios con acceso a este hardware.
- Prototipado de pipelines de captura volumetrica: la salida en metros con ejes de camara y la estimacion de longitud focal integrada facilitan la integracion en sistemas de reconstruccion multi-vista.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no medidos en el bundle final, sino en su arbol de desarrollo):

| Configuracion | ms por fotograma | MPJPE | PVE | PVE en foto held-out |
|---|---:|---:|---:|---:|
| q-base (primer port TTNN) | 278,1 | 2,96 mm | 1,99 mm | 1,59 mm |
| u65-ht35-seq2 | 64,5 | 3,88 mm | 2,74 mm | 2,74 mm |
| u65-ht35-seq2-moge-compact (recomendada) | 63,2 | 4,32 mm | 3,14 mm | 2,53 mm |
| Fast SAM 3D Body en RTX 5090 (autores) | ~65 | no disponible | no disponible | no disponible |

En video (clip de 396 frames a 1280x720, comparado sobre 381 frames con una persona detectada):

| Configuracion | ms media / p95 | Error de longitud focal | Keypoints corporales | Todos los keypoints media / mediana |
|---|---:|---:|---:|---:|
| q-base | 262,3 / 273,6 | referencia | referencia | referencia |
| u65-ht35-seq2 | 61,7 / 62,0 | 17,5% | 7,4 mm | 11,7 / 7,4 mm |
| u65-ht35-seq2-moge-compact | 60,3 / 60,6 | 1,5% | 2,7 mm | 8,8 / 3,2 mm |

Notas: los errores MPJPE (70 keypoints) y PVE (18.439 vertices) miden la cercania del port al codigo original en FP32 sobre CPU, no la fidelidad a la realidad. El tiempo de 60,8 ms corresponde a una foto de 480x640 y 65,6 ms a una de 2250x1500; no incluye la decodificacion de la imagen. La cifra de RTX 5090 proviene del paper y no fue medida por el autor.

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent Blackhole p150a con driver y firmware compatibles con ttnn 0.82.0.
- Sistema: Linux y Python 3.12.
- Disco: aproximadamente 5 GB.
- VRAM: no aplica (no es GPU NVIDIA); el modelo se ejecuta en la memoria de la p150a. No se especifica el consumo de memoria de la tarjeta.
- GPU recomendadas: Tenstorrent Blackhole p150a (objetivo del port). La referencia original se ejecuta en RTX 5090 (~65 ms segun los autores).
- Cabe en GPU consumer: el port esta disenado para la p150a, no para GPUs consumer. La ruta FP32 en CPU existe solo para verificacion de referencia.
- Opciones de despliegue: script run_p150a.py del bundle (imagenes, video o carpeta de imagenes); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 63,2 ms por fotograma en configuracion recomendada (batch 1, una persona); 60,8 ms para 480x640 y 65,6 ms para 2250x1500.
- Throughput: no disponible.
- Tiempo de compilacion de kernels: aproximadamente medio minuto una vez compilados; los dos primeros fotogramas deben mostrar exactamente una persona para calentar el grafo antes del trazado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast SAM 3D Body (p150a, este port) | no disponible | imagen RGB / video | 63,2 ms/frame, PVE 3,14 mm | sam-license | gated, bundle publicado |
| Fast SAM 3D Body en RTX 5090 (original) | no disponible | imagen RGB / video | ~65 ms/frame (autores) | sam-license | paper y codigo de autores |
| SAM 3D Body (facebook/sam-3d-body-dinov3) | no disponible | imagen RGB | no disponible | sam-license | gated en Hugging Face |

No se dispone de datos de benchmarks ni parametros de las alternativas en la informacion proporcionada; las comparaciones de rendimiento se limitan a las cifras reportadas por el autor del port.

## Limitaciones y advertencias

- El bundle no ha sido ejecutado aun en una tarjeta real: todos los numeros provienen del arbol de desarrollo del autor a traves de un servidor que mantiene la tarjeta abierta entre trabajos. La parte de run_p150a.py que abre y cierra la tarjeta no esta probada.
- Los pesos de SAM 3D Body estan gated: es necesario solicitar acceso en facebook/sam-3d-body-dinov3 antes de usar el bundle.
- Las aproximaciones del port (convoluciones de MoGe desde 6x6, fusion de parches a partir del bloque 8 y 12, omision de dos capas en el decodificador de manos) degradan la precision respecto al original: PVE pasa de 1,99 mm (q-base) a 3,14 mm.
- El detector puede encontrar varias personas; el autor recomienda confiar solo en filas con 1 persona. Los dos primeros fotogramas deben mostrar exactamente una persona.
- El tiempo de inferencia no incluye la decodificacion de la imagen.
- En video, la configuracion anterior (u65-ht35-seq2) presenta un error de longitud focal del 17,5% que desplaza el cuerpo completo; la recomendada lo reduce al 1,5%, pero queda un artefacto de mano oculta que salta en fotogramas sueltos.
- Licencia sam-license: revisar restricciones de uso comercial en el enlace de licencia antes de desplegar en produccion.
- Modelo de vision puro: no procesa texto ni idiomas, no soporta tool calling ni agentes.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria del bundle.

## Enlaces

- Hugging Face: https://huggingface.co/Siro0202/fast-sam-3d-body-p150a
- Modelo base (gated): https://huggingface.co/facebook/sam-3d-body-dinov3
- Licencia: https://github.com/facebookresearch/sam-3d-body/blob/main/LICENSE
- Paper Fast SAM 3D Body: https://arxiv.org/abs/2603.15603
- Paper referenciado: https://arxiv.org/abs/2612.24195
- Paper referenciado: https://arxiv.org/abs/2602.15989
- Paper referenciado: https://arxiv.org/abs/2507.02546
- Paper referenciado: https://arxiv.org/abs/2508.10104
