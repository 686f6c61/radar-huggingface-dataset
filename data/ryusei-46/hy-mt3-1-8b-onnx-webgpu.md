# ryusei-46/Hy-MT3-1.8B-ONNX-WebGPU

## Resumen

Hy-MT3-1.8B-ONNX-WebGPU es una distribucion del modelo de traduccion multilingue Hy-MT3-1.8B de Tencent, convertido a formato ONNX en cuantizacion int4 (q4f16) para su ejecucion en el navegador mediante transformers.js y WebGPU. El repositorio lo mantiene el usuario ryusei-46 y no introduce ninguna modificacion sobre los pesos: es una copia byte a byte de la conversion realizada por konstbet en el repositorio konstbet/Hy-MT3-1.8B-ONNX, fijada a un commit concreto para servir como fuente de descarga estable de una herramienta de doblaje de video en el navegador.

El modelo subyacente, tencent/Hy-MT3-1.8B, es un transformer denso de 1.800 millones de parametros especializado en traduccion automatica, con arquitectura hunyuan_v1_dense segun la etiqueta de transformers. Su interes practico reside en que permite ejecutar traduccion neuronal directamente en el cliente, sin servidor, lo que habilita casos de uso de privacidad y de bajo coste en aplicaciones web.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una conversion original, sino de un artefacto de distribucion (1,1 GB de pesos int4) pensado para un pipeline muy concreto. Cualquier evaluacion tecnica del modelo debe remitirse al modelo base de Tencent y a la conversion original de konstbet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta hunyuan_v1_dense) |
| Parametros totales | 1,8 mil millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 q4f16 (ONNX); el repo solo incluye model_q4f16.onnx |
| Idiomas soportados | no disponible (modelo base descrito como multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_q4f16.onnx + model_q4f16.onnx_data) para transformers.js/WebGPU |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-1.8B de Tencent es un transformer denso orientado a traduccion, identificado en los tags como hunyuan_v1_dense. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; estos datos deben consultarse en la model card del modelo original de Tencent.

La conversion a ONNX la realizo konstbet a partir de los pesos safetensors, generando un grafo int4 para ONNX Runtime GenAI y empaquetandolo para WebGPU. La innovacion tecnica relevante aqui no esta en el modelo sino en el formato: la cuantizacion q4f16 reduce el peso a aproximadamente 1,07 GB de datos externos mas un grafo de 369 KB, lo que hace viable la inferencia en el navegador. El adaptador WebGPU debe soportar la extension shader-f16, requisito imprescindible para que los calculos en media precision funcionen.

## Capacidades

- Traduccion automatica de texto entre idiomas, con el modelo base descrito como multilingue.
- Ejecucion integra en el navegador del cliente mediante transformers.js y WebGPU, sin backend.
- Interfaz de chat mediante chat_template incluido en tokenizer_config.json.
- Formato de prompt especifico de traduccion: instruccion del tipo "Translate the following text into German..." seguida de linea en blanco y el texto a traducir, con salida restringida al resultado traducido.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- El soporte multilingue concreto (lista de idiomas) no esta disponible.

## Casos de uso

- Doblaje de video en el navegador: es el caso de uso real para el que se publico este repositorio; la herramienta Media Tools de ryusei-46 carga los pesos fijados a este commit para traducir los subtitulos antes de la sintesis de voz, garantizando que la version del modelo no cambie entre despliegues.
- Traduccion de subtitulos en aplicaciones web sin servidor: al ejecutarse con WebGPU en el cliente, el texto del usuario no sale del navegador, lo que resulta adecuado para contenido sensible.
- Prototipado rapido de funciones de traduccion en frontend: transformers.js permite integrar el modelo en una aplicacion JavaScript con pocas lineas, sin montar infraestructura de inferencia.
- Extensiones de navegador para traduccion de paginas o fragmentos seleccionados: el tamano int4 (1,1 GB) es asumible como descarga opcional en una extension.
- Herramientas de accesibilidad en tiempo real: traduccion de transcripciones o chat en directo dentro del navegador, donde la latencia de red hacia un servidor externo seria un inconveniente.
- Demos y entornos educativos de traduccion neuronal: permite mostrar el funcionamiento de un modelo de traduccion sin GPU dedicada en servidor, usando unicamente el hardware del visitante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el peso int4 ocupa aproximadamente 1,07 GB, por lo que se necesita al menos ese espacio en memoria de GPU mas el overhead de activaciones y del runtime WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU y extension shader-f16; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano int4, aunque no hay confirmacion oficial de modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: transformers.js con WebGPU en navegador; el formato ONNX tambien podria ejecutarse con ONNX Runtime GenAI fuera del navegador, aunque no se documenta en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ryusei-46/Hy-MT3-1.8B-ONNX-WebGPU | 1,8 B | no disponible | ONNX int4 WebGPU | Apache 2.0 | Hugging Face |
| konstbet/Hy-MT3-1.8B-ONNX | 1,8 B | no disponible | ONNX (varias cuantizaciones) | Apache 2.0 | Hugging Face |
| tencent/Hy-MT3-1.8B | 1,8 B | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de traduccion de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo original: es una copia sin modificaciones de la conversion de konstbet, fijada a un commit. No debe citarse como trabajo propio ni como version oficial.
- Solo se incluye la cuantizacion q4f16; no hay pesos en otras precisiones en este repositorio.
- Requiere un navegador y GPU con WebGPU y soporte de shader-f16; sin esa extension la inferencia no funciona.
- El prompt debe seguir el formato exacto del chat template del modelo base; desviarse de el puede degradar la calidad de la traduccion.
- Riesgo de alucinacion y de traducciones incorrectas inherente al modelo base; no se documentan evaluaciones de calidad en este repositorio.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo original de Tencent por si imponen condiciones adicionales.
- El repositorio tiene un uso muy especifico (fuente fijada para una herramienta de doblaje); no se garantiza mantenimiento ni actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryusei-46/Hy-MT3-1.8B-ONNX-WebGPU
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Conversion original: https://huggingface.co/konstbet/Hy-MT3-1.8B-ONNX
- transformers.js: https://github.com/huggingface/transformers.js
- Herramienta de doblaje de video: https://media.tools.ryusei.io/video/dubbing
