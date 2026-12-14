# Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-S

## Resumen

Inkling-2-Mini-LLVQ-Tetra-S es una cuantizacion de 2 bits del modelo Inkling 2 Mini de Thinking Machines (26.400 millones de parametros, arquitectura de mezcla de expertos), realizada por el desarrollador independiente Pier-Jean mediante su metodo LLVQ (Leech-lattice vector quantization). El resultado comprime los 26.400 millones de parametros en un checkpoint de 8,15 GB (2,47 bits por parametro) que se ejecuta integramente en una sola GPU de consumo o profesional de gama media, manteniendo los pesos comprimidos en memoria y decodificandolos dentro de un kernel CUDA fusionado.

El modelo base es un MoE de 26.400 millones de parametros con 3.072 expertos, orientado a generacion de texto, razonamiento con bloque de pensamiento previo y llamadas a herramientas. La cuantizacion no entrena nada: los codigos de la retícula de Leech (48 bits por bloque de 24 pesos) se obtienen mediante una busqueda ponderada por la matriz hessiana sobre texto de calibracion, lo que preserva la curvatura local de la funcion de perdida en lugar de minimizar un error cuadratico simple.

Su relevancia practica es que permite servir un MoE de 26.400 millones de parametros con 8,4 GB de VRAM y una API compatible con OpenAI y Ollama, a 72 tokens por segundo en una L40S y 37 en una L4. Es un preview solo de texto (la torre de vision no esta incluida) y requiere el runtime propietario `llvq-tetra`, disponible para Linux con GPU NVIDIA RTX 40 o superior y para macOS con Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 3.072 expertos; pesos comprimidos con cuantizacion vectorial sobre retícula de Leech (LLVQ Tetra) |
| Parametros totales | 26.400 millones (683 millones fuera de los expertos, en 16 bits) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido prompts de 9.000 tokens sin error) |
| Tipos de cuantizacion | 2 bits efectivos (2,47 bits por parametro); variantes LLVQ_XXS (7,14 GB), LLVQ_XS (7,75 GB), LLVQ_S (8,15 GB); LLVQ_M a LLVQ_XXL (9-17 GB) anunciadas como proximas |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para las capas densas, mas directorios `layers/` y `tables/` en formato propio LLVQ que el Hub no interpreta |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26.400 millones de parametros totales, de los cuales 683 millones (capas de atencion, embeddings, normalizaciones y cabecera de salida) permanecen en 16 bits en el fichero `model.safetensors`. Los 3.072 expertos se almacenan como codigos de retícula de Leech: cada bloque de 24 pesos se codifica en 48 bits, lo que da 2 bits por peso en la parte experta y 2,47 bits por parametro contando las tablas.

No hubo entrenamiento ni ajuste fino en esta cuantizacion. Los codigos se generan mediante una busqueda ponderada por la matriz hessiana sobre un corpus de calibracion, un criterio que aproxima el impacto del error de cuantizacion en la salida del modelo en lugar de minimizar la distancia euclidiana de los pesos. La innovacion de ingenieria es el kernel CUDA fusionado: los pesos nunca se descomprimen a un buffer intermedio, sino que se decodifican y se multiplican en el mismo paso, lo que explica que un modelo de 26.400 millones de parametros quepa en 8,4 GB de VRAM. El runtime esta escrito en Rust con extensiones CUDA y soporta tambien Metal en Apple Silicon.

## Capacidades

- Generacion de texto en ingles con bloque de razonamiento previo a la respuesta (etiquetas think), activo incluso en el nivel de esfuerzo de razonamiento mas bajo.
- Razonamiento multi-paso y descomposicion de problemas dentro del bloque de pensamiento.
- Llamadas a herramientas (tool calling) verificadas en las 13 comprobaciones del servidor de inferencia.
- Servicio mediante API compatible con OpenAI y con Ollama, lo que permite integrarlo sin adaptadores en clientes existentes.
- Procesamiento de prompts largos: se han medido lecturas de 9.000 tokens con reutilizacion de cache en turnos posteriores.
- Capacidades multilingues limitadas al ingles segun la model card.
- No incluye vision: la torre visual del modelo base no esta en este repositorio.

## Casos de uso

- Asistente de razonamiento en estaciones de trabajo con una sola GPU: un MoE de 26.400 millones de parametros servido en 8,4 GB de VRAM permite desplegar razonamiento de gama alta en una RTX 4090 o una L4 sin infraestructura multi-GPU.
- Agentes con tool calling en produccion: la API compatible con OpenAI y Ollama permite conectar el modelo a frameworks de agentes existentes y ejecutar bucles de llamada a funciones sin escribir un cliente nuevo.
- Procesamiento de documentos largos en ingles: con prompts de 9.000 tokens medidos a 62 tokens por segundo en L40S y reutilizacion de cache entre turnos (20 tokens nuevos tras 8.791 cacheados en 0,36 s), es adecuado para analisis de contratos, informes o articulos por secciones.
- Backend de chat multi-turno de bajo coste: el consumo de 8,4 GB deja espacio en la misma tarjeta para otros servicios, y el throughput de 37-72 tokens por segundo cubre conversaciones interactivas con varios usuarios en cola.
- Evaluacion e investigacion sobre cuantizacion extrema: las variantes XS y XXS (7,75 y 7,14 GB) permiten estudiar la degradacion de calidad frente al modelo nativo de 19,53 GB en el mismo hardware.
- Despliegue en portatiles Apple Silicon: la ruta Metal ofrece 27,7 tokens por segundo en un Mac M-series, util para entornos de desarrollo y demos sin GPU NVIDIA.
- Prototipado de pipelines de razonamiento: el bloque de pensamiento previo permite inspeccionar la traza de razonamiento del modelo, util para depurar agentes antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos por el autor son de velocidad y memoria:

