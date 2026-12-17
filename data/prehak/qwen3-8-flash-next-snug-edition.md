# Prehak/Qwen3.8-Flash-Next-Snug-Edition

## Resumen

Prehak/Qwen3.8-Flash-Next-Snug-Edition es una cuantizacion extrema del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Prehak, disenada para ejecutarse en Macs con Apple Silicon y al menos 64 GB de memoria unificada. La compresion se realiza con la herramienta Snug (trellis-coded LittleBit-NL sobre los expertos, a unos 3,1 bits, y 4-8 bits en el resto de las partes), lo que reduce el peso del repositorio a 97,2 GB.

El modelo esta pensado para uso local en macOS 14 o superior, con un runtime propio derivado de Kapitsa (Apache-2.0) que expone una API compatible con OpenAI en `http://127.0.0.1:8000/v1`. Incluye un interruptor "Unrestricted" que aplica una ablacion de cuatro direcciones de rechazo en las capas 12-40, lo que reduce drasticamente las negativas a responder.

Es relevante porque demuestra una via practica de ejecutar un modelo MoE de gran tamano en hardware de consumo Apple sin depender de Transformers, MLX ni llama.cpp, sacrificando la parte de vision y aceptando una perdida pequena de calidad (KL 0,064 en una prueba corta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.8-Flash-Next), con drafter integrado (MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Expertos a ~3,1 bits (trellis-coded LittleBit-NL); resto a 4-8 bits; tabla n-gram en 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (con condiciones para algunos usos comerciales) |
| Formato de pesos | safetensors (`layer_*.safetensors`, `rest.safetensors`, `mtp.safetensors`) + `ngram_q6.npy` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura MoE de la familia Qwen 3.8. Esta edicion no reentrena el modelo: aplica compresion post-entrenamiento con Snug. Los expertos se codifican con cuantizacion trellis-coded LittleBit-NL a aproximadamente 3,1 bits, mientras que atencion, embeddings y otras partes se mantienen entre 4 y 8 bits. Se conserva el drafter MTP integrado (`mtp.safetensors`) para decodificacion especulativa y se anade una tabla n-gram en 6 bits (`ngram_q6.npy`).

La parte de vision se elimina por completo: el modelo resultante es solo texto. Ademas, se anade `ablation.json`, que define cuatro direcciones de rechazo en las capas 12-40 que el runtime puede restar de la salida para pasar al modo Unrestricted. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento y matematicas de nivel escolar (GSM8K ~80-82% en pruebas pequenas del runtime).
- Tool calling / function calling (94% en 16 casos de prueba).
- Decodificacion especulativa mediante el drafter MTP integrado.
- Modo "thinking" desactivable (las metricas de rechazo se midieron con thinking off).
- Interruptor Restricted/Unrestricted para reducir negativas a responder.
- API compatible con OpenAI servida localmente.
- Sin capacidades de vision, audio ni multimodalidad (la parte de vision fue eliminada).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta integramente en un M1 Max o superior con 64 GB, sirviendo una API OpenAI-compatible en `127.0.0.1:8000/v1` que cualquier aplicacion local puede consumir sin salida a internet.
- Automatizacion de agentes con tool calling: el 94% de exito en 16 casos de function calling permite integrarlo en flujos de agentes que invocan herramientas locales (ficheros, shell, APIs internas) desde el propio Mac.
- Prototipado offline de aplicaciones de chat: con 32.768 tokens de contexto y ~35-41 tokens/s de escritura, es adecuado para desarrollar y probar interfaces conversacionales sin coste de API ni dependencia de la nube.
- Analisis de documentos largos en local: la ventana de 32k tokens permite resumir o extraer informacion de contratos, informes o codigo en maquinas sin GPU dedicada.
- Evaluacion de modelos sin censura para investigacion: el modo Unrestricted (102 de 104 prompts rechazados en modo Restricted frente a 4 en Unrestricted) permite estudiar comportamiento de rechazo y alineacion en entornos controlados.
- Razonamiento matematico basico en pipelines de datos: con ~80-82% en GSM8K, puede usarse para resolver y verificar problemas aritmeticos en procesos batch locales.
- Sustitucion de APIs en entornos air-gapped: al no requerir Python, Homebrew ni Xcode, el zip de runtime simplifica el despliegue en equipos Apple Silicon aislados.

## Benchmarks y rendimiento

Datos medidos por el autor en un M1 Max (GPU de 32 nucleos, 64 GB) con el runtime Snug:

| Metrica | Restricted | Unrestricted |
|---|---|---|
| Prompts rechazados (104 de prueba, thinking off) | 102 | 4 |
| Tool calls (16 casos) | 94% | 94% |
| GSM8K (40 preguntas) | 82% | 80% |
| Velocidad de escritura | igual | igual |

| Metrica de inferencia | Valor |
|---|---|
| Escritura | ~35-41 tokens/s |
| Lectura de prompt | 210-290 tokens/s |
| Memoria usada | ~54 GB |
| Divergencia respecto al original | KL 0,064 (prueba de 4 x 1024 tokens) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: 64 GB o mas de memoria unificada (uso observado ~54 GB); disco libre ~100 GB.
- Hardware recomendado: Apple Silicon M1 Max o superior (probado en M1 Max de 32 nucleos GPU). No probado en otros Mac.
- Sistema operativo: macOS 14 o superior.
- No cabe en GPUs consumer NVIDIA ni en Macs con menos de 64 GB.
- Despliegue: runtime propio Snug (derivado de Kapitsa) con `start.sh` y API OpenAI-compatible; no es compatible con Transformers, MLX, llama.cpp ni Kapitsa oficial.
- Rendimiento estimado: ~35-41 tokens/s de generacion y 210-290 tokens/s de prefill en M1 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prehak/Qwen3.8-Flash-Next-Snug-Edition | no disponible (MoE) | 32.768 | Qwen Community 1.0 | HF, runtime Snug propio |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | no disponible | Qwen Community 1.0 | HF, Transformers/MLX/vLLM |
| Otras cuantizaciones GGUF/MLX del mismo base | no disponible | no disponible | Qwen Community 1.0 | HF, llama.cpp/MLX |

El Snug Edition se diferencia del original por la compresion a ~3,1 bits en expertos, la eliminacion de vision, la adicion del interruptor Unrestricted y el requisito de un runtime propietario. Frente a cuantizaciones GGUF o MLX, ofrece un formato no estandar que solo lee su propio motor. No se dispone de datos comparativos de rendimiento con alternativas.

## Limitaciones y advertencias

- Solo texto: la parte de vision del modelo base fue eliminada.
- Incompatible con Transformers, MLX, llama.cpp y Kapitsa oficial; solo funciona con el runtime Snug incluido en el zip.
- Requiere macOS 14+ y Apple Silicon con 64 GB; no hay soporte para otras plataformas.
- La cuantizacion a ~3,1 bits introduce perdida de calidad (KL 0,064 en prueba corta); los benchmarks son pruebas pequenas y deben leerse como aproximaciones.
- El modo Unrestricted reduce los rechazos de 102/104 a 4/104; el autor advierte que el modelo actua sin juicio propio y la responsabilidad del uso recae en el usuario.
- Licencia Qwen Community 1.0 con condiciones para ciertos usos comerciales; es una modificacion no oficial no revisada por Qwen ni por Nace AI.
- El runtime deriva de Kapitsa (Apache-2.0) modificado; los textos de licencia y cambios estan en `runtime/licenses`.
- macOS bloquea descargas de programas no verificados desde el navegador; hay que usar `curl`.
- Sesgos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Solo 12 descargas y 0 likes en el momento de la consulta; proyecto con validacion comunitaria minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prehak/Qwen3.8-Flash-Next-Snug-Edition
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Snug: https://github.com/prehakanson-art/snug
- Release del runtime: https://github.com/prehakanson-art/snug/releases/tag/flash-next-snug-v1
- Runtime Kapitsa: https://github.com/nace-ai/kapitsa
