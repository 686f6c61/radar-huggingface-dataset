# romainkh14/brimkern-video-BRIK

## Resumen

Brimkern video pipeline — BRIK (int8) es un pipeline de generacion de video texto-a-video empaquetado en el formato propio BRIK por el desarrollador romainkh14. Combina los modulos de movimiento de AnimateDiff-Lightning (ByteDance) sobre una base Stable Diffusion 1.5 afinada (epiCRealism), cuantizados a int8, junto con el codificador de texto CLIP-L y el interpolador de fotogramas RIFE 4.26. Su proposito es ejecutar inferencia de video completamente en el navegador mediante WebGPU, sin servidor de inferencia y sin subir el prompt ni los fotogramas a ninguna maquina externa.

El pipeline ocupa aproximadamente 1,54 GB en total y genera clips de 16 a 24 fotogramas que, tras la interpolacion x4 de RIFE, se convierten en clips de 4 a 6 segundos a 16 fps. La relevancia actual radica en que demuestra que un pipeline de difusion de video puede cargarse por rangos HTTP, cachearse y ejecutarse offline en una pestana de navegador sobre GPU de consumo, con tiempos medidos de unos 10 segundos por clip en un Mac M4.

No es un modelo unico sino un conjunto de ficheros interdependientes: UNet int8, modulos de movimiento de 1, 2 o 4 pasos, CLIP-L int8, RIFE en f16 y el decodificador TAESD (este ultimo descargado de su propio repositorio). No se dispone de informacion sobre parametros totales, arquitectura de red mas alla de la descripcion del pipeline, idiomas soportados ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion texto-a-video: UNet SD 1.5 (epiCRealism) + modulos de movimiento AnimateDiff-Lightning + CLIP-L + RIFE 4.26 + TAESD |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusion) |
| Tipos de cuantizacion | int8 (UNet, modulos de movimiento, CLIP-L); f16 (RIFE); contenedor propietario BRIK con niveles de cuantizacion embebidos |
| Idiomas soportados | no disponible |
| Licencia | creativeml-openrail-m (pesos derivados; RIFE y TAESD son MIT; motor Brimkern MIT) |
| Formato de pesos | .brik (contenedor propio autodescriptivo) y .safetensors (RIFE f16) |
| Tamano del repositorio | 2,5 GB |
| Tamano del pipeline cargado | 1,54 GB (UNet + un modulo de movimiento + CLIP + RIFE + TAESD de 4,7 MB) |
| Resolucion de generacion | 256 px (medido en benchmarks del autor) |
| Fotogramas generados | 16 a 24 (interpolados x4 -> 64 a 96 fotogramas, 4 a 6 s a 16 fps) |
| Libreria | brimkern |
| Pipeline (Hugging Face) | text-to-video |

## Arquitectura y entrenamiento

El pipeline sigue la arquitectura clasica de difusion latente para video: un UNet de Stable Diffusion 1.5 afinado (epiCRealism) que procesa los latentes, al que se le insertan modulos de movimiento temporales de AnimateDiff-Lightning entre los bloques del UNet. El texto se codifica con CLIP-L. AnimateDiff-Lightning fija el numero de pasos de muestreo en el propio checkpoint, de modo que existen tres variantes de modulos de movimiento (1, 2 y 4 pasos) que comparten el mismo UNet y el mismo CLIP; la aplicacion carga solo uno de ellos. Tras la generacion, RIFE 4.26 interpola tres fotogramas entre cada par (el ultimo par enlaza con el primero porque el clip es en bucle), pasando de 16 fotogramas unicos a 64 a 16 fps. El decodificador TAESD (4,7 MB) se descarga de su repositorio independiente.

Todos los componentes de difusion estan cuantizados a int8 dentro del contenedor BRIK, un formato autodescriptivo en el que la topologia y los niveles de cuantizacion viajan dentro del propio fichero y cada shard es un rango HTTP contiguo, lo que permite cargar el pipeline por streaming en una pestana. El motor Brimkern implementa las operaciones en kernels WGSL para WebGPU; segun el autor, el port de RIFE coincide con la referencia de PyTorch con un error absoluto maximo de 5·10⁻⁵ en un fotograma interpolado. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni si hubo RLHF o DPO en los modelos base; el autor indica que ByteDance describe el checkpoint de 1 paso como proporcionado "para fines de investigacion".

