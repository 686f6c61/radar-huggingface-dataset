# yosagi/sarashina2.2-0.5b-logprob-onnx-int8

## Resumen

`yosagi/sarashina2.2-0.5b-logprob-onnx-int8` es una conversion a ONNX en precision de 8 bits del modelo Sarashina2.2-0.5B de SB Intuitions, realizada por el usuario yosagi. A diferencia de una conversion convencional, la salida se ha modificado para que el modelo no devuelva logits sobre todo el vocabulario, sino unicamente la log-probabilidad de tokens concretos en posiciones concretas de la secuencia. El resultado es un modelo de puntuacion de frases, no un generador de texto.

La motivacion practica es comparar varias frases que solo difieren en una parte y decidir cual resulta mas natural, un patron habitual en la deteccion de errores de reconocimiento automatico del habla (por ejemplo, distinguir entre dos transcripciones candidatas). Para ello se exponen entradas adicionales (`pick`, `target` y una matriz `bias`) que permiten evaluar en una sola pasada varias frases que comparten prefijo sin duplicar el calculo de la parte comun. Se ha eliminado la cache KV.

Es relevante porque demuestra un patron poco comun: reutilizar los pesos de un LLM pequeno (0,5B) como puntuador discriminativo exportado a ONNX int8, ejecutable en CPU via `onnxruntime` y en GPU/WebGPU via `onnxruntime-ep-webgpu`, con un tamano de repo de 1,0 GB y licencia MIT. No esta pensado para generacion de texto ni para cargarse con `transformers` u `onnxruntime-genai`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Sarashina2.2-0.5B, adaptado a puntuacion de log-probabilidades (sin cache KV) |
| Parametros totales | 0,5B (modelo base `sbintuitions/sarashina2.2-0.5b`) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la entrada se define por numero de tokens S, sin limite publicado) |
| Tipos de cuantizacion | int8 (conversion ONNX con el builder de `onnxruntime-genai` 0.20.0, orientada a WebGPU) |
| Idiomas soportados | japones (`ja`), ingles (`en`) |
| Licencia | MIT (Copyright (c) 2025 SB Intuitions) |
| Formato de pesos | ONNX (`model.onnx`) + `tokenizer.model` (SentencePiece) |

Entradas y salidas segun la model card (S = numero de tokens, N = numero de posiciones a puntuar, batch size 1):

