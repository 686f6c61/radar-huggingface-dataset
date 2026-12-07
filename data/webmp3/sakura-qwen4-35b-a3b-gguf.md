# webmp3/Sakura-Qwen4-35B-A3B-GGUF

## Resumen
Sakura-Qwen4-35B-A3B-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario webmp3 bajo licencia Apache 2.0. No se trata de un modelo original, sino de una conversion a cuantizaciones de 2, 3, 4 y 5 bits pensada para ejecucion local con llama.cpp, LM Studio y Ollama, reduciendo el peso original en BF16 (112,8 GB) hasta un 64-78 % segun la variante.

El modelo base es un transformer de tipo mezcla de expertos (arquitectura `qwen4_moe`) con 56.376.690.560 parametros totales y un esquema A3B (aproximadamente 3 mil millones de parametros activos por token), desarrollado por el equipo Qwen de Alibaba. Esta orientado a cargas conversacionales y de razonamiento con soporte multilingue en ingles y chino, e incluye un proyector de vision (`mmproj-F16.gguf`) que habilita entrada de imagenes.

La relevancia de esta publicacion radica en que permite desplegar un MoE de gran tamano en hardware de consumo: gracias a la tabla n-gram por capa `per_layer_token_embd`, que llama.cpp mantiene en disco y no carga en VRAM, la variante Q2_K puede ejecutarse en una GPU de 16 GB y la Q4_K_M en una de 24 GB. Es una opcion practica para investigadores y desarrolladores que quieren probar el modelo sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3 mil millones (esquema A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M; proyector de vision en F16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors como formato fuente del modelo original) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (`qwen4_moe`) con 56,8 mil millones de parametros totales y activacion dispersa de aproximadamente 3 mil millones por token. Una particularidad tecnica destacable es la presencia de una tabla n-gram por capa (`per_layer_token_embd`) que ocupa entre 11,5 y 15,4 GB segun la cuantizacion; llama.cpp la lee directamente del archivo en disco mediante mapeo de memoria (`--lazy-mode auto` para tensores de mas de 4 GiB) en lugar de cargarla en RAM o VRAM, lo que reduce drasticamente los requisitos de memoria grafica.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original dentro de la informacion proporcionada. La cuantizacion se realizo a partir del archivo `Qwen4-35B-A3B-BF16.gguf` del repositorio `unsloth/Qwen4-35B-A3B-GGUF`, con procedencia verificada y hashes SHA-256 publicados para cada archivo. El autor declara que todos los archivos han sido cargados y usados para generar texto al menos una vez con llama.cpp, pero no se aportan metricas de perplexidad ni puntuaciones de calidad propias de las cuantizaciones.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones, segun las capacidades del modelo base Qwen4-35B-A3B.
- Procesamiento de imagenes mediante el proyector de vision `mmproj-F16.gguf` (entrada multimodal; el autor indica que no ha sido probada en esta release).
- Compatibilidad con la API compatible con OpenAI que expone `llama-server` en `/v1`, lo que facilita la integracion en pipelines existentes.
- Ejecucion local mediante llama.cpp, LM Studio y Ollama.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Prototipado local de asistentes conversacionales: con la variante Q3_K_M (28,9 GB) o Q4_K_M (36,1 GB) se puede levantar un servidor `llama-server` con API compatible con OpenAI y probar flujos de chat sin depender de la nube, usando una unica GPU de 24 GB.
- Evaluacion de modelos MoE de gran tamano en hardware de consumo: la variante Q2_K (25,0 GB) cabe en una GPU de 16 GB dejando unos 3,6 GiB para contexto y buffers, lo que permite a investigadores comparar el comportamiento del modelo base con recursos limitados.
- Despliegue en estaciones de trabajo con NVMe rapido: al mantenerse la tabla n-gram en SSD, equipos con 32 GB de VRAM pueden ejecutar Q5_K_M (41,0 GB) con 8,4 GiB libres para cache KV, adecuado para tareas de generacion de texto de larga duracion.
- Procesamiento de documentos con imagenes: usando `llama-mtmd-cli` con el proyector `mmproj-F16.gguf` se pueden describir o analizar imagenes localmente, util para clasificacion de capturas o extraccion de informacion visual en entornos con requisitos de privacidad.
- Integracion en entornos de desarrollo con LM Studio u Ollama: al estar disponible en el Hub con esos formatos, un equipo puede descargar la cuantizacion y exponer el modelo como servicio local para pruebas de aplicaciones sin escribir codigo de servidor.
- Escenarios multilingues ingles-chino: el soporte nativo de ambos idiomas lo hace util para traduccion asistida, atencion al cliente bilingue o generacion de contenido para mercados de habla china e inglesa.
- Fine-tuning o experimentacion con adaptadores: aunque la cuantizacion GGUF no es el formato ideal para reentrenar, sirve para validar rapidamente el comportamiento del modelo base antes de invertir en infraestructura con los safetensors originales.

