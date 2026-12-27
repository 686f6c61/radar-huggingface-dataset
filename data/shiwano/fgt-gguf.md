# shiwano/fgt-gguf

## Resumen

`shiwano/fgt-gguf` es una conversión a formato GGUF del modelo FGT (Flow-Guided Transformer) de Kaidong Zhang para *video inpainting*, empaquetada específicamente para el motor de inferencia `imaging.cpp`. El repositorio contiene dos redes —la de completado de flujo óptico y la de completado de vídeo— del checkpoint original `hitachinsk/FGT`, con la arquitectura `fgt-lafc` y sin la cabeza de predicción de bordes LAFC (no usada en este pipeline).

El modelo no es un LLM ni un modelo multimodal generativo de propósito general: es un modelo de visión por computador que, a partir de un fotograma y de máscaras binarias por fotograma (píxeles distintos de cero indican la zona a eliminar), sintetiza el contenido faltante en el vídeo. La conversión permite ejecutar inferencia local del pipeline completo junto con el modelo de flujo óptico RAFT Small y FFmpeg, sin depender de PyTorch.

Es relevante ahora por su empaquetado ligero (161,7 MiB en FP32 y 81,0 MiB en FP16), su licencia MIT y su integración directa en `imaging.cpp`, lo que facilita flujos de eliminación de objetos de vídeo totalmente offline. Los pesos completos suman 42.391.725 parámetros según los metadatos del Hub, y el tamaño total del repositorio es de aproximadamente 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-Guided Transformer (FGT) con bloque LAFC; identificada como `fgt-lafc` |
| Parametros totales | 42.391.725 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | GGUF FP32 (`fgt-lafc-f32.gguf`, 161,7 MiB) y FP16 (`fgt-lafc-f16.gguf`, 81,0 MiB) |
| Idiomas soportados | no disponible (sin componente de texto; el vídeo no está restringido por idioma) |
| Licencia | MIT (copyright 2022 Kaidong Zhang) |
| Formato de pesos | GGUF / GGML (post-conversión); checkpoints originales PyTorch: `fgt.pth.tar` y `lafc.pth.tar` |

## Arquitectura y entrenamiento

FGT es un transformer guiado por flujo óptico diseñado para *video inpainting* (arXiv:2208.06768). En lugar de operar directamente sobre fotogramas y máscaras, el pipeline propaga la información de los fotogramas circundantes mediante campos de flujo óptico y completa tanto el flujo como el contenido de vídeo; el bloque LAFC aporta agregación guiada por flujo. La conversión a GGUF incluye las dos redes (completado de flujo y completado de vídeo) y omite la cabeza no utilizada de predicción de bordes LAFC.

El repositorio no proporciona detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si se usó optimización adicional (RLHF/DPO no aplica a un modelo de visión de este tipo). La model card solo remite a la implementación de referencia y al paper original para información de entrenamiento. Como innovación práctica de la conversión, el pipeline usa RAFT Small con 12 actualizaciones de refinamiento en lugar de RAFT Things con 20, reduciendo el coste de estimación de flujo.

## Capacidades

- *Video inpainting*: rellena regiones enmascaradas de un vídeo a partir de un fotograma y una secuencia de máscaras en escala de grises (`mask-0.png`, `mask-1.png`, etc.), donde los píxeles distintos de cero marcan el área a eliminar.
- Completado de flujo óptico entre fotogramas, que guía la agregación de información temporal.
- Procesamiento por lotes de vídeo a través de `imaging-cli`, generando PNG por fotograma con las dimensiones originales.
- Integración con RAFT Small (`raft-small-f32.gguf`) para la estimación de flujo y con FFmpeg para la lectura y escritura del vídeo.
- No soporta generación de texto, razonamiento, código, *tool calling*, agentes, capacidades multilingües de lenguaje natural, visión general, audio ni modo de razonamiento; es exclusivamente un modelo de visión para completado de vídeo.

## Casos de uso

