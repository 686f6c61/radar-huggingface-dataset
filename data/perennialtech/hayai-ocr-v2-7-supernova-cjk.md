# perennialtech/hayai-ocr-v2.7-supernova-cjk

## Resumen

hayai-ocr-v2.7-supernova-cjk es un ajuste fino (fine-tune) del modelo JustANormalTinkerer/hayai-ocr-v2.7-supernova, publicado por perennialtech el 29 de diciembre de 2026. Está especializado en OCR de alto rendimiento a nivel de recorte (crop) para cómics, manga y manhwa, y amplía la cobertura del modelo original a chino (simplificado y tradicional) y coreano sin degradar el rendimiento en japonés e inglés. El modelo está pensado para integrarse en Koharu, la herramienta de OCR de cómics de perennialtech, y es compatible con cualquier cargador del upstream Hayai v2.7 Supernova.

Con 158,4 millones de parámetros almacenados (151,2 millones activos en inferencia y ONNX), el modelo combina un codificador visual SigLIP2 NaFlex con un proyector DSCProjector, fusión de profundidad estática (StaticDepthFusion), VisualCausalFlow y un decodificador GQA de 12 capas con vocabulario de 16.004 tokens. La arquitectura, el tokenizador, el vocabulario y el layout de 395 tensores son idénticos a los del modelo base, lo que permite sustituirlo directamente (drop-in) sin cambios en el pipeline.

Su relevancia radica en la combinación de precisión y velocidad: reduce el CER de cómics chinos en retención del 20,77% al 3,25% y el CER sin espacios de cómics y rotulación coreana del 20,73% al 7,03%, manteniendo puntuaciones superiores al 97% en benchmarks de manga japonés, todo con 5,2 veces menos parámetros que los VLM competidores de 818 millones y una velocidad de 43,7 a 120,4 recortes por segundo en una NVIDIA L4. Se distribuye bajo licencia Apache 2.0 en formatos safetensors, ONNX BF16 y TensorRT-RTX, con exportaciones cuantizadas INT8 e INT4 en un repositorio compañero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual SigLIP2 NaFlex de 12 capas + DSCProjector (downscaling 2x2, mixer depthwise 3x3 y VisualCausalFlow horizontal/vertical de doble orden) + StaticDepthFusion + decodificador GQA de 12 capas con mRoPE 2D (text_rope_offset = 64.0) y vocab_size = 16.004 |
| Parametros totales | 158.379.408 almacenados en model.safetensors (151,2 M activos en inferencia / ONNX) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (checkpoint de 604,2 MiB), BF16 (evaluacion PyTorch y ONNX opset-23 de 289,0 MiB), INT8 (ONNX Runtime, 218,6 MB) e INT4 (ONNX Runtime, 124,6 MB) en el repositorio companion |
| Idiomas soportados | Japones, chino (simplificado y tradicional), coreano e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), ONNX opset-23 BF16 (directorio onnx/) y ONNX Runtime INT8/INT4 en perennialtech/hayai-ocr-v2.7-supernova-cjk-onnx |

## Arquitectura y entrenamiento

El modelo es un fine-tune sobre JustANormalTinkerer/hayai-ocr-v2.7-supernova que conserva la arquitectura completa del base: un codificador visual SigLIP2 NaFlex de 12 capas alimenta un DSCProjector de reduccion 2x2 (con mixer depthwise 3x3 y VisualCausalFlow de orden horizontal/vertical), y StaticDepthFusion inyecta residuales agrupados 2x2 procedentes de las 12 profundidades de vision en cada capa del decodificador. El decodificador es un transformador GQA de 12 capas con RoPE multi-dimension (mRoPE 2D, con text_rope_offset = 64.0) y un vocabulario de 16.004 tokens. La entrada es un unico recorte RGB de texto y la salida es una cadena de texto plano en UTF-8.

El ajuste se centra en la mejora del reconocimiento de cómics, manga y manhwa en chino (simplificado y tradicional) y coreano, preservando la precision en japones e ingles del modelo base. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los unicos datos de entrenamiento implicitos que se mencionan son los conjuntos de evaluacion retenidos: 1.055 recortes chinos y 862 recortes de comics y rotulacion coreana. No se documentan innovaciones tecnicas adicionales mas alla de las heredadas del modelo base.

