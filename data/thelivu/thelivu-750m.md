# Thelivu/Thelivu-750M

## Resumen

Thelivu-750M es un modelo base encoder-decoder tipo Transformer de 752 millones de parametros (751.889.408, con embeddings de entrada y salida atados), desarrollado por Saravanan Arjuna Ravi bajo la organizacion Thelivu. Su proposito principal no es funcionar como asistente conversacional, sino servir como fundamento congelado sobre el que se anaden adaptadores LoRA: un adaptador de rango 16 en cada capa lineal entrena 18.287.616 parametros (2,4 % del total) sin modificar los pesos base.

La arquitectura sigue un esquema T5/UL2 con 24 capas de encoder y 24 de decoder, ancho d_model de 1.024, 16 cabezas de 64 dimensiones, feed-forward de 2.816 con GELU con compuerta, RMSNorm en pre-norm y sesgo de posicion relativa con 32 buckets y distancia maxima 128. Se entreno desde cero con una mezcla de denoisers UL2 sobre prosa en ingles, codigo fuente y texto de linea de comandos, lo que le permite continuar texto, rellenar huecos cortos y reconstruir fragmentos largos mediante los tokens de modo `[S]`, `[R]` y `[X]`.

Su relevancia actual radica en el enfoque de despliegue: el repositorio incluye un export ONNX en int8 para inferencia en dispositivo y en navegador, ademas de un decoder dividido (`onnx/split/`) que reparte la ejecucion entre cliente y servidor. La primera aplicacion publicada sobre el modelo es EchoMeBetter, una extension de navegador que ejecuta adaptadores de reescritura de texto localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence), entrenado con mezcla de denoisers UL2 |
| Parametros totales | 751.889.408 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada y 2.048 tokens de salida |
| Tipos de cuantizacion | int8 (export ONNX); checkpoint base en fp32, entrenado en bf16 mixed precision |
| Idiomas soportados | Ingles, codigo fuente y texto de linea de comandos |
| Licencia | Thelivu License, Version 1.0 (license_name: thelivu-license-1.0) |
| Formato de pesos | safetensors, ONNX (int8), tokenizer SentencePiece (`spm.model`) |
| Capas | 24 encoder + 24 decoder |
| Dimension del modelo | d_model 1.024, 16 cabezas x 64, feed-forward 2.816 (GELU con compuerta) |
| Normalizacion y posiciones | RMSNorm (pre-norm), sesgo de posicion relativa, 32 buckets, distancia maxima 128 |
| Vocabulario | 33.728 piezas SentencePiece con byte fallback |
| Checkpoint | Paso 90.000 de 90.000 (el mejor de la ejecucion) |
| Fecha de publicacion | Octubre de 2026 |
| Tamano del repositorio | 4,3 GB |

## Arquitectura y entrenamiento

Thelivu-750M es un Transformer sequence-to-sequence con encoder bidireccional y decoder autorregresivo con cross-attention. El encoder lee la secuencia completa antes de iniciar la generacion, de modo que el decoder puede copiar literalmente fragmentos del texto de entrada en tareas de transformacion: URLs, codigo, numeros y nombres se preservan tal cual. El tokenizador es SentencePiece con 33.728 piezas y byte fallback, y la entrada se prefija con un token de modo que selecciona el comportamiento: `[S]` para continuar, `[R]` para rellenar huecos cortos y `[X]` para reconstruir huecos largos. En los modos `[R]` y `[X]` los fragmentos rellenados se marcan con centinelas `<extra_id_N>`.

El entrenamiento se realizo desde cero con una mezcla de denoisers UL2 sobre prosa en ingles, codigo fuente y texto de linea de comandos, en precision mixta bf16, hasta el paso 90.000 (el checkpoint publicado es el mejor de la ejecucion). No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; el modelo es explicitamente un base model sin instruction tuning. La innovacion principal del proyecto no es arquitectonica sino de flujo de trabajo: el modelo se entrena una vez y cada nueva capacidad se incorpora como adaptador LoRA de rango 16 sobre todas las capas lineales (18.287.616 parametros entrenables, 2,4 % del total) con los pesos base congelados. El repositorio incluye ademas un export ONNX int8 y una variante de decoder dividido en parte cliente y parte servidor para ejecucion hibrida entre dispositivo y servidor.

## Capacidades

- Generacion de texto y continuacion de secuencias mediante el modo `[S]`.
- Relleno de huecos cortos (`[R]`) y reconstruccion de fragmentos largos (`[X]`) con centinelas `<extra_id_N>`.
- Copia literal de fragmentos de la entrada gracias al encoder bidireccional y la cross-attention, util para preservar URLs, codigo, numeros y nombres.
- Procesamiento de codigo fuente y texto de linea de comandos, presente en el corpus de entrenamiento.
- Capacidad de recibir adaptadores LoRA y adapters como mecanismo principal para anadir tareas (por ejemplo, reescritura de texto en EchoMeBetter).
- Inferencia en dispositivo y en navegador mediante el export ONNX int8.
- Inferencia hibrida cliente-servidor mediante el decoder dividido (`onnx/split/`).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido: es un modelo base sin instruction tuning.
- Capacidad multilingue limitada al ingles; no se documentan otros idiomas.

