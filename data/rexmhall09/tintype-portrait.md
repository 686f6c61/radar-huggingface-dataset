# rexmhall09/tintype-portrait

## Resumen

Tintype Portrait es el modelo de tamano medio de la familia Tintype, una serie de modelos de difusion textual en paralelo (masked diffusion) orientados a escritura creativa e infilling. Lo desarrolla rexmhall09 y se distribuye en Hugging Face bajo licencia Apache-2.0. Con 395,9 millones de parametros, es el punto intermedio entre Tintype Pocket (150M) y Tintype Folio (1.0B).

En lugar de generar token a token de izquierda a derecha como un modelo autoregresivo, Tintype desarrolla un pasaje completo en oleadas paralelas: el usuario puede fijar palabras en cualquier posicion, rellenar huecos entre dos fragmentos de texto o reescribir un tramo conservando el contexto a ambos lados. Esta formulacion de masked diffusion resultaria especialmente util para tareas de edicion controlada y reescritura localizada, donde un modelo autoregresivo tendria que regenerar toda la continuacion.

El modelo trabaja con un contexto de 256 tokens y un vocabulario de 50.368 tokens BPE a nivel de byte. Se publica en PyTorch (safetensors, BF16) y en ONNX cuantizado a 4 bits, con una interfaz web local que se ejecuta en el navegador sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada bidireccional nativa, con RoPE y GeGLU |
| Parametros totales | 395.881.664 (395,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | BF16 (safetensors) y 4 bits (ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, ~792 MB) y ONNX 4 bits (~288 MB); tamano total del repo 1,1 GB |

## Arquitectura y entrenamiento

Tintype Portrait es un transformer de difusion enmascarada nativa (native bidirectional masked diffusion transformer) con 28 capas, 16 cabezas de atencion, `d_model = 1024` y capas feed-forward GeGLU con `d_ff = 2624`. Usa codificacion posicional rotatoria (RoPE) y una atencion bidireccional, lo que permite que cada token atienda tanto al prefijo como al sufijo del pasaje. El vocabulario es de 50.368 tokens BPE a nivel de byte, con los tokens especiales `[CLS]` (50281), `[SEP]` (50282) y `[MASK]` (50284).

La generacion se realiza por oleadas: un lienzo de tokens enmascarados se va desenmascarando en `steps` iteraciones (16 en el ejemplo de la model card), con parametros de muestreo `temperature` y `top_p`. La API `develop_ids` devuelve tambien un mapa de oleadas (`wave_map`), lo que permite reconstruir el orden en que se desenmascaro cada posicion. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en paralelo mediante difusion enmascarada, con desenmascarado progresivo por oleadas.
- Infilling: relleno de huecos entre un prefijo y un sufijo dados, con ambos lados en contexto.
- Bridge / gap filling: la API de alto nivel `bridge(prefix, suffix, gap_tokens=...)` genera texto de un numero fijo de tokens entre dos fragmentos.
- Edicion controlada: fijado de palabras en cualquier posicion, disolucion y reescritura de cualquier tramo conservando el contexto circundante.
- Escritura creativa orientada a ingles, con muestreo controlable mediante temperatura y top-p.
- Despliegue sin servidor en navegador mediante ONNX 4 bits y una interfaz web local.
- Soporte de `trust_remote_code` en transformers (`AutoModel.from_pretrained`).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Escritura creativa con edicion localizada: el usuario redacta un pasaje, fija las palabras que quiere conservar y regenera solo un tramo. Por ejemplo, cambiar un parrafo de dialogo manteniendo fijo el inicio y el desenlace de la escena.
- Relleno de huecos (infilling) en textos de ficcion: a partir de un prefijo y un sufijo concretos se piden N tokens intermedios con `bridge`, util para completar frases o parrafos intermedios en guiones, relatos y poemas.
- Exploracion de variantes creativas: con temperatura y top-p ajustables y la generacion en oleadas, se pueden generar distintas resoluciones del mismo hueco sin reescribir el contexto.
- Demos educativas de difusion textual: el mapa de oleadas de `develop_ids` permite visualizar el proceso de desenmascarado paso a paso y compararlo con la decodificacion autoregresiva.
- Prototipos de edicion asistida en navegador: los 396M de parametros en ONNX 4 bits (~288 MB) permiten ejecutar el modelo en un navegador de escritorio sin backend, adecuado para demos interactivas o entornos sin servidor.
- Generacion de texto en CPU local de baja exigencia: el modelo en ONNX 4 bits esta pensado para ejecucion local en CPU y navegador, y su tamano lo hace asequible en equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~792 MB para los pesos BF16 en `model.safetensors`, mas memoria adicional para activaciones y KV cache con una ventana de 256 tokens; ~288 MB para el modelo ONNX 4 bits.
- Con 396M de parametros, cabe en cualquier GPU de consumo (por ejemplo, RTX 3060 8 GB o superior); no se dispone de datos especificos de pruebas en GPUs concretas.
- El modelo esta orientado explicitamente a escritura creativa local y a ejecucion en navegador de escritorio (via ONNX), por lo que la CPU es una opcion viabilidad real.
- No hay cifras de latencia ni throughput publicadas.
- Opciones de despliegue documentadas: transformers en PyTorch con `trust_remote_code=True`, paquete `tintype` desde el repositorio de GitHub, ONNX 4 bits para el navegador y la interfaz web de tintype.rexmhall.com.
- No se mencionan vLLM, llama.cpp, Ollama ni TGI; su compatibilidad no esta documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tintype Portrait (este modelo) | 395,9M | 256 tokens | Difusion enmascarada | Apache-2.0 | Hugging Face, ONNX, PyTorch |
| Tintype Pocket | 150M | no disponible | Difusion enmascarada | no disponible | Hugging Face (rexmhall09/tintype-pocket) |
| Tintype Folio | 1.0B | no disponible | Difusion enmascarada | no disponible | Hugging Face (rexmhall09/tintype-folio) |
| Modelos autoregresivos de ~400M en ingles | no disponible | no disponible | Transformer causal | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (benchmarks, calidad de generacion, latencia) entre los tres modelos de la familia ni frente a alternativas autoregresivas de tamano similar.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay evidencia de capacidades multilingues.
- La ventana de contexto es de 256 tokens, muy corta para documentos extensos, conversaciones multi-turno largas o tareas de razonamiento que requieran contexto amplio.
- Es un modelo de 395,9M de parametros; no cabe esperar capacidades de razonamiento complejo, matematicas ni generacion de codigo de modelos de mayor escala.
- No hay informacion publicada sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La generacion por difusion enmascarada esta calibrada para escritura creativa e infilling; el comportamiento fuera de ese dominio (por ejemplo, preguntas factuales) no esta documentado y es probable que presente alucinaciones.
- Uso comercial permitido bajo Apache-2.0, pero deben cumplirse las obligaciones de la licencia (incluir aviso de copyright y licencia, indicar cambios).
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del repositorio: conviene revisar el codigo antes de usarlo en produccion.
- El modelo registra 0 descargas y 0 likes, por lo que no hay evidencia publica de uso ni validacion por parte de la comunidad.
- No se especifican parametros concretos de despliegue (soporte en vLLM, llama.cpp, etc.) ni cifras de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/rexmhall09/tintype-portrait
- Interfaz web local: https://tintype.rexmhall.com
- Repositorio de GitHub: https://github.com/rexmhall09/tintype
- Tintype Pocket: https://huggingface.co/rexmhall09/tintype-pocket
- Tintype Folio: https://huggingface.co/rexmhall09/tintype-folio
