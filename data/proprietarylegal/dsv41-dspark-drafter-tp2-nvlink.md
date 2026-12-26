# ProprietaryLegal/dsv41-dspark-drafter-tp2-nvlink

## Resumen

DeepSeek-V4.1-Flash TP2 DSpark drafter es un componente de *speculative decoding* (borrador remoto) para DeepSeek-V4.1-Flash, publicado por PLI Labs (Proprietary Legal Intelligence) bajo licencia Apache 2.0. No es un modelo generativo completo, sino un *drafter* que propone tokens que el modelo objetivo (DeepSeek-V4.1-Flash cuantizado en EXL3 a 2,75 bpw) verifica, acelerando la decodificacion. Esta variante reparte el drafter entre dos NVIDIA RTX 3090 unidas por puente NVLink (NV4) mediante paralelismo tensorial (`--tp 2`), manteniendo el mismo contrato de comunicacion (CONTRACT v1.8) que la version de una sola tarjeta.

El modelo esta marcado como **retirado** por su autor: forma parte de un *build* que ya no se ejecuta y se conserva como registro del metodo. Su sustituto recomendado para configuraciones de dos nodos DGX Spark es DGX 2X AmPLIfy. La relevancia tecnica esta en la implementacion de colectivos personalizados sobre NVLink (extension CUDA propia con *push* one-shot, *epoch flags*, doble buffer y palabra de error persistente) y en la precision de los resultados: las sumas parciales en fp32 son conmutativas, de modo que ambos rangos mantienen bits identicos. No se dispone de datos sobre arquitectura interna, parametros ni longitud de contexto del modelo; las etiquetas y la documentacion indican que se trata de un borrador asociado a DeepSeek-V4, sin especificar su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa para DeepSeek-V4.1-Flash; paralelismo tensorial en dos rangos (`--tp 2`) sobre NVLink. Cabecera y Markov con vocabulario particionado, atencion y `wq_b` con split de cabecera, `wo_a` con split de grupo, `wo_b` en paralelo por filas, expertos enrutados con split de canal y experto compartido en split columna/fila; embedding, mHC, normas, `wq_a`, `wkv`, anillo KV, enrutamiento y confianza replicados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No disponible en esta entrada; el banco de expertos enrutados usa EXL3 en `tp_size 2`. El modelo objetivo asociado se sirve en EXL3 a 2,75 bpw |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores verificados por recibo, identicos a los del worker de una sola tarjeta; formato concreto no disponible |

## Arquitectura y entrenamiento

El componente es un *drafter* de decodificacion especulativa, no un modelo base entrenado de forma autonoma. Su diseno divide el trabajo entre dos procesos de rango que comparten una copia de los estados de contexto replicados (embedding, mHC, normas, `wq_a`, `wkv`, anillo KV, enrutamiento y confianza) y reparten las partes costosas: la cabecera y la cadena de Markov se particionan por vocabulario con un intercambio de `argmax` en cada paso de Markov; la atencion y `wq_b` se dividen por cabeceras; `wo_a` por grupos; `wo_b` en paralelo por filas; y los expertos enrutados (banco EXL3 a `tp_size 2`) y el experto compartido se reparten por canales y por columna/fila respectivamente.

Los colectivos se implementan con una extension CUDA propia (`code/dspark/worker/p2p/`) que hace un *push* one-shot sobre NVLink con *epoch flags*, doble buffer y una palabra de error persistente en caso de *timeout*. Las sumas parciales se acumulan en fp32 y la suma es conmutativa, por lo que ambos rangos obtienen resultados bit a bit identicos. Las CUDA graphs de cada rango se capturan por separado y se reproducen en *lockstep*. El estado entre pares se asigna fuera del asignador de segmentos expandibles de Torch, cada punto de captura usa un *stream* del dispositivo correcto, los fallos del par se replican, los intercambios exitosos esperan acuses de consumo y un contexto CUDA envenenado rechaza su reutilizacion. Hay una extension precompilada que elimina la compilacion del arranque del worker. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO para este componente.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre DeepSeek-V4.1-Flash (el modelo objetivo verifica las propuestas).
- Ejecucion en configuracion de dos GPU con paralelismo tensorial `--tp 2` sobre NVLink con acceso entre pares habilitado.
- Mantenimiento de un contrato de comunicacion estable (CONTRACT v1.8, mismo puerto que la version de una tarjeta) que permite sustituir la unidad worker sin modificar el cliente del lado Spark.
- Precision determinista entre rangos: sumas parciales en fp32 con resultado bit a bit identico en ambos rangos.
- Captura y reproduccion de CUDA graphs en lockstep por rango.
- Gestion de fallos: replicacion de fallos entre pares, acuses de consumo, palabra de error persistente y rechazo de contexto CUDA envenenado.
- Extraccion de codigo fuente como dominio principal (etiqueta `source-code`).
- Capacidades de tool calling, agentes, reasoning, vision o audio: no disponibles (el componente es un drafter, no un asistente general).

## Casos de uso

