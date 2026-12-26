# Samqra/auto-reader-models

## Resumen
Samqra/auto-reader-models no es un modelo propio, sino un repositorio de redistribucion con copias sin modificar de pesos y artefactos de terceros que la aplicacion Auto-Reader descarga como espejo cuando las direcciones originales no responden. Reune un conjunto heterogeneo de encoders de vision, modelos de generacion y edicion de imagen, superresolucion, segmentacion de mascaras, OCR, deteccion facial, inpainting y texto-a-voz, empaquetados en formatos ONNX, GGUF y safetensors.

El autor declara explicitamente que ninguno de los modelos fue creado por Auto-Reader y que las licencias son por archivo ("per-file-see-table"), con especial atencion a Supertonic 3, que se distribuye bajo OpenRAIL-M con restricciones de uso. Los metadatos del Hub indican 3.875.544.576 parametros agregados y un tamano de repositorio de 8,2 GB, aunque al tratarse de multiples modelos empaquetados esa cifra agregada no representa una arquitectura unica.

Es relevante ahora porque funciona como espejo operativo para evitar fallos de descarga en produccion, con hashes SHA-256 documentados para verificar integridad. Para desarrolladores e investigadores no es un modelo evaluable en si mismo, sino un conjunto de artefactos con licencias y procedencias dispares que deben auditarse archivo por archivo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: difusion (FLUX.2 klein, Kandinsky SR), LLM transformer (Qwen3-4B, Hy-MT3-1.8B), SAM/MobileSAM, OCR Paddle, TTS Supertonic 3, inpainting LaMa, clasificadores CNN |
| Parametros totales | 3.875.544.576 (agregado de todos los pesos del repo, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternary, Q4_K_S, Q4_K_M, Q8_0/Q2_0 (GGUF), int8, fp32 (ONNX/safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | per-file-see-table (Apache 2.0, MIT y OpenRAIL-M con restricciones para Supertonic 3) |
| Formato de pesos | GGUF, ONNX y safetensors |

## Arquitectura y entrenamiento
El repositorio agrupa artefactos de origenes distintos. En `flux2-klein` se incluyen `klein-4b-ternary.gguf` (derivado de Bonsai Image ternario 4B de Prism ML, a partir de FLUX.2 [klein] 4B de Black Forest Labs), `qwen3-4b-q4.gguf` (Qwen3-4B de Alibaba Cloud) y `flux2-vae.safetensors` (VAE de FLUX.2-small-decoder). En `kandinsky-sr-flash` se redistribuye un superresolucionador INT8 de Kandinsky lab y el VAE de FLUX.1 [schnell]. `mobile-sam` contiene dos exports ONNX de MobileSAM; `hy-mt3-1.8b` incluye `Hy-MT3-1.8B-Q4_K_M.gguf` de Tencent; `supertonic-3` reune siete ficheros INT8 para sherpa-onnx; `lama` contiene LaMa fp32 en ONNX; `anime-face` incluye deteccion facial y clasificacion de genero; y `paddle-devanagari` contiene deteccion y reconocimiento OCR en ONNX.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO en este repositorio. Tampoco hay innovaciones tecnicas propias: las copias son byte a byte identicas a los originales, con nombres acortados en algunos casos y hashes SHA-256 publicados para verificacion. La innovacion operativa es el uso como espejo de respaldo para la aplicacion Auto-Reader.

## Capacidades
- Generacion y edicion de imagen mediante FLUX.2 klein 4B en GGUF ternario y Qwen3-4B como componente de texto.
- Superresolucion de imagen con Kandinsky-ImageSR-2.0-Flash en INT8.
- Segmentacion de imagenes con prompt mediante MobileSAM en ONNX.
- Traduccion automatica con Hy-MT3-1.8B en GGUF.
- Sintesis de voz (TTS) con Supertonic 3 en formato INT8 para sherpa-onnx.
- Inpainting de imagenes con LaMa en ONNX.
- Deteccion de caras de anime y clasificacion de genero con modelos ONNX.
- OCR de escritura devanagari con deteccion y reconocimiento PaddleOCR en ONNX.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso
- Espejo de descarga en produccion: Auto-Reader descarga desde este repo cuando las URLs originales fallan, usando los SHA-256 publicados para verificar la integridad de cada archivo antes de cargarlo.
- Generacion de imagenes local: el GGUF ternario de 4B permite ejecutar FLUX.2 klein en equipos con poca VRAM gracias a la cuantizacion ternaria y al VAE safetensors.
- Superresolucion en pipelines de imagen: Kandinsky SR INT8 se integra en flujos de reescalado de miniaturas o fotos con requisitos moderados de memoria.
- Segmentacion interactiva: MobileSAM en ONNX permite recortar objetos a partir de prompts en herramientas de edicion de imagen dentro de aplicaciones de escritorio.
- Traduccion integrada: Hy-MT3-1.8B Q4_K_M encaja en aplicaciones de lectura o traduccion de documentos con memoria limitada.
- Lectura en voz alta: Supertonic 3 INT8 con sherpa-onnx permite sintetizar voz en local para funciones de lectura de textos, respetando las restricciones OpenRAIL-M.
- Limpieza de imagenes: LaMa ONNX se usa para eliminar elementos no deseados o restaurar zonas en flujos de edicion semiautomatica.
- OCR multilingue: los modelos Paddle devanagari permiten digitalizar texto en ese alfabeto dentro de procesos de ingesta documental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma agregada; depende del artefacto cargado. Como referencia, el GGUF ternario de 4B y los Q4 de 1.8B-4B pueden ejecutarse en GPU consumer de 6-8 GB con cuantizacion, mientras que los ONNX fp32 de LaMa o los safetensors INT8 pueden requerir mas memoria segun resolucion.
- GPU recomendadas: no disponibles en la documentacion; modelos de 4B cuantizados caben en RTX 3060/4060/4090; los modelos ONNX y TTS suelen ejecutarse en CPU o GPU modesta.
- Cabe en GPU consumer: si, al menos los GGUF ternarios y Q4 y los modelos ONNX ligeros.
- Opciones de despliegue: llama.cpp y Ollama para ficheros GGUF; sherpa-onnx para Supertonic 3; ONNX Runtime para los modelos ONNX; vLLM y TGI no estan documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: este repositorio no es un modelo unico y las comparativas directas variarian por artefacto. Las alternativas serian los propios repositorios originales de cada pieza (FLUX.2-klein-4B, Qwen3-4B, Kandinsky-ImageSR-2.0-Flash, MobileSAM, Hy-MT3-1.8B, Supertonic 3, LaMa, PaddleOCR), que ofrecen documentacion y actualizaciones que este espejo no incluye.

## Limitaciones y advertencias
- El repositorio no es un modelo entrenado por el autor: es una copia de terceros; los problemas tecnicos deben consultarse con los autores originales.
- Licencias heterogeneas por archivo: algunas piezas son Apache 2.0 o MIT, pero Supertonic 3 se rige por BigScience OpenRAIL-M con restricciones de uso en el parrafo 5 y el Anexo A, que deben respetarse y propagarse.
- Riesgo de alucinacion: aplica a los componentes generativos (Qwen3-4B, FLUX.2 klein, Hy-MT3) y no puede evaluarse sin pruebas especificas.
- No se documentan idiomas soportados ni limites de contexto.
- Los nombres de archivo pueden diferir de los originales; solo se garanticen bytes identicos si el SHA-256 coincide.
- Para produccion, conviene fijar versiones por hash y no depender de nombres acortados.
- El tamano del repo (8,2 GB) y su caracter mixto complican el despliegue selectivo si no se descargan solo los archivos necesarios.
- Algunos formatos (ternary GGUF) pueden tener soporte limitado en versiones antiguas de los motores de inferencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Samqra/auto-reader-models
- Tabla de licencias por archivo: https://huggingface.co/Samqra/auto-reader-models#files-sources-and-licences
- Bonsai Image ternario 4B (Prism ML): https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked
- FLUX.2 [klein] 4B (Black Forest Labs): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Qwen3-4B (Alibaba Cloud): https://huggingface.co/Qwen/Qwen3-4B
- Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- MobileSAM (GitHub): https://github.com/ChaoningZhang/MobileSAM
- Hy-MT3-1.8B-GGUF (Tencent): https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- Supertonic 3 (Supertone): https://huggingface.co/Supertone/supertonic-3
- LaMa (GitHub): https://github.com/advimman/lama
- PaddleOCR devanagari rec ONNX: https://huggingface.co/PaddlePaddle/devanagari_PP-OCRv5_mobile_rec_onnx
