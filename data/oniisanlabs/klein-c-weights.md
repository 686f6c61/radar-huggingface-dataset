# oniisanlabs/klein.c-weights

## Resumen

`oniisanlabs/klein.c-weights` es un repositorio de pesos empaquetados para **klein.c**, un motor de inferencia escrito en C, Objective-C y Metal 4 para Apple Silicon, sin dependencias externas. El paquete contiene los pesos del modelo de generacion de imagenes **FLUX.3 Image Klein** (transformer destilado de 5,6B parametros) de Black Forest Labs, junto con un codificador de texto derivado de Qwen3-VL-4B y un VAE destilado (Student VAE v2.1). El modelo base es `black-forest-labs/flux-3-image-klein`, y este repositorio redistribuye una version comprimida y lista para ejecutar en macOS con GPU Metal.

El formato propietario `KPK1` reduce el tamano de los pesos de 20,07 GB en BF16 a un unico fichero de 8,51 GB (factor 2,36x) manteniendo, segun el autor, paridad bit-exacta mediante SHA-256 con los pesos originales. Ademas, incluye de forma opcional un modulo de superresolucion nativa **PixelSR v3 MoE** (47,34M parametros en BF16) capaz de escalar a 2K y 4K. Es relevante porque permite ejecutar generacion y edicion de imagenes de alta calidad en portatiles y equipos Apple Silicon sin depender de CUDA ni de frameworks Python pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion destilado (FLUX.3 Image Klein) + codificador de texto Qwen3-VL-4B + VAE destilado (Student VAE v2.1); superresolucion opcional PixelSR v3 MoE |
| Parametros totales | 5,6B (transformer FLUX.3 destilado); codificador de texto Qwen3-VL-4B; PixelSR v3 MoE: 47,34M |
| Parametros activos | No disponible (PixelSR v3 se describe como MoE, sin detalle de parametros activos) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | Pesos empaquetados con codec KPK1: DFloat11 sin perdida para tensores pequenos y QINT8_RANS (W8 por grupo) para matrices grandes del transformer y del codificador de texto |
| Idiomas soportados | No disponible (prompts de texto; el codificador Qwen3-VL es multilingue pero no se detalla) |
| Licencia | FLUX Kommunity License (uso no comercial; uso comercial de salidas permitido a usuarios con ingresos anuales inferiores a 5M USD). Componentes Qwen3-VL bajo Apache-2.0; PixelSR bajo terminos de investigacion/no comercial |
| Formato de pesos | KPK1 (bundle propietario de 8,51 GB), safetensors (PixelSR), CoreML `.mlmodelc` (decodificador PixelSR fp16) |

## Arquitectura y entrenamiento

El componente principal es un transformer de difusion destilado de 5,6B parametros derivado de FLUX.3 Image Klein, con soporte conjunto para resoluciones multiples (256x256, 512x512 y 1024x1024) tanto en generacion texto-a-imagen como en edicion de imagen. El codificador de texto es un Qwen3-VL-8B alineado y reducido a 4B, al que se le han eliminado la torre de vision y las capas finales (32 a 35) que no se ejecutan en tareas de texto-a-imagen o edicion; esta poda ahorra 1,64 GB. El VAE es un Student VAE v2.1 destilado con latencia de 62 ms.

El empaquetado KPK1 aplica dos estrategias de compresion: DFloat11 (codificacion rANS de exponentes BF16 con signo y mantisa en bruto) para tensores pequenos, modulaciones y el VAE; y QINT8_RANS (W8 por grupo) para las matrices grandes del transformer (4,96 GB, SNR de pesos de 39,7 dB) y del codificador Qwen3-VL-4B (3,48 GB, SNR de 41,7 dB). Segun el autor, la rejilla de cuantizacion coincide con la del runtime de klein.c, lo que produce cero perdida por doble cuantizacion y paridad bit-exacta verificable por SHA-256 con los pesos BF16 originales. En la primera ejecucion el bundle se descomprime en cache local (~11 s) y las ejecuciones posteriores usan mmap y prefetch NVMe asincrono con 0 ms de sobrecoste.

El modulo PixelSR v3 MoE se entrena desde cero usando Kandinsky-ImageSR-2.0 y DINOv2-S como profesores de destilacion sobre conjuntos academicos de superresolucion y retratos (DIV2K, Flickr2K, FFHQ), con tiempos declarados de 0,20 s para 2K y 0,76 s para 4K.

## Capacidades

