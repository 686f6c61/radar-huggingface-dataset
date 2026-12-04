# xuckless/pixl-demosaic-v1

## Resumen

pixl-demosaic-v1 es un modelo de visión por computador orientado al procesado de imágenes RAW que combina en un solo paso el demosaicing (reconstrucción de color a partir de un mosaico de fotositos) y la reducción de ruido. Lo desarrolla xuckless dentro del motor PIXL (PIXL engine), y se distribuye en formato ONNX con licencia Apache 2.0. El modelo resuelve un problema clásico de los pipelines fotográficos: los sensores solo capturan un canal de color por fotosito (patrón Bayer o X-Trans) y el ruido de la señal RAW degrada la reconstrucción; en lugar de encadenar un demosaicer y un denoiser independientes, este modelo realiza ambas tareas de forma conjunta.

Se publican dos variantes según el patrón del sensor: una para Bayer (12.438.684 parámetros, 50 MB) y otra para X-Trans (27.851.211 parámetros, 112 MB), esta última habitual en cámaras Fujifilm. La entrada es un tensor float32 de cuatro canales `[1, 4, height, width]` (tres canales de color del mosaico más un mapa de nivel de ruido) y la salida es RGB en el mismo espacio tonal. El modelo está pensado para integrarse en herramientas de revelado RAW, no para uso genérico de texto o multimodal.

La relevancia actual radica en que compite con pipelines clásicos (demosaicnet + SCUNet, PMRID, Markesteijn) y con modelos de denoising RAW como RawForge, obteniendo resultados de PSNR ligeramente superiores en las pruebas internas del autor. Al ser ONNX y de tamaño contenido, es desplegable en CPU o GPU de consumo dentro de un flujo de procesado por teselas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para image-to-image (detalles de capas no disponibles) |
| Parametros totales | 12.438.684 (Bayer) / 27.851.211 (X-Trans) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (float32) |
| Entrada | `input`, float32, `[1, 4, height, width]`; alto y ancho multiplos de 16 (Bayer) o 24 (X-Trans) |
| Salida | `output`, float32, `[1, 3, height, width]` (RGB) |
| Curva tonal | `y = sign(x) * ln(1 + 64 * min(|x|, 8)) / ln(513)` |
| Tamano del repo | 0,2 GB |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de describirla como un modelo image-to-image que transforma un mosaico RAW ruidoso en RGB limpio en un solo paso. La entrada consta de cuatro capas: las tres primeras contienen los fotositos rojo, verde y azul (cada uno aislado en su capa, con ceros en el resto), con valores restados de negro y balanceados de blancos, donde 1.0 corresponde al clip del sensor antes del balance de blancos. La cuarta capa contiene el nivel de ruido (desviación estándar) de cada fotosito tras el balance de blancos, multiplicado por la pendiente de la curva tonal. La salida es RGB en el mismo espacio de curva, de modo que el usuario debe deshacer la curva y aplicar la matriz de color de la cámara.

El entrenamiento se apoya en datos RAW de dominio público y con licencia abierta: raw.pixls.us (CC0 1.0), RawNIND (CC0 1.0, con escenas `LucieB_*` bajo CC BY-SA 4.0), el dataset HDR+ (CC BY-SA 4.0) y, solo para la variante Bayer, fotos propias del autor. No se especifica el número de tokens ni de iteraciones, ni si hubo etapas de RLHF o DPO (no aplica a un modelo de imagen). Para imágenes grandes se recomienda inferencia por teselas solapadas: PIXL usa teselas de 576 x 576 con solape de 32 píxeles (Bayer) o 48 píxeles (X-Trans).

## Capacidades

- Demosaicing conjunto de patrones Bayer y X-Trans en una sola pasada.
- Reducción de ruido simultánea al demosaicing, usando un mapa de ruido por fotosito como cuarta entrada.
- Procesado de imágenes RAW tras resta de negro y balance de blancos, con salida en espacio tonal definido por una curva logarítmica.
- Inferencia por teselas para fotografías de alta resolución.
- Ejecución en ONNX Runtime, con soporte de CPU y GPU según el proveedor disponible.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente image-to-image.

## Casos de uso

- Revelado RAW en aplicaciones de escritorio: el modelo se ejecuta como etapa única tras la lectura del archivo RAW, sustituyendo la cadena demosaicer + denoiser y reduciendo el número de pasos del pipeline.
- Procesado por lotes de archivos de cámaras Canon (Bayer) o Fujifilm (X-Trans): al disponer de variantes específicas por patrón, se puede enrutar cada archivo a la red correspondiente según el sensor.
- Integración en servidores de conversión de imágenes: al ser ONNX de 50-112 MB, se puede desplegar en contenedores sin GPU dedicada y procesar por teselas de 576 x 576.
- Herramientas de previsualización rápida en cámaras o software de tethering: el tamaño reducido y la inferencia en un solo paso permiten generar una vista previa limpia antes del revelado completo.
- Investigación en pipelines RAW: sirve como referencia reproducible para comparar demosaicing conjunto frente a enfoques secuenciales (demosaicnet + SCUNet, PMRID + demosaicnet).
- Procesado de imágenes astronómicas o de alta sensibilidad ISO donde el ruido es elevado, siempre que se disponga de una estimación fiable del nivel de ruido por fotosito.
- Restauración de archivos RAW de archivo con patrones Bayer o X-Trans, aplicando la matriz de color de la cámara a posteriori.

