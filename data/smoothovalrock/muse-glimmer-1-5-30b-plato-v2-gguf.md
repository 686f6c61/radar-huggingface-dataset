# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2-GGUF es una cuantizacion GGUF nativa en INT4 del modelo multimodal Muse-Glimmer-1.5-30B (meta-models), publicada por el usuario smoothovalrock. El modelo base es un modelo de 30.000 millones de parametros con capacidades de vision (proyector ViT-G/14) y un pipeline image-text-to-text, orientado a generacion de codigo, razonamiento, agentic y tool calling. Esta variante se ha entrenado de forma consciente de la cuantizacion: segun la model card, las fases de SFT con CKA y Dr. GRPO se ejecutan a traves de un estimador straight-through de grupo gs=256, con el objetivo de evitar la perdida de calidad habitual al exportar a Q4_K.

La propuesta de valor de esta version es doble. Por un lado, reduce el consumo de tokens de razonamiento (la model card cita un 39,9 % menos, 7.593 frente a 12.635 tokens, y 1,55 veces menor tiempo hasta la respuesta en cualquier hardware). Por otro lado, mejora la tasa de exito en tool calling en paralelo (66,7 % frente a 29,2 % en la version anterior). Segun el autor, el modelo base obtiene un 56,25 % (9/16) en el conjunto deepswe-mini de LocalLLaMA, por delante de modelos citados como Claude Opus 4.8 (max) con un 55,0 %.

La relevancia practica reside en que el repositorio ofrece perfiles para distintos niveles de VRAM (12 GB con EvoPress, 16 GB con IQ3_M y 24 GB o mas con INT4-Q4_K), con soporte para llama.cpp, Ollama y LM Studio, y con decodificacion especulativa DFlash-2 integrada en el mismo directorio. La licencia es MITNC-1.0 (MIT con clausula "No Claude") para el trabajo derivado, mientras que los pesos base siguen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision ViT-G/14); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de ejecucion de la model card; maximo oficial no disponible |
| Tipos de cuantizacion | INT4-Q4_K (gs=256), IQ3_M, EvoPress-12GB |
| Idiomas soportados | en (ingles) |
| Licencia | MITNC-1.0 para los derivados; pesos base Apache-2.0 |
| Formato de pesos | GGUF (98.295.808 bloques block_q4_K en la variante Q4_K) |

Datos adicionales de la model card: tamano del repositorio de 66,7 GB, biblioteca gguf, pipeline image-text-to-text, compatibilidad con llama.cpp, Ollama y LM Studio, y tags que mencionan CUDA y ROCm.

## Arquitectura y entrenamiento

La model card describe un proceso de entrenamiento en dos fases sobre el modelo base cuantizado a INT4 (gs=256): una fase 2A denominada sft-cka y una fase 2B con Dr. GRPO. Ambas se ejecutan con un estimador straight-through de grupo gs=256 (ste_gs256=True) dentro de los embeddings, normas y cabeza de salida calibrados en INT4 de Meta. El autor declara 0,0000 de divergencia KL en la exportacion, es decir, una diferencia de logits a nivel de bit nula entre la politica entrenada en PyTorch y el fichero GGUF, con 98.295.808 bloques block_q4_K uniformes.

El entrenamiento utiliza dos profesores: Amazon Ergo 1.1T y DeepSeek-V4.1-Flash-1214, con anclaje por CKA. Se menciona tambien un anclaje coseno explicito sobre las 5 capas de taps de DFlash-2 ([L1, L13, L25, L37, L49]) con un bloqueo de coseno del 98,33 %, lo que segun el autor eleva la tasa de aceptacion del borrador especulativo al 66,7 %. El modelo incorpora decodificacion especulativa DFlash-2 y un proyector de vision ViT-G/14. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la arquitectura interna detallada (numero de capas, dimensiones, atencion, tipo de FFN).

## Capacidades

