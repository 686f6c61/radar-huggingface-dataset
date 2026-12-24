# sunnymeadsound/stem-separation-models

## Resumen

`sunnymeadsound/stem-separation-models` es un repositorio comunitario que recopila conversiones a Core ML de modelos publicos de separacion de pistas (stem separation) musical. No es un modelo unico, sino un paquete de seis familias de modelos (BS-Roformer, DrumSep MDX23C, Karaoke BS-Roformer y MVSep Mega 53 Stems) empaquetadas como `.mlpackage` en precision fp16 para ejecucion nativa en Apple Silicon.

La propuesta resuelve un problema practico: llevar modelos de separacion de fuentes de audio a un formato ejecutable en macOS/iOS sin depender de Python, PyTorch ni CUDA, usando Core ML. El repositorio ocupa 1,8 GB e incluye `manifest.json` con tamanos, SHA-256 y version minima de macOS de cada fichero, ademas de un `LICENSES.md` con el estado legal de cada peso.

Su relevancia actual es acotada pero util: los pesos proceden de autores terceros (jarredou, aufr33, unwa, anvuew, frazer, becruily, ZFTurbo) y conservan sus licencias originales, algunas sin licencia publicada. Cada entrada cubre entre 1 y 53 pistas segun el modelo, con tamanos por fichero desde 60 MB hasta 708 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de separacion de fuentes basados en espectrogramas; BS-Roformer y MDX23C segun el modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de audio) |
| Tipos de cuantizacion | fp16 (mlprogram) |
| Idiomas soportados | No aplica (audio musical); no disponible |
| Licencia | Por modelo (ver LICENSES.md); incluye MIT, GPL-3.0, CC BY-NC-SA 4.0 y modelos sin licencia publicada |
| Formato de pesos | `.mlpackage` comprimido en zip (Core ML), fp16 mlprogram |

Desglose por modelo:

| Modelo | Autor original | Tamano de descarga | Licencia | macOS minimo |
|---|---|---|---|---|
| BS-Roformer SW (6 stems) | jarredou (checkpoint editado, no entrenado) | 328 MB | Sin licencia conocida | 14+ |
| DrumSep MDX23C (6 stems) | aufr33 y jarredou | 201 MB | CC BY-NC-SA 4.0 (no comercial) | 14+ |
| BS-Roformer Leap (vocals + instrumental) | unwa (pcunwa) | 111 MB + 111 MB | Sin licencia publicada | 14+ |
| Karaoke BS-Roformer (anvuew) | anvuew | 95 MB | GPL-3.0 | 14+ |
| Karaoke BS-Roformer (frazer & becruily) | frazer & becruily | 95 MB | Sin licencia publicada | 14+ |
| MVSep Mega 53 Stems v1 | ZFTurbo | 71 MB, 60 MB, 708 MB | MIT | 15+ |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de forma detallada ni aporta datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni mencion a RLHF, DPO o fine-tuning. Lo que se deduce de los nombres y del formato es que se trata de modelos de separacion de fuentes de audio operando sobre espectrogramas: BS-Roformer (arquitecturas basadas en Transformer con band-splitting) y MDX23C (redes convolucionales tipo TFC-TDF), convertidas a Core ML.

Una restriccion tecnica importante es que los `.mlpackage` trabajan con tensores de espectrograma. La STFT y la STFT inversa **no** estan incluidas en el paquete: el codigo del usuario debe realizar ambas transformaciones antes y despues de la inferencia. Las formas exactas de los tensores se documentan en la tarjeta de cada carpeta. Los modelos Leap y Mega 53 exigen macOS 15 o superior; el resto, macOS 14.

## Capacidades

- Separacion de audio en pistas (stems) musicales: hasta 6 stems en BS-Roformer SW y DrumSep MDX23C.
- Separacion en dos pistas voz/instrumental con BS-Roformer Leap (dos ficheros de 111 MB).
- Separacion de voz principal y coros para karaoke con los dos modelos Karaoke BS-Roformer (95 MB cada uno).
- Separacion granular hasta 53 stems con MVSep Mega 53 Stems v1 (tres ficheros: 71 MB, 60 MB y 708 MB).
- Inferencia nativa en Apple Silicon via Core ML, sin requerir PyTorch ni CUDA.
- Integracion en apps macOS/iOS mediante el framework Core ML y el `.mlpackage`.
- No incluye procesado de texto, razonamiento, codigo, tool calling, agentes, vision, audio generativo ni capacidades multilingues.

## Casos de uso

- Produccion musical en estaciones de trabajo para Apple: un DAW o app de mezcla en macOS puede cargar el `.mlpackage` con Core ML y separar una mezcla en 6 stems (328 MB, BS-Roformer SW) sin salir del entorno nativo.
- Editor de karaoke o aplicacion de practica vocal: los modelos Karaoke BS-Roformer (95 MB) separan voz principal y coros para generar pistas de acompanamiento en local.
- Pipeline offline para streaming o distribucion musical: procesar catalogo de promociones en un Mac con chip Apple Silicon y extraer stems para mastering o remezclas, con el coste de ejecucion controlado.
- Investigacion en MIR (music information retrieval): generar datasets etiquetados por stem con MVSep Mega 53 Stems (MIT, hasta 53 pistas) para entrenar o evaluar modelos descendentes.
- Apps de privacidad en audio: procesar grabaciones locales sin subir audio a la nube, usando Core ML en macOS 14/15.
- Prototipado rapido sin GPU dedicada: desarrolladores que ya tienen un Mac ejecutando Core ML para otras tareas pueden reutilizar el pipeline para separacion de stems.
- Tasacion creativa y remixes para atencion al cliente discografica: separar canciones en partes instrumentales para generar versiones acusticas o pistas de acompanamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye SDR, SIR, SAR ni otro tipo de metricas comparativas para los modelos.