- Aceleracion de inferencia de DeepSeek-V4.1-Flash en produccion: usar el par de RTX 3090 como borrador remoto mientras el modelo objetivo cuantizado en EXL3 (2,75 bpw) se sirve en dos nodos DGX Spark GB10, reduciendo el tiempo de borrador por ronda de decodificacion.
- Despliegues con requisito de determinismo: el esquema de sumas parciales en fp32 y la conmutatividad garantizan resultados bit a bit identicos en ambos rangos, util si necesitas reproducibilidad entre ejecuciones de verificacion.
- Integracion sobre un despliegue ya calificado de una sola tarjeta: si ya dispones de un drafter remoto de una RTX 3090 validado y aparece una pareja con puente NVLink, el contrato de comunicacion v1.8 permite cambiar el worker sin tocar el cliente Spark.
- Recuperacion ante fallos del par: el componente implementa replicacion de errores, *ack* de consumo y rechazo de contexto CUDA envenenado, permitiendo reiniciar de forma controlada en un pipeline con supervision.
- Investigacion sobre colectivos CUDA de baja latencia: la extension de `push` one-shot con *epoch flags* y doble buffer se puede estudiar como referencia para implementar intercambios entre pares en NVLink en otros borradores.
- Reproduccion de mediciones controladas en banco de pruebas: el arnes de medicion y el informe de proyecto permiten replicar comparativas entre worker de una y dos tarjetas en el mismo hardware (dos DGX Spark GB10).
- Extensibilidad hacia el build vigente: para entornos de dos DGX Spark, el autor recomienda migrar a DGX 2X AmPLIfy; este caso de uso es el de referencia tecnica y comparativa, no el de despliegue productivo.

## Benchmarks y rendimiento

La model card describe comparativas controladas entre un worker de una RTX 3090 y la pareja NVLinked en dos DGX Spark GB10 (fecha 2026-10-23), con la configuracion EXL3 2,75 bpw, borrado remoto en modo capacity, Engram remoto y KV de objetivo ampliada. Sin embargo, los valores numericos de esas tablas no aparecen en la informacion disponible (la transcripcion se corta antes de los resultados).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dos NVIDIA RTX 3090 con puente NV4, con acceso entre pares habilitado.
- Entorno verificado de PyTorch, CUDA y exllamav3; extension CUDA precompilada (elimina la compilacion en el arranque del worker).
- Objetivo: dos nodos DGX Spark (GB10) con cliente remoto en modo capacity y un host x86 de *offload*. No se requiere cambio de overlay en el objetivo para seleccionar TP2.
- Necesidad de alimentacion y refrigeracion sostenidas para la pareja de tarjetas.
- Rendimiento solo por PCIe: no calificado por las pruebas del autor.
- VRAM estimada por tarjeta: no disponible; la model card pide provisionar memoria segun las observaciones por tarjeta posteriores y no solo segun el tamano del checkpoint empaquetado.
- Opciones de despliegue: libreria vllm con el worker remoto especifico; no se documenta soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion. La card indica que la ganancia medida del worker es mayor que la ganancia del motor, porque el drafter remoto ocupa solo parte de la ronda de decodificacion del objetivo, y que el proxy asincrono de proceso solapa mas del resto de la ronda.

## Comparativa con modelos similares

| Modelo / variante | Tarjetas | Paralelismo | Contrato de comunicacion | Licencia | Estado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash TP2 DSpark drafter (esta entrada) | 2x RTX 3090 + NVLink NV4 | TP2 | CONTRACT v1.8 | Apache 2.0 | Retirado |
| Drafter remoto DSpark de una RTX 3090 (linea base) | 1x RTX 3090 | no | CONTRACT v1.8 | no disponible en esta ficha | Linea base de comparacion |
| DGX 2X AmPLIfy (DeepSeek-V4.1-Flash EXL3, 2x DGX Spark TP2) | 2x DGX Spark GB10 | TP2 | no disponible | no disponible en esta ficha | Recomendado por el autor |
| DGX sPLIce (2x DGX Spark + 2x RTX 3090 drafter x86 offload) | 2x DGX Spark + 2x RTX 3090 | no disponible | no disponible | no disponible en esta ficha | Variante relacionada |

La comparativa se limita a variantes del mismo metodo publicadas por el mismo autor: no se dispone de modelos alternativos comparables con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Componente **retirado**: el autor indica que forma parte de un build que ya no se ejecuta y solo se conserva como registro del metodo.
- No es un modelo autonomo: requiere DeepSeek-V4.1-Flash como objetivo y una infraestructura remota (dos DGX Spark GB10 y host x86 de offload) para operar como se describe.
- Requiere puente NVLink NV4 y acceso entre pares habilitados: el rendimiento por PCIe no esta calificado.
- Requiere la misma huella de tensores del drafter verificados por recibo que el worker de una tarjeta y un entorno concreto de PyTorch/CUDA/exllamav3 probado; no hay garantia en otras combinaciones.
- Un exito en la bateria de pruebas de CPU no califica el ordenamiento entre pares, la reproduccion de CUDA graphs ni el manejo de fallos persistentes en hardware.
- La memoria por tarjeta debe provisionarse segun observaciones reales, no solo por el tamano del checkpoint empaquetado.
- Consume una GPU adicional: no debe usarse si esa segunda tarjeta tiene otro uso, o si la pareja no puede sostener la alimentacion y la refrigeracion.
- Sin informacion sobre idiomas, sesgos, riesgo de alucinacion o contexto maximo del drafter.
- Conviene cualificar la extension precompilada, la imagen, los pesos y la calibracion de coste exactos que se vayan a servir.
- La licencia Apache 2.0 permite uso comercial del componente; las condiciones del modelo objetivo o de los pesos asociados deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-dspark-drafter-tp2-nvlink
- Codigo y documentacion (GitHub): https://github.com/ProprietaryLegal/dsv41-dspark-drafter-tp2-nvlink
- Build vigente (DGX 2X AmPLIfy): https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Variante DGX sPLIce (GitHub): https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Coleccion completa: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Archivo fuente del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Arnes de medicion: https://github.com/ProprietaryLegal/dsv41-window-harness
- Borrado con muestreo: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe de proyecto del 27 de octubre: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- Modelo objetivo cuantizado (EXL3 2,75 bpw): https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
