# PowerBeef02/Upcello-Models

## Resumen

Upcello Models es un repositorio de contenedores de pesos preempaquetados (formato propietario `.upcello`) para Upcello, una aplicacion de superresolucion de imagen local-first desarrollada por PowerBeef02 y disenada especificamente para Apple Silicon (Metal 4.1, familias de GPU MTLGPUFamilyApple10+). No se trata de un modelo de lenguaje ni de un modelo entrenado desde cero: son empaquetados optimizados de dos modelos existentes, el transformer de superresolucion Kandinsky-ImageSR-2.0 (MIT) y el VAE de FLUX.1-schnell (Apache-2.0), con el objetivo de ejecutar inferencia image-to-image en dispositivos Apple sin dependencias de red.

El repositorio incluye dos variantes: Studio (cuantizacion SmoothQuant W8A8, 4,20 GB) y Reference (BF16 sin perdida, 8,13 GB). Ambas incorporan pre-horneado de sesgos AdaLN y cross-attention para 26 timesteps, poda de canales muertos del encoder VAE, pesos convolucionales pretranspuestos a formato HWIO y slabs alineados a paginas de 16 KiB para permitir mapeo zero-copy a buffers Metal. Es relevante ahora porque demuestra un flujo de despliegue de difusion de alta resolucion en hardware de consumo Apple (iPhone 17 Pro, M6), un nicho poco cubierto por las herramientas habituales de inferencia (vLLM, llama.cpp, TGI).

La propuesta de valor es la eficiencia: el tier Studio ocupa 4,20 GB con un heap de 512-768 MiB y procesa teselas de 1024x1024 en 4,71 s en un M6 y 11,52 s en un iPhone 17 Pro, con PSNR end-to-end de 43,90-43,98 dB y MS-SSIM de 0,9973. El tier Reference alcanza 48,15 dB de PSNR a costa de duplicar el tamano y el tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion image-to-image (transformer Kandinsky-ImageSR-2.0 + VAE de FLUX.1-schnell) empaquetada en contenedor `.upcello` |
| Parametros totales | no disponible (el repo pesa 15,4 GB; el tier Studio ocupa 4,20 GB y el Reference 8,13 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; teselas de 1024x1024) |
| Tipos de cuantizacion | Studio: SmoothQuant W8A8 (50 bloques); Reference: BF16 sin perdida |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | MIT y Apache-2.0 combinadas (transformer MIT, VAE Apache-2.0, runtime Apache-2.0) |
| Formato de pesos | `.upcello` (contenedor propietario para Metal 4.1; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es un pipeline de superresolucion por difusion: un transformer Kandinsky-ImageSR-2.0 que opera sobre representaciones latentes y un VAE de FLUX.1-schnell que codifica y decodifica entre espacio de pixeles y latente. No hay informacion sobre el entrenamiento original de Kandinsky-ImageSR-2.0 en la model card proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO); esos datos deberian consultarse en la model card del modelo base.

La innovacion tecnica de este repositorio no esta en el entrenamiento sino en el empaquetado para inferencia en Apple Silicon. Se pre-hornean los sesgos de AdaLN y cross-attention para los 26 timesteps de muestreo, lo que elimina calculos en tiempo de ejecucion y reduce el checkpoint en 2,29 GB respecto al original. Se podan los canales `logvar` muertos del encoder VAE (indices 16 a 31) y se pretransponen los pesos convolucionales a HWIO. Los tensores se organizan en slabs alineados a paginas de 16 KiB para permitir `mmap` zero-copy hacia `MTLDevice.newBufferWithBytesNoCopy`, y se incluye una tabla de verificacion SHA-256 por chunks de 16 MiB. En el tier Studio se aplica SmoothQuant W8A8 sobre 50 bloques; en dispositivos de 12 GB (A19 Pro / M5) se usa un heap de colocacion por franjas de 512 MiB que, segun el autor, es bit-exacto respecto al heap completo de 768 MiB (diferencia float de 0.0).

## Capacidades

- Superresolucion de imagen con factores de escala x1, x2 y x4 sobre teselas de 1024x1024.
- Pipeline image-to-image: acepta una imagen de entrada y produce una version de mayor resolucion o calidad.
- Ejecucion completamente local y offline, sin llamadas de red.
- Inferencia nativa en Apple Silicon mediante Metal 4.1 (MTLGPUFamilyApple10+, macOS 27 / iOS 27 / iPadOS 27).
- Dos perfiles de calidad: Studio (W8A8, rapido, 43,90-43,98 dB PSNR) y Reference (BF16, 48,15 dB PSNR).
- Verificacion de integridad de pesos mediante tabla SHA-256 embebida por chunks.
- No soporta tool calling, function calling, agentes, texto, vision general, audio ni razonamiento multi-step: es exclusivamente un modelo de imagen.

## Casos de uso

