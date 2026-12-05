# roman220220/gemma-4-E2B-it-qat-phone-GGUF

## Resumen

Gemma 4 E2B es un modelo multimodal (texto, imagen y audio) de Google, publicado bajo licencia Apache 2.0 y entrenado con quantization-aware training (QAT) para el formato `Q4_0` de llama.cpp. Esta ficha describe la build GGUF `gemma-4-E2B-it-qat-phone-GGUF`, publicada por el usuario roman220220, que reempaqueta los pesos QAT de Google con una mezcla de tipos por tensor para reducir el tamano a 2,86 GB manteniendo una perplejidad inferior a la del GGUF oficial de Google.

El modelo base declara 4.628.569.635 parametros totales en safetensors, lo que lo situa en la categoria de modelos pequenos orientados a ejecucion local y en dispositivos moviles. La build incluye dos ficheros: el decodificador de texto cuantizado (2,86 GB) y un segundo fichero `mmproj` de 0,99 GB con las torres de vision y audio, tomado sin modificar del repositorio oficial de Google.

La relevancia de esta build es practica: consigue un GGUF medio gigabyte mas pequeno que el de Google (3,35 GB) y, segun las mediciones del autor, una perplejidad de 42,24 frente a 46,47 del oficial y 42,84 del bf16 de referencia. Esta pensada para llama.cpp, Ollama y aplicaciones moviles que necesiten un modelo multimodal con huella de almacenamiento reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torres de vision y audio), no se detalla mas en la informacion disponible |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: 149 Linears de texto en `Q4_0`, 126 Linears en `Q8_0`, embeddings por capa en `Q4_K`, embeddings de tokens en `Q6_K`; el `mmproj` se distribuye como fichero aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un modelo multimodal con decodificador de texto y torres separadas de vision y audio, empaquetadas en el fichero `mmproj`. El modelo base, `google/gemma-4-E2B-it-qat-q4_0-unquantized`, es la version QAT de `google/gemma-4-E2B-it`, es decir, Google entreno el modelo teniendo en cuenta la cuantizacion a 4 bits para el grid `Q4_0` de llama.cpp. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta build concreta es la estrategia de cuantizacion por tensor. Los 149 Linears de texto en `Q4_0` son byte a byte identicos a los del GGUF oficial de Google, por lo que se preserva el grid para el que se entreno el QAT. Los 126 Linears que mas pierden a 4 bits (puertas por capa, proyecciones y proyecciones de atencion) se elevan a `Q8_0`, seleccionados mediante un escaneo de sensibilidad KL por MB realizado sobre la build MLX hermana. Los embeddings por capa, que segun el autor constituyen la mitad del modelo, se cuantizan a `Q4_K`, y los embeddings de tokens a `Q6_K`. La conversion se realizo con `llama-quantize --tensor-type` a partir del GGUF bf16 del modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia de Gemma 4, que requiere el flag `--jinja` en llama.cpp para aplicar correctamente los tokens de control.
- Comprension de imagenes: el fichero `mmproj` incluye la torre de vision; el autor verifico la descripcion de una fotografia de un zorro.
- Transcripcion de audio: el mismo `mmproj` incluye la torre de audio; el autor verifico la transcripcion literal de una locucion.
- Entrada multimodal combinada texto-imagen y texto-audio a traves de `llama-mtmd-cli`.
- Capacidad de razonamiento y codigo: no hay datos especificos en la informacion disponible sobre rendimiento en estas tareas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente conversacional en aplicaciones moviles: con 2,86 GB de decodificador y 0,99 GB de `mmproj`, el modelo cabe en el almacenamiento de un telefono de gama media-alta y puede ejecutarse con llama.cpp u Ollama sin conexion, manteniendo conversaciones multi-turno mediante la plantilla de chat nativa.
- Descripcion de imagenes en el dispositivo: el fichero `mmproj` permite pasar fotografias a `llama-mtmd-cli` y obtener descripciones en lenguaje natural, util para accesibilidad o etiquetado automatico de fotos sin enviar datos a la nube.
- Transcripcion de audio local: la torre de audio incluida en `mmproj` permite transcribir notas de voz o grabaciones cortas en local, adecuado para aplicaciones de dictado o archivado de reuniones con requisitos de privacidad.
- Prototipado rapido de pipelines multimodales: al ser un GGUF compatible con llama.cpp, se puede integrar en scripts de prueba con `llama-cli` y `llama-mtmd-cli` para validar flujos de vision o audio antes de invertir en infraestructura mayor.
- Despliegue en entornos con recursos limitados: la reduccion de tamano frente al GGUF oficial (2,86 GB frente a 3,35 GB) facilita distribuir el modelo en imagenes de contenedor o dispositivos con almacenamiento ajustado, manteniendo una perplejidad comparable o mejor que la referencia bf16.
- Base para aplicaciones de escritorio con API compatible con OpenAI: el tag `endpoints_compatible` sugiere que puede servirse a traves de herramientas que exponen una API compatible, util para integrar el modelo en herramientas de desarrollo locales.