- Generacion de texto y razonamiento en ingles, con un modo de "thinking" eficiente en tokens segun la model card (etiquetas think).
- Generacion de codigo y resolucion de tareas de ingenieria de software, con una puntuacion declarada del 56,25 % en deepswe-mini.
- Capacidades multimodales de entrada: imagen y texto (image-text-to-text) mediante proyector ViT-G/14.
- Tool calling y function calling, con enfasis en llamadas a herramientas en paralelo (tasa de exito del 66,7 % segun el autor).
- Flujos agenticos y razonamiento multi-paso.
- Decodificacion especulativa con DFlash-2 integrada en el mismo repositorio.
- Multilingue: limitado a ingles (unico idioma declarado).
- No se mencionan capacidades de audio ni de salida de imagen.

## Casos de uso

- Agentes de programacion en CLI o IDE: el perfil Fast-INT4-Q4_K (14,6 GiB) permite ejecutar un agente de codigo en una GPU de 24 GB con contexto de 65.536 tokens y decodificacion especulativa activada mediante llama-server, lo que reduce la latencia en ciclos iterativos de edicion y ejecucion de tests.
- Resolucion automatizada de incidencias de software (SWE agents): el modelo declara un 56,25 % (9/16 repositorios Docker) en deepswe-mini con 79.948 tests P2P sin regresiones, lo que permite integrarlo en pipelines que abren parches y validan contra tests reales.
- Despacho paralelo de herramientas en produccion: la tasa del 66,7 % en tool calling en paralelo lo hace adecuado para orquestadores que deben invocar varias APIs en una sola ronda, reduciendo el numero de turnos en agentes.
- Asistentes con entrada de imagen: el proyector ViT-G/14 permite tareas como analisis de capturas de pantalla, diagramas o documentacion escaneada en combinacion con razonamiento y tool calling.
- Despliegue en portatiles o equipos con 12 GB de VRAM: la variante EvoPress-12GB permite ejecutar el modelo en una GPU de gama media, Mac o CPU, segun la model card.
- Inferencia local en GPU AMD: la model card cita hasta 440,9 tok/s en una RX 7900 XTX de 24 GB con decodificacion especulativa, lo que habilita asistentes de codigo interactivos en entornos ROCm.
- Atencion con contexto largo en ingles: la ventana de 65.536 tokens permite mantener conversaciones o sesiones de refactorizacion con ficheros y documentacion extensos dentro del prompt.

## Benchmarks y rendimiento

| Benchmark | Valor declarado | Notas |
|---|---|---|
| deepswe-mini (LocalLLaMA) | 56,25 % (9/16 repos) | Sobre el modelo base INT4 auditado; 622/771 tests F2P, 79.948/79.948 tests P2P |
| Reduccion de tokens de razonamiento | -39,9 % (12.635 → 7.593) | Perfil Plato-v2-Fast, algoritmos competitivos |
| Tiempo hasta la respuesta | 1,55x mas rapido | En cualquier hardware segun el autor |
| Aceptacion DFlash-2 (borrador) | 66,7 % | Tool calling en paralelo |
| Tool calling en paralelo (ATEM) | 66,7 % (vs 29,2 % en Plato v1) | Mejora de 2,28x |
| Velocidad declarada | Hasta 440,9 tok/s | RX 7900 XTX 24 GB con decodificacion especulativa |
| Divergencia KL de exportacion | 0,0000 | Entre politica PyTorch y GGUF |

