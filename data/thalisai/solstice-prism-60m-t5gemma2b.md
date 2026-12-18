# ThalisAI/solstice-prism-60m-t5gemma2b

## Resumen

Solstice Prism 60M es un codificador de texto (text encoder) de 57,3 millones de parametros desarrollado por ThalisAI, destilado a partir del codificador de google/t5gemma-2b-2b-ul2 y afinado desde google/t5gemma-s-s-prefixlm. Su funcion es convertir una descripcion textual en lenguaje natural (un prompt de sprite) en una condicionamiento tensorial de forma `[64, 2304]` que consume el modelo de generacion de pixel art Solstice 62M. Sustituye al codificador T5Gemma-2b original (2 mil millones de parametros) con aproximadamente un 2 % de su tamano, lo que permite ejecutar el pipeline completo en navegador, CPU o una GPU pequena.

La relevancia practica esta en la reduccion de huella: 117 MB en ONNX fp16 frente a los varios GB del codificador docente, sin descarga con control de acceso (no gated) y con soporte para WebGPU y transformers.js. La version 2 del modelo (diciembre de 2026) amplia el vocabulario de 57.437 a 57.785 filas y re-destila con prompts reordenados y abreviados, mejorando la similitud coseno con el docente en prompts cortos o con el sujeto principal desplazado. No es un modelo generativo de texto: su tarea es exclusivamente feature extraction / codificacion de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (T5Gemma, derivado de google/t5gemma-s-s-prefixlm) |
| Parametros totales | 57.783.808 (57,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (ONNX de 117 MB); no se documentan otras |
| Idiomas soportados | No disponibles (entrenado sobre captions en ingles segun los ejemplos de la model card) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX |
| Dimension de salida | `[64, 2304]` |
| Vocabulario | 57.785 filas (version 2) |
| Modelo base | google/t5gemma-s-s-prefixlm |
| Docente | Codificador de google/t5gemma-2b-2b-ul2 |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia T5Gemma, inicializado desde google/t5gemma-s-s-prefixlm y destilado para aproximar la salida del codificador de T5Gemma-2b. La destilacion se realiza a nivel de embeddings de token: la model card reporta similitud coseno por token frente a T5Gemma-2b, con valores de 0,9643 en captions held-out de la version 1 y mejoras notables en la version 2 (0,899 a 0,967 en captions con palabras nuevas; 0,869 a 0,924 en prompts held-out con palabras nuevas).

La version 2 incorpora dos cambios de entrenamiento: ampliacion de la tabla de embeddings con 348 tokens nuevos (paintball, copier, mediterranean, guesthouse, macchiato, entre otros) inicializados desde los embeddings propios de T5Gemma, y un tercio del entrenamiento con variantes codificadas por el docente (clausulas reordenadas, listas permutadas, prompts abreviados como "iron sword"). El modelo conserva el mismo tokenizador, la misma interfaz de carga y la misma forma de salida que la version 1; el `config.json` incluye el campo `table_rows`. No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica a un encoder de destilacion).

## Capacidades

- Codificacion de prompts de texto libre en condicionamiento `[64, 2304]` para el modelo de generacion Solstice 62M.
- Extraccion de caracteristicas (pipeline `feature-extraction`).
- Ejecucion en navegador via WebGPU y transformers.js, y en CPU.
- Compatibilidad directa con el pipeline de Solstice sin cambios de codigo (mismo tokenizador e interfaz).
- Sensibilidad mejorada a orden de palabras y prompts cortos en la version 2.
- No es un modelo generativo: no produce texto, codigo, matematicas ni razonamiento.
- No soporta tool calling, function calling ni agentes multi-paso.
- No dispone de vision, audio ni modo thinking.
- Capacidades multilingues: no documentadas; los ejemplos y captions de entrenamiento estan en ingles.

## Casos de uso

