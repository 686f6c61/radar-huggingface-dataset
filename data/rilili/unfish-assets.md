# rilili/unfish-assets

## Resumen

`rilili/unfish-assets` no es un modelo de lenguaje generativo, sino un repositorio de artefactos ONNX compactos pensados para inferencia en el cliente (navegador o dispositivo) dentro del proyecto Unfish, una herramienta de filtrado de comentarios y *danmaku* mediante agentes de IA ejecutados en local con `onnxruntime-web` (WASM). El repositorio agrupa dos clasificadores independientes: un clasificador visual de avatares basado en MobileNetV3-Small cuantizado en INT8 y un clasificador semantico de comentarios en chino (`OjinjinNet-Nano v1.5.1`) también cuantizado en INT8.

Su relevancia radica en el enfoque *on-device*: ambos modelos pesan menos de 2 MB cada uno, se cargan con `onnxruntime` en cualquier lenguaje y permiten filtrar contenido sin enviar datos a servidores externos. El repositorio actúa como espejo de artefactos de terceros con licencias permisivas (MIT y Apache-2.0), e incluye verificación de integridad mediante SHA-256 antes de persistir los pesos en `IndexedDB`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (clasificador de avatares) y RepConv17-2Stage (clasificador de texto, derivado de la familia MiniRBT/MacBERT/Chinese-ELECTRA) |
| Parametros totales | no disponible (solo se publica el tamano en bytes de cada artefacto) |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no aplica a vision; `max_len=192` (con `head_len=140`) en el clasificador de texto |
| Tipos de cuantizacion | INT8: W8A32 per-channel simetrica en el clasificador visual; QDQ INT8 estatico en el clasificador de texto |
| Idiomas soportados | Chino en el clasificador de comentarios; el clasificador visual es independiente del idioma |
| Licencia | MIT (clasificador de avatares) y Apache-2.0 (clasificador de texto, espejo sin modificar) |
| Formato de pesos | ONNX (`.onnx`); el clasificador de texto se distribuye dentro de un `.zip` con `model_int8.onnx`, `model_cascade_int8.onnx`, `vocab.txt`, `manifest.json`, `fusion_weights.json` y `NOTICE` |

## Arquitectura y entrenamiento

El clasificador de avatares (`unfish-avatar-v2-int8.onnx`, 1.879.020 bytes) emplea una columna vertebral MobileNetV3-Small con el *stem* y las convoluciones *depthwise* en FP32 y las convoluciones *pointwise* cuantizadas en INT8 simetrico por canal (W8A32). La normalizacion por canal y un escalado de temperatura calibrado por clases (`T = 0.78`) estan fusionados directamente en el grafo ONNX. La entrada es una imagen `float32[N, 3, 128, 128]` en formato NCHW, RGB, recortada al centro en cuadrado y escalada linealmente a `[0.0, 1.0]`; la salida es un logit calibrado `float32[N, 1]` del que se obtiene la probabilidad mediante sigmoide. La cuantizacion reporta una deriva maxima FP32→W8 del 4,13 % y una deriva media del 0,067 %, con ROC-AUC de validacion de 0,9970.

El clasificador de comentarios (`ojinjinnet-nano-int8-v1.5.1.zip`, 1.841.698 bytes) es un paquete upstream sin modificar que contiene `model_int8.onnx` (WordPiece con vocabulario de 4.096 tokens, `max_len=192`, `head_len=140`), una variante en cascada `model_cascade_int8.onnx`, el vocabulario, un manifiesto y pesos de fusion. La arquitectura subyacente es `RepConv17-2Stage`, con atribuciones upstream a HFL (MiniRBT, MacBERT, RBT6, Chinese-ELECTRA) y a BAAI (bge-small-zh-v1.5). Las entradas son `input_ids` y `attention_mask` en `int64[N, L]` y la salida es un logit `float32[N]` convertido a probabilidad con sigmoide.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de imagenes de avatar (probabilidad calibrada de pertenecer a una clase objetivo) a partir de recortes cuadrados de 128x128.
- Clasificacion semantica de comentarios y *danmaku* en chino, con salida de probabilidad por sigmoide.
- Variante en cascada (`model_cascade_int8.onnx`) y pesos de fusion (`fusion_weights.json`) para combinar senales de clasificacion.
- Inferencia completamente offline en navegador mediante `onnxruntime-web` (WASM) o en cualquier lenguaje con `onnxruntime`.
- Verificacion de integridad SHA-256 con WebCrypto antes de persistir los pesos en `IndexedDB`.
- No dispone de generacion de texto, razonamiento multi-paso, *tool calling*, vision generativa ni capacidades multilingues mas alla del chino en el clasificador de texto.

