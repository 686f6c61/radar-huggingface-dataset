# Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-S

## Resumen

Inkling-2-Mini-LLVQ-Tetra-S es una cuantizacion de 2 bits del modelo Inkling 2 Mini de Thinking Machines (26.400 millones de parametros, arquitectura de mezcla de expertos con 3.072 expertos), realizada por el autor independiente Pier-Jean mediante una tecnica propia denominada LLVQ Tetra. El metodo codifica los pesos de los expertos como codigos de red de Leech, usando 48 bits por bloque de 24 pesos, y los mantiene comprimidos en la tarjeta grafica: un unico kernel CUDA los decodifica y multiplica sin materializarlos nunca en memoria.

El resultado ocupa 8,15 GB de pesos (2,47 bits por parametro) mas 0,64 GB de cabeza de borrador para decodificacion especulativa, lo que permite servir un modelo MoE de 26.400 millones de parametros en una GPU de consumo de generacion RTX 40 o superior con 8,78 GB de descarga. Es relevante porque demuestra que la cuantizacion extrema por reticulos puede llevar modelos MoE de gran tamano a hardware modesto manteniendo la API compatible con OpenAI y Ollama y el soporte de tool calling.

Se trata de una vista previa solo de texto (sin torre de vision) y con un runtime propio en Rust y CUDA, no compatible con vLLM, llama.cpp ni Ollama nativos. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), modelo base Inkling 2 Mini de Thinking Machines |
| Parametros totales | 26.400 millones (26,4B); 683 millones fuera de los expertos en 16 bits |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se probo un prompt de 8.791 tokens en la validacion del runtime) |
| Tipos de cuantizacion | 2 bits aproximados: 2,47 bits por parametro; codigos de red de Leech, 48 bits por bloque de 24 pesos |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para el modelo base y `mtp.safetensors` para la cabeza de borrador; archivos propios en `layers/` y `tables/` con formato llvq (no legibles por el Hub) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines, un transformer de mezcla de expertos con 26.400 millones de parametros y 3.072 expertos. La cuantizacion LLVQ Tetra no entrena pesos: los codigos se obtienen mediante una busqueda ponderada por la matriz Hessiana sobre texto de calibracion, y los expertos se almacenan como codigos de red de Leech. En inferencia, un kernel CUDA decodifica y multiplica los pesos comprimidos directamente en la tarjeta, sin escribir nunca la matriz completa en memoria.

La innovacion principal es la decodificacion especulativa mediante una cabeza de borrador (`mtp.safetensors`, 0,64 GB) que forma parte del paquete descargado pero no del modelo. Segun el autor, las respuestas de la decodificacion especulativa coinciden con las del bucle simple. El runtime (`llvq-tetra`) esta escrito en Rust con kernels CUDA y expone rutas compatibles con OpenAI y Ollama, con soporte de tool calling. Las versiones XS y XXS (7,75 GB y 7,14 GB) son el mismo modelo ligeramente mas alejado del nativo y se sirven con el bucle simple; las versiones M a XXL (9 a 17 GB) estan anunciadas como proximas y el motor aun no las ejecuta a velocidad utilizable.

## Capacidades

- Generacion de texto y razonamiento con bloque de razonamiento previo a la respuesta (etiquetas think), incluso en el nivel de esfuerzo minimo.
- Tool calling y function calling a traves de la API compatible con OpenAI y la ruta compatible con Ollama.
- Compatibilidad con clientes OpenAI y Ollama mediante `llvq serve`.
- Streaming de respuestas y conversaciones de multiples turnos.
- Decodificacion especulativa con la cabeza de borrador en LLVQ_S (release v0.1.6 o posterior).
- Solo texto en esta vista previa: la torre de vision no esta incluida en el repositorio.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el servidor expone una ruta compatible con OpenAI con tool calling, de modo que un asistente puede consultar sistemas internos mediante funciones y mantener conversaciones de varios turnos; el prompt de 8.791 tokens validado indica margen para historiales largos, aunque la longitud de contexto no esta publicada.
- Generacion de codigo asistida en local: al caber en una GPU de consumo de generacion RTX 40 o superior con 8,78 GB, es adecuado para entornos de desarrollo sin acceso a la nube, con tool calling para invocar ejecutores de pruebas o linters.
- Despliegue de un MoE de 26,4B en hardware modesto: una unica GPU NVIDIA L4 sirve el modelo a entre 45,85 y 85,03 tokens por segundo en modo greedy con decodificacion especulativa, frente a 36,05-40,47 del bucle simple, lo que lo hace viable para servicios de inferencia con presupuesto de VRAM reducido.
- Agentes de multiples pasos: el bloque de razonamiento previo y el soporte de tool calling permiten cadenas de razonamiento y llamadas a herramientas; conviene asignar un limite de tokens generosos porque una respuesta corta puede quedar consumida solo por el razonamiento.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores que estudian cuantizacion de 2 bits por reticulos pueden reproducir las cifras del autor con el runtime publicado y comparar LLVQ_S, XS y XXS, que son el mismo modelo con distinto grado de alejamiento del nativo.
- Integracion en pipelines existentes compatibles con Ollama: la ruta compatible con Ollama permite sustituir un modelo local por este sin reescribir el cliente, siempre que el entorno sea Linux con GPU NVIDIA RTX 40 o posterior y driver 550 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son de velocidad, medidos por el autor en una NVIDIA L4, batch 1, modo greedy:

| Metrica | LLVQ_S con bucle especulativo | LLVQ_S con bucle simple |
|---|---|---|
| Velocidad de decodificacion (tokens/s) | 45,85 - 85,03 | 36,05 - 40,47 |
| Coincidencia de respuestas greedy | Iguales al bucle simple (6 de 6) | Referencia |

## Requisitos de hardware

- VRAM estimada: alrededor de 8,78 GB de descarga (8,15 GB de pesos mas 0,64 GB de cabeza de borrador); el modelo permanece comprimido en la tarjeta, por lo que la VRAM necesaria se aproxima a ese tamano mas el contexto.
- GPU recomendadas: NVIDIA L4 (medida por el autor), y en general tarjetas NVIDIA de generacion RTX 40 o posterior con driver 550 o superior.
- Cabe en GPU de consumo: si, en tarjetas RTX 40 o posteriores con al menos 9-10 GB de VRAM; las versiones XS (7,75 GB) y XXS (7,14 GB) reducen el requisito.
- Opciones de despliegue: exclusivamente el runtime propio `llvq-tetra` (Rust y CUDA), instalable con un script y ejecutable con `llvq run inkling2:mini` o `llvq serve`; no hay soporte para vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: 45,85-85,03 tokens/s con decodificacion especulativa y 36,05-40,47 tokens/s sin ella en una NVIDIA L4, batch 1, greedy.
- Requisitos de entorno: Linux, sin compilador ni CUDA toolkit; el campo `inference: false` de la model card indica que la libreria `llvq` no ejecuta inferencia por si sola.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LLVQ-Tetra-S | 26,4B MoE, 2,47 bits/param | no disponible | 45,85-85,03 tok/s en L4 (especulativo) | Apache 2.0 | Runtime llvq-tetra, 8,78 GB |
| Inkling-2-Mini-LLVQ-Tetra-XS | 26,4B MoE, misma tecnica | no disponible | bucle simple | Apache 2.0 | Runtime llvq-tetra, 7,75 GB |
| Inkling-2-Mini-LLVQ-Tetra-XXS | 26,4B MoE, misma tecnica | no disponible | bucle simple | Apache 2.0 | Runtime llvq-tetra, 7,14 GB |
| Inkling 2 Mini (nativo, Thinking Machines) | 26,4B MoE | no disponible | no disponible | no disponible | 19,53 GB, texto y vision |
| LLVQ Tetra Qwen (Qwen3 4B, 8B y 14B) | 4B, 8B y 14B | no disponible | no disponible | no disponible | Coleccion en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar la calidad de estas variantes con el modelo nativo ni con alternativas de otros autores.

## Limitaciones y advertencias

- Vista previa: solo texto, sin torre de vision, y los archivos estan en el formato que lee el motor del autor, con `inference: false` en la model card.
- Solo ingles: el unico idioma declarado es `en`; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad, por lo que no hay evidencia publica sobre la fidelidad de las respuestas tras la cuantizacion de 2 bits.
- Bloque de razonamiento obligatorio: el modelo escribe razonamiento antes de responder incluso en el nivel minimo de esfuerzo, de modo que limites de tokens bajos pueden dejar la respuesta sin contenido.
- Ecosistema cerrado: requiere el runtime `llvq-tetra` en Linux con GPU NVIDIA RTX 40 o posterior y driver 550 o superior; no funciona con vLLM, llama.cpp, Ollama nativo ni TGI.
- Versiones incompletas: las tallas M a XXL (9-17 GB) estan anunciadas como proximas y el runtime las rechaza desde la release v0.1.5.
- Cifras autoinformadas: todas las medidas de velocidad son del autor, en una sola tarjeta y con batch 1; no hay verificacion independiente.
- Dependencia de versiones del runtime: copias antiguas de LLVQ_S no incluyen la cabeza de borrador y las releases anteriores a v0.1.4 no reconocen XS ni XXS.
- Recuento de parametros del Hub: la insignia muestra 0,7B en F32/BF16 porque solo cuenta `model.safetensors`; los 26,4B reales incluyen los expertos en formatos que el Hub no lee.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la trazabilidad de la calibracion deben verificarse antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-S
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante LLVQ_XS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XS
- Variante LLVQ_XXS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XXS
- Coleccion LLVQ Tetra - Qwen: https://huggingface.co/collections/Pier-Jean/llvq-tetra-qwen
- Runtime llvq-tetra: https://github.com/pjmalandrino/llvq-tetra
- Instalador: https://github.com/pjmalandrino/llvq-tetra/releases/latest/download/install.sh
- Articulos referenciados en los tags: arxiv:2603.11021 y arxiv:2609.35465 (no se ha verificado su contenido)