- Restauracion de fotografia antigua o de baja resolucion en dispositivos Apple: el modelo reescala x2 o x4 teselas de 1024x1024 con PSNR superior a 43 dB, adecuado para digitalizar archivos familiares sin subir imagenes a la nube.
- Edicion fotografica profesional en Mac: integrado en un flujo de trabajo local con el tier Reference (BF16, 48,15 dB) para ampliaciones donde la fidelidad de color importa (Delta E00 medio de 0,42).
- Previsualizacion rapida en iPhone o iPad: el tier Studio procesa una tesela en 11,52 s en un iPhone 17 Pro con un footprint de 613,7 MiB, lo que permite iterar sobre recortes y ampliaciones en movilidad.
- Aumento de resolucion de assets para impresion o diseno grafico: la escala x4 sobre teselas de 1024x1024 permite generar salidas de 4096x4096 por tesela, util para carteleria o texturas.
- Preparacion de datasets de vision por computador: ampliar imagenes de entrenamiento de baja resolucion antes de alimentar pipelines de deteccion o segmentacion, manteniendo coherencia perceptual (MS-SSIM de 0,9973).
- Restauracion de capturas de pantalla y documentos escaneados: el pipeline image-to-image con x2 mejora legibilidad de texto y bordes en escaneos, ejecutandose localmente para cumplir requisitos de privacidad.
- Prototipado de apps iOS/iPadOS con IA on-device: el contenedor `.upcello` y el runtime Apache-2.0 permiten embeber superresolucion en una app sin backend, con verificacion de integridad de pesos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en Apple M6 y iPhone 17 Pro fisico, con `MTL_DEBUG_LAYER=1` y 0 errores):

| Metrica | Studio (W8A8) | Reference (BF16) |
|---|---|---|
| Tamano del archivo | 4.204.118.016 B (4,20 GB) | 8.128.036.864 B (8,13 GB) |
| Heap | 512 MiB (iOS 12 GB) / 768 MiB (16 GB+) | 768 MiB |
| Tesela 1024² en M6 | 4,71 s | 7,20 s |
| Tesela 1024² en iPhone 17 Pro | 11,52 s | no disponible |
| PSNR end-to-end | 43,90-43,98 dB | 48,15 dB |
| MS-SSIM | 0,9973 | 0,9986 |
| Delta E00 medio | 0,57 | 0,42 |

En iPhone/iPad de 12 GB (A19 Pro / M5), el tier Studio usa un heap por franjas de 512 MiB con un pico de footprint sucio de 613,7 MiB y 5,40 GiB de margen libre; el autor afirma que es bit-exacto frente al heap completo de 768 MiB. No se han publicado resultados de benchmarks comparativos con otros modelos de superresolucion en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Apple Silicon con MTLGPUFamilyApple10+ y sistema operativo macOS 27, iOS 27 o iPadOS 27 (Metal 4.1). No hay soporte para GPU NVIDIA, AMD ni CPU x86.
- Memoria: tier Studio con heap de 512 MiB en dispositivos de 12 GB y 768 MiB en 16 GB+; tier Reference requiere 768 MiB de heap.
- Almacenamiento: 4,20 GB (Studio) o 8,13 GB (Reference); el repo completo ocupa 15,4 GB.
- Dispositivos verificados: Apple M6 y iPhone 17 Pro fisico; el autor menciona A19 Pro y M5 para el modo de 12 GB.
- Despliegue: exclusivamente mediante el runtime Upcello (repositorio PowerBeef/Upcello, Apache-2.0). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Diffusers directamente, ya que el formato `.upcello` es propietario.
- Latencia: 4,71 s por tesela 1024² en M6 (Studio) y 11,52 s en iPhone 17 Pro (Studio). No se publica throughput agregado ni latencia del tier Reference en movil.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Upcello Models (este repo) | Superresolucion empaquetada para Apple Silicon | no disponible | Teselas 1024x1024, escalas x1/x2/x4 | MIT + Apache-2.0 | Hugging Face, runtime propio |
| Kandinsky-ImageSR-2.0 | Superresolucion (modelo base) | no disponible | no disponible | MIT | Hugging Face |
| FLUX.1-schnell (VAE) | VAE de difusion (modelo base) | no disponible | no aplica | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento frente a otros modelos de superresolucion.

## Limitaciones y advertencias

- Formato propietario: los pesos `.upcello` solo se cargan con el runtime Upcello; no son interoperables con el ecosistema estandar (safetensors, GGUF, ONNX).
- Dependencia de plataforma: requiere Apple Silicon con Metal 4.1 y macOS/iOS/iPadOS 27; inutilizable en Linux, Windows o GPUs NVIDIA/AMD.
- Modelo de imagen, no de lenguaje: no soporta texto, codigo, razonamiento, tool calling ni agentes; cualquier caso de uso conversacional queda fuera de su alcance.
- Rendimiento medido por el autor: los benchmarks (PSNR, MS-SSIM, Delta E00, latencias) provienen de la model card y no han sido replicados de forma independiente.
- Riesgo de artefactos de difusion: como todo modelo generativo de superresolucion, puede introducir detalles plausibles pero inexistentes (alucinacion visual), especialmente en texturas finas o texto.
- Licencia combinada: el transformer es MIT pero el VAE es Apache-2.0; el uso comercial debe respetar ambas licencias y las atribuciones indicadas por el autor.
- Sin datos de sesgo: no hay informacion sobre sesgos demograficos o de contenido en la model card; conviene evaluar en el dominio concreto antes de produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-11-29) en los metadatos de Hugging Face, lo que sugiere que el repositorio podria ser reciente o tener metadatos inconsistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PowerBeef02/Upcello-Models
- Modelo base Kandinsky-ImageSR-2.0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Modelo base FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Runtime y packer Upcello: https://github.com/PowerBeef/Upcello
