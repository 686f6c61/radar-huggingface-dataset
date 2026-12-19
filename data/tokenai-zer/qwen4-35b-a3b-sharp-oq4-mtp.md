# TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ4-mtp

## Resumen

Qwen4-35B-A3B-Sharp-oQ4-mtp es una cuantizacion en 4 bits del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario TokenAI-zer para ejecucion en Apple Silicon mediante la libreria MLX y el runtime oMLX. No es un ajuste fino: los pesos son los del modelo base cuantizados, a los que se anade una plantilla de chat "Sharp" (procedente del proyecto Qwen-Sharp-Chat-Templates de peculiar-ragdoll) que instruye al modelo a responder de forma directa, sin preambulos ni relleno. Segun la model card, esta plantilla reduce un 47% el tiempo total de respuesta y un 55% los tokens de razonamiento en preguntas cotidianas, y puede desactivarse con el parametro `terse: false`.

El modelo es un MoE multimodal (imagen-texto) con arquitectura Qwen4MoeForConditionalGeneration: 40 capas que combinan Gated DeltaNet y Qwen Sparse Attention en proporcion 3:1, 256 expertos enrutados con top-8 mas un experto compartido, y una tabla de n-gram embeddings. Incluye vision y una cabeza MTP (multi-token prediction) de la actualizacion de Qwen del 7 de diciembre de 2026, pensada para decodificacion especulativa en oMLX Lightning MTP.

Su relevancia practica es que permite ejecutar un modelo MoE de gran tamano en equipos Apple Silicon con 32,80 GiB de pesos, manteniendo contexto configurado de hasta 1.048.576 tokens (limitado por la memoria disponible) y una velocidad de decodificacion reportada de 188 tok/s en un M5 Max. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas (Gated DeltaNet + Qwen Sparse Attention 3:1), hidden size 2048, MoE con 256 expertos enrutados top-8 + 1 compartido, n-gram embeddings, cabeza MTP |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el modelo de lenguaje, 20,480B en la tabla n-gram, 0,859B en la cabeza MTP, 0,447B en el encoder de vision) |
| Parametros activos | no disponible (el nombre del modelo indica A3B, pero la model card no detalla el numero exacto de parametros activos) |
| Longitud de contexto | 1.048.576 tokens en config; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | Affine 4-bit grupo 64, Affine 4-bit grupo 32, Affine 8-bit grupo 64, Affine 6-bit grupo 64, Affine 8-bit grupo 128 y BF16 (encoder de vision); 4,958 bits/peso efectivos en el conjunto |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, 32,80 GiB / 35,22 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de 40 capas que alterna Gated DeltaNet (un mecanismo de atencion lineal de estado recurrente) con Qwen Sparse Attention en proporcion 3:1, con un tamano oculto de 2048. La capa MoE dispone de 256 expertos enrutados con top-8 activos mas un experto compartido, y se complementa con una tabla de n-gram embeddings de 20.480B parametros logicos. La cabeza MTP (multi-token prediction) es una capa adicional introducida en la actualizacion de Qwen del 7 de diciembre de 2026, que oMLX Lightning MTP aprovecha para decodificacion especulativa.

Esta variante concreta no ha sido reentrenada ni ajustada: la model card indica explicitamente "Fine-tuning: none". El proceso consistio en cuantizar el release BF16 (revision `849378c`) con oMLX oQ4 (grupo 64 por defecto) y sustituir la cabeza MTP por la version actualizada (revision `c93e56b`) en Affine 4-bit grupo 64. Sobre los pesos se aplica la plantilla de chat Sharp, que anade unos 155 tokens al inicio de cada conversacion y puede desactivarse. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con un modo "terse" activado por defecto que reduce la verbosidad y los tokens de razonamiento.
- Comprension de imagenes (pipeline image-text-to-text) mediante un encoder de vision incluido en el checkpoint.
- Generacion de codigo y matematicas; la model card indica que en tareas de codigo y matematicas dificiles la plantilla terse no aporta diferencias significativas.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de agentes y bucles de herramientas: la model card recomienda `terse: false` para agentes de codigo y tool loops, aunque no detalla si el modelo base expone function calling nativo.
- Decodificacion especulativa mediante la cabeza MTP integrada, compatible con oMLX Lightning MTP.
- Plantilla de chat configurable: `terse` activado o desactivado por peticion (via `chat_template_kwargs`) o de forma persistente en los ajustes de oMLX.
- Etiquetas think presentes en la plantilla de chat del modelo base (mencionadas indirectamente por la reduccion de "thinking tokens").

## Casos de uso

