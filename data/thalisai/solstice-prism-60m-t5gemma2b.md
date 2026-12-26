# ThalisAI/solstice-prism-60m-t5gemma2b

## Resumen

Solstice Prism 60M es el codificador de texto pequeno de la familia Solstice, desarrollado por ThalisAI. Su funcion es convertir un prompt de texto libre en el condicionamiento `[64, 2304]` que consume el modelo de generacion de sprites Solstice 62M, sustituyendo al codificador de T5Gemma-2b original con aproximadamente un 3% de su tamano. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) destilado, no un generador de texto.

El modelo parte de `google/t5gemma-s-s-prefixlm` y se ha destilado a partir del codificador de `google/t5gemma-2b-2b-ul2` usando las captions del conjunto de entrenamiento de Solstice y un vocabulario ampliado. La version 3, publicada el 25 de diciembre de 2026, cuenta con 71,9 millones de parametros (146 MB en ONNX fp16) y mantiene la misma interfaz que versiones anteriores, lo que permite desplegarlo en navegador via WebGPU y transformers.js, o en CPU sin descargas con acceso restringido.

Su relevancia actual reside en que permite ejecutar el pipeline completo de generacion de pixel-art de Solstice dentro del navegador o en hardware muy modesto, sin necesidad de un codificador T5 de miles de millones de parametros. La licencia es Gemma Terms of Use, heredada de los modelos base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder, destilado como text encoder); el nombre de la arquitectura segun tags es `solstice_prism` |
| Parametros totales | 71,9 millones (version 3); 57,5 millones en version 2 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp16 (146 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles formalmente; el vocabulario ampliado cubre captions en ingles y las 50.000 palabras inglesas mas comunes |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un codificador de texto derivado de T5Gemma, inicializado desde `google/t5gemma-s-s-prefixlm` y destilado a partir del codificador de `google/t5gemma-2b-2b-ul2` (el modelo teacher). La salida es un tensor de condicionamiento de forma `[64, 2304]` que alimenta al modelo de difusion/imagen Solstice 62M. El vocabulario de embeddings crecio de 57.437 filas en version 1 a 57.785 en version 2 y a 85.895 en version 3; las filas nuevas se inicializan desde los embeddings nativos de T5Gemma y se entrenan con un conjunto codificado por el teacher de palabras sueltas y frases cortas.

El entrenamiento de la version 3 incluyo captions del nuevo conjunto de Solstice, un quinto de cada batch con cambios de mayusculas y errores tipograficos codificados tal cual por el teacher, y reservo los tokens `<unused0>` a `<unused31>` de Gemma como disparadores sin significado previo para LoRAs y fine-tunes. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO, dado que la tarea es de destilacion de embeddings.

## Capacidades

- Codificacion de prompts de texto libre en condicionamiento `[64, 2304]` para el modelo Solstice 62M.
- Extraccion de caracteristicas de texto (pipeline `feature-extraction`).
- Robustez ante cambios de mayusculas y errores tipograficos en el prompt (entrenado especificamente para ello).
- Cobertura de vocabulario ampliada: captions de Solstice mas las 50.000 palabras inglesas mas comunes en minuscula y con mayuscula inicial.
- Tokens reservados `<unused0>`-`<unused31>` como disparadores de un solo token para LoRAs y fine-tunes.
- Compatibilidad con la misma interfaz, tokenizer y entradas/salidas ONNX que las versiones 1 y 2.
- Ejecucion en navegador via WebGPU y transformers.js.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.

## Casos de uso

- Generacion de pixel-art en navegador: combinar Prism 60M con Solstice 62M en una pagina web usando transformers.js y WebGPU, permitiendo a usuarios crear sprites sin instalar nada.
- Integracion en Spaces y demos de Hugging Face: el modelo ocupa 146 MB en ONNX fp16 y se carga rapidamente, ideal para demos interactivas.
- LoRAs y fine-tunes de Solstice: los tokens reservados `<unused0>`-`<unused31>` permiten entrenar disparadores especificos sin interferir con el vocabulario general.
- Servidores de baja latencia en CPU: al ser un codificador de 71,9 millones de parametros puede ejecutarse en CPU junto al modelo de imagen, reduciendo la latencia total de encodado.
- Pipelines de generacion de assets en lote: encodar grandes colecciones de prompts de captions para precalcular condicionamientos y reutilizarlos con distintas semillas.
- Prototipado rapido de prompts para artistas: la Space permite probar codificaciones de prompts sin acceso restringido a T5Gemma-2b.
- Despliegue en GPUs pequenas: caber junto al modelo de imagen en GPUs de consumo modesto sin necesidad de un encoder de miles de millones de parametros.

## Benchmarks y rendimiento

| Test set | Version 2 | Version 3 |
|---|---|---|
| Captions con mayusculas tal cual | 0,925 | 0,934 |
| Captions con errores tipograficos | 0,943 | 0,946 |
| Mismas captions en minuscula | 0,967 | 0,968 |
| Todos los 346 prompts de test no vistos | 0,961 | 0,964 |
| Captions retenidas, clausulas en orden | 0,956 | 0,962 |
| Sujeto principal movido al final | 0,948 | 0,952 |
| Prompts cortos para objetos no vistos | 0,980 | 0,979 |

Las metricas son coseno de tokens frente al codificador de T5Gemma-2b (mayor es mas cercano). El solapamiento de sprites con los de T5Gemma sobre prompts no vistos es 0,892 en version 2 y 0,893 en version 3. No se publican benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 146 MB en ONNX fp16; en CPU o GPU integrada el consumo es minimo.
- GPU recomendadas: cualquier GPU con soporte WebGPU (navegadores modernos con Chrome/Edge), GPUs de gama baja o integradas con WGPU; con el modelo de imagen Solstice 62M junto, cabe en GPUs de consumo como RTX 3060/4060.
- Si cabe en consumer GPU: si, en practicamente cualquier GPU de consumo, incluidas integradas, y en CPU.
- Opciones de despliegue: transformers (Python), transformers.js con WebGPU, ONNX Runtime, y Space de Hugging Face para pruebas en navegador.
- Latencia y throughput: no se documentan cifras oficiales; el tamano reducido (71,9M) sugiere encodado en el orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 60M (v3) | 71,9M | no disponible | Text encoder destilado | Gemma Terms | Abierto, sin gated download |
| Solstice Prism 140M | 159,0M | no disponible | Text encoder destilado | Gemma Terms | Abierto |
| T5Gemma-2b encoder (teacher) | ~2B | no disponible | Text encoder | Gemma Terms | Abierto con gated download |
| T5Gemma-s-s-prefixlm (base) | ~57M | no disponible | Encoder-decoder | Gemma Terms | Abierto con gated download |

No hay modelos comparables de terceros documentados en la informacion disponible con la misma tarea especifica (condicionamiento para un modelo de pixel-art).

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento o codigo.
- El vocabulario y el entrenamiento estan orientados al ingles; los idiomas soportados no estan declarados formalmente y el rendimiento en otros idiomas no esta garantizado.
- Riesgo de deriva en prompts muy alejados de las captions de entrenamiento; los tokens desconocidos caen en la fila de unknown.
- Los tokens `<unused0>`-`<unused31>` no tienen significado hasta que un LoRA o fine-tune los entrene; con T5Gemma-2b no funcionan.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y redistribucion; consultar los terminos de Google antes de desplegar en produccion.
- El nombre del repositorio (60M) no refleja el numero real de parametros (71,9M) tras la version 3; puede causar confusion en estimaciones de recursos.
- La longitud de contexto no esta documentada, lo que limita la evaluacion previa de prompts largos.
- El modelo esta disenado para un unico consumidor (Solstice 62M); su salida de 2304 dimensiones no es util como embedding generalista para otras tareas sin fine-tuning.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Space de prueba en navegador: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Version mayor Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Teacher: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Base: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
