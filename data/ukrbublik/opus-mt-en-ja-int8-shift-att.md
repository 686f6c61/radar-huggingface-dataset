# ukrbublik/opus-mt-en-ja-int8-shift-att

## Resumen

`ukrbublik/opus-mt-en-ja-int8-shift-att` es una conversion a ONNX con cuantizacion INT8 del modelo de traduccion automatica `Helsinki-NLP/opus-tatoeba-en-ja`, desarrollado originalmente por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki (OPUS-MT). El modelo traduce directamente de ingles a japones sin pivotar por otro idioma, y ha sido adaptado por el autor `ukrbublik` para el runtime on-device de la aplicacion Android Subtitle Tap.

La relevancia de esta ficha radica en que muestra un caso de despliegue de traduccion neuronal en dispositivos moviles: el modelo se exporta a ONNX (opset 17, sin past key/values), se cuantiza dinamicamente a INT8 (QInt8, per-channel) y se anade una salida de alineacion (`alignment_shift_l2`) que expone las probabilidades de atencion encoder-decoder de la capa 2, util para tareas de alineacion de subtitulos sin modificar los pesos ni la decodificacion.

El repositorio ocupa aproximadamente 0,3 GB y se distribuye bajo licencia Apache 2.0. No es un modelo de proposito general sino una pieza de infraestructura de traduccion para un caso de uso concreto: subtitulado en tiempo real en Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian / OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (QInt8, per-channel) via onnxruntime |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_quantized.onnx`), opset 17, sin past key/values |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-tatoeba-en-ja`, un transformer encoder-decoder de la familia Marian entrenado sobre datos OPUS, en concreto el corpus Tatoeba para el par ingles-japones. La model card original no detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La conversion realizada por `ukrbublik` no modifica los pesos ni el proceso de decodificacion. Se exporta el modelo a ONNX con `optimum` (opset 17, sin past key/values) y se aplica cuantizacion dinamica INT8 per-channel con onnxruntime. Ademas, el decoder expone una salida adicional `alignment_shift_l2` que es una `Identity` de un nodo existente: corresponde a las probabilidades de atencion encoder-decoder de la capa 2. El repositorio incluye tambien `tokenizer_runtime.json` (piezas y puntuaciones del SentencePiece original mapeadas a IDs de vocabulario, mas las cadenas de tokens objetivo) y `alignment.json`, un recibo que vincula la salida de alineacion con el SHA-256 del decoder.

## Capacidades

- Traduccion directa de ingles a japones sin pivotar por un idioma intermedio.
- Salida de alineacion de atencion (`alignment_shift_l2`) para tareas de correspondencia entre tokens origen y destino, util en subtitulado.
- Ejecucion on-device en Android mediante el runtime OPUS de la aplicacion Subtitle Tap.
- Inferencia cuantizada a INT8 para reducir huella de memoria y latencia en dispositivos moviles.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento extendido.
- Capacidad multilingue limitada al par en-ja.

## Casos de uso

- Subtitulado en tiempo real en Android: la aplicacion Subtitle Tap usa el modelo para traducir subtitulos de ingles a japones en el dispositivo, aprovechando la cuantizacion INT8 y la ausencia de dependencia de red.
- Alineacion de subtitulos: la salida `alignment_shift_l2` permite mapear palabras o fragmentos del texto origen con el texto traducido, lo que facilita sincronizar tiempos y resaltar correspondencias en la interfaz.
- Traduccion offline en movilidad: al ejecutarse con onnxruntime en el telefono, el modelo funciona sin conexion, adecuado para viajes o entornos con conectividad limitada.
- Procesamiento por lotes de lineas de dialogo en aplicaciones de video: el modelo traduce linea a linea con un coste de memoria reducido (repo de 0,3 GB), lo que permite incrustarlo en pipelines locales de postproduccion.
- Investigacion en traduccion de bajo coste: sirve como referencia reproducible de exportacion ONNX + INT8 + salida de atencion para estudiar el impacto de la cuantizacion en calidad de traduccion.
- Integracion en reproductores multimedia personalizados: desarrolladores que necesiten un traductor en-ja embebido en una app Android pueden reutilizar los archivos ONNX y el `tokenizer_runtime.json` con un runtime compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio completo ocupa 0,3 GB, por lo que la huella en memoria de los dos ficheros ONNX cuantizados es del orden de cientos de MB.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion on-device en Android (CPU/NPU del telefono) mediante onnxruntime.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1 GB de VRAM libre, aunque no hay datos oficiales.
- Opciones de despliegue: onnxruntime (runtime OPUS de Subtitle Tap); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo Marian ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ukrbublik/opus-mt-en-ja-int8-shift-att` | no disponible | no disponible | Apache 2.0 | ONNX INT8 | Conversion con salida de alineacion para Android |
| `Helsinki-NLP/opus-tatoeba-en-ja` | no disponible | no disponible | Apache 2.0 | PyTorch/safetensors (no confirmado) | Modelo base original |
| Otros OPUS-MT en-ja (p. ej. `Helsinki-NLP/opus-mt-en-jap`) | no disponible | no disponible | Apache 2.0 | no disponible | Variantes de la familia OPUS-MT; no se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un unico par de idiomas (en-ja); no sirve para otros pares sin reentrenamiento o conversion adicional.
- Al estar cuantizado a INT8, puede presentar una ligera perdida de calidad respecto al modelo base en frases ambiguas o poco frecuentes; no se han publicado metricas que lo cuantifiquen.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos Marian de tamano reducido, especialmente en texto tecnico, nombres propios y japones coloquial.
- La salida `alignment_shift_l2` es una `Identity` de un nodo interno de atencion; su semantica exacta y fiabilidad para alineacion no estan documentadas en detalle.
- No se especifica la longitud maxima de secuencia soportada; el modelo no maneja past key/values en la exportacion, lo que puede afectar a la eficiencia en secuencias largas.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a la Universidad de Helsinki (OPUS-MT) y citar el articulo de Tiedemann y Thottingal (2020).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion fuera de la aplicacion Subtitle Tap.

## Enlaces

- Hugging Face: https://huggingface.co/ukrbublik/opus-mt-en-ja-int8-shift-att
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-tatoeba-en-ja
- Repositorio OPUS-MT (referencia): https://github.com/Helsinki-NLP/OPUS-MT
- Articulo de atribucion: Tiedemann, J. and Thottingal, S. (2020). OPUS-MT — Building open translation services for the World. EAMT 2020.
