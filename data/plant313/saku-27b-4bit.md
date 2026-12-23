# plant313/Saku-27B-4bit

## Resumen

Saku-27B-4bit es una version cuantizada a 4 bits en formato MLX del modelo Saku, una adaptacion al dialogo en coreano del checkpoint Jackrong/Qwopus3.8-27B-Flash-V2, que a su vez deriva de Qwen/Qwen3.8-27B. Lo publica el usuario plant313 en Hugging Face con licencia Apache 2.0 y un tamano de repositorio de 15,2 GB. El modelo esta pensado para experimentacion en estilos conversacionales coreanos y consistencia de personaje, no para tareas generales de razonamiento o codigo.

La ficha tecnica disponible es escasa: la model card documenta el linaje, el proceso de ajuste (SFT y DPO con LoRA) y una evaluacion interna de estilo conversacional, pero no detalla parametros totales, longitud de contexto ni datos de entrenamiento. El propio autor lo etiqueta como modelo experimental y advierte de que no es un agente autonomo fiable ni un asistente factual verificado. Su relevancia actual es limitada: se trata de un snapshot cuantizado para Apple Silicon via MLX, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | no disponible (el nombre indica 27B, no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 15,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen/Qwen3.8-27B a traves de la cadena Qwen3.8-27B → Qwopus3.8-27B-Flash → Qwopus3.8-27B-Flash-V2 → adaptacion Saku. No se proporcionan detalles sobre el numero de capas, dimensiones, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

El ajuste se realizo en dos fases segun la model card: primero un SFT de estilo conversacional coreano con 180 ejemplos de entrenamiento y 26 de validacion (registros de primera ronda), y despues optimizacion de preferencias con DPO mediante LoRA (rank 16, alpha 32, dropout 0 en la configuracion inicial registrada). Los pesos adaptados se fusionaron con el modelo base y posteriormente se cuantizaron a MLX 4-bit con group size 64. El checkpoint BF16 inicial se evaluo con diez comprobaciones de estilo conversacional: 45/51 comprobaciones automaticas, 49/51 revisadas y 9/10 prompts que cumplen todos los criterios. El autor aclara que esta evaluacion no es un benchmark general de razonamiento ni de codigo, ni una evaluacion independiente de este snapshot cuantizado.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Estilo de dialogo coreano y consistencia de personaje (objetivo declarado del ajuste).
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso; el autor lo desaconseja explicitamente como agente autonomo.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas a ko y en segun los metadatos.

## Casos de uso

- Experimentacion academica en estilos conversacionales coreanos: el modelo sirve como banco de pruebas para estudiar como el SFT y el DPO con LoRA modifican el tono y la consistencia de personaje en un modelo de 27B, con un conjunto de evaluacion interno de 51 comprobaciones.
- Investigacion sobre cuantizacion MLX: permite comparar el comportamiento del checkpoint BF16 frente al snapshot 4-bit affine (group size 64) en tareas de dialogo, midiendo la degradacion introducida por la cuantizacion.
- Prototipado de chatbots de personaje en coreano sobre Apple Silicon: al estar en formato MLX, se puede cargar en Macs con memoria unificada para pruebas locales de conversacion, siempre que no se requiera precision factual.
- Generacion de dialogos sinteticos en coreano para aumento de datos: el modelo puede producir turnos conversacionales con un estilo controlado, utiles como material de partida para entrenar modelos mas pequenos, con revision humana obligatoria.
- Evaluacion de tecnicas de alineacion: el pipeline SFT + DPO con LoRA documentado (rank 16, alpha 32) sirve como receta reproducible para comparar metodos de preferencia en modelos Qwen de 27B.
- Demos interactivas en entornos de investigacion: integrable en cuadernos y scripts MLX para mostrar conversaciones de ejemplo en articulos o clases sobre fine-tuning y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion documentada es interna y de estilo conversacional:

| Evaluacion | Resultado | Notas |
|---|---|---|
| Comprobaciones automaticas de estilo | 45/51 | Checkpoint BF16 inicial |
| Comprobaciones revisadas | 49/51 | Checkpoint BF16 inicial |
| Prompts con todos los criterios | 9/10 | Checkpoint BF16 inicial |

El autor indica que esta evaluacion no corresponde al snapshot cuantizado 4-bit ni mide razonamiento o codigo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 15,2 GB en pesos MLX 4-bit; la memoria en ejecucion sera superior por el contexto KV y los buffers de MLX, pero no se ha publicado una cifra.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (chips M-series con memoria unificada); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible para GPU NVIDIA. En Macs con memoria unificada de 32 GB o superior es plausible, pero no esta confirmado por el autor.
- Opciones de despliegue: libreria MLX (mlx / mlx-lm). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Saku-27B-4bit | no disponible (nombre indica 27B) | no disponible | Apache 2.0 | MLX safetensors 4-bit | Hugging Face, 0 descargas |
| Jackrong/Qwopus3.8-27B-Flash-V2 | no disponible | no disponible | Apache 2.0 (heredada) | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | no disponible | no disponible | Apache 2.0 (heredada) | no disponible | Hugging Face (origen) |

Los tres modelos forman la misma cadena de linaje, por lo que la comparativa relevante es frente al checkpoint base sin adaptacion coreana y frente al snapshot sin cuantizar. No se dispone de datos de rendimiento comparativos entre ellos.

## Limitaciones y advertencias

- Modelo experimental: el autor lo declara explicitamente como no fiable para uso como agente autonomo ni como asistente factual verificado.
- Riesgo de alucinacion: la model card advierte de que puede inventar informacion y fallar instrucciones complejas.
- Fuga de razonamiento: puede exponer texto de razonamiento en la salida (etiquetas think), lo que puede requerir post-procesado.
- Evaluacion no independiente: no existe evaluacion independiente del snapshot cuantizado 4-bit ni de entrada de imagenes.
- Datos de entrenamiento no distribuidos: los ejemplos de entrenamiento y los registros de evaluacion privados no se publican; no se garantiza la ausencia de datos memorizados.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones (adaptacion coreana y cuantizacion) deben atribuirse a los modelos upstream.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/plant313/Saku-27B-4bit
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
