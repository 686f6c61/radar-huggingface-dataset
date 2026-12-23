# rawmodels/flint-roleplay-antislop

## Resumen

flint-roleplay-antislop es un ajuste fino (finetune) del modelo base RecursiveSI/flint, desarrollado por rawmodels, orientado a escritura creativa y roleplay de personajes. El modelo parte de una arquitectura MoE de 39,8 mil millones de parametros totales con aproximadamente 2,5 mil millones de parametros activos (256 expertos, top-6 mas un experto compartido), lo que permite una inferencia mucho mas economica que un modelo denso del mismo tamano.

La modificacion principal consiste en un post-entrenamiento con GRPO (Group Relative Policy Optimization) sobre tareas de continuacion de texto con una rubrica de calidad de escritura ("antislop"), usando como juez a Claude Opus 5.5 y una recompensa calibrada sobre textos de referencia por dominio. El objetivo es reducir el estilo generico y repetitivo tipico de los modelos de lenguaje en ficcion y dialogo de personajes.

Es relevante ahora porque combina un MoE eficiente en activacion con un metodo de RL documentado y con evaluaciones reproducibles (comparativas ciegas por pares, fidelidad de cuantizacion), y se distribuye en BF16 safetensors y GGUF (BF16, Q8_0, Q4_K_M), lo que facilita su despliegue tanto en servidores como en equipos locales con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlintForCausalLM (transformer MoE): 49 capas, hidden 2048, 32 cabezas de consulta / 4 de KV, 256 expertos top-6 + experto compartido, atencion de ventana deslizante 513 + atencion completa, QK-norm por cabeza y attention sinks |
| Parametros totales | 39.785.287.456 (~39,8 B) |
| Parametros activos | ~2,5 B |
| Longitud de contexto | no disponible (la model card menciona ventana deslizante de 513 tokens combinada con atencion completa, sin cifra de contexto maximo) |
| Tipos de cuantizacion | BF16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 15 shards, 79,6 GB) y GGUF (BF16 79,6 GB, Q8_0 44,1 GB, Q4_K_M 25,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de RecursiveSI/flint (commit `2a247be`): un transformer MoE de 49 capas con dimension oculta 2048, 32 cabezas de consulta y 4 de clave-valor, 256 expertos con enrutamiento top-6 mas un experto compartido, atencion de ventana deslizante de 513 tokens combinada con atencion completa, normalizacion QK por cabeza y attention sinks. Mantiene el mismo tokenizador y plantilla de chat que Flint; el modo de razonamiento se desactiva con etiquetas think vacias.

El post-entrenamiento se realizo con GRPO (4 muestras por prompt, learning rate 1e-5, coeficiente KL beta 0,04) sobre prompts de continuacion de tweets con rubrica antislop. La recompensa se obtiene puntuando cada respuesta con Claude Opus 5.5 contra una rubrica de escritura por tarea, calibrada mediante un ajuste sigmoide sobre la distribucion de puntuaciones de textos de referencia por dominio (calibrated-v1), de modo que la senal mide la mejora frente a la escritura tipica de un modelo y no la escala bruta del juez. La recompensa final se multiplica por un factor de longitud. Los pesos resultantes se publican en BF16.

## Capacidades

- Generacion de texto en ingles con enfasis en escritura creativa, ficcion interactiva y dialogo de personajes.
- Roleplay multi-turno con tarjetas de personaje y escenas personalizadas.
- Reduccion de estilo generico ("slop") en prosa y continuacion de texto, medida con rubrica de calidad.
- Modo de razonamiento configurable mediante plantilla de chat (desactivado con etiquetas think vacias).
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp via GGUF.
- Capacidades de tool calling, agentes y vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Roleplay de personajes en produccion: el modelo esta ajustado especificamente para mantener voz y caracterizacion en conversaciones multi-turno con tarjetas de personaje; la evaluacion ciega por pares frente al base muestra 28 victorias, 22 derrotas y 14 empates en 64 comparaciones, lo que lo hace adecuado para aplicaciones de ficcion interactiva con moderacion propia.
- Ficcion interactiva y novelas visuales: con 39,8 B totales y ~2,5 B activos, el coste por token es bajo para un modelo de esta calidad, permitiendo generar continuaciones largas en servidores modestos con cuantizacion Q4_K_M (25,3 GB).
- Continuacion de texto creativo en pipelines editoriales: el RL antislop reduce formulaciones repetitivas y cliches, util para borradores de narrativa que luego se revisan humanamente.
- Despliegue local en estaciones de trabajo: la version Q4_K_M (25,3 GB) cabe en una GPU de 32 GB o en configuraciones multi-GPU consumer, con una divergencia KL de 0,050 respecto a BF16 y 90 % de coincidencia en el token top.
- Servido de alto rendimiento con vLLM: el modelo fue evaluado sirviendose con vLLM en BF16, por lo que existe una ruta de despliegue probada para entornos de inferencia concurrente.
- Base para post-entrenamiento adicional: al compartir arquitectura, tokenizador y plantilla de chat con Flint, sirve como punto de partida para ajustes especificos de dominio sin rehacer la infraestructura.
- Generacion de dialogos para prototipado de videojuegos: escenas de coqueteo y romance fueron evaluadas especificamente (16 escenas: 6 victorias, 7 derrotas, 3 empates), aunque con resultados mixtos que aconsejan validacion propia.

## Benchmarks y rendimiento

Evaluaciones sobre los pesos exactos publicados frente a RecursiveSI/flint oficial, servidos ambos con vLLM en BF16, temperatura 1.0, mismos prompts y semillas. Juez: Claude Opus 5.5.

Calidad de escritura en conjunto held-out (24 prompts, mayor es mejor):

| Metrica | Base | Este modelo | Delta |
|---|---:|---:|---:|
| Puntuacion de rubrica (0-10) | 4,92 | 5,90 | +0,98 |
| Recompensa calibrada (0-1) | 0,12 | 0,31 | +0,19 |

Roleplay, comparativa ciega por pares juzgada en ambos ordenes (una victoria debe sostenerse en los dos):

| Conjunto | n | Victorias este modelo | Victorias base | Empates |
|---|---:|---:|---:|---:|
| Todas las escenas (24 tarjetas held-out + 8 escenas propias, x2 semillas) | 64 | 28 | 22 | 14 |
| Solo escenas propias de romance/coqueteo | 16 | 6 | 7 | 3 |

En la rubrica absoluta de roleplay de la ejecucion los dos modelos estan cerca (base 6,38; este modelo 6,13; n=24); el autor advierte que las muestras son pequenas y con un solo juez, por lo que deben leerse como direccionales.

Fidelidad de cuantizacion (divergencia KL respecto al BF16 de este modelo, menor es mejor):

| GGUF | Receta | KLD media | Mismo token top |
|---|---|---:|---:|
| Q8_0 | expertos Q8_0; embeddings, salida, atencion, expertos compartidos y capas densas en BF16 | 0,0077 | 96 % |
| Q4_K_M | layout por tensor de bartowski para Flint + imatrix | 0,050 | 90 % |

Como referencia, los pesos BF16 de Flint difieren en KLD 0,0034 entre kernels de CPU y GPU en llama.cpp, y los presets estandar de `llama-quantize` pierden entre 1,5 y 2 veces mas (Q8_0 0,0119; Q4_K_M 0,099).

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~80 GB de pesos (15 shards, 79,6 GB); Q8_0 ~44,1 GB; Q4_K_M ~25,3 GB. Hay que sumar el espacio de cache KV, no cuantificado en las cifras anteriores.
- GPU recomendadas: BF16 requiere configuracion multi-GPU (por ejemplo, 2x A100 80 GB o 2x H100 80 GB); Q8_0 cabe en una A100/H100 de 80 GB; Q4_K_M cabe en una GPU de 32 GB (A100 40 GB, RTX 5090 de 32 GB o similar).
- GPU consumer: Q4_K_M (25,3 GB) es la unica variante viable en consumer de gama alta con 32 GB de VRAM; en GPUs de 24 GB no cabe completa en VRAM y requeriria descarga parcial a RAM.
- Opciones de despliegue: vLLM (ruta usada en la evaluacion), llama.cpp (soporte GGUF explicito), y cualquier runtime compatible con transformers/safetensors. Ollama y TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se conoce la relacion de activacion (~2,5 B activos de 39,8 B totales), que reduce el coste computacional por token frente a un denso de mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint-roleplay-antislop | 39,8 B totales / ~2,5 B activos (MoE) | no disponible | Roleplay y escritura creativa con RL antislop | Apache 2.0 | HF (safetensors + GGUF) |
| RecursiveSI/flint (base) | 39,8 B totales / ~2,5 B activos (MoE) | no disponible | Modelo base generalista en ingles | Apache 2.0 (segun este finetune) | HF |
| Otras alternativas de roleplay del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos medidos es frente al modelo base: +0,98 en rubrica de calidad (5,90 vs 4,92) y 28/22/14 en comparativa ciega de roleplay. No se dispone de datos de benchmarks frente a modelos de terceros.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue.
- El contenido de roleplay puede incluir temas adultos; el autor recomienda desplegar con una capa de moderacion propia y cumplir la legislacion aplicable.
- El comportamiento de seguridad se hereda de Flint y no fue objetivo del entrenamiento, por lo que no hay garantias adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Las evaluaciones se basan en muestras pequenas (n=24 y n=64) con un unico juez (Claude Opus 5.5); el propio autor las califica de direccionales.
- En escenas de romance/coqueteo el resultado frente al base es ligeramente desfavorable (6 victorias, 7 derrotas, 3 empates en 16 escenas), por lo que conviene validar en el dominio concreto de uso.
- La longitud de contexto maxima no esta documentada; la ventana deslizante de 513 tokens limita el alcance de la atencion local.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado y su moderacion son responsabilidad del desplegador.
- El repo ocupa 228,7 GB en total por incluir todas las variantes; descargar solo la cuantizacion necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rawmodels/flint-roleplay-antislop
- Modelo base RecursiveSI/flint: https://huggingface.co/RecursiveSI/flint
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Carpeta GGUF del modelo: https://huggingface.co/rawmodels/flint-roleplay-antislop/tree/main/gguf
