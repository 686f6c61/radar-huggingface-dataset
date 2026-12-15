# raesrreseach/sr_decoder_iclr

## Resumen

RAESR es un paquete de publicacion de modelos de superresolucion de imagen en una sola pasada, asociado a un paper (ICLR, segun el identificador del repositorio). El autor, raesrreseach, libera dos variantes: RAESR, que combina un latente fusionado de DINOv3-L/16 congelado con un decodificador ViT-XL con RoPE, y RAESR-D, que sustituye el encoder grande por DINOv3-S/16+ congelado mas un frontend aprendido (proyector) que alimenta al mismo decodificador liberado.

El protocolo es fijo: la imagen RGB de entrada se redimensiona por interpolacion bicubica a 512x512, se realiza una unica pasada forward y se aplica un ajuste de color por medias en el dominio float antes de cuantizar a PNG. El repositorio incluye el checkpoint del decodificador (Stage 3, seed 42, step-600 EMA), los pesos del frontend de RAESR-D, el runtime, scripts de inferencia, verificacion de artefactos y un conjunto de benchmark con metricas del paper.

Es relevante para investigadores que quieran reproducir resultados de superresolucion con un pipeline determinista y verificable (hashes SHA-256 de artefactos y manifiestos por ejecucion), aunque su uso practico esta limitado por la licencia no comercial y por la dependencia de pesos de DINOv3 que no se redistribuyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador ViT-XL con RoPE 2D; encoder congelado DINOv3-L/16 (RAESR) o DINOv3-S/16+ con frontend proyector aprendido (RAESR-D) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, entrada fija 512x512) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | CC-BY-NC-4.0 (los pesos de DINOv3 se rigen por la DINOv3 License de Meta) |
| Formato de pesos | PyTorch `.pt` (`ema_decoder.pt`, `weights/raesr_d_frontend.pt`); pesos DINOv3 en `.pth` |
| Pipeline | image-to-image |
| Resolucion de entrada/salida | 512x512 (entrada redimensionada bicubicamente, salida 512x512) |
| Tamano del repositorio | 1.9 GB |
| SHA-256 del decodificador | `2e4de5df246172f067e0437f2346d17ca719a8dd12146624df0042983c580cb3` |
| Entorno de referencia | Python 3.10, PyTorch 2.7.1, torchvision 0.22.1 (CUDA 12.8) |

## Arquitectura y entrenamiento

RAESR es un sistema de superresolucion de una sola pasada. El encoder es un DINOv3 congelado (ViT-L/16 en RAESR, ViT-S/16+ en RAESR-D) que produce un latente fusionado; en RAESR-D ese latente pasa por un frontend aprendido (proyector) antes de entrar al decodificador. El decodificador es un ViT-XL con RoPE 2D, entrenado y liberado como checkpoint Stage 3, seed 42, step-600 EMA. Las capas del encoder se indexan desde 0 en codigo y manifiestos (capas 1..23 para RAESR y 1..11 para RAESR-D), que corresponden a las capas 2-24 y 2-12 en la notacion 1-indexada del paper.

El protocolo de inferencia esta fijado y documentado: imagen RGB, redimensionado bicubico a 512x512, una pasada forward y ajuste de color por medias por canal en dominio float, `clamp(sr - mean(sr,H,W) + mean(lr,H,W), 0, 1)`, antes de cuantizar a PNG. No hay alineacion de color oculta, postprocesado adicional ni modelo de respaldo implicito. La formula queda registrada en cada manifiesto de ejecucion. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO; el material disponible no los detalla.

## Capacidades

- Superresolucion de imagen en una sola pasada (single-pass) con salida fija de 512x512.
- Entrada RGB redimensionada bicubicamente a 512x512; soporta PNG, JPEG, BMP, TIFF y WebP.
- Dos variantes: RAESR (encoder DINOv3-L/16) y RAESR-D (DINOv3-S/16+ con frontend aprendido).
- Ajuste de color determinista por medias por canal en dominio float antes de la cuantizacion a PNG.
- Inferencia por carpetas con reanudacion de salidas validas, sobrescritura selectiva y reparto en shards por GPU (`--num-shards`, `--shard-index`).
- Manifiestos por ejecucion con hashes, versiones de runtime, entradas, salidas y protocolo fijo.
- Verificacion de integridad de artefactos mediante SHA-256 (`verify_artifacts.py`).
- Evaluacion reproducible sobre datos emparejados (LSdir, RealSR, DRealSR, DIV2K) con el conjunto de metricas del paper.
- No se documentan capacidades de texto, codigo, tool calling, agentes, vision general ni audio.