## Capacidades

- Generacion de video texto-a-video a partir de un prompt de texto, con clips de 16 a 24 fotogramas generados.
- Interpolacion de fotogramas x4 con RIFE 4.26: de 16 fotogramas unicos a 64 fotogramas (4 s a 16 fps), o hasta 96 fotogramas con 24 generados.
- Ejecucion on-device en navegador mediante WebGPU, sin servidor de inferencia y sin enviar el prompt ni los fotogramas fuera de la maquina.
- Carga por streaming HTTP Range con cacheo y reutilizacion offline de los ficheros.
- Seleccion de calidad/velocidad mediante la variante de modulo de movimiento (1, 2 o 4 pasos).
- Barra de progreso real y estimacion de tiempo restante basadas en bloques del UNet por paso y fotogramas decodificados.
- Clips en bucle (el ultimo par de fotogramas enlaza con el primero para la interpolacion).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo de difusion de video, no un modelo de lenguaje.

## Casos de uso

- Generacion de video creativo en el navegador: un usuario escribe un prompt y obtiene un clip de 4 a 6 segundos sin instalar nada ni enviar datos a un servidor, gracias a la carga por streaming de 1,54 GB y a la ejecucion WebGPU.
- Prototipado rapido de ideas visuales: la variante de 1 paso (10 s por clip en un Mac M4) permite iterar sobre prompts y semillas con tiempos de espera bajos antes de pasar a un pipeline de mayor calidad.
- Aplicaciones con requisitos de privacidad: al no salir el prompt ni los fotogramas de la maquina, es adecuado para entornos donde no se permite subir contenido a servicios en la nube.
- Demos y experiencias web interactivas: la integracion en una pestana con barra de progreso y estimacion de tiempo restante facilita incorporar generacion de video a productos web sin infraestructura de GPU en servidor.
- Generacion de clips cortos en bucle para fondos, banners o animaciones de interfaz: la interpolacion x4 con RIFE y el bucle del ultimo par producen clips suaves de 4 a 6 s a 16 fps.
- Evaluacion y benchmarking de motores WebGPU: los scripts de benchmark reutilizables del repositorio permiten medir el rendimiento de kernels WGSL (convolucion int8 3x3, GEMM implicito) en distintas GPU.
- Investigacion sobre cuantizacion int8 en difusion de video: el contenedor BRIK con niveles de cuantizacion embebidos y los pesos int8 permiten estudiar el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac M4 (24 GB), Chrome, build de produccion, GPU duty 1, semilla 42, mismo prompt, ajustes alternados, dos ejecuciones por serie, clip de 16 fotogramas a 256 px:

| Modulo de movimiento | Segundos por clip |
|---|---|
| 1 paso (por defecto) | 10,0 / 10,0 / 10,0 / 10,0 |
| 2 pasos | 16,0 / 16,5 |
| 4 pasos | 28,1 / 28,1 |

Interpolacion de fotogramas en la misma maquina y ajustes, alternados:

| Configuracion | Segundos por clip |
|---|---|
| 16 fotogramas sin RIFE | 8,5 / 8,5 |
| Con RIFE x4 (64 fotogramas, 4 s) | 10,5 / 10,0 |