## Capacidades

- Reconocimiento optico de caracteres a nivel de recorte sobre dialogos, narracion, rotulacion estilizada y texto vertical y horizontal en comics, manga y manhwa.
- Soporte de chino simplificado, chino tradicional, coreano, japones e ingles en un mismo modelo.
- Generacion de texto plano UTF-8 a partir de una imagen RGB de una unica region de texto.
- Inferencia por lotes (batch_size configurable, p. ej. 32) con procesamiento de parches configurable (max_patches="auto" o extendido de 128 a 1024).
- Compatibilidad directa con cualquier cargador del upstream Hayai v2.7 Supernova sin cambios de tokenizador ni de arquitectura.
- Ejecucion en PyTorch BF16 con CUDA graphs y en tiempo de ejecucion TensorRT-RTX sin uso de Torch (runner static-KV de Koharu, version 1.8.2.18).
- Exportaciones ONNX BF16 para GPU y ONNX Runtime INT8/INT4 para movil y CPU.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni otros modos especiales como thinking o audio.

## Casos de uso

- Traduccion de manga y manhwa en produccion editorial: el modelo reconoce dialogos y rotulacion en japones, chino y coreano a nivel de recorte, lo que permite extraer el texto original para alimentar pipelines de traduccion automatica con una tasa de error baja en CJK (CER del 3,25% en chinos y 7,03% en coreanos, con 2,02% en recortes de alta confianza).
- Localizacion de webtoons y comics digitales: procesamiento por lotes de cientos de recortes por captura con 43,7 a 120,4 recortes por segundo en una NVIDIA L4 en BF16, adecuado para catalogar capitulos completos en minutos.
- Digitalizacion de archivos de manga escaneado: los resultados en JMangaBench (98,71 de compuesto, 97,14 de 1-NED en SFX, 97,12 en Hard) respaldan la extraccion de texto de escaneos con rotulacion estilizada y efectos de sonido.
- Aplicaciones moviles de lectura asistida: las exportaciones INT8 (218,6 MB) e INT4 (124,6 MB) en ONNX Runtime permiten ejecutar OCR CJK en dispositivos sin GPU, con un modelo de solo 151,2 millones de parametros activos.
- Integracion en herramientas de edicion tipo Koharu: compatibilidad drop-in con el upstream Hayai v2.7 Supernova, de modo que un usuario existente solo necesita cambiar el identificador del modelo para obtener mejoras en chino y coreano.
- Procesamiento de rotulacion en escaneos historicos o de baja resolucion: el escalado de parches configurable (max_patches desde "auto" hasta 1024) permite adaptar el coste computacional a imagenes con texto pequeno o denso.
- Clasificacion y busqueda de contenido en repositorios de comics: la extraccion de texto en UTF-8 facilita indexar y buscar por palabras clave en colecciones multilingues CJK sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado |
|---|---|
| Chinos retenidos (1.055 recortes), core CER | 3,25% (antes 20,77% en el modelo base), 87,20% EM |
| Coreanos retenidos: comics y rotulacion (862 recortes), sl-CER | 7,03% (antes 20,73%), 76,57% EM |
| Coreanos retenidos, recortes de alta confianza, sl-CER | 2,02%, 89,18% EM |
| JMangaBench_Read v1.3.4 | 98,71 compuesto, 95,57% EM, 0,93% CER |
| JMangaBench_Read SFX | 97,14 1-NED, 93,16% EM |
| JMangaBench_Hard v1.2 | 97,12 de puntuacion, 91,60% EM, 3,24% CER |
| Conjunto cruzado chino (1.115 recortes) | 4,61% core CER |
| Rendimiento en NVIDIA L4 (BF16 PyTorch, bs=32) | 43,7 a 120,4 recortes/s |
| Rendimiento en NVIDIA L4 (TensorRT-RTX, B = 12 dense) | 46,4 a 76,7 recortes/s |
| Comparativa PP-OCRv6 en CPU (Intel Xeon 2,20 GHz, 4 hilos) | 31,8 ms/recorte en 200 recortes chinos |

## Requisitos de hardware