## Benchmarks y rendimiento

Datos medidos por el autor el 2026-10-13, con 12 recortes por fotograma. No constituyen un benchmark público.

**Bayer** (nueve fotogramas ruidosos de tres escenas RawNIND, cada una en una cámara Canon distinta):

| Metodo | PSNR (dB) | MS-SSIM |
|---|---|---|
| pixl-demosaic-v1-bayer | 39,94 | 0,9792 |
| RawForge TreeNetDenoiseHeavy | 39,33 | 0,9786 |
| demosaicnet + SCUNet | 39,26 | 0,9738 |
| demosaicnet + NAFNet (SIDD) | 39,19 | 0,9758 |
| RawNIND joint model | 38,84 | 0,9757 |
| PMRID + demosaicnet | 38,83 | 0,9739 |

**X-Trans** (nueve fotogramas ruidosos de una escena RawNIND en Fujifilm X-T1):

| Metodo | PSNR (dB) | MS-SSIM |
|---|---|---|
| pixl-demosaic-v1-xtrans | 40,15 | 0,9744 |
| RawForge RestormerXTrans | 39,88 | 0,9742 |
| RawForge TreeNetDenoiseXTrans | 39,34 | 0,9703 |
| demosaicnet-xtrans + denoise PIXL | 36,05 | 0,9374 |
| Markesteijn + denoise PIXL | 35,47 | 0,9285 |

En Bayer, SCUNet superó al modelo en 0,09 dB en un fotograma (Canon 500D a ISO 3200). En X-Trans, Restormer superó al modelo en 1,3 dB en un fotograma muy oscuro; el autor indica que la diferencia global es pequeña y no concluyente. En parches Bayer limpios y sin ruido, el modelo queda 0,73 dB por debajo de demosaicnet.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño (50 MB Bayer, 112 MB X-Trans) la inferencia cabe holgadamente en cualquier GPU de consumo con al menos 2 GB de VRAM, incluyendo las teselas de 576 x 576.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o DirectML); no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por el reducido tamaño de los pesos.
- Opciones de despliegue: ONNX Runtime (`pip install numpy onnxruntime`), con posibilidad de usar proveedores de ejecución CUDA, DirectML o CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR Bayer (dB) | Licencia | Formato |
|---|---|---|---|---|---|
| pixl-demosaic-v1 (Bayer) | 12,44 M | no aplica | 39,94 | Apache 2.0 | ONNX |
| pixl-demosaic-v1 (X-Trans) | 27,85 M | no aplica | 40,15 (X-Trans) | Apache 2.0 | ONNX |
| RawForge TreeNetDenoiseHeavy | no disponible | no aplica | 39,33 | no disponible | no disponible |
| demosaicnet + SCUNet | no disponible | no aplica | 39,26 | no disponible | no disponible |
| RawNIND joint model | no disponible | no aplica | 38,84 | CC0 / CC BY-SA (datos) | no disponible |

La comparación se limita a los datos de la model card; no se dispone de parámetros ni licencias de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Requiere una estimación fiable del nivel de ruido por fotosito; una estimación incorrecta deja ruido residual o elimina detalle.
- No repara píxeles muertos ni píxeles calientes.
- Las altas luces quemadas no formaron parte del entrenamiento.
- Puede inventar textura en fotografías muy subexpuestas.
- No se entrenó con banding, ruido de fila ni ruido de patrón fijo.
- En parches Bayer limpios y sin ruido queda 0,73 dB por debajo de demosaicnet.
- Los benchmarks son internos, con pocos recortes y no constituyen una evaluación pública; además, algunos modelos comparados pueden haber visto escenas de las mismas cámaras durante el entrenamiento.
- El resultado depende del pipeline del usuario: hay que deshacer la curva tonal y aplicar la matriz de color de la cámara.
- La licencia Apache 2.0 obliga a conservar el archivo NOTICE en las copias.
- No se especifican sesgos ni limitaciones idiomáticas porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xuckless/pixl-demosaic-v1
- Motor PIXL: https://engine.pixlfoundation.com
- RawForge: https://github.com/rymuelle/RawForge
- RawNIND: https://github.com/trougnouf/rawnind_jddc
- raw.pixls.us: https://raw.pixls.us
- HDR+: https://hdrplusdata.org
