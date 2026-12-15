# ukrbublik/opus-mt-ro-ru-int8-shift-att

## Resumen

`ukrbublik/opus-mt-ro-ru-int8-shift-att` es una conversion a ONNX con cuantizacion INT8 del modelo multilingue `Helsinki-NLP/opus-mt-tc-bible-big-mul-mul`, orientada a la traduccion directa rumano-ruso (ro→ru) sin pivote intermedio por ingles. El autor, ukrbublik, lo prepara especificamente para el runtime OPUS en el dispositivo de la aplicacion Android "Subtitle Tap", de modo que la inferencia se ejecuta en local sobre el telefono.

Se trata de un modelo Marian de traduccion neuronal, exportado con optimum (opset 17, sin past key/values) y cuantizado dinamicamente a INT8 con onnxruntime (QInt8 por canal, manteniendo en FP32 la matriz `encoder:/layers.5/fc1/MatMul`). Ademas de las salidas estandar del decoder, expone una salida de alineamiento (`alignment_shift_l2`) con las probabilidades de atencion del encoder en la capa 2, que permite alineacion a nivel de token sin alterar los pesos ni la decodificacion.

Su relevancia es practica: ofrece un traductor ro→ru compacto (repo de 0,8 GB) bajo licencia Apache 2.0, ejecutable en ONNX Runtime en dispositivos con recursos limitados, con un tokenizador runtime propio (`tokenizer_runtime.json`) y un prefijo de idioma destino (`>>rus<<`) para seleccionar el ruso dentro del modelo multilingue de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (QInt8, per-channel) via onnxruntime; matriz `encoder:/layers.5/fc1/MatMul` en FP32 |
| Idiomas soportados | ro (origen), ru (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, sin past key/values) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-tc-bible-big-mul-mul`, un sistema de traduccion neuronal Marian multilingue desarrollado por el Language Technology Research Group de la Universidad de Helsinki (OPUS-MT, Tiedemann y Thottingal, EAMT 2020) y entrenado sobre datos de OPUS. La conversion de ukrbublik no modifica pesos ni decodificacion: solo cambia el formato (exportacion ONNX con optimum) y aplica cuantizacion dinamica INT8 con onnxruntime.

Como el modelo de origen es multi-destino, el repositorio incluye `tokenizer_runtime.json`, que mapea las piezas y puntuaciones del modelo SentencePiece original a IDs de vocabulario y anade el prefijo `>>rus<<` antes de cada frase fuente (`sourcePrefixTokenIds`) para forzar la salida en ruso. El decoder expone ademas `alignment_shift_l2`, una identidad sobre un nodo existente que devuelve las probabilidades de atencion encoder-decoder de la capa 2; `alignment.json` es un recibo que vincula esa salida con el SHA-256 del decoder. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traduccion automatica directa rumano → ruso sin pivote por ingles.
- Traduccion a nivel de frase con tokenizacion SentencePiece gestionada por `tokenizer_runtime.json`.
- Seleccion de idioma destino mediante prefijo `>>rus<<` inyectado en la entrada.
- Salida de alineamiento token a token (`alignment_shift_l2`, atencion de la capa 2) para sincronizacion de subtitulos.
- Ejecucion en dispositivo via ONNX Runtime con pesos INT8.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Subtitulado automatico en Android: la aplicacion Subtitle Tap usa el modelo en local para traducir subtitulos de rumano a ruso en tiempo real, aprovechando la salida `alignment_shift_l2` para alinear los tiempos de cada token traducido con el audio original.
- Traduccion offline en dispositivos moviles: al estar cuantizado a INT8 y exportado a ONNX, puede ejecutarse en telefonos sin conexion ni llamadas a API, reduciendo coste y preservando privacidad del contenido.
- Sincronizacion de pistas de subtitulos: la informacion de atencion por capa permite construir marcas temporales por palabra, util en reproductores y editores de video que necesitan subtitulos karaoke o resaltado progresivo.
- Traduccion de contenido editorial rumano a ruso: articulos, documentacion o correos de baja latencia en un pipeline local con ONNX Runtime, sin depender de servicios en la nube.
- Procesamiento por lotes en servidores modestos: el modelo cabe en 0,8 GB de repositorio y puede servirse con ONNX Runtime en CPU para traducir volumenes grandes de texto ro→ru a bajo coste.
- Integracion en pipelines de accesibilidad: aplicaciones de lectura o asistentes de voz que necesitan traducir texto rumano a ruso en el dispositivo antes de sintetizarlo, con latencia controlada y sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,8 GB; con pesos INT8 el modelo cabe holgadamente en menos de 1 GB de memoria en ejecucion.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU/ONNX Runtime, por lo que cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) es suficiente y sobredimensionada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM; tambien en CPU de movil y de escritorio.
- Opciones de despliegue: ONNX Runtime (principal, con cuantizacion dinamica INT8), y en general cualquier runtime compatible con ONNX (por ejemplo, ejecucion en Python, C++, Android via onnxruntime-mobile).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `ukrbublik/opus-mt-ro-ru-int8-shift-att` | no disponible | no disponible | ro→ru | Apache 2.0 | ONNX INT8 |
| `Helsinki-NLP/opus-mt-tc-bible-big-mul-mul` | no disponible | no disponible | multilingue (modelo base) | Apache 2.0 | safetensors/PyTorch |
| `Helsinki-NLP/opus-mt-ro-ru` (variantes OPUS-MT) | no disponible | no disponible | ro→ru | Apache 2.0 | PyTorch/ONNX |

La principal diferencia frente al modelo base es el formato: este repositorio ofrece ONNX INT8 listo para movil y una salida de alineamiento adicional, mientras que el original es un modelo multilingue en PyTorch. Frente a otras variantes OPUS-MT ro→ru, esta version esta optimizada para el runtime Android de Subtitle Tap y no requiere pivote por ingles.

## Limitaciones y advertencias

- Modelo especializado en traduccion ro→ru; no es un modelo de proposito general ni soporta otras tareas.
- La cuantizacion INT8 puede introducir una ligera perdida de calidad frente al modelo FP32 original; no se han publicado evaluaciones comparativas.
- La salida de alineamiento (`alignment_shift_l2`) es una identidad sobre un nodo existente y su calidad depende de la atencion de la capa 2, no de un mecanismo de alineacion entrenado especificamente.
- El prefijo `>>rus<<` debe inyectarse correctamente; un uso incorrecto del tokenizador runtime puede producir salidas en el idioma equivocado.
- Riesgo de alucinacion y errores en frases largas o dominios muy especializados, como en cualquier modelo Marian de traduccion.
- No se documentan sesgos especificos ni evaluaciones de robustez.
- Licencia Apache 2.0: permite uso comercial con atribucion al grupo OPUS-MT de la Universidad de Helsinki y a los autores originales.
- No hay informacion sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset OPUS utilizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ukrbublik/opus-mt-ro-ru-int8-shift-att
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-mul
- Referencia OPUS-MT: Tiedemann, J. y Thottingal, S. (2020), "OPUS-MT — Building open translation services for the World", EAMT 2020.
- Organizacion OPUS-MT en Hugging Face: https://huggingface.co/Helsinki-NLP
