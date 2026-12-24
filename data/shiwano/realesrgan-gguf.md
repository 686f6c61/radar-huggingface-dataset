# shiwano/realesrgan-gguf

## Resumen

shiwano/realesrgan-gguf es una coleccion de conversiones a GGUF de los modelos Real-ESRGAN para superresolucion de imagen, empaquetadas para su uso con imaging.cpp. Real-ESRGAN es un modelo de aumento de resolucion blind (sin conocer la degradacion) desarrollado por Xintao Wang y colaboradores, presentado en el paper "Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data" (ICCV Workshops 2021). El repositorio redistribuye los pesos oficiales convertidos a un formato unico con configuracion embebida, de modo que un unico fichero GGUF contiene tanto los pesos como la arquitectura necesaria para ejecutar la inferencia.

El paquete cubre siete ficheros correspondientes a cinco variantes: `realesrgan-x4plus` (4x, imagenes generales), `realesrgan-x2plus` (2x, imagenes generales), `realesrgan-x4plus-anime-6b` (4x, anime), `realesr-general-x4v3` (imagenes generales) y `realesr-animevideov3` (fotogramas de anime). Las dos primeras usan RRDBNet y las tres restantes SRVGGNetCompact, segun la model card. Su relevancia actual es practica: permiten ejecutar superresolucion clasica de alta calidad sin dependencias de PyTorch ni de Python, integrndola en pipelines nativos mediante la CLI de imaging.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (`realesrgan-x4plus`, `realesrgan-x2plus`, `realesrgan-x4plus-anime-6b`) y SRVGGNetCompact (`realesr-general-x4v3`, `realesr-animevideov3`) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | F32 y F16 (en los ficheros F16 las convoluciones se redondean a F16 y sesgos y PReLU se mantienen en F32) |
| Idiomas soportados | no disponible |
| Licencia | BSD 3-Clause |
| Formato de pesos | GGUF (familia `realesrgan` de imaging.cpp) |

Detalle de los ficheros incluidos:

| Fichero | Tamano | Arquitectura / proposito | Escala |
|---|---:|---|---|
| `realesrgan-x4plus-f16.gguf` | 31.9 MiB | `realesrgan-x4plus`, imagenes generales | 4x |
| `realesrgan-x2plus-f16.gguf` | 31.9 MiB | `realesrgan-x2plus`, imagenes generales | 2x |
| `realesrgan-x4plus-anime-6b-f16.gguf` | 8.5 MiB | `realesrgan-x4plus-anime-6b`, imagenes anime | 4x |
| `realesr-general-x4v3-f32.gguf` | 4.6 MiB | `realesr-general-x4v3`, imagenes generales | 4x (segun nombre upstream) |
| `realesr-general-x4v3-f16.gguf` | 2.3 MiB | `realesr-general-x4v3`, imagenes generales | 4x (segun nombre upstream) |
| `realesr-animevideov3-f32.gguf` | 2.4 MiB | `realesr-animevideov3`, fotogramas anime | no disponible |
| `realesr-animevideov3-f16.gguf` | 1.2 MiB | `realesr-animevideov3`, fotogramas anime | no disponible |

El tamano total del repositorio es de aproximadamente 0,1 GB.

## Arquitectura y entrenamiento

Real-ESRGAN es una red de superresolucion de imagen que sigue el esquema de un generador con entrenamiento adversario (GAN) y perdida perceptual. El generador de las variantes `x4plus` y `x2plus` es RRDBNet, una red residual en profundidad formada por bloques densos y conexiones de pixel-shuffle para el muestreo; la variante `x4plus-anime-6b` utiliza una configuracion reducida de RRDBNet. Las variantes `realesr-general-x4v3` y `realesr-animevideov3` emplean SRVGGNetCompact, un generador convolucional mucho mas ligero y rapido, adecuado para fotogramas de video y despliegue en tiempo casi real. El repo no detalla el numero de bloques ni de canales de cada variante, por lo que esos datos figuran como no disponibles.