- Generacion de pixel art en navegador: el modelo codifica el prompt del usuario en el cliente y alimenta a Solstice 62M en un Space o aplicacion web, eliminando la necesidad de un backend con GPU para la parte de codificacion.
- Aplicaciones de escritorio o moviles con CPU: al ocupar 117 MB en fp16 ONNX, cabe en entornos sin GPU y permite generar sprites localmente con latencia de codificacion baja.
- Pipelines de generacion de assets para videojuegos: integrado junto a Solstice 62M en un flujo batch que convierte descripciones de assets (personajes, objetos, tiles) en sprites consistentes con el estilo del modelo.
- Prototipado rapido de prompts: la similitud coseno frente a T5Gemma-2b permite evaluar variantes de prompt sin cargar el docente de 2B, usando el Prism 60M como proxy.
- Educacion y demos interactivas: el Space publico y la ejecucion en WebGPU facilitan demostraciones sin instalacion ni descarga con control de acceso.
- Sistemas con restricciones de memoria: en GPUs pequenas donde el codificador T5Gemma-2b no cabe junto al modelo de imagen, Prism 60M libera varios GB de VRAM.
- Investigacion sobre destilacion de encoders: el modelo sirve como caso de estudio de destilacion de un encoder de 2B a 57M con metricas publicadas de similitud coseno por token.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K). Publica metricas especificas de la tarea: similitud coseno por token frente a T5Gemma-2b y solapamiento de sprites generados por Solstice 62M.

Similitud coseno por token frente a T5Gemma-2b (version 1 a version 2):

| Conjunto de prueba | Prism 60M |
|---|---|
| Captions con palabras nuevas | 0,899 a 0,967 |
| Prompts held-out con palabras nuevas | 0,869 a 0,924 |
| Sujeto principal desplazado al final | 0,937 a 0,951 |
| Clausulas "wearing / holding" intercambiadas | 0,940 a 0,957 |
| Caida al mover el sujeto principal | -0,020 a -0,010 |
| Captions held-out de la version 1 | 0,9640 a 0,9643 |

Solapamiento de sprites con Solstice 62M:

| Tamano | Parametros | ONNX fp16 | Solapamiento (391 prompts) | Prompts de texto libre |
|---|---:|---:|---:|---:|
| Prism 140M | 137,2 M | 277 MB | 0,905 | 0,867 |
| Prism 60M | 57,3 M | 117 MB | 0,893 | 0,860 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (117 MB de pesos ONNX mas activaciones y buffers); ejecutable en CPU.
- GPU recomendadas: cualquier GPU con WebGPU para navegador; en servidor, GPU consumer como RTX 3060 o superiores son mas que suficientes, aunque el modelo esta pensado para entornos sin GPU dedicada.
- Cabe en cualquier GPU consumer y en CPU; tambien en WASM via transformers.js.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), ONNX Runtime, WebGPU, transformers.js, Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 60M | 57,3 M | No disponible | Solapamiento 0,893 (391 prompts) | Gemma Terms of Use | Hugging Face, ONNX, WebGPU |
| Solstice Prism 140M | 137,2 M | No disponible | Solapamiento 0,905 (391 prompts) | Gemma Terms of Use | Hugging Face |
| T5Gemma-2b (codificador docente) | 2 B | No disponible | Referencia (docente) | Gemma Terms of Use | Hugging Face (gated) |

Prism 60M sacrifica 0,012 de solapamiento frente a Prism 140M y 0,047 frente al docente T5Gemma-2b en prompts de texto libre, a cambio de reducir el tamano a menos de la mitad del 140M y a un 2 % del docente. La eleccion recomendada por el autor: T5Gemma-2b donde quepa, Prism 140M donde no quepa pero haya GPU, y Prism 60M para CPU, WASM y descargas minimas.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para texto, codigo, razonamiento ni tareas fuera de codificacion de prompts para Solstice.
- Los sprites generados con Prism suelen coincidir con los de T5Gemma en sujeto y composicion, pero difieren a menudo en detalles y paleta.
- Sensibilidad al orden de palabras residual: parte de la sensibilidad vive en el propio modelo de imagen Solstice, no solo en el encoder.
- Idiomas: no hay evidencia de soporte multilingue; los captions de entrenamiento y los ejemplos son en ingles.
- Licencia Gemma Terms of Use: existen restricciones y obligaciones de uso comercial que deben revisarse antes de desplegar en produccion.
- Requiere `trust_remote_code=True` en transformers por el codigo personalizado (`custom_code`).
- Longitud de contexto no documentada: no se especifica el maximo de tokens de entrada.
- Version 2 cambia la tabla de embeddings (57.785 filas): los pesos de la version 1 no son intercambiables sin revisar el `config.json`.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el encoder puede producir condicionamientos degradados para prompts muy alejados de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Space de demostracion WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Version 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Modelo base: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Docente: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