| Metrica | NVIDIA L40S | NVIDIA L4 | Apple M-series (Metal) |
|---|---|---|---|
| Decodificacion tras prompt de 32 tokens | 72,2 tok/s | 36,9 tok/s | 27,7 tok/s |
| Decodificacion tras prompt de 9.000 tokens | 62,1 tok/s | 31,2 tok/s | no disponible |
| Memoria de tarjeta tras carga | 8,39 GB | 8,13 GB | no disponible |
| Pico de memoria leyendo prompt de 9.000 tokens | 12,0 GB | 11,5 GB | no disponible |
| Tiempo de lectura de prompt de 9.000 tokens | 23,9 s | 77,1 s | no disponible |
| Primer token tras prompt de 32 tokens | 0,76 s | no medido | no disponible |

Mediciones del 23 y 24 de noviembre de 2026, una sola tarjeta, batch 1, con el stack fusionado. El autor advierte que las cifras de ambas tarjetas no son comparables entre si ni con las de otros motores de inferencia.

## Requisitos de hardware

- VRAM: 8,4 GB tras la carga en el caso de LLVQ_S; pico de 12,0 GB al procesar un prompt de 9.000 tokens. Las variantes XS y XXS requieren 7,75 y 7,14 GB de descarga respectivamente.
- GPU soportadas: NVIDIA RTX 40 o superior con driver 550 o posterior; probado en L40S y L4. En Apple Silicon funciona mediante Metal.
- GPU de consumo: si, cabe en tarjetas de 12 GB o mas de la generacion RTX 40 (por ejemplo RTX 4070 Ti, 4080, 4090); en tarjetas de 8 GB el margen es insuficiente al procesar prompts largos por el pico de 12 GB.
- Despliegue: exclusivamente mediante el runtime `llvq-tetra` (instalacion con `install.sh`, comandos `llvq run` y `llvq serve`). No hay soporte para vLLM, llama.cpp, TGI ni Ollama nativo; la compatibilidad con Ollama es a nivel de API, no de motor.
- Latencia y throughput: 72,2 tok/s en L40S y 36,9 tok/s en L4 con prompts cortos; 0,76 s hasta el primer token en L40S. La lectura inicial de prompts largos es el cuello de botella declarado (23,9 s para 9.000 tokens en L40S).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| Inkling-2-Mini-LLVQ-Tetra-S | 26.400 M (MoE) | no disponible | 8,15 GB | Apache 2.0 | llvq-tetra (propietario) |
| Inkling 2 Mini (nativo, texto y vision) | 26.400 M (MoE) | no disponible | 19,53 GB | Apache 2.0 | no disponible |
| Inkling-2-Mini-LLVQ-Tetra-XS | 26.400 M (MoE) | no disponible | 7,75 GB | Apache 2.0 | llvq-tetra |
| Inkling-2-Mini-LLVQ-Tetra-XXS | 26.400 M (MoE) | no disponible | 7,14 GB | Apache 2.0 | llvq-tetra |

No se dispone de datos de benchmarks que permitan comparar la calidad frente a otras cuantizaciones del mismo modelo base ni frente a modelos de tamano similar. El autor publica el mismo metodo aplicado a Qwen3 4B, 8B y 14B en la coleccion LLVQ Tetra - Qwen, que podrian servir como referencia metodologica, pero no se aportan cifras comparativas en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente el idioma `en`, sin garantias de calidad en castellano u otros idiomas.
- Preview sin vision: la torre visual del modelo base no esta incluida en este repositorio.
- Dependencia de un runtime propietario: no funciona con vLLM, llama.cpp, TGI ni Ollama como motor; requiere el binario `llvq-tetra`, lo que limita el despliegue en entornos gestionados o contenedores estandar.
- Requisito de hardware estricto: GPU NVIDIA RTX 40 o superior con driver 550 o posterior, o Apple Silicon con Metal. No hay soporte para GPU AMD, Intel ni NVIDIA de generaciones anteriores.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al ser una cuantizacion de 2 bits, es esperable cierta degradacion respecto al modelo nativo, aunque el autor no cuantifica la perdida de calidad.
- Bloque de razonamiento obligatorio: el modelo escribe etiquetas think antes de responder incluso con el esfuerzo de razonamiento minimo, por lo que respuestas con limite de pocas decenas de tokens pueden contener solo razonamiento y ninguno de contenido.
- Lectura lenta de prompts largos: 23,9 s para 9.000 tokens en L40S y 77,1 s en L4 en la primera pasada, lo que penaliza casos de uso con documentos largos y una sola consulta.
- Variantes superiores no utilizables: los tamanos LLVQ_M a LLVQ_XXL (9-17 GB) estan anunciados como proximos y el runtime los rechaza desde la version v0.1.5.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 del checkpoint lo permite, pero la dependencia del runtime `llvq-tetra` anade una capa de licenciamiento de software que debe revisarse por separado antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-S
- Variante LLVQ_XS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XS
- Variante LLVQ_XXS: https://huggingface.co/Pier-Jean/Inkling-2-Mini-LLVQ-Tetra-XXS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion LLVQ Tetra - Qwen: https://huggingface.co/collections/Pier-Jean/llvq-tetra-qwen
- Repositorio del runtime: https://github.com/pjmalandrino/llvq-tetra
- Paper de referencia 1: arxiv:2603.11021
- Paper de referencia 2: arxiv:2609.35465