El entrenamiento upstream del que proceden estos pesos se describe en el paper referenciado: Real-ESRGAN emplea un pipeline de entrenamiento con datos sinteticos puros, es decir, degradaciones realistas generadas mediante un modelo de degradacion de orden superior (desenfoque, ruido, compresion y remuestreo aplicado de forma repetida) en lugar de pares degradados obtenidos con kernels de degradacion sencillos. El modelo esta pensado para imagenes reales cuya degradacion se desconoce. Los ficheros GGUF no se reentrenan: son conversiones directas de los checkpoint originales, cuyas sumas SHA-256 se incluyen en la model card. Las conversiones F32 conservan todos los pesos en F32; las F16 redondean las convoluciones a F16 y dejan sesgos y pendientes PReLU en F32.

## Capacidades

- Superresolucion de imagenes estaticas con factor de escala 2x (`realesrgan-x2plus`) y 4x (`realesrgan-x4plus`, `realesrgan-x4plus-anime-6b`).
- Restauracion de imagenes reales con degradacion desconocida (blind super-resolution), combinando aumento de resolucion y reduccion de ruido, desenfoque y artefactos de compresion.
- Modelos especializados para contenido anime (`realesrgan-x4plus-anime-6b` y `realesr-animevideov3`), optimizados para lineas limpias y areas planas de color.
- Variantes ligeras basadas en SRVGGNetCompact (`realesr-general-x4v3`, `realesr-animevideov3`) con ficheros de 1,2 a 4,6 MiB, orientadas a video y a entornos con pocos recursos.
- Ejecucion de inferencia por linea de comandos con imaging.cpp, sin Python ni PyTorch en tiempo de ejecucion.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision (image-to-image), por lo que esas filas no aplican.

## Casos de uso

- Restauracion de archivo fotografico: se pasa cada imagen escaneada por `imaging-cli -m realesrgan-x4plus-f16.gguf -i entrada.png -o salida-4x` para obtener una version 4x con reduccion de ruido y artefactos de compresion. Al ser un fichero GGUF sin dependencias, el proceso se puede empaquetar en un contenedor minimo junto al binario.
- Reescalado de fotogramas de anime para produccion de video: con `realesr-animevideov3-f16.gguf` (1,2 MiB) o `realesrgan-x4plus-anime-6b-f16.gguf` (8,5 MiB) se puede procesar una secuencia de fotogramas de forma secuencial en una CPU o GPU modesta, evitando el coste de levantar un entorno de PyTorch por cada lote.
- Preprocesado para pipelines de vision por computador: antes de pasar imagenes a un modelo de deteccion o segmentacion se pueden subir de 2x con `realesrgan-x2plus-f16.gguf`, con el fin de aumentar la proporcion de objetos pequenos bien definidos.
- Integracion en herramientas de escritorio o aplicaciones nativas: al distribuirse como un unico fichero GGUF con configuracion embebida, el desarrollador puede incluir el modelo como asset y llamar a imaging.cpp por API C, sin descargar checkpoints `.pth` ni ejecutar scripts de conversion.
- Preparacion de material de impresion o edicion de imagen: el factor 4x de `x4plus` permite obtener versiones ampliadas de capturas de baja resolucion y posters pequenos antes de llevarlos a un lienzo mayor.
- Aplicaciones de bajo consumo en servidor o CI: los ficheros `realesr-general-x4v3-f16.gguf` (2,3 MiB) permiten un paso de mejora ligero dentro de un job de CI para generar thumbnails o miniaturas de mayor calidad sin anadir grandes dependencias.
- Verificacion de integridad en despliegue: las sumas SHA-256 publicadas de los siete ficheros permiten automatizar la comprobacion de descarga en scripts de aprovisionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas PSNR, SSIM, LPIPS ni comparativas numericas para estas conversiones; el paper upstream (arXiv:2107.10833) evalua Real-ESRGAN, pero no se han proporcionado sus cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Por el tamano de los pesos, las variantes F16 de SRVGGNetCompact ocupan 1,2 a 2,3 MiB; las F32 de las mismas, 2,4 a 4,6 MiB; las tres de RRDBNet F16 ocupan 8,5 o 31,9 MiB. El limitante real de memoria sera el tamano de la imagen de entrada y su tensor intermedio de salida a 2x o 4x, no los pesos.
- GPU recomendadas: no disponible en la documentacion. Cualquier GPU con soporte de coma flotante F16 o F32 es suficiente en terminos de pesos; la seleccion dependera del throughput necesario y del backend que utilice imaging.cpp.
- Uso en GPU de consumo: si, todas las variantes caben holgadamente en mercado de consumo (incluso en GPU integradas o en CPU), dado que ningun fichero supera 31,9 MiB.
- Opciones de despliegue: CLI (`imaging-cli -m <fichero.gguf> -i <entrada> -o <salida>`) y API nativa del proyecto imaging.cpp. No consta soporte en esta informacion para llama.cpp, Ollama, vLLM ni TGI, ya que es un modelo de vision y no de lenguaje.
- Latencia y throughput: no disponible. La model card no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escalas | Tamano de pesos | Licencia | Formato |
|---|---|---|---|---|---|
| Real-ESRGAN GGUF (este repo) | RRDBNet / SRVGGNetCompact | 2x y 4x | 1,2 a 31,9 MiB por fichero | BSD 3-Clause | GGUF para imaging.cpp |
| Real-ESRGAN upstream (Xintao Wang) | RRDBNet / SRVGGNetCompact | 2x y 4x | checkpoints `.pth` | BSD 3-Clause | PyTorch `.pth` |
| Otros modelos de superresolucion (por ejemplo, ESRGAN original) | Generador GAN basado en RRDB | 4x | no disponible | no disponible | no disponible |