Mejoras de motor medidas por el autor contra un interruptor que las desactiva: convoluciones como GEMM implicito (clip de 8 fotogramas de 28 a 23 s) y mostrar el clip en cuanto la GPU termina, sin codificar el WebM en tiempo real (de -9 a -10 s por clip). La convolucion int8 3x3 por tiles reporta x1,84 en ese kernel y x1,67 de extremo a extremo en una imagen de 256 px. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FVD, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pipeline completo pesa 1,54 GB en disco/descarga y se ejecuta en GPU con 24 GB en las mediciones del autor (Mac M4). No se indica el minimo de VRAM.
- GPU recomendadas: Apple M4 (medido, 24 GB). No se proporcionan datos de otras GPU.
- GPU de consumo: el autor indica que funciona en GPU del visitante via WebGPU y que otros GPU diferiran; no confirma modelos concretos de NVIDIA o AMD.
- Opciones de despliegue: motor Brimkern en navegador con WebGPU (libreria `brimkern`), carga por HTTP Range; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este pipeline).
- Latencia y throughput: 10,0 s por clip de 16 fotogramas con el modulo de 1 paso en Mac M4; 16,0-16,5 s con 2 pasos; 28,1 s con 4 pasos; 10,0-10,5 s con RIFE x4 (64 fotogramas). El autor advierte que en GPU mas pequenas los tiempos seran mayores.
- Almacenamiento: 2,5 GB de repositorio; 1,54 GB de pipeline cargado (mas 4,7 MB de TAESD desde su repositorio).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / fotogramas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brimkern video BRIK (este) | Pipeline texto-a-video on-device (WebGPU) | 1,54 GB cargado (int8) | 16-24 fotogramas generados, 64-96 interpolados | creativeml-openrail-m (pesos), MIT (motor y RIFE/TAESD) | Hugging Face + demo en brimkern.com/chat |
| ByteDance/AnimateDiff-Lightning | Modulos de movimiento para SD 1.5 | no disponible | 16 fotogramas (modulos) | creativeml-openrail-m | Hugging Face |
| emilianJR/epiCRealism | UNet SD 1.5 afinado (imagen) | no disponible | no aplica (imagen) | creativeml-openrail-m | Hugging Face |
| Stable Video Diffusion (referencia de categoria) | Modelo texto-a-video | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a los componentes base citados en la model card; no se dispone de datos de benchmarks ni de especificaciones de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo unico: es un pipeline de varios ficheros que deben cargarse juntos; el deeplink `?model=repo` no aplica.
- Coste anunciado: 1,54 GB de descarga y unos 10 s de trabajo de GPU por clip en un Mac M4, mas en GPU menores.
- Resolucion limitada a 256 px en las mediciones; no se documenta soporte de resoluciones mayores.
- Longitud de clip limitada: 16 a 24 fotogramas generados (4 a 6 s interpolados); se elimino la opcion de 8 fotogramas porque los modulos de movimiento estan entrenados con 16 y por debajo los fotogramas se degradan.
- El checkpoint de 1 paso de AnimateDiff-Lightning lo describe ByteDance como proporcionado "para fines de investigacion"; el autor lo usa como predeterminado por velocidad, con resultado ligeramente mas suave que el de 2 pasos.
- La interpolacion con RIFE suaviza y ralentiza el movimiento, pero no inventa movimiento nuevo.
- Licencia creativeml-openrail-m en los pesos derivados: conviene revisar sus restricciones antes de uso comercial; convertir pesos no cambia la licencia de origen.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual, idiomas soportados ni datos de entrenamiento de los modelos base.
- Dependencia de WebGPU y del motor Brimkern; el rendimiento varia segun GPU y navegador.
- El decodificador TAESD no esta replicado en el repositorio y se descarga de su propio origen.

## Enlaces

- Hugging Face: https://huggingface.co/romainkh14/brimkern-video-BRIK
- Demo: https://brimkern.com/chat
- Repositorio del motor: https://github.com/RomainKH/Brimkern
- Especificacion del formato BRIK: https://github.com/RomainKH/Brimkern/blob/main/BRIK_FORMAT.md
- Scripts de benchmark: https://github.com/RomainKH/Brimkern/tree/main/scripts/e2e
- AnimateDiff-Lightning: https://huggingface.co/ByteDance/AnimateDiff-Lightning
- epiCRealism: https://huggingface.co/emilianJR/epiCRealism
- RIFE (repositorio): https://github.com/hzwer/Practical-RIFE
- RIFE (pesos): https://huggingface.co/hzwer/RIFE
- TAESD: https://huggingface.co/madebyollin/taesd