## Requisitos de hardware

- **Apple Silicon obligatorio**: los `.mlpackage` de Core ML solo se ejecutan nativamente en ARM64 con macOS 14 (leap, karaoke, BS-Roformer SW, DrumSep MDX23C) o macOS 15 (Leap y Mega 53).
- **RAM**: no se proporciona una cifra oficial; los ficheros van de 60 MB a 708 MB en fp16, por lo que la inferencia es viable en Macs con 16 GB o mas. Los tres ficheros de Mega 53 Stems suman ~839 MB.
- **VRAM unificada**: no se indica cifra exacta. En Macs con memoria unificada de 16 GB en adelante se puede cargar uno o varios modelos sin problema; para cargas concurrentes en modelos grandes se recomienda 32 GB o mas.
- **GPU recomendadas**: chips Apple M1/M2/M3/M4 (incluidos Pro, Max y Ultra). No hay soporte para GPU NVIDIA ni AMD en este formato.
- **No cabe en consumer GPU convencionales** en el sentido habitual de CUDA: no hay versiones GGUF, ONNX ni safetensors en este repo; solo `.mlpackage`.
- **Opciones de despliegue**: Core ML (framework de Apple), Core ML Tools para inspeccion del `.mlpackage`, integracion en Swift o en Python con `coremltools` en macOS Apple Silicon. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no son modelos de texto).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. Los modelos de origen (BS-Roformer, DrumSep MDX23C, Leap, Karaoke, Mega 53 Stems) son, en si mismos, la referencia; sus repositorios de origen (jarredou, ZFTurbo, aufr33, unwa, anvuew, frazer/becruily) pueden consultarse para comparar con variantes en PyTorch.

| Modelo | Formato | Plataforma | Licencia | Tamano |
|---|---|---|---|---|
| BS-Roformer SW (6 stems) | `.mlpackage` fp16 | Core ML / Apple Silicon | Sin licencia conocida | 328 MB |
| DrumSep MDX23C (6 stems) | `.mlpackage` fp16 | Core ML / Apple Silicon | CC BY-NC-SA 4.0 | 201 MB |
| BS-Roformer Leap | `.mlpackage` fp16 | Core ML / Apple Silicon | Sin licencia publicada | 111 MB x 2 |
| Karaoke BS-Roformer (anvuew) | `.mlpackage` fp16 | Core ML / Apple Silicon | GPL-3.0 | 95 MB |
| Karaoke BS-Roformer (frazer & becruily) | `.mlpackage` fp16 | Core ML / Apple Silicon | Sin licencia publicada | 95 MB |
| MVSep Mega 53 Stems v1 | `.mlpackage` fp16 | Core ML / Apple Silicon | MIT | 71 + 60 + 708 MB |

## Limitaciones y advertencias

- **Licencias muy heterogeneas**: algunos pesos no tienen licencia publicada ("No license known" en BS-Roformer SW y "No license published" en Leap y Karaoke frazer/becruily). El autor del repo indica expresamente que no concede permisos sobre esos pesos; el uso comercial queda bajo responsabilidad del usuario.
- **DrumSep MDX23C es CC BY-NC-SA 4.0** (no comercial) y obliga a mantener la misma licencia en obras derivadas.
- **GPL-3.0 en Karaoke BS-Roformer (anvuew)**: si se integra en un producto, la GPL puede contaminar el codigo propietario; valorar implicaciones legales.
- **Restriccion de plataforma**: solo Apple Silicon y macOS reciente (14+/15+). No es ejecutable en Linux ni en GPUs NVIDIA.
- **STFT/ISTFT no incluidas**: el implementador debe encadenar la transformada antes y despues de la inferencia; un error en la ventana o el salto produce artefactos.
- **Calidad no documentada**: no hay benchmarks (SDR, SIR) en la model card; el rendimiento percibido depende del model original y de la mezcla.
- **No es un modelo linguistico**: no genera texto, no tiene contexto, ni soporte de tool calling; no aplicar patrones de ficha de LLM.
- **Mantenimiento comunitario**: el repo tiene 0 descargas y 1 like en el momento de la ficha; su continuidad no esta garantizada.
- **Ultima verificacion de licencias**: `LICENSES.md` fechado a 22 de diciembre de 2026; las condiciones pueden cambiar en los repositorios originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sunnymeadsound/stem-separation-models
- Fichero de licencias: https://huggingface.co/sunnymeadsound/stem-separation-models/blob/main/LICENSES.md
- Manifest: https://huggingface.co/sunnymeadsound/stem-separation-models/blob/main/manifest.json
- Repositorios de origen (no enlazados desde la model card pero citados): jarredou, aufr33, unwa (pcunwa), anvuew, frazer y becruily, ZFTurbo / MVSep Mega 53 Stems v1, MVSep.