## Casos de uso

- Reproduccion de resultados de investigacion: el repositorio incluye `verify_paper_reproduction.py`, manifiestos con metricas de referencia del paper y un runner de benchmark, lo que permite replicar las cifras publicadas sobre LSdir, RealSR, DRealSR y DIV2K con el protocolo exacto.
- Evaluacion comparativa de decodificadores de superresolucion: al fijar el protocolo de entrada (bicubico 512x512) y el ajuste de color por medias, se pueden comparar RAESR y RAESR-D de forma controlada sin variaciones de preprocesado.
- Restauracion y mejora de imagenes de baja resolucion en flujos academicos: el modelo produce una salida 512x512 en una unica pasada, adecuado para experimentos donde la latencia de un pipeline multi-etapa no es aceptable.
- Procesado por lotes en carpetas: `infer.py` acepta directorios de entrada, reanuda salidas existentes y permite lanzar workers disjuntos por GPU con `--num-shards`, util para evaluar conjuntos grandes en maquinas multi-GPU.
- Auditoria y trazabilidad de experimentos: cada ejecucion escribe un manifiesto con hashes de artefactos, versiones de runtime y la formula de ajuste de color, lo que facilita la revision por pares y la deteccion de deriva entre ejecuciones.
- Investigacion sobre encoders congelados y proyectores: RAESR-D permite estudiar el efecto de sustituir un encoder grande (DINOv3-L/16) por uno pequeno (DINOv3-S/16+) con un frontend aprendido, manteniendo el mismo decodificador.
- Validacion de integridad en entornos reproducibles: `smoke_test.py` y `verify_artifacts.py` permiten comprobar contratos de imagen, salida y paquete sin descargar pesos ni cargar modelo en GPU, util en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye manifiestos con metricas de referencia del paper y scripts para ejecutar el conjunto de metricas sobre LSdir, RealSR, DRealSR y DIV2K, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 1.9 GB y el entorno de referencia usa CUDA 12.8; el decodificador es un ViT-XL y el encoder DINOv3-L/16, por lo que se requiere una GPU con memoria suficiente para ambos, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible. El script de inferencia acepta `--device cuda` y el runner de benchmark acepta `--gpu-ids` con asignacion determinista de shards por GPU fisica.
- Compatibilidad con GPU de consumo: no disponible; no se documenta si cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: runtime propio en PyTorch (`raesr/`, `scripts/infer.py`, `benchmark/run_raesr_benchmark.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias de entorno: Python 3.10, PyTorch 2.7.1, torchvision 0.22.1 (ruedas CUDA 12.8), mas paquetes fijados en `environment/requirements-runtime.txt` y `environment/requirements-metrics.txt`.
- Requiere el checkout nativo de DINOv3 (`hubconf.py`) y los pesos canonicos de Meta, que no se redistribuyen en el repositorio.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de superresolucion de una sola pasada con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial de los pesos liberados.
- Los pesos de DINOv3 no se redistribuyen y se rigen por la DINOv3 License de Meta; es necesario obtenerlos por separado desde el repositorio oficial de facebookresearch/dinov3.
- Entrada y salida fijas a 512x512: no se documenta soporte para otras resoluciones.
- El protocolo impone redimensionado bicubico de la entrada y ajuste de color por medias; cualquier variacion en el preprocesado altera los resultados y rompe la comparabilidad con el paper.
- No hay modelo de respaldo implicito ni postprocesado adicional; los resultados dependen estrictamente de la formula registrada en el manifiesto.
- Riesgo de artefactos propios de la superresolucion (texturas sinteticas, halos, perdida de detalle fino) no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no aplica (modelo de imagen); no se documenta sesgo geografico o cultural del dataset de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni de soporte de la comunidad.
- El identificador del repositorio contiene la errata "raesrreseach" en el nombre de usuario; conviene verificar la URL canonica antes de automatizar descargas.
- Las capas del encoder se indexan desde 0 en codigo y manifiestos, mientras que el paper usa indexacion 1; mezclar ambas notaciones puede inducir errores al configurar experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/raesrreseach/sr_decoder_iclr
- DINOv3 (codigo y pesos canonicos de Meta): https://github.com/facebookresearch/dinov3
- Documentacion de reproducibilidad del repositorio: `docs/REPRODUCIBILITY.md` (dentro del repositorio de Hugging Face)
- Scripts de inferencia y benchmark: `scripts/infer.py`, `benchmark/run_raesr_benchmark.py` (dentro del repositorio de Hugging Face)
- Manifiestos de artefactos y metricas de referencia: `manifests/` (dentro del repositorio de Hugging Face)