## Casos de uso

- Reescritura de texto en el navegador: la extension EchoMeBetter ejecuta los adaptadores de reescritura de Thelivu sobre el export ONNX int8 en el dispositivo del usuario, sin enviar el texto a un servidor, lo que reduce latencia y coste de infraestructura.
- Relleno de plantillas y documentos: con el modo `[R]` el modelo completa huecos cortos en formularios, correos o plantillas manteniendo intactos los campos fijos (nombres, importes, URLs) gracias a la copia literal del encoder.
- Autocompletado de codigo y comandos: el modelo se entreno con codigo fuente y texto de linea de comandos, por lo que el modo `[S]` sirve para continuar lineas de shell o fragmentos de codigo en herramientas de edicion.
- Investigacion sobre modelos compactos con adaptadores: el modelo permite estudiar el coste y el rendimiento de adaptadores LoRA de rango 16 (2,4 % de parametros entrenables) sobre un backbone congelado de 752M en un entorno de un solo nodo.
- Despliegue hibrido cliente-servidor: el decoder dividido de `onnx/split/` permite ejecutar la mayor parte de la decodificacion en el dispositivo del usuario y delegar una porcion pequena en el servidor, util para privacidad parcial y control de costes.
- Generacion aumentada con recuperacion en local: al ejecutarse en navegador o dispositivo, el modelo puede transformar o resumir el texto recuperado de un indice local sin salida de datos a terceros.
- Prototipado rapido de tareas de transformacion de texto: para tareas de reescritura, normalizacion o reformateo de texto en ingles, se entrena un adaptador pequeno en lugar de ajustar el modelo completo, lo que abarata la iteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en fp32 ocupa aproximadamente 3 GB de pesos (752M parametros x 4 bytes); el export ONNX int8 reduce los pesos a aproximadamente 0,75 GB. No se dispone de mediciones oficiales de memoria pico con cache KV para 2.048 tokens.
- GPU recomendadas: no se documentan GPU concretas en la informacion disponible. Por tamano, el modelo en fp32 cabe en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); la variante int8 esta pensada para ejecucion en dispositivo y navegador.
- Cabe en GPU de consumo: si, en el rango de 8 GB de VRAM o superior con el checkpoint fp32; el export int8 esta orientado a entornos aun mas restringidos.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), ONNX Runtime para el export int8, entornos de navegador y dispositivo para la variante ONNX, y despliegue hibrido cliente-servidor con `onnx/split/`. El tag `text-generation-inference` aparece en los metadatos de Hugging Face, pero no se documenta una configuracion TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Thelivu-750M | 751.889.408 | 2.048 in / 2.048 out | Ingles, codigo, shell | Thelivu License 1.0 | Base model con enfoque en adaptadores LoRA y ONNX int8 |
| T5-base | ~220M | 512 | Ingles | Apache 2.0 | Referencia clasica encoder-decoder; contexto menor |
| FLAN-T5-base | ~250M | 512 | Ingles | Apache 2.0 | Variante instruction-tuned de T5; Thelivu no es instruction-tuned |
| UL2 | ~20B (versiones grandes) | 512 | Ingles | Apache 2.0 | Inspiracion del esquema de denoisers; mucho mayor |

La comparacion con T5 y FLAN-T5 se ofrece como referencia de categoria (encoder-decoder de tamano medio en ingles); no se dispone de benchmarks que permitan comparar rendimiento numerico entre Thelivu-750M y estos modelos.

## Limitaciones y advertencias

- Es un base model sin instruction tuning: no debe usarse como asistente ni para seguir instrucciones sin un adaptador entrenado al efecto.
- Bajo decodificacion greedy puede caer en repeticiones; la model card recomienda `no_repeat_ngram_size=3` y decodificacion determinista en los ejemplos.
- Solo soporta ingles, codigo y texto de linea de comandos; no se documentan capacidades en otros idiomas.
- Ventana de contexto limitada a 2.048 tokens de entrada y 2.048 de salida.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Uso no previsto explicitamente por el autor: decisiones criticas de seguridad, medicas, legales o financieras, y cualquier uso fuera de los terminos de la licencia.
- La licencia Thelivu License 1.0 es una licencia propia (`license: other`); las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el archivo LICENSE del repositorio.
- El tamano del repositorio (4,3 GB) incluye checkpoint fp32, export ONNX int8, decoder dividido y tokenizer; conviene descargar solo los patrones necesarios como muestra el ejemplo de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Thelivu/Thelivu-750M
- Informe tecnico: https://saravanan-a-r.github.io/Thelivu/
- Codigo fuente (GitHub): https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