- Eliminación de objetos o personas en vídeo: se genera una máscara binaria por fotograma marcando el objeto y se ejecuta `imaging-cli` con el vídeo y el directorio `masks`; el modelo reconstruye el fondo y devuelve PNG del tamaño original.
- Limpieza de marcas de agua o logotipos sobre material propio: al ser una máscara por fotograma, se pueden cubrir regiones estáticas o seguir un logotipo en movimiento sin editar manualmente cada cuadro.
- Restauración de vídeo con artefactos o elementos corruptos: se enmascaran los píxeles dañados y el modelo rellena el contenido usando coherencia temporal del flujo óptico.
- Automatización de postproducción en un pipeline de CI o *batch*: el binario `imaging-cli` puede ejecutarse sobre un directorio de vídeos con máscaras pregeneradas, útiles para tareas repetitivas sobre grandes volúmenes.
- Prototipado e investigación en *video inpainting*: el formato GGUF con FP32/FP16 y el código de conversión reproducible (`scripts/convert/fgt.py`) permiten reproducir resultados y experimentar localmente sin PyTorch pesado.
- Despliegue en entornos sin GPU o con VRAM limitada: el peso FP16 (81 MiB) hace viable la ejecución en equipos modestos para procesar vídeo por fotogramas, usando `imaging.cpp` como runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye hashes SHA-256 de los checkpoints y de los ficheros GGUF; no reporta métricas de calidad (por ejemplo, PSNR, SSIM o FVD) ni latencias medidas.

## Requisitos de hardware

- Tamaño de pesos: 161,7 MiB en FP32 y 81,0 MiB en FP16; el modelo cabe sobradamente en cualquier GPU de consumo y también en memoria RAM de CPU.
- VRAM estimada: no disponible explícitamente en la documentación; por el tamaño de los ficheros, la huella del modelo es muy reducida y el consumo dominante vendrá de los tensores de vídeo y del modelo RAFT Small.
- GPU recomendadas: no disponibles; al ser un modelo de pequeña envergadura y no especificarse requisitos, no es posible indicar modelos concretos (A100, H100, RTX 4090, etc.) racionalmente.
- Opciones de despliegue: `imaging.cpp` (runtime principal y explícitamente soportado) con `imaging-cli`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; dependerán de la resolución y duración del vídeo, del número de fotogramas y del coste de RAFT Small con 12 actualizaciones.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Los modelos comparables de la misma tarea (por ejemplo, otras implementaciones de *video inpainting* basadas en flow-guided transformers) no aparecen en los datos proporcionados con métricas comunes. Tabla:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/fgt-gguf (FGT + LAFC) | 42.391.725 | no disponible | no disponible | MIT | Hugging Face (GGUF) |
| hitachinsk/FGT (original) | no disponible | no disponible | no disponible | MIT (según ficha) | Hugging Face (PyTorch) |
| Alternativas de inpainting | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto ni sigue instrucciones; cualquier expectativa de LLM es incorrecta.
- El pipeline requiere un modelo de flujo óptico adicional (`raft-small-f32.gguf`) que se descarga aparte y tiene su propia licencia; no se puede asumir la licencia MIT del repositorio FGT para ese componente.
- Las máscaras deben estar en escala de grises y nombradas de forma secuencial (`mask-0.png`, `mask-1.png`, etc.), una por fotograma; cualquier desajuste por nombre o número de fotogramas provoca fallos en `imaging-cli`.
- El modelo omite la cabeza de predicción de bordes LAFC; cualquier uso que dependa de esa predicción no está soportado por estos GGUF.
- El repositorio tiene 0 descargas y 0 *likes*, con actualización el 2026-12-26: el despliegue es muy reciente y poco validado por la comunidad.
- Riesgo de artefactos visuales en zonas enmascaradas grandes, oclusiones prolongadas o movimiento complejo; no se han publicado evaluaciones cuantitativas que permitan acotar el error.
- No se detallan sesgos, idiomas ni datos de entrenamiento en la model card; la capacidad multilingüe no es aplicable.
- Al usarse `imaging.cpp`, conviene verificar que la versión del runtime coincida con la arquitectura `fgt-lafc` y con la versión de los GGUF; además, revisar los SHA-256 proporcionados tras la descarga.
- Licencia MIT permite uso comercial, pero el modelo derivado debe mantener el aviso de copyright de Kaidong Zhang (2022).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/fgt-gguf
- Modelo base: https://huggingface.co/hitachinsk/FGT
- Checkpoint base (commit 04a5058): https://huggingface.co/hitachinsk/FGT/tree/04a50589778b622a4b0afc0edabe9450eea5b5bb
- Implementación de referencia: https://github.com/hitachinsk/FGT/tree/b6b01e3fc82931e050cf4d7062f3879f70677bad
- Paper: https://arxiv.org/abs/2208.06768
- Runtime: https://github.com/shiwano/imaging.cpp
- RAFT Small en GGUF: https://huggingface.co/shiwano/raft-gguf/resolve/main/raft-small-f32.gguf