## Benchmarks y rendimiento

El autor publica una comparacion de perplejidad con `llama-perplexity --kl-divergence` sobre wikitext-2 (test), 32 fragmentos de 512 tokens:

| GGUF | Tamano | PPL | PPL frente a bf16 |
|---|---|---|---|
| bf16 de los pesos QAT | 9,27 GB | 42,84 | — |
| `gemma-4-E2B_q4_0-it.gguf` de Google | 3,35 GB | 46,47 | +8,5% |
| Esta build | 2,86 GB | 42,24 | −1,4% |

El autor advierte que una PPL ligeramente inferior a la del bf16 esta dentro del ruido del test, ya que el modelo QAT se entreno a traves de sus pesos de 4 bits. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el decodificador de texto ocupa 2,86 GB en disco y el `mmproj` 0,99 GB; en ejecucion, la VRAM necesaria depende del contexto configurado y de si se cargan las torres multimodales, pero el modelo esta disenado para caber en dispositivos moviles.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, es apto para GPUs de consumo y para aceleracion en Apple Silicon mediante la build MLX hermana.
- Cabe en GPU de consumo: si, por el tamano del fichero; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama y aplicaciones que consuman GGUF; el autor menciona tambien LLMTray para macOS con la build MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (roman220220) | 4.628.569.635 | no disponible | 42,24 | Apache 2.0 | GGUF en Hugging Face |
| `google/gemma-4-E2B-it-qat-q4_0-gguf` | mismo modelo base | no disponible | 46,47 | Apache 2.0 | GGUF en Hugging Face |
| `google/gemma-4-E2B-it-qat-q4_0-unquantized` (bf16) | mismo modelo base | no disponible | 42,84 | Apache 2.0 | safetensors en Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La plantilla de chat de Gemma 4 usa tokens de control (`<|turn>`, `<|channel>`); sin el flag `--jinja` en llama.cpp se aplica una plantilla simplificada y la conversacion se rompe.
- Los pesos de este repositorio son versiones modificadas del modelo original, no los ficheros originales; cualquier auditoria de pesos debe tenerlo en cuenta.
- La seleccion de que Linears van a `Q8_0` se baso en un escaneo de sensibilidad realizado sobre la build MLX, no directamente sobre el GGUF, por lo que la transferencia de esa decision al formato GGUF es una aproximacion.
- La mejora de perplejidad frente al bf16 (−1,4%) esta dentro del ruido del test segun el propio autor; no debe interpretarse como una mejora real de calidad.
- No hay datos publicados sobre sesgos, tasas de alucinacion, cobertura idiomatica ni rendimiento en tareas de razonamiento o codigo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de Google por si existieran condiciones adicionales no reflejadas en la informacion disponible.
- El modelo tiene solo 137 descargas y 0 likes en el momento de la ficha, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/gemma-4-E2B-it-qat-phone-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- GGUF oficial de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Modelo original: https://huggingface.co/google/gemma-4-E2B-it
- Build MLX hermana: https://huggingface.co/roman220220/gemma-4-E2B-it-qat-phone-mlx
- Codigo y notas del metodo: https://github.com/rromenskyi/quant-ternary/tree/main/gemma4-quant
- LLMTray (IPSupport): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Repositorio LLMTray en GitHub: https://github.com/ipsupport-llc/llmtray
