# Thelivu/Thelivu-750M

## Resumen
Thelivu-750M es un modelo base encoder-decoder de tipo Transformer desarrollado por Saravanan Arjuna Ravi (Thelivu), con 751.889.408 parametros y embeddings de entrada y salida compartidos. Fue preentrenado desde cero sobre prosa en ingles, codigo fuente y texto de linea de comandos, y su proposito principal es servir de base congelada sobre la que entrenar adaptadores LoRA en lugar de reentrenar modelos completos.

El modelo emplea un esquema de entrenamiento UL2 con una mezcla de denoisers, lo que le permite continuar texto, rellenar huecos cortos y reconstruir spans largos mediante tokens centinela. Su contexto es de 2.048 tokens de entrada y 2.048 de salida, y la arquitectura tiene 24 capas de encoder y 24 de decoder con d_model de 1.024. No esta ajustado a instrucciones ni es un modelo de chat: el comportamiento de tarea se anade mediante adaptadores LoRA, como un rango 16 sobre cada capa lineal que entrena 18.287.616 parametros (2,4 % del total).

Su relevancia actual radica en la combinacion de un tamano compacto, una exportacion int8 en ONNX pensada para ejecucion en dispositivo y en navegador, y un vocabulario SentencePiece de 33.728 piezas con byte fallback. El primer producto construido sobre el es EchoMeBetter, una extension de navegador que ejecuta adaptadores de reescritura de texto en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence), modelo base |
| Parametros totales | 751.889.408 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada y 2.048 tokens de salida |
| Tipos de cuantizacion | int8 (exportacion ONNX); checkpoint en fp32, entrenado en bf16 |
| Idiomas soportados | ingles, codigo fuente y texto de linea de comandos |
| Licencia | Thelivu License, Version 1.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
Thelivu-750M es un Transformer secuencial con un encoder bidireccional que lee la entrada completa antes de empezar a generar y un decoder que atiende al encoder mediante cross-attention en cada paso. Esta disposicion permite copiar literalmente fragmentos del texto de entrada, de modo que URLs, codigo, numeros y nombres se mantienen tal cual se escribieron. Las capas emplean RMSNorm en configuracion pre-norm, bias de posicion relativa con 32 buckets y distancia maxima de 128, y un feed-forward de 2.816 unidades con GELU con compuerta. El ancho del modelo es de 1.024 con 16 cabezas de 64 dimensiones.

El preentrenamiento se realizo desde cero con una mezcla de denoisers UL2, lo que habilita tres modos seleccionados mediante token de prefijo: `[S]` para continuar, `[R]` para rellenar spans cortos y `[X]` para reconstruir spans largos. En los modos `[R]` y `[X]` los huecos rellenados se marcan con tokens centinela `<extra_id_N>`. El checkpoint publicado corresponde al paso 90.000 de 90.000, descrito como el mejor de la ejecucion. No se indica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion practica del modelo es su diseno para adaptadores: un adaptador LoRA de rango 16 sobre cada capa lineal entrena 18.287.616 parametros (2,4 % del modelo) manteniendo los pesos base congelados. El tokenizador es SentencePiece con 33.728 piezas y byte fallback, e incluye un `token_map.json` con los identificadores de los tokens de modo y control.

## Capacidades
- Generacion de texto en modo continuacion (`[S]`), rellenado de spans cortos (`[R]`) y reconstruccion de spans largos (`[X]`).
- Copia literal de fragmentos de la entrada gracias al encoder bidireccional y la cross-attention, util para preservar URLs, codigo, numeros y nombres.
- Procesamiento de codigo fuente y texto de linea de comandos, presente en los datos de preentrenamiento.
- Capacidad de servir como base para adaptadores LoRA de tareas especificas, con entrenamiento de solo el 2,4 % de los parametros.
- Exportacion int8 en ONNX para inferencia en dispositivo y en navegador.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, ya que es un modelo base sin ajuste a instrucciones.
- Capacidades multilingues limitadas al ingles; el nombre Thelivu proviene del tamil, pero el entrenamiento declarado es solo en ingles.