## Casos de uso

- Moderacion de comentarios en directos: el clasificador de texto en chino puntua cada mensaje entrante en menos de 2 MB de pesos y permite ocultar o marcar *danmaku* ofensivo sin salida a red, manteniendo la latencia por debajo de lo que exige un chat en tiempo real.
- Deteccion de avatares no deseados en perfiles: el clasificador visual procesa recortes de 128x128 y devuelve una probabilidad calibrada, adecuado para prefiltrar imagenes de perfil antes de una revision humana.
- Extension de navegador de filtrado en cliente: al ejecutarse con `onnxruntime-web` (WASM) y `IndexedDB`, se integra en una extension sin backend y con verificación de integridad de los pesos descargados.
- Filtrado en dispositivos de bajos recursos: ambos modelos suman menos de 4 MB y caben en memoria de un movil o un navegador, lo que permite despliegues en entornos sin GPU.
- Pipeline de moderacion en cascada: combinando la variante `model_cascade_int8.onnx` con los `fusion_weights.json` se puede construir un filtro de dos etapas que reduzca falsos positivos en comentarios ambiguos.
- Servicio de clasificacion embebido en backend ligero: cargando los `.onnx` con `onnxruntime` en Python o C++ se puede exponer un endpoint de moderacion con CPU exclusivamente, sin dependencias de frameworks de deep learning.

## Benchmarks y rendimiento

| Metrica | Valor | Modelo |
|---|---|---|
| ROC-AUC de validacion | 0,9970 | `unfish-avatar-v2-int8.onnx` |
| Deriva maxima FP32→W8 | 4,13 % | `unfish-avatar-v2-int8.onnx` |
| Deriva media FP32→W8 | 0,067 % | `unfish-avatar-v2-int8.onnx` |
| Temperatura de calibracion | 0,78 | `unfish-avatar-v2-int8.onnx` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni metricas de rendimiento para el clasificador de texto.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en ambos casos; los artefactos pesan 1,88 MB y 1,84 MB respectivamente, por lo que la inferencia cabe holgadamente en CPU.
- GPU recomendadas: no se requiere GPU; el diseno apunta a CPU y a WASM en navegador. Cualquier GPU moderna (A100, H100, RTX 4090) es sobredimensionada para estos modelos.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU de movil.
- Opciones de despliegue: `onnxruntime-web` (WASM) en navegador, `onnxruntime` en Python/C++/Java, y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a clasificadores ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unfish-avatar-v2-int8.onnx` | Clasificador visual (MobileNetV3-Small INT8) | 1,88 MB | no aplica | MIT | ONNX en este repo |
| `ojinjinnet-nano-int8-v1.5.1` | Clasificador de texto en chino (RepConv17-2Stage INT8) | 1,84 MB | `max_len=192` | Apache-2.0 | ONNX en este repo y upstream |
| MobileNetV3-Small FP32 (referencia) | Clasificador visual | no disponible | no aplica | Apache-2.0 (upstream) | TensorFlow/PyTorch |
| MiniRBT / MacBERT (upstream) | Codificadores de texto en chino | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo generativo: no debe evaluarse con benchmarks de LLM ni usarse para tareas de generacion, razonamiento o *tool calling*.
- El clasificador de texto esta entrenado y orientado al chino; su rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de entrada del clasificador de texto esta limitada a `max_len=192` tokens, lo que restringe comentarios largos.
- El clasificador visual espera imagenes recortadas al centro en cuadrado y reescaladas a 128x128; un preprocesado distinto degrada la calibracion.
- Riesgo de sesgo y de falsos positivos/negativos inherente a clasificadores binarios calibrados; no se documentan analisis de sesgo.
- El paquete `ojinjinnet-nano-int8-v1.5.1.zip` es un espejo sin modificar de un release upstream; la responsabilidad de mantenimiento y soporte recae en el proyecto original `LiJiaHua1024/OjinjinNet`.
- Las licencias son permisivas (MIT y Apache-2.0) y permiten uso comercial, pero se deben conservar los ficheros `LICENSE-MIT`, `LICENSE-APACHE-2.0` y `NOTICE` con las atribuciones upstream.
- El repositorio tiene 0 descargas y 0 *likes* en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rilili/unfish-assets
- Proyecto Unfish en GitHub: https://github.com/uf-hy/unfish
- Release upstream de OjinjinNet v1.5.1: https://github.com/LiJiaHua1024/OjinjinNet/releases/tag/v1.5.1