La comparativa principal es con el propio Real-ESRGAN upstream: mismo modelo y licencia, pero diferentes en formato de despliegue. El repo GGUF reduce el peso del entorno en produccion (elimina la dependencia de PyTorch y de los scripts de conversion) a cambio de depender de imaging.cpp como runtime. No se dispone de cifras comparativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance de parametros sin verificar: el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de VRAM.
- Alucinacion en el sentido de detalle inventado: los modelos GAN de superresolucion generan textura plausible que no corresponde necesariamente a la escena original; no son adecuados para usos forenses, medicos o cientificos donde el detalle deba ser fiel.
- Diferencias entre variantes: `realesrgan-x4plus-anime-6b` y `realesr-animevideov3` estan especializados en anime; usarlos sobre fotografia general puede dar resultados pobres. Y al contrario, `x4plus`/`x2plus` no estan optimizados para lineas de anime.
- Escala fija: cada fichero aplica un factor concreto (2x o 4x); no hay superresolucion de escala arbitraria.
- Precision: los ficheros F16 redondean las convoluciones a F16 y mantienen sesgos y PReLU en F32, por lo que puede haber diferencias minimas frente a los F32. Para comparativa exacta con el original, usar los ficheros F32.
- Licencia: BSD 3-Clause permite uso comercial pero exige conservar el aviso de copyright y la clausula de atribucion; revisar la clausula sobre endoso del proyecto upstream.
- Idiomas: no aplica; el modelo no procesa texto.
- Dependencia de runtime: la model card exige usar la familia `realesrgan` de imaging.cpp en una build con soporte RRDBNet; otros runtimes GGUF no pueden cargar estos ficheros.
- Repositorio de terceros: la conversion y el runtime imaging.cpp estan mantenidos por el autor `shiwano`, no por el equipo original de Real-ESRGAN. Las sumas SHA-256 publicadas permiten verificar la integridad de los ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shiwano/realesrgan-gguf
- Repositorio upstream de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper (arXiv:2107.10833): https://arxiv.org/abs/2107.10833
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Checkpoint `RealESRGAN_x4plus.pth` (v0.1.0): https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth
- Checkpoint `RealESRGAN_x2plus.pth` (v0.2.1): https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth
- Checkpoint `RealESRGAN_x4plus_anime_6B.pth` (v0.2.2.4): https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth
- Release v0.2.5.0 (checkpoints `realesr-general-x4v3.pth` y `realesr-animevideov3.pth`): https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Licencia BSD 3-Clause: https://huggingface.co/shiwano/realesrgan-gguf/blob/main/LICENSE
