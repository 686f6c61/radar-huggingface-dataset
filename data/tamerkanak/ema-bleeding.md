# tamerkanak/ema-bleeding

## Resumen

EMA Bleeding es un port independiente del modelo de síntesis de voz en turco EMA Lightning (desarrollado por Canberk Aslan) en forma de programa escrito en Blood que ejecuta la inferencia sobre CPU sin depender de Python ni de PyTorch. El repositorio de Hugging Face `tamerkanak/ema-bleeding` contiene los pesos originales de EMA Lightning en formato safetensors, con 8,6 millones de parametros en precision completa (float32) y sin cuantizacion alguna; la relación con el modelo base se etiqueta como "quantized" en la plataforma, pero el autor aclara que se trata de una conversion de formato, no de una cuantizacion real.

El modelo resuelve el problema de ejecutar TTS neural en turco en entornos con recursos muy limitados: segun las mediciones del autor, en un portatil de 2017 con 4 hilos consigue 27,8 veces tiempo real frente a las 7,0 veces de la version PyTorch, con 62 MB de memoria pico frente a 433 MB, 76 ms hasta el primer sonido (frente a 247 ms) y 0,08 s de arranque (frente a 4,6 s). Es relevante para desarrolladores que necesitan TTS en turco embebido en dispositivos sin GPU, pipelines de audio de baja latencia o aplicaciones de escritorio ligeras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para TTS (detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 8,6 millones (337 tensores en float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en float32 sin cuantizar) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ema-lightning.safetensors, SHA-256 576774de3f5f0228af6010247e969afda4604e00fe4b9162712161b9e29f37d9) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (transformer, VITS, flujo acustico o vocoder), solo que produce audio a partir de texto en turco y que el port ha reordenado algunos ejes y plegado la normalizacion de pesos en los 337 tensores float32. Los pesos provienen de los ficheros `ema.pt` y `decoder.pt` del repositorio original en la revision `1ff3873` del modelo base.

No se dispone de datos sobre el conjunto de entrenamiento (numero de tokens, horas de audio, composicion del dataset), el uso de tecnicas como RLHF/DPO ni innovaciones en decodificacion. La contribucion principal del port es de ingenieria: eliminar la dependencia de Python y PyTorch mediante una implementacion en el lenguaje Blood que ejecuta los mismos pesos en CPU con multiples hilos.

## Capacidades

- Sintesis de voz (text-to-speech) en turco a partir de texto de entrada.
- Salida en audio WAV, con un comando de consola que acepta texto y genera el fichero (`./ema-bleeding -o merhaba.wav "..."`).
- Inferencia sobre CPU con multiples hilos (mediciones con 4 hilos).
- Facilidad de integracion: los pesos se pueden cargar desde una API de Blood (`ema.Voice.open` y `voice.say`).
- Ejecucion en Windows, Linux y macOS mediante binarios precompilados en releases.
- No se indica soporte de tool calling, control de estilo, clonacion de voz ni otros idiomas distintos del turco.

## Casos de uso

- Avisos de voz en tiempo real en aplicaciones de escritorio o sistemas embebidos: la latencia de 76 ms hasta el primer sonido y 0,08 s de arranque permiten iniciar la locucion practicamente al recibir un evento (notificaciones, alertas, mensajes de confirmacion).
- Telefonia o mensajeria automatizada en turco: el modelo se usa para leer mensajes dinamicos como confirmaciones de pedidos, importes y fechas; la CPU como unico requisito abarata el despliegue.
- Locucion offline en dispositivos sin GPU: con 62 MB de memoria pico cabe en Raspberry Pi o portatiles modestos, util para kits educativos, puntos de informacion o quioscos en entornos turco-parlantes.
- Lectura de noticias o articulos en lote: el rendimiento de 27,8 veces tiempo real (mas de 27 segundos de audio por segundo de computo) permite procesar volumenes altos de texto en un servidor sin GPU.
- Prototipado y pruebas de accesibilidad: la ausencia de dependencias Python simplifica pipelines reproducibles y despliegues contenerizados minimos.
- Integracion en aplicaciones Blood o Rust: el propio motor expone una API de voz, adecuada para proyectos que ya usen el mismo ecosistema.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a la implementacion PyTorch (ema-lightning 1.3.0) en un portatil de 2017 con 4 hilos, procesando una frase cada vez:

| Metrica | ema-lightning 1.3.0 (PyTorch) | ema-bleeding |
|---|---|---|
| Velocidad | 7,0x tiempo real | 27,8x tiempo real |
| Primer sonido en streaming | 247 ms | 76 ms |
| Tiempo de CPU por segundo de audio | 544 ms | 118 ms |
| Memoria pico | 433 MB | 62 MB |
| Tiempo de arranque | 4,6 s | 0,08 s |

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, comparativas dentro de benchmarks estandar como MMLU o GSM8K, que no aplican a TTS) en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB. El modelo no requiere GPU; se ejecuta en CPU.
- Memoria RAM: aproximadamente 62 MB en el pico de uso, segun las mediciones del autor.
- CPU: probado en un portatil de 2017 con 4 hilos; no se indican minimos oficiales.
- GPU recomendadas: ninguna; no se documenta soporte de aceleracion por GPU.
- Despliegue: binarios para Windows, Linux y macOS en las releases del repositorio de GitHub; puede compilarse desde fuentes y usarse como paquete dentro de programas escritos en Blood.
- Latencia y throughput: 76 ms hasta el primer sonido, 27,8x tiempo real y 118 ms de CPU por segundo de audio en el hardware de prueba; el rendimiento escalara con el numero de hilos y la CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Ejecucion | Disponibilidad |
|---|---|---|---|---|---|
| EMA Bleeding (este repositorio) | 8,6 M | Turco | Apache 2.0 | CPU, binario nativo | Pesos en Hugging Face, binarios en GitHub |
| EMA Lightning 1.3.0 (modelo base) | 8,6 M | Turco | Apache 2.0 | CPU/GPU via PyTorch, 7,0x tiempo real | Hugging Face y GitHub |
| Otras alternativas TTS en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada; la unica referencia directa es su propio modelo base.

## Limitaciones y advertencias

- Solo soporta turco; no hay evidencia de manejo de texto en otros idiomas.
- La voz es sintetica; el autor recomienda indicar explicitamente este hecho en cualquier contexto donde el oyente pueda confundirla con una grabacion real.
- La documentacion no cubre el comportamiento ante numeros, abreviaturas o simbolos no turcos mas alla de los ejemplos de la model card (fechas, importes).
- No hay datos sobre sesgos, degradacion en textos largos o robustez fuera del dominio de las muestras publicadas.
- La etiqueta "quantized" en Hugging Face es una clasificacion automatica de la plataforma; los pesos estan a precision completa (float32), lo que implica mayor tamano de fichero que una version cuantizada.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un port no oficial conviene verificar tambien las condiciones del proyecto original EMA Lightning en caso de redistribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de los resultados publicados.

## Enlaces

- Repositorio Hugging Face del port: https://huggingface.co/tamerkanak/ema-bleeding
- Repositorio GitHub del port: https://github.com/tamerkanak/ema-bleeding
- Mediciones de rendimiento: https://github.com/tamerkanak/ema-bleeding/blob/main/docs/benchmarks.md
- Releases con binarios: https://github.com/tamerkanak/ema-bleeding/releases/latest
- Script de conversion: https://github.com/tamerkanak/ema-bleeding/blob/main/tools/convert.py
- README en turco: https://github.com/tamerkanak/ema-bleeding/blob/main/README.tr.md
- Lenguaje Blood: https://github.com/anomalyco/blood
- Modelo base EMA Lightning (Hugging Face): https://huggingface.co/canberkkkkkk/ema-lightning
- Revision de pesos origen: https://huggingface.co/canberkkkkkk/ema-lightning/tree/1ff3873991abec587ec6fc68e95df4e72b9d297a
- Codigo fuente de EMA Lightning: https://github.com/canberk7/ema-lightning