## Benchmarks y rendimiento
La model card incluye una imagen con los resultados publicados por el equipo Qwen para el modelo original en precision completa, pero no se proporcionan los valores numericos en texto y el autor indica explicitamente que no se midieron sobre estos archivos cuantizados. No se han publicado resultados de benchmarks en la informacion disponible para las versiones GGUF.

## Requisitos de hardware

| Cuantizacion | Tamano del archivo | Tabla n-gram (SSD) | Embedding (RAM) | Parte en GPU | GPU minima | VRAM libre restante |
|---|---:|---:|---:|---:|---|---:|
| Q2_K | 25,0 GB | 11,5 GB | 0,2 GB | 13,3 GB (12,4 GiB) | 16 GB | 3,6 GiB |
| Q3_K_M | 28,9 GB | 11,5 GB | 0,2 GB | 17,2 GB (16,0 GiB) | 24 GB | 8,0 GiB |
| Q4_K_M | 36,1 GB | 14,1 GB | 0,3 GB | 21,7 GB (20,2 GiB) | 24 GB | 3,8 GiB |
| Q5_K_M | 41,0 GB | 15,4 GB | 0,3 GB | 25,3 GB (23,6 GiB) | 32 GB | 8,4 GiB |

- VRAM estimada: entre 13,3 GB (Q2_K) y 25,3 GB (Q5_K_M) para los pesos, mas el espacio para cache KV y buffers de computo.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q3_K_M y Q4_K_M; A100 40 GB, H100 o RTX A6000 (48 GB) para Q5_K_M con margen amplio; GPUs de 16 GB como RTX 4080 o RTX 4070 Ti Super para Q2_K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 para Q3_K_M y Q4_K_M, y en GPUs de 16 GB para Q2_K.
- Opciones de despliegue: llama.cpp (build b12973 o superior, necesario para la arquitectura `qwen4_moe`), `llama-server`, `llama-mtmd-cli` para vision, LM Studio y Ollama.
- Almacenamiento: se recomienda SSD NVMe rapido, ya que la tabla n-gram se lee desde disco; el sistema operativo usa la RAM libre como cache.
- Latencia y throughput: no disponibles; el autor no midio la velocidad de lectura de la tabla desde el SSD ni el rendimiento de inferencia.
- Alternativa para GPUs mas pequenas: `--n-cpu-moe N` mantiene los expertos de N capas en RAM del sistema (mas lento, no probado por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-Qwen4-35B-A3B-GGUF | 56,4 B (MoE, ~3 B activos) | no disponible | apache-2.0 | GGUF | Cuantizacion comunitaria; tabla n-gram en disco |
| Qwen/Qwen4-35B-A3B | 56,4 B (MoE, ~3 B activos) | no disponible | apache-2.0 | safetensors, GGUF | Modelo original en BF16 (112,8 GB) |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4 B (MoE, ~3 B activos) | no disponible | apache-2.0 | GGUF | Repositorio fuente del que se parte; incluye el proyector de vision |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada. La diferencia principal entre Sakura y el repositorio de unsloth es la seleccion de cuantizaciones (Q2_K a Q5_K_M) y la documentacion detallada del reparto de memoria entre SSD, RAM y VRAM.

## Limitaciones y advertencias
- Cuantizacion comunitaria no oficial: el autor indica explicitamente que no es una release oficial del equipo Qwen; para produccion critica conviene validar contra el modelo original.
- Sin metricas de calidad: no se aportan perplexidad ni puntuaciones de benchmarks de las versiones cuantizadas; las perdidas por cuantizacion a 2 y 3 bits pueden ser significativas en tareas de razonamiento.
- Entrada de imagenes no probada: el proyector de vision se copia sin cambios, pero el autor declara que la entrada multimodal no ha sido testeada en esta release.
- Dependencia de version de llama.cpp: requiere un build que soporte la arquitectura `qwen4_moe` (b12973 o superior); versiones antiguas de LM Studio u Ollama pueden no cargar el modelo.
- Rendimiento dependiente del SSD: la tabla n-gram se lee desde disco, por lo que un almacenamiento lento degradara la latencia; no se han publicado mediciones al respecto.
- Idiomas limitados: solo ingles y chino declarados; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para estas cuantizaciones.
- Sesgos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se deben mantener la atribucion y los avisos de licencia del modelo original y del repositorio fuente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del modelo original en el commit de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/README.md
- Repositorio GGUF fuente (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
