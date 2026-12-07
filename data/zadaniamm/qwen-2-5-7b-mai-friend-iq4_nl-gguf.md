# zadaniamm/qwen-2.5-7b-mai-friend-IQ4_NL-GGUF

## Resumen
Este repositorio contiene una cuantizacion GGUF en formato IQ4_NL del modelo zadaniamm/qwen-2.5-7b-mai-friend-merged-bf16, un fine-tune de Qwen 2.5 de 7B desarrollado por el usuario zadaniamm. Se trata de un ajuste mediante QLoRA (PEFT) sobre el modelo base Qwen 2.5, posteriormente fusionado (merge) con los pesos originales y finalmente convertido a GGUF con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai. El modelo esta orientado a generacion de texto en indonesio (idioma `id`) y lleva la etiqueta `synthetic`, lo que sugiere que el dataset de ajuste fue generado de forma sintetica.

El interes practico de este repositorio es acotado: es una cuantizacion de 4 bits de un fine-tune comunitario, no un modelo original ni un lanzamiento oficial. Resulta relevante para quienes quieran ejecutar en local un modelo de 7B afinado para conversacion en indonesio con requisitos de memoria reducidos (el repo ocupa 4,4 GB). La licencia CC-BY-NC-4.0 impide el uso comercial.

La ficha se centra en los datos verificables del repositorio; la model card original del modelo fusionado no se ha incluido en la informacion proporcionada, por lo que muchos detalles de entrenamiento y evaluacion quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen 2.5 7B); no se detalla en el repo |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el repo; la model card de ejemplo usa `-c 2048` en llama-server, sin confirmar el maximo |
| Tipos de cuantizacion | IQ4_NL (4 bits, con Importance Matrix); el repo contiene el archivo `qwen-2.5-7b-mai-friend-merged-bf16-iq4_nl-imat.gguf` |
| Idiomas soportados | indonesio (`id`) declarado; el modelo base Qwen 2.5 es multilingue, pero el fine-tune solo declara `id` |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer decoder-only de Qwen 2.5 con 7,6B parametros. Sobre el se aplico un ajuste QLoRA (PEFT) que despues se fusiono en los pesos base (`merged-bf16`), y finalmente se convirtio a GGUF. La cuantizacion IQ4_NL emplea una Importance Matrix calibrada con `wiki.train.raw` (WikiText-103, articulos de Wikipedia en ingles), segun indica la model card; el objetivo declarado es preservar las capas de atencion y limitar la degradacion a 4 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset sintetico, ni si hubo RLHF o DPO. La etiqueta `synthetic` sugiere datos generados automaticamente, pero no se detalla el proceso. Tampoco se documentan innovaciones tecnicas propias mas alla del pipeline estandar de cuantizacion de llama.cpp.

## Capacidades
- Generacion de texto conversacional en indonesio, segun el idioma declarado y el nombre del modelo ("mai friend", orientado a compania conversacional).
- Ajuste fino sobre Qwen 2.5, por lo que hereda las capacidades generales del base (razonamiento, codigo, matematicas), aunque sin garantia de que el fine-tune las preserve.
- Compatible con `llama.cpp` (CLI y servidor) y con el tag `endpoints_compatible`.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: solo se declara indonesio; el resto no esta verificado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso
- Prototipado de chatbot conversacional en indonesio en local: el GGUF IQ4_NL de 4,4 GB se puede cargar con `llama-server` y servir una API compatible con OpenAI para pruebas de conversacion multi-turno.
- Asistente personal offline: al caber en equipos de consumo, permite desplegar un asistente en indonesio sin conexion ni costes de API, adecuado para demos y experimentacion.
- Evaluacion de fine-tunes comunitarios: util como referencia para comparar la calidad de un QLoRA fusionado frente al Qwen 2.5 base en tareas de conversacion en indonesio.
- Generacion de texto sintetico en indonesio: puede emplearse para producir corpus de entrenamiento o aumentacion de datos, dado el origen sintetico del ajuste.
- Integracion en pipelines de llama.cpp: el formato GGUF y el tag `endpoints_compatible` facilitan su inclusion en herramientas que consumen endpoints tipo OpenAI (por ejemplo, interfaces de chat locales).
- Educacion e investigacion: sirve para estudiar el efecto de la cuantizacion IQ4_NL con imatrix sobre un modelo de 7B afinado, comparando salidas frente a la version bf16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: en torno a 4,5-5 GB para el archivo IQ4_NL de 4,4 GB mas overhead de contexto y KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en el lado profesional, A100 o H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato GGUF, frontends como Ollama o LM Studio (no confirmado explicitamente).
- Latencia y throughput: no disponibles; la model card solo muestra un ejemplo con `-c 2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zadaniamm/qwen-2.5-7b-mai-friend-IQ4_NL-GGUF | 7,6B | no disponible | CC-BY-NC-4.0 | GGUF IQ4_NL | Fine-tune comunitario en indonesio, no comercial |
| Qwen 2.5 7B Instruct (oficial) | 7,6B | 32K (segun model card oficial de Qwen) | Apache 2.0 | safetensors, GGUF | Base multilingue con uso comercial permitido |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Alternativa generalista con contexto largo |

La comparativa con el Qwen 2.5 oficial es la mas directa: mismo tamano y arquitectura, pero con licencia permisiva y contexto documentado. Los datos de contexto de los modelos de referencia provienen de sus model cards publicas y no de la informacion de este repositorio.

## Limitaciones y advertencias
- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion del autor.
- Modelo comunitario sin evaluacion publica: no hay benchmarks que respalden su calidad frente al Qwen 2.5 base.
- Riesgo de alucinacion inherente a los modelos de 7B, agravado por el ajuste con datos sinteticos y la cuantizacion a 4 bits.
- Solo se declara soporte de indonesio; el rendimiento en castellano u otros idiomas no esta verificado y puede degradarse respecto al base.
- La cuantizacion IQ4_NL introduce perdida de precision; la imatrix se calibro con texto en ingles, no en indonesio, lo que puede afectar de forma desigual a ese idioma.
- Longitud de contexto no documentada: el ejemplo de la model card usa 2048 tokens, muy por debajo de los 32K del Qwen 2.5 oficial.
- Sin garantias de mantenimiento: 156 descargas y 0 likes indican un modelo de nicho con poca validacion de la comunidad.
- El fine-tune puede haber erosionado capacidades del base (codigo, matematicas, tool calling) al haberse especializado en conversacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-IQ4_NL-GGUF
- Modelo base fusionado: https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-merged-bf16
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
