# onnx-community/BEN3-ONNX

## Resumen

BEN3-ONNX es la conversion a ONNX del generador publico BEN3 de Prama LLC (BackgroundErase), empaquetada por onnx-community para su uso con Transformers.js. El modelo realiza segmentacion de imagen orientada a eliminacion de fondo y matting: predice una mascara alfa suave que separa el primer plano del fondo, y el pipeline `background-removal` recompone la imagen original con esa mascara aplicada sobre los pixeles RGB.

La relevancia de esta version radica en que permite ejecutar la eliminacion de fondo integramente en el navegador, sobre WebGPU o WebAssembly, sin backend Python. El repositorio incluye cinco perfiles de precision ONNX (FP32, FP16, Q8, Q4 y Q4F16) que van de 414,51 MB a 82,69 MB, con el perfil Q8 (113,20 MB) como opcion por defecto. La entrada es un tensor RGB fijo de 1024x1024 y la salida es un tensor alfa float32 de la misma resolucion.

Conviene senalar que esta conversion cubre solo el generador publico: la red de fusion propietaria de BEN3 queda fuera del alcance. El modelo base es PramaLLC/BEN3 y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador tipo `ben` (Transformers.js), exportado a ONNX opset 17; atencion por bloques con proyecciones de atencion y MLP, y decodificador convolucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen fija de 1024x1024) |
| Tipos de cuantizacion | FP32, FP16, INT8 agrupado (grupos de 64), INT4/INT8 mixto con grupos de 32 en las proyecciones MLP y activaciones FP32 o FP16 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`, `model_quantized.onnx`, `model_q4.onnx`, `model_q4f16.onnx`) |

Tabla de perfil y tamano de pesos:

| `dtype` | Fichero | Tamano | Formato de pesos |
|---|---|---:|---|
| `fp32` | `onnx/model.onnx` | 414,51 MB | FP32 |
| `fp16` | `onnx/model_fp16.onnx` | 207,27 MB | FP16 |
| `q8` | `onnx/model_quantized.onnx` | 113,20 MB | INT8 agrupado, activaciones FP32 |
| `q4` | `onnx/model_q4.onnx` | 88,99 MB | INT4 e INT8 mixto, activaciones FP32 |
| `q4f16` | `onnx/model_q4f16.onnx` | 82,69 MB | INT4 e INT8 mixto, activaciones FP16 |

## Arquitectura y entrenamiento

El modelo corresponde al generador publico de BEN3, una red de segmentacion/matting que trabaja con tokens de parche a resolucion 1024x1024 y capas de atencion seguidas de un decodificador convolucional que produce la mascara alfa. Segun la model card, la conversion selecciona internamente la mascara de mayor puntuacion entre tres candidatas dentro del propio grafo; la red de fusion propietaria del sistema completo de BEN3 no forma parte de esta exportacion. La configuracion reutiliza el tipo de modelo `ben` ya existente en Transformers.js, sin clase JS ni pipeline personalizado.

En la exportacion se introdujeron dos ajustes relevantes de ingenieria. Primero, cada capa de atencion procesa 2.048 y 2.053 queries por separado, atendiendo ambas grupos a las 4.101 keys y values, para evitar una limitacion de secuencias largas observada con ORT Web 1.31.1 en WASM (con un coste adicional en WebGPU de una llamada de atencion y una operacion de split y concatenacion por capa). Segundo, en FP32, Q8 y Q4 las ultimas capas de mascara se ejecutan en tres franjas solapadas con recorte de margenes antes de unirlas, lo que mantiene las entradas de convolucion por debajo de 128 MiB y evita un error de compilacion de shaders en adaptadores con limite de binding de buffer de almacenamiento de 128 MiB; los dos modelos de media precision ejecutan esas capas en una sola pasada.

Sobre el entrenamiento no hay informacion en la model card: no se detallan el numero de tokens o imagenes, la composicion del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables, por otra parte, a este tipo de modelo). Los datos de calibracion de la cuantizacion fueron 18 imagenes distintas, y la evaluacion de fidelidad se hizo sobre 13 fotos de desarrollo.

## Capacidades

- Eliminacion de fondo en imagenes: prediccion de mascara alfa suave para matting y recorte de primer plano.
- Separacion de primer plano y fondo con bordes suaves (alpha matting), apta para pelo, bordes finos y zonas semitransparentes.
- Seleccion interna de la mejor de tres mascaras candidatas dentro del grafo ONNX.
- Ejecucion en navegador con `@huggingface/transformers` mediante el pipeline estandar `background-removal`.
- Aceleracion por WebGPU (`device: 'webgpu'`) con blobs ONNX para GPU.
- Ejecucion en CPU del navegador con WebAssembly (`device: 'wasm'`).
- Compatibilidad entre backends: el mismo fichero Q8 funciona en WebGPU y en WASM.
- Reutilizacion del pipeline para procesar varias imagenes y liberacion de memoria con `dispose()`.
- No soporta tool calling, agentes, generacion de texto, vision general, audio ni otras modalidades.

## Casos de uso

- Herramientas web de recorte automatico: integracion del pipeline en una pagina en el navegador que devuelve un PNG con transparencia directamente en cliente, sin subir la imagen a un servidor, usando Q8 sobre WebGPU o WASM.
- Editor de imagenes en linea con matting suave: el modelo predice alfa suave, lo que permite componer el primer plano sobre fondos nuevos y ajustar el borde con los canales alfa antes de exportar.
- Fichas de producto en comercio electronico: eliminacion masiva del fondo para unificar fondos blancos o transparentes, procesando imagen a imagen dado que el batch y la resolucion estan fijos en 1 y 1024x1024.
- Retoque de retratos y avatares: generacion de recortes con borde fino para avatares y fotos de perfil, aprovechando la calidad de matting sobre pelo y bordes delicados.
- Aplicaciones de privacidad: procesamiento local en el dispositivo para generar stickers o recortes sin enviar fotos personales a terceros.
- Preprocesado en pipelines de vision: obtencion de mascaras alfa como paso previo a tareas como composicion, segmentacion aguas abajo o generacion de datos sinteticos.
- Demos y prototipos sin servidor de inferencia: pruebas de concepto con ONNX Runtime Web para validar UX de recorte antes de montar un backend dedicado.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo). Si publica una comparativa de fidelidad frente al generador FP32 original, medida sobre 13 fotos de desarrollo (sin mascaras de referencia, usadas para seleccionar los perfiles de cuantizacion):

| Perfil | IoU medio de mascara | Peor IoU de mascara | MAE de alfa |
|---|---:|---:|---:|
| FP16 | 99,923% | 99,151% | 0,000195 |
| Q8 G64 | 99,669% | 96,017% | 0,000864 |
| Mixed Q4 | 98,555% | 84,202% | 0,003948 |
| Mixed Q4F16 | 98,670% | 85,804% | 0,003607 |

Estas mediciones se hicieron con los grafos sin dividir en ONNX Runtime 1.32.0 nativo en CPU; los exports con backend compartido conservan los mismos pesos. En el retrato de ejemplo a resolucion completa, el cambio absoluto maximo respecto al perfil sin dividir fue inferior a 0,0000003 para los cinco exports en ONNX Runtime CPU nativo. El IoU se calcula con alfa mayor que 0,5 y el MAE de alfa es el error absoluto medio en valores de mascara suave.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: no se publica una cifra concreta; la model card advierte de que el pico de memoria puede superar el tamano de descarga. Como referencia de peso en disco: 414,51 MB (FP32), 207,27 MB (FP16), 113,20 MB (Q8), 88,99 MB (Q4) y 82,69 MB (Q4F16).
- GPU recomendadas: no se especifican modelos de GPU. La model card solo indica que FP16 y Q4F16 requieren un adaptador WebGPU con la caracteristica `shader-f16`.
- Compatibilidad con GPU de consumo: el perfil Q8 (113,20 MB) y el Q4/Q4F16 estan pensados para ejecucion en navegador, por lo que deberian caber en GPU integradas y de consumo que soporten WebGPU; no se aportan pruebas de tiempos ni de compatibilidad por modelo.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con ONNX Runtime Web sobre WebGPU o WASM; los propios ficheros ONNX son ejecutables con ONNX Runtime nativo. No hay referencias a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles; la model card no publica cifras.
- Notas operativas: una sola imagen por inferencia, resolucion y dimension de batch fijas; el pipeline reutilizable debe liberarse con `dispose()` tras la ultima imagen; WebGPU exige contexto seguro (HTTPS o localhost).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica comparacion documentada es interna al propio repositorio, entre los perfiles de precision (FP16, Q8 G64, Mixed Q4 y Mixed Q4F16) y frente al generador FP32 original de PramaLLC/BEN3.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEN3-ONNX (este) | no disponible | no aplica (imagen 1024x1024 fija) | Fidelidad frente a FP32 original: 99,923% IoU medio (FP16), 99,669% (Q8), 98,555% (Q4) | MIT | ONNX para Transformers.js |
| PramaLLC/BEN3 | no disponible | no disponible | Referencia FP32 de la comparativa anterior | MIT | Hugging Face |
| Otros modelos de eliminacion de fondo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance de la conversion: solo incluye el generador publico; la red de fusion propietaria de BEN3 queda fuera, por lo que el resultado no es identico al sistema completo de BackgroundErase.
- Resolucion y batch fijos: una imagen por inferencia y entrada de 1024x1024; no admite lotes ni resoluciones arbitrarias sin reescalado previo.
- Precision variable segun perfil: el peor caso de IoU cae al 84,202% en Mixed Q4 y al 85,804% en Q4F16, frente al 96,017% de Q8 y el 99,151% de FP16; la model card recomienda revisar escenas con mucha gente y bordes finos al elegir la precision.
- Dependencia de caracteristicas del backend: FP16 y Q4F16 requieren WebGPU con `shader-f16`; WASM puede promover operaciones de media precision internamente.
- Resultados dependientes del execution provider: la model card indica que los resultados pueden variar segun el ejecutor; las cifras de fidelidad se midieron en ONNX Runtime 1.32.0 nativo en CPU.
- Pico de memoria: puede superar el tamano de descarga del fichero ONNX.
- Workarounds con coste: la division de queries y de franjas de mascara evita errores de ORT Web 1.31.1, pero anade operaciones y puede reducir el rendimiento en WebGPU.
- Sesgos: no hay informacion sobre sesgos del modelo en la documentacion disponible.
- Riesgo de alucinacion: no aplica en sentido estricto al no generar texto; el equivalente seria una mascara incorrecta en escenas ambiguas o con fondos poco contrastados, no cuantificado en la ficha.
- Licencia: MIT tanto en la conversion como en el generador original, lo que permite uso comercial segun los terminos del upstream; conviene revisar la model card de PramaLLC/BEN3 para detalles de origen de los datos.
- Confiabilidad de la ficha: el repositorio registra 0 descargas y 0 likes en el momento de la consulta y es de creacion reciente, por lo que parece estar poco validado por la comunidad.

## Enlaces

- Repositorio ONNX: https://huggingface.co/onnx-community/BEN3-ONNX
- Modelo base: https://huggingface.co/PramaLLC/BEN3
- Generador publico (revision concreta): https://huggingface.co/PramaLLC/BEN3/tree/65375e59851e9ce58ca5033bfa44f4ff75aa00d5
- Pesos FP32: https://huggingface.co/onnx-community/BEN3-ONNX/blob/main/onnx/model.onnx
- Pesos FP16: https://huggingface.co/onnx-community/BEN3-ONNX/blob/main/onnx/model_fp16.onnx
- Pesos Q8: https://huggingface.co/onnx-community/BEN3-ONNX/blob/main/onnx/model_quantized.onnx
- Pesos Q4: https://huggingface.co/onnx-community/BEN3-ONNX/blob/main/onnx/model_q4.onnx
- Pesos Q4F16: https://huggingface.co/onnx-community/BEN3-ONNX/blob/main/onnx/model_q4f16.onnx
- Licencia: https://huggingface.co/onnx-community/BEN3-ONNX/blob/main/LICENSE
- Imagen de ejemplo del pipeline: https://huggingface.co/datasets/Xenova/transformers.js-docs/resolve/main/portrait-of-woman_small.jpg