- VRAM estimada: el checkpoint FP32 ocupa 604,2 MiB; el bundle BF16 de inferencia ONNX con KV estatico ocupa 289,0 MiB; las exportaciones INT8 e INT4 ocupan 218,6 MB y 124,6 MB respectivamente. Con batches de 32 y BF16, el modelo cabe con holgura en cualquier GPU con 8 GB o mas.
- GPU recomendadas: NVIDIA L4 (23 GiB de instancia, referencia de los benchmarks); cualquier GPU Ampere o posterior (el codigo recomienda bfloat16 en Ampere+ para reproducir la configuracion de benchmark).
- GPU de consumo: cabe en tarjetas consumer con 8 GB o mas (por ejemplo, RTX 3060, 4060, 4070 o 4090) en BF16, FP16 o INT8/INT4.
- Opciones de despliegue: PyTorch con transformers (requiere trust_remote_code=True para modeling_hayai.py, processing_hayai.py y configuration_hayai.py), ONNX opset-23 BF16 con TensorRT-RTX 1.8.2.18 (runner static-KV de Koharu sin Torch) y ONNX Runtime con cuantizacion INT8/INT4 para CPU y movil.
- Latencia y throughput: 43,7 a 120,4 recortes/s en PyTorch BF16 (bs=32) y 46,4 a 76,7 recortes/s en TensorRT-RTX (B = 12 dense) sobre una NVIDIA L4; es 3,8 a 4,2 veces mas rapido que los VLM base de 0,8B.
- Notas de ejecucion: al omitir dtype en CUDA, modeling_hayai.py usa float16 por defecto; se recomienda pasar dtype=torch.bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas CJK | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| hayai-ocr-v2.7-supernova-cjk | 158,4 M (151,2 M activos) | Chino, japones, coreano, ingles | No disponible | Apache 2.0 | Hugging Face (safetensors, ONNX, TensorRT-RTX, INT8/INT4) | 3,8 a 4,2 veces mas rapido que los VLM de 0,8B en L4 |
| hayai-ocr-v2.7-supernova (modelo base) | No disponible | Japones e ingles (el fine-tune mejora CJK) | No disponible | No disponible en la informacion | Hugging Face | CER chino 20,77% y coreano 20,73% antes del fine-tune |
| VLM competidores de 818 M | 818 M | No disponible | No disponible | No disponible | No disponible | 5,2 veces mas parametros; base de la comparativa de velocidad |
| PP-OCRv6 | No disponible | No disponible | No disponible | No disponible | No disponible | Solo CPU en la comparativa; 31,8 ms/recorte con 4 hilos en Xeon |

## Limitaciones y advertencias

- No se documentan sesgos especificos en la model card; al tratarse de un modelo entrenado para texto de comics CJK, su comportamiento en otros generos o dominios no esta evaluado.
- El modelo esta disenado exclusivamente para OCR a nivel de recorte: recibe un unico recorte RGB y devuelve texto plano; no ofrece comprension de escena, deteccion de cajas ni descripcion de imagenes.
- No se ha publicado informacion sobre la longitud maxima de contexto, los datos de entrenamiento ni las tecnicas de alineacion, lo que limita la evaluacion de riesgos de alucinacion en rotulacion ambigua.
- La precision en chino y coreano se reporta sobre conjuntos retenidos de comics y rotulacion; en otros estilos tipograficos o idiomas distintos del chino, japones, coreano e ingles no hay datos.
- Los benchmarks se han medido con configuraciones especificas (BF16, bs=32, max_patches="auto", TensorRT-RTX 1.8.2.18); el rendimiento puede variar con otras configuraciones o hardware.
- Aunque la licencia Apache 2.0 permite uso comercial, las evaluaciones realizadas sobre el modelo base y el fine-tune solo cubren los conjuntos citados; no hay garantias de precision en produccion sin validacion propia.
- Requiere trust_remote_code=True para los modulos del modelo y del procesador, lo que implica ejecutar codigo remoto; conviene auditar esos archivos antes de desplegarlo en entornos sensibles.
- El modelo se limita a la inferencia de un recorte por llamada salvo por el batching del metodo ocr; no soporta tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-cjk
- Modelo base: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
- Exportaciones ONNX INT8/INT4: https://huggingface.co/perennialtech/hayai-ocr-v2.7-supernova-cjk-onnx
- Repositorio Koharu: https://github.com/perennialtech/koharu