Comparaciones citadas en la model card para deepswe-mini: Claude Opus 4.8 (max) 55,0 %, Muse Spark 1.2 816B (xhigh) 54,69 %, GPT-5.6-Luna (xhigh) 54,69 % y Qwen3.8-Max 2.4T (xhigh) 45,31 %. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,0 GiB en una GPU de 24 GB con tronco de 30B, borrador DFlash-2, proyector ViT-G/14 y cache KV de 16K–32K cargados simultaneamente; aproximadamente 16,2 GiB en modo solo texto sin vision ni borrador.
- Perfiles por memoria: EvoPress-12GB para 12 GB de VRAM, IQ3_M para 16 GB y INT4-Q4_K para 24 GB o mas.
- GPU recomendadas: RX 7900 XTX de 24 GB (hasta 440,9 tok/s declarados), GPUs NVIDIA con soporte CUDA (se menciona CUDA en los tags); no se indican modelos NVIDIA concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: si, segun la model card cabe en 12 GB (EvoPress) y 24 GB (Q4_K), y tambien se cita ejecucion en Mac y CPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y LM Studio; se mencionan tags de endpoints compatibles.
- Latencia y rendimiento: el autor cita 1,55x de mejora en tiempo hasta la respuesta, 440,9 tok/s en RX 7900 XTX y tiempos de referencia de 40 tok/s en portatil, 85 tok/s en Mac Studio y 200+ tok/s en GPU de escritorio.
- Se mencionan kernels especificos en GitHub (platos-key, gfx1100 W4A8) para ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Plato v2 (este) | 30B | 65.536 (ejemplo) | 56,25 % deepswe-mini; 66,7 % tool calling paralelo | MITNC-1.0 (derivados), Apache-2.0 (base) | GGUF en HF; llama.cpp, Ollama, LM Studio |
| Muse-Glimmer-1.5-30B base (INT4) | 30B | no disponible | 56,25 % deepswe-mini | Apache-2.0 | HF (meta-models) |
| Muse-Glimmer-1.5-30B Plato v1 | 30B | no disponible | 29,2 % tool calling paralelo | no disponible | GGUF (smoothovalrock) |
| Muse-Glimmer-1.5-30B Plato-v2 Heretic (sin censura) | 30B | no disponible | KL 0,0073 | no disponible | GGUF (smoothovalrock) |
| Modelos citados en deepswe-mini (Claude Opus 4.8 max, GPT-5.6-Luna, Qwen3.8-Max 2.4T) | no comparables | no disponible | 45,31 %–55,0 % en deepswe-mini | propietarias o no disponibles | no disponible como GGUF local |

La comparacion directa mas relevante es frente al modelo base INT4 y a Plato v1, ya que comparten arquitectura y tamano. Frente a modelos propietarios de gran escala la comparacion solo es posible en la metrica deepswe-mini citada por el autor.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al ser un modelo entrenado principalmente en ingles, el sesgo linguistico hacia el ingles es previsible.
- Alucinacion: como cualquier modelo generativo, puede producir codigo o respuestas incorrectas; los benchmarks citados son declarados por el autor y no han sido verificados de forma independiente.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Contexto: la ventana de 65.536 tokens aparece en el comando de ejemplo; no se confirma si es el maximo oficial ni su comportamiento en contextos cercanos al limite.
- Licencia: los pesos derivados usan MITNC-1.0 (MIT con clausula "No Claude"), que puede restringir usos concretos; los pesos base son Apache-2.0. Es necesario revisar el fichero LICENSE antes de uso comercial.
- Cuantizacion: el repositorio contiene una cuantizacion INT4 nativa; aunque el autor declara 0,0000 de divergencia KL en la exportacion, la cuantizacion a 4 bits puede degradar tareas sensibles no evaluadas.
- Rendimiento: las cifras de tok/s y de aceptacion especulativa dependen del hardware y de la configuracion (perfil medium, T=0); no se garantizan en otros entornos.
- Recuento de parametros: el dato de 30B procede del nombre y no esta verificado; no se deben inferir tamanos de pesos o VRAM a partir de el.
- Produccion: el autor publica evaluaciones y codigo propios (platos-key); conviene auditar los kernels y la compatibilidad antes de desplegar en entornos productivos.
- Modelo publicado por un usuario individual (smoothovalrock) con 0 likes y 9.808 descargas en el momento de la consulta; el soporte y mantenimiento no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Hermano sin censura: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Coleccion Plato Glimmer 1.5: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Codigo y kernel W4A8: https://github.com/Clifford-Swartz/platos-key
- Dataset deepswe-mini: https://huggingface.co/datasets/LocalLLaMA/deepswe-mini
- Licencia (LICENSE del repositorio): ./LICENSE