- Chat y preguntas cotidianas en Apple Silicon: con `terse` activado por defecto, el modelo responde en un 47% menos de tiempo y con un 55% menos de tokens de razonamiento, lo que lo hace adecuado para asistentes interactivos en un Mac con memoria unificada.
- Agentes de codigo y bucles de herramientas: con `terse: false` el comportamiento coincide con el de Qwen original; segun la model card, en pruebas de arreglo de proyectos se resolvieron los mismos casos con aproximadamente un 15% mas de tokens, por lo que es la configuracion recomendada para pipelines de agentes.
- Analisis de imagenes y documentos con texto: el pipeline image-text-to-text permite describir imagenes, extraer informacion de capturas o responder preguntas sobre figuras dentro de un flujo multimodal.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o scripts sobre macOS sin depender de la nube, aprovechando la decodificacion especulativa MTP para reducir la latencia.
- Procesamiento de contextos largos: con 1.048.576 tokens configurados (sujeto a memoria disponible), es util para resumir repositorios, analizar conversaciones extensas o trabajar con documentos largos en ingles o chino.
- Evaluacion de calidad de respuestas concisas: la plantilla Sharp permite comparar el efecto de la verbosidad sobre la precision; la model card advierte que en preguntas tipo examen MMLU-Pro baja de 86,3% a 81,7%, por lo que conviene desactivar `terse` en ese escenario.
- Despliegue local de un MoE multimodal con licencia Apache 2.0 para prototipos internos o investigacion, sin costes de API y con control total de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta mediciones internas del autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Tiempo de respuesta en preguntas cotidianas | -47% | Con `terse` activado frente a la plantilla original |
| Tokens de razonamiento | -55% | Con `terse` activado |
| Retencion de hechos clave | 239 de 240 | Prueba propia del autor con `terse` activado |
| MMLU-Pro | 86,3% -> 81,7% | Dato citado del autor de la plantilla Sharp con `terse` activado |
| Velocidad de decodificacion (oQ4-mtp) | 188 tok/s | 12 ejecuciones en Apple M5 Max (18 CPU, 40 GPU, 128 GB), macOS 27.2.1, oMLX 0.8.6rc2 |
| Velocidad de decodificacion (oQ8-mtp) | 159 tok/s | Mismo entorno |
| Respuesta completa a pregunta cotidiana | 6,0 s (oQ4) / 7,4 s (oQ8) | Mismo entorno |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32,80 GiB (35,22 GB) solo para los pesos en oQ4-mtp; hay que sumar la cache KV y el contexto, que con ventanas muy largas puede crecer de forma significativa.
- La variante oQ8-mtp ocupa 57,79 GiB (62,05 GB), por lo que requiere equipos con al menos 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor midio en un Apple M5 Max con 128 GB. No se proporcionan datos para GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual, ya que el formato es MLX para Apple Silicon; en Mac, un equipo con 48-64 GB o mas es lo minimo razonable para oQ4-mtp.
- Opciones de despliegue: oMLX 0.8.5 o superior (probado en 0.8.6rc2) con Trust Remote Code activado; no es compatible con llama.cpp, vLLM ni Ollama, porque el repositorio es MLX safetensors, no GGUF ni PyTorch.
- Latencia y throughput: 188 tok/s de decodificacion en M5 Max con oQ4-mtp y MTP activado; 6,0 s para una respuesta completa a una pregunta cotidiana.
- Requisito adicional: el tokenizer y el renderizado del chat ejecutan codigo Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`), por lo que es obligatorio activar Trust Remote Code.

## Comparativa con modelos similares

| Modelo | Parametros logicos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sharp-oQ4-mtp (este) | 56,823B en checkpoint (35,038B LM + 20,480B n-gram + 0,859B MTP + 0,447B vision) | 1.048.576 tokens en config | MLX safetensors, 4,958 bits/peso | Apache 2.0 | Plantilla Sharp, MTP actualizado, 32,80 GiB |
| Qwen4-35B-A3B-Sharp-oQ8-mtp | Igual | Igual | MLX safetensors, 8,736 bits/peso | Apache 2.0 | 57,79 GiB, 159 tok/s, mas fiel al BF16 |
| Qwen/Qwen4-35B-A3B (base) | No disponible en la informacion | No disponible en la informacion | BF16 (revision `849378c`) | Apache 2.0 | Modelo original de Qwen, sin plantilla Sharp |
| Nail-Qwen4-35B-A3B-GGUF | No disponible en la informacion | No disponible en la informacion | GGUF | No disponible en la informacion | Misma plantilla Sharp, para llama.cpp |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es con perdida: la model card lo advierte explicitamente y recomienda oQ8-mtp si se busca mayor fidelidad al BF16.
- La plantilla `terse` reduce la precision en preguntas tipo examen: el autor de la plantilla reporta una caida de MMLU-Pro de 86,3% a 81,7%, por lo que conviene desactivarla en evaluaciones de conocimiento.
- En agentes de codigo y bucles de herramientas, `terse` no aporta ahorro y puede aumentar el consumo de tokens en torno a un 15%, segun las pruebas del autor.
- El modelo solo soporta ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- El contexto configurado de 1.048.576 tokens es teorico: el contexto usable depende de la memoria disponible, y en oQ4-mtp los pesos ya consumen 32,80 GiB.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo Python del repositorio; es un riesgo de seguridad a evaluar en entornos de produccion.
- Dependencia de oMLX 0.8.5 o superior y de Apple Silicon; no hay soporte para CUDA, llama.cpp ni vLLM.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible.
- El autor declara no estar afiliado a Qwen, Alibaba ni peculiar-ragdoll; la variante es una integracion de terceros, no un release oficial.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ4-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ8-mtp
- Plantilla Sharp Qwen4 (peculiar-ragdoll): https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/tree/main/qwen4
- Modelo GGUF con la misma plantilla: https://huggingface.co/peculiar-ragdoll/Nail-Qwen4-35B-A3B-GGUF
- Licencia: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Sharp-oQ4-mtp/blob/main/LICENSE