## Casos de uso
- Reescritura de texto en el navegador: la extension EchoMeBetter ejecuta adaptadores de reescritura sobre la exportacion int8 en ONNX, aprovechando que el modelo cabe en dispositivo y no requiere servidor.
- Rellenado de plantillas y documentos: el modo `[R]` con tokens centinela `<extra_id_N>` permite completar huecos cortos en formularios, correos o contratos manteniendo intactos los campos que no deben cambiar.
- Autocompletado de codigo y comandos: el modelo fue preentrenado con codigo fuente y texto de linea de comandos, y el modo `[S]` puede continuar lineas o comandos respetando la sintaxis existente.
- Investigacion sobre modelos pequenos basados en adaptadores: el modelo sirve como banco de pruebas para estudiar LoRA de rango 16 sobre una base congelada de 752M parametros con un coste de entrenamiento reducido.
- Generacion aumentada con recuperacion en local: al copiar literalmente fragmentos de la entrada, puede usarse para insertar citas, referencias o pasajes recuperados dentro de un texto generado sin alterar su contenido.
- Normalizacion y limpieza de texto tecnico: la combinacion de encoder bidireccional y modo de reconstruccion permite reformatear bloques de codigo o registros de consola preservando valores y rutas exactas.
- Prototipado de funciones de transformacion de texto en entornos sin GPU: la exportacion ONNX int8 habilita ejecucion en CPU y en navegador para tareas de sustitucion y reescritura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: alrededor de 3 GB solo para pesos (751,9M parametros a 4 bytes), mas activaciones y cache; el tamano del repositorio es de 3,9 GB.
- VRAM estimada con la exportacion int8 en ONNX: aproximadamente 0,75 GB para pesos, adecuada para dispositivos con memoria limitada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar la version fp32; la version int8 esta pensada para CPU, dispositivo y navegador.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con `AutoModelForSeq2SeqLM` (ejemplo oficial en la model card), runtime ONNX para la exportacion int8, y text-generation-inference segun los tags del repositorio; no se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thelivu-750M | 751,9M | 2.048 entrada / 2.048 salida | Encoder-decoder base con UL2 | Thelivu License 1.0 | Hugging Face, ONNX int8 |
| T5-base | 220M | 512 | Encoder-decoder base | Apache 2.0 | Hugging Face |
| FLAN-T5-base | 250M | 512 | Encoder-decoder ajustado a instrucciones | Apache 2.0 | Hugging Face |
| UL2 (small) | ~250M | 512 | Encoder-decoder con mezcla de denoisers | Apache 2.0 | Hugging Face |

Frente a T5-base y FLAN-T5-base, Thelivu-750M triplica aproximadamente el numero de parametros y cuadruplica la ventana de contexto (2.048 frente a 512), pero no esta ajustado a instrucciones, por lo que no compite en tareas de seguimiento de ordenes sin un adaptador. Frente a UL2, comparte el esquema de denoisers pero con un vocabulario mayor (33.728 piezas) y una licencia propia mas restrictiva que Apache 2.0. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico.

## Limitaciones y advertencias
- Es un modelo base sin ajuste a instrucciones: no debe usarse como asistente ni para seguir ordenes sin un adaptador entrenado.
- Bajo decodificacion greedy puede entrar en bucles de repeticion; la model card recomienda fijar `no_repeat_ngram_size`.
- Entrenado unicamente en ingles, codigo y texto de linea de comandos; no hay soporte multilingue declarado.
- La licencia Thelivu License 1.0 es propia y distinta de las licencias abiertas habituales; deben revisarse sus terminos antes de cualquier uso comercial.
- Uso no previsto para decisiones criticas de seguridad, medicas, legales o financieras.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de error.
- El contexto esta limitado a 2.048 tokens de entrada y 2.048 de salida, insuficiente para documentos largos sin fragmentacion.
- El recuento de parametros del repositorio esta marcado como no verificado por Hugging Face; el dato de 751.889.408 proviene de la model card.
- El modelo es reciente (publicado en octubre de 2026) y cuenta con 507 descargas y 2 likes, por lo que la validacion comunitaria es escasa.

## Enlaces
- Hugging Face: https://huggingface.co/Thelivu/Thelivu-750M
- Informe tecnico: https://saravanan-a-r.github.io/Thelivu/
- Codigo fuente: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