| Tensor | Tipo | Forma | Contenido |
|---|---|---|---|
| `input_ids` | int64 | [1, S] | Tokens de entrada |
| `attention_mask` | int64 | [1, S] | Todos a 1 |
| `position_ids` | int64 | [1, S] | Posicion de cada token en la frase |
| `bias` | float16 | [1, 1, S, S] | 0 si el token es visible, minimo de float16 si no lo es; los tokens posteriores se enmascaran dentro del modelo |
| `pick` | int64 | [N] | Posiciones cuya probabilidad se quiere |
| `target` | int64 | [N] | Token que sigue a cada posicion de `pick` |
| `logprob` (salida) | float32 | [N, 1] | Log-probabilidad en logaritmo natural |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/sarashina2.2-0.5b` (revision `5fb086c49f49824cfc93f09cc4ed5cd5917bef3d`) y se convierte a ONNX con el builder de `onnxruntime-genai` 0.20.0 en int8, con destino WebGPU. Sobre esa base se modifican tres aspectos del grafo: la salida pasa de logits de vocabulario completo a log-probabilidades de pares (posicion, token objetivo); la mascara de atencion se expresa como matriz `bias` en float16 que permite definir por pares que tokens pueden referenciarse entre si, de modo que varias frases con prefijo comun se evaluan en una sola pasada sin recalcular la parte compartida; y se elimina la cache KV, ya que el uso previsto es de una sola pasada completa.

No se ha realizado ningun entrenamiento adicional ni ajuste fino: es exclusivamente una transformacion de formato y de interfaz. El `tokenizer.model` es identico al del modelo original. La model card indica que tanto el script de conversion como la propia model card se elaboraron con Claude Opus 5.6 (Anthropic), y que la conversion no proviene de SB Intuitions.

## Capacidades

- Puntuacion de frases: devuelve la log-probabilidad (logaritmo natural) de tokens concretos en posiciones concretas, sumables para obtener la puntuacion total de una frase.
- Comparacion de frases casi identicas: gracias a `pick`, `target` y `bias`, puede puntuar varias variantes que difieren solo en un tramo en una unica inferencia, sin duplicar el prefijo comun.
- Deteccion de errores en transcripciones: comparar candidatos de ASR y elegir el mas probable.
- Enmascaramiento arbitrario por pares: el campo `bias` permite controlar que tokens pueden atender a cuales.
- Idiomas: japones e ingles.
- Ejecucion en CPU con `onnxruntime` (`CPUExecutionProvider`) y en GPU via `onnxruntime-ep-webgpu`.
- No genera texto: la interfaz de salida esta recortada al calculo de log-probabilidades.
- No incluye tool calling, modo "thinking", vision, audio ni capacidades de agente.

## Casos de uso

- Correccion de transcripciones ASR: dado un n-best de hipotesis que difieren en un tramo (por ejemplo, una palabra o un caracter kanji), puntuar cada variante y seleccionar la de mayor log-probabilidad; el modelo esta disenado explicitamente para este escenario en japones.
- Re-ranking de traducciones automaticas: evaluar varias traducciones candidatas al japones o al ingles y reordenarlas segun su log-probabilidad, aprovechando que las variantes que comparten prefijo se calculan una sola vez.
- Deteccion de errores tipograficos u homofonos: comparar una frase original con variantes corregidas ("kaigyo" frente al error "kaiyo" en el ejemplo de la model card) y decidir cual es mas natural.
- Filtrado de texto generado en pipelines de datos: usar la log-probabilidad media por token como criterio de calidad para descartar frases degeneradas o incoherentes antes de entrenar otros modelos.
- Verificacion de normalizacion de texto en preprocesado: evaluar formas normalizadas frente a formas originales (numeros, unidades, furigana) y elegir la variante mas probable.
- Puntuacion de hipotesis en busqueda / generacion restringida: como funcion de coste para elecciones locales en decodificacion de sistemas propios, aunque no puede usarse como generador autonomo.
- Servicio ligero en navegador: al ser ONNX int8 con soporte WebGPU, puede ejecutar la puntuacion en cliente sin backend dedicado, util para interfaces de comprobacion de escritura en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,0 GB en disco (pesos ONNX int8 mas tokenizer); no se ha publicado el desglose por tensor ni la memoria en ejecucion. Con 0,5B parametros en int8, la carga de pesos rondaria los 0,5 GB, a lo que se suman las activaciones y la matriz `bias` de forma [1, 1, S, S] en float16, que crece de forma cuadratica con S y es el factor dominante en secuencias largas.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo se ha convertido con destino WebGPU, y la model card menciona `onnxruntime-ep-webgpu` para GPU.
- Cabe en GPU de consumo: para el calculo de pesos si, al tratarse de un modelo de 0,5B en int8; no se especifican modelos concretos de GPU soportados.
- Opciones de despliegue: `onnxruntime` (CPU con `CPUExecutionProvider`) y `onnxruntime-ep-webgpu` para GPU/WebGPU, con tokenizador SentencePiece (`sentencepiece.SentencePieceProcessor`). No es compatible con `transformers` ni con `onnxruntime-genai`, segun la model card.
- Latencia y throughput estimados: no disponible. Notese que el batch size es fijo a 1 y que no existe cache KV, por lo que cada puntuacion implica una pasada completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yosagi/sarashina2.2-0.5b-logprob-onnx-int8` | 0,5B | no disponible | ONNX int8 (S=sin cache KV, batch 1) | MIT | Hugging Face |
| `sbintuitions/sarashina2.2-0.5b` (modelo base) | 0,5B | no disponible | no disponible | MIT | Hugging Face |
| Otros puntuadores de frases de ~0,5B en ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con su propio modelo base: comparten pesos, tokenizador y licencia MIT, pero el modelo base genera texto y expone logits sobre el vocabulario completo, mientras que esta conversion solo calcula log-probabilidades de tokens seleccionados y admite evaluar variantes con prefijo comun en una sola pasada. No se dispone de datos de otros puntuadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No sirve para generar texto: la salida esta recortada a log-probabilidades y la interfaz de entrada ha cambiado.
- No carga con `transformers` ni con `onnxruntime-genai`; hay que invocarlo directamente con `onnxruntime` o `onnxruntime-ep-webgpu`.
- Batch size fijo a 1 y sin cache KV: el coste de cada puntuacion es una pasada completa por longitud S, y la matriz `bias` de tamanio [1, 1, S, S] en float16 hace inviable, por memoria, puntuar secuencias muy largas. No se publica el limite practico de S.
- No se ha realizado ningun ajuste fino: la calidad depende enteramente del modelo base, y no se publican resultados de evaluacion para la tarea de puntuacion de frases.
- Idiomas limitados a japones e ingles; es previsible un rendimiento degradado en castellano u otros idiomas, aunque no se han publicado mediciones.
- Riesgo de sesgos y de alucinacion: no hay evaluaciones publicadas en la informacion disponible; al ser un modelo de puntuacion, se manifiesta como preferencias de naturalidad que pueden favorecer patrones frecuentes del corpus de entrenamiento.
- Transformacion no oficial: la conversion, el script y la model card los ha creado un tercero (con asistencia de Claude Opus 5.6, segun la propia card) y no provienen de SB Intuitions; la licencia MIT corresponde al modelo base y la incertidumbre sobre soporte y mantenimiento recae en el publicador.
- Repositorio sin descargas ni likes en el momento de la consulta (creado y actualizado el 2026-12-31), sin datos de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yosagi/sarashina2.2-0.5b-logprob-onnx-int8
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-0.5b
- Paquete ONNX Runtime WebGPU: https://pypi.org/project/onnxruntime-ep-webgpu/
- Licencia del modelo base (MIT), incluida en el repositorio como `LICENSE`
- Papers, blogs y demos adicionales: no disponible