- Generacion texto-a-imagen en resoluciones multiples (256, 512 y 1024 px) con un unico modelo.
- Edicion de imagen guiada por prompt (flag `-i`).
- Superresolucion nativa 2K y 4K mediante PixelSR v3 MoE (`--upscale 2/4`).
- Soporte de LoRA en tiempo de ejecucion (`--lora`) con paridad bit-exacta.
- Codificador de texto derivado de Qwen3-VL-4B, con capacidad de comprension de prompts complejos y detallados.
- Ejecucion nativa en Apple Silicon mediante Metal 4, sin dependencias Python ni CUDA.
- Sin capacidades de tool calling, agentes, razonamiento multi-paso ni audio (es un modelo de difusion de imagen).

## Casos de uso

- Generacion de ilustracion y fotografia conceptual en equipos Apple Silicon: con 8,51 GB de pesos el modelo cabe en un Mac con 16 GB de memoria unificada, permitiendo generar imagenes 1024x1024 sin GPU dedicada.
- Edicion iterativa de imagenes en flujos creativos: el soporte de `-i` y de LoRA permite aplicar estilos o correcciones sobre imagenes existentes manteniendo paridad con los pesos originales.
- Superresolucion de material grafico a 4K: PixelSR v3 MoE escala en 0,76 s, adecuado para preparar imagenes para impresion o pantallas de alta densidad.
- Prototipado rapido de pipelines de difusion: al ser un motor C sin dependencias, facilita la integracion en aplicaciones nativas de macOS y en entornos sin acceso a CUDA.
- Investigacion en compresion de modelos: el codec KPK1 y su verificacion SHA-256 bit-exacta sirven como referencia para estudiar cuantizacion W8 por grupo y compresion sin perdida de pesos BF16.
- Despliegue local con privacidad: al ejecutarse en local sin llamadas a servicios externos, es apto para generar imagenes con datos sensibles que no deben salir del equipo.
- Evaluacion de destilacion de modelos de difusion: el Student VAE v2.1 y el transformer destilado permiten comparar calidad frente a los modelos base en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa proporcionada es la relacion de compresion (8,51 GB frente a 20,07 GB en BF16, factor 2,36x), las SNR de pesos tras cuantizacion (39,7 dB para el transformer y 41,7 dB para Qwen3-VL-4B) y los tiempos de superresolucion (0,20 s a 2K y 0,76 s a 4K).

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~8,5 GB para el bundle KPK1 en disco; en ejecucion se descomprime a aproximadamente 11 GB en cache (W8 + tensores sin perdida), por lo que se recomienda un minimo de 16 GB de memoria unificada en Apple Silicon.
- GPU: exclusivamente Apple Silicon con Metal 4 (series M1 en adelante); no soporta GPUs NVIDIA ni AMD.
- No cabe en GPU consumer de NVIDIA ni en GPUs discretas convencionales: el motor es especifico de Metal y Objective-C.
- Opciones de despliegue: binario `klein` compilado con `make -j8`; descarga de pesos con `./download_model.sh flux3`, `pixel-sr` o `all`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para generacion texto-a-imagen; para superresolucion se declaran 0,20 s (2K) y 0,76 s (4K), y 62 ms para el VAE. La primera ejecucion anade ~11 s de descompresion del bundle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| oniisanlabs/klein.c-weights (FLUX.3 Klein empaquetado) | 5,6B transformer + Qwen3-VL-4B + VAE | 256/512/1024 px, upscale 2K/4K | FLUX Kommunity License | Hugging Face, solo Apple Silicon |
| black-forest-labs/flux-3-image-klein (modelo base) | 5,6B destilado | Multi-resolucion | FLUX Kommunity License | Hugging Face, pesos BF16 (20,07 GB) |
| Stable Diffusion 3 / SDXL | ~2-8B | 1024 px | CreativeML / Stability | Amplio soporte CUDA y difusion |
| Qwen-Image u otros modelos de difusion abiertos | Variable | Variable | Variable | No disponible en la informacion |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de rendimiento frente a alternativas de otros proveedores.

## Limitaciones y advertencias

- Restriccion de licencia: la FLUX Kommunity License limita el uso comercial a usuarios con ingresos anuales inferiores a 5M USD; el uso comercial por encima de ese umbral requiere licencia adicional de Black Forest Labs.
- PixelSR v3 MoE se entrena sobre datasets academicos con terminos de investigacion/no comercial (DIV2K, Flickr2K, FFHQ), lo que puede restringir su uso en produccion comercial.
- Dependencia exclusiva de Apple Silicon y Metal 4: no es ejecutable en Linux, Windows ni GPUs NVIDIA, lo que limita su portabilidad a servidores.
- El modelo es de difusion de imagen: no soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- La paridad bit-exacta declarada por el autor no ha sido verificada de forma independiente en la informacion disponible.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base FLUX.3 y de los datasets de entrenamiento, no cuantificado en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en produccion.
- El codec KPK1 es propietario y solo lo implementa klein.c; no es interoperable con otras herramientas de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oniisanlabs/klein.c-weights
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Licencia FLUX Kommunity: https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md
- Profesor de superresolucion: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
