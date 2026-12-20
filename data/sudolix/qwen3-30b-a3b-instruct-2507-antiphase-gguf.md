# sudolix/Qwen3-30B-A3B-Instruct-2507-Antiphase-GGUF

## Resumen

Qwen3-30B-A3B-Instruct-2507-Antiphase-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por Sudolix mediante su metodo de compresion propietario llamado Antiphase. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 30.532.122.624 parametros totales, de los que solo unos 3B se activan por token, lo que permite inferencia rapida incluso cuando parte de los pesos reside en memoria del sistema.

La relevancia de esta ficha concreta reside en el tamano: el archivo GGUF ocupa 10,25 GB frente a los 32,5 GB del original en Q8_0, lo que permite ejecutar un modelo de 30B en tarjetas graficas de 8 GB de VRAM delegando los expertos no residentes en RAM del sistema. El autor reporta que el archivo mantiene una divergencia KL de 0,079 frente al original en WikiText-2, inferior a la de cuantizaciones comparables de Unsloth (0,114) o ByteShape (0,246).

La licencia es Apache 2.0, heredada del modelo original, y el repo se distribuye como un unico archivo GGUF compatible con llama.cpp, LM Studio y Ollama. No es un fine-tune: conserva el comportamiento, la plantilla de chat y la licencia del Qwen3-30B-A3B-Instruct-2507 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen3-30B-A3B-Instruct-2507 |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | Aproximadamente 3B por token (segun el autor y la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | GGUF comprimido con Antiphase, archivo unico de 10,25 GB; no se detallan otros niveles en la model card |
| Idiomas soportados | Ingles (`en`) segun los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 10,25 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-30B-A3B-Instruct-2507: un transformer de tipo Mixture-of-Experts con 30,5B parametros totales y aproximadamente 3B activos por token. Esta relacion de activacion explica el rendimiento observado: el autor reporta 45-48 tokens/s en una RTX 5060 Ti de 8 GB con un Ryzen 7 7800X3D y 32 GB de RAM, y unos 26 tokens/s en builds antiguos de llama.cpp que fuerzan todos los expertos a memoria del sistema con `-ngl 99 --cpu-moe`.

El entrenamiento del modelo base no se detalla en la informacion disponible; esta ficha se centra en la cuantizacion. Antiphase es un metodo de compresion desarrollado por Sudolix que reduce el archivo de 32,5 GB (Q8_0) a 10,25 GB sin cambiar la plantilla de chat ni el comportamiento del modelo. El autor afirma haber verificado que ninguna de las preguntas de evaluacion (GSM8K, ARC, MMLU, WikiText-2) ni los chats del examen aparecen en el texto de practica usado durante la compresion.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat heredada del modelo original.
- Razonamiento y matematicas: el autor reporta 93,6% en GSM8K completo (1.319 preguntas), practicamente a la par que la cuantizacion de Unsloth (93,9%).
- Conocimiento general: 81,5% en MMLU y 93,9% en ARC en el examen del autor, frente a 83,7% y 95,0% del original.
- Ejecucion en hardware de gama media: disenado para correr en GPUs de 8 GB con parte de los expertos en RAM del sistema.
- Compatibilidad con llama.cpp, LM Studio y Ollama mediante un unico archivo GGUF.
- Soporte de tool calling / function calling y modo agente: no disponible en la informacion proporcionada para esta cuantizacion concreta; depende del modelo base.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos de gama media: con un archivo de 10,25 GB y llama-server, un usuario con una GPU de 8 GB puede desplegar un modelo de 30B en local para chat multi-turno en ingles, con la ventaja de que solo ~3B parametros se activan por token.
- Prototipado de agentes en estaciones de trabajo sin GPU de datacenter: la combinacion de MoE disperso y cuantizacion Antiphase permite ejecutar el modelo en un portatil o torre con 32 GB de RAM y una GPU consumer, manteniendo velocidades de 45-48 tokens/s.
- Evaluacion de cuantizaciones en pipelines de investigacion: el repo incluye metodologia reproducible con `llama-perplexity --kl-divergence` frente al Q8_0 original, util para comparar tecnicas de compresion en WikiText-2 y GSM8K.
- Generacion de codigo y matematicas en entornos con restricciones de VRAM: el rendimiento en GSM8K (93,6%) lo hace adecuado para tareas de razonamiento aritmetico en local, aunque sin garantias de tool calling documentadas en esta cuantizacion.
- Despliegue via Ollama o LM Studio para usuarios finales: el autor documenta `ollama run hf.co/sudolix/...` y la busqueda directa en LM Studio, lo que simplifica la distribucion a equipos no tecnicos.
- Servidor HTTP local con llama-server: el ejemplo `llama-server -hf sudolix/... -c 8192` expone una API en `http://127.0.0.1:8080`, adecuada para integrar el modelo en aplicaciones internas con contexto de 8K.
- Comparativa de metodos de cuantizacion: util como referencia para equipos que evaluan Antiphase frente a Unsloth UD-IQ2_XXS, ByteShape IQ3_S o las cuantizaciones estandar de llama.cpp en tareas de chat y conocimiento general.

## Benchmarks y rendimiento

Datos reportados por el autor (Sudolix) el 17 de diciembre de 2026, medidos con las herramientas de llama.cpp en una RTX 5060 Ti:

| Archivo | Tamano | KL divergencia WikiText-2 (menor es mejor) | Perplejidad WikiText-2 | GSM8K (1.319) |
|---|---|---|---|---|
| Original (Q8_0) | 32,5 GB | 0 | 7,49 | no ejecutado |
| Antiphase (este archivo) | 10,25 GB | 0,079 | 7,92 | 93,6% |
| Unsloth UD-IQ2_XXS | 10,34 GB | 0,114 | 8,04 | 93,9% |

Examen de chat propio del autor (62 chats no vistos durante la compresion, 16 de diciembre de 2026):

| Archivo | Tamano | KL divergencia en chats (menor es mejor) | Misma siguiente palabra |
|---|---|---|---|
| Antiphase (este archivo) | 10,25 GB | 0,099 | 90,2% |
| Unsloth UD-IQ2_XXS | 10,34 GB | 0,161 | 87,9% |
| llama.cpp IQ2_M estandar | 10,17 GB | 0,214 | 86,0% |
| ByteShape IQ3_S 2,69 bpw | 10,26 GB | 0,246 | 84,5% |
| llama.cpp automatic | 10,25 GB | 0,308 | 82,7% |

Resultados en opcion multiple: 93,9% en ARC y 81,5% en MMLU para esta cuantizacion, frente a 95,0% y 83,7% del original. El autor indica que en el conjunto completo de GSM8K la diferencia de 0,3 puntos con Unsloth esta dentro del ruido.

## Requisitos de hardware

- VRAM estimada: el autor demuestra ejecucion en una GPU de 8 GB (RTX 5060 Ti) con `llama-server -c 8192`, dejando que llama.cpp coloque en GPU lo que quepa y el resto de expertos en RAM del sistema.
- GPU recomendadas: RTX 5060 Ti 8 GB (configuracion medida por el autor); cualquier GPU consumer con 8 GB o mas deberia funcionar con colocacion automatica. No se reportan mediciones en A100, H100 ni RTX 4090.
- RAM del sistema: 32 GB recomendados segun la configuracion del autor; con builds antiguos de llama.cpp y `-ngl 99 --cpu-moe`, todos los expertos van a memoria del sistema.
- Cabe en GPU consumer: si, en tarjetas de 8 GB con colocacion automatica de llama.cpp.
- Opciones de despliegue: llama.cpp (build del 16 de diciembre de 2026 probado por el autor), LM Studio (busqueda en el catalogo), Ollama (`ollama run hf.co/sudolix/Qwen3-30B-A3B-Instruct-2507-Antiphase-GGUF`). vLLM y TGI no se mencionan en la informacion disponible.
- Rendimiento: 45-48 tokens/s en RTX 5060 Ti 8 GB + Ryzen 7 7800X3D + 32 GB RAM con colocacion automatica; ~26 tokens/s con `-ngl 99 --cpu-moe` en builds antiguos de llama.cpp.

## Comparativa con modelos similares

| Modelo / archivo | Parametros | Contexto | Licencia | Tamano | Rendimiento relativo |
|---|---|---|---|---|---|
| Antiphase (este archivo) | 30,5B totales, ~3B activos | no disponible | Apache 2.0 | 10,25 GB | KL 0,079 (WikiText-2), GSM8K 93,6% |
| Unsloth UD-IQ2_XXS | 30,5B totales, ~3B activos | no disponible | Apache 2.0 | 10,34 GB | KL 0,114, GSM8K 93,9% |
| llama.cpp IQ2_M estandar | 30,5B totales, ~3B activos | no disponible | Apache 2.0 | 10,17 GB | KL 0,214 en chats |
| ByteShape IQ3_S 2,69 bpw | 30,5B totales, ~3B activos | no disponible | Apache 2.0 | 10,26 GB | KL 0,246 en chats |
| Qwen3-30B-A3B-Instruct-2507 original (Q8_0) | 30,5B totales, ~3B activos | no disponible | Apache 2.0 | 32,5 GB | Referencia (KL 0) |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen3-30B-A3B-Instruct-2507, por lo que comparten arquitectura, licencia y capacidades; la diferencia esta en el metodo de compresion y en la fidelidad relativa al original.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL 0,079 en WikiText-2 y 0,099 en chats frente al original, con 90,2% de coincidencia en la siguiente palabra.
- El modelo base esta orientado a ingles segun los metadatos del Hub; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- No se documentan capacidades de tool calling, function calling ni modo agente especificas de esta cuantizacion; conviene verificar el comportamiento en el modelo base antes de usarlo en produccion.
- El metodo Antiphase es propietario de Sudolix y los benchmarks son auto-reportados por el autor; no se han publicado evaluaciones independientes en la informacion disponible.
- La longitud de contexto del modelo base no se detalla en la ficha; el ejemplo de llama-server usa `-c 8192`, pero no se confirma cual es el maximo soportado.
- Requiere builds recientes de llama.cpp (16 de diciembre de 2026) para la colocacion automatica; en builds antiguos hay que usar `-ngl 99 --cpu-moe` con penalizacion de velocidad (~26 tokens/s frente a 45-48).
- Riesgo de alucinacion inherente a modelos de 30B en tareas de conocimiento general: MMLU 81,5% frente a 83,7% del original.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3-30B-A3B-Instruct-2507 y sus terminos asociados antes de desplegar en produccion.
- El repositorio tiene muy poca traccion (662 descargas, 1 like) y fue creado en diciembre de 2026; no hay historial de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sudolix/Qwen3-30B-A3B-Instruct-2507-Antiphase-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/blob/main/LICENSE
- Discord de Sudolix: https://discord.gg/sudolix
- Contacto comercial de Sudolix: contact@sudolix.com
