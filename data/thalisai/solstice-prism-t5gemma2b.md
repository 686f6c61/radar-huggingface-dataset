# ThalisAI/solstice-prism-t5gemma2b

## Resumen
Solstice Prism 60M (T5Gemma-2b) es un codificador de texto pequeno desarrollado por ThalisAI que transforma una descripcion textual en ingles (prompt) de un sprite en un condicionamiento de `[64, 2304]` que consume el modelo generativo de pixel art Solstice 62M. Sustituye al encoder de google/t5gemma-2b-2b-ul2, su modelo profesor, conservando aproximadamente el 3 % del tamano de este. La model card indica que el modelo tiene 71.9M parametros pese a mantener "60M" en el nombre (la cifra corresponde a la clase de tamano de la version 1).

La arquitectura parte de google/t5gemma-s-s-prefixlm, un modelo T5Gemma encoder-decoder pequeno ajustado con objetivo prefix-LM, y se ha destilado a partir del encoder de T5Gemma-2b-2b-ul2 sobre subtitulos de un conjunto de datos de pixel art. Su relevancia practica estriba en que se distribuye en formato ONNX para WebGPU y transformers.js (146 MB en fp16) y en safetensors para transformers; de esta forma puede ejecutarse en navegador, CPU o junto al modelo de imagen en una GPU pequena sin descargas con control de acceso.

La version 3 (25 de diciembre de 2026) amplia la tabla de embeddings de 57.785 a 85.895 filas, anade reserva de tokens "unused" de Gemma como disparadores para LoRA y aumenta la robustez frente a mayusculas y errores tipograficos. El repositorio ocupa 2.3 GB y acumula 862 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5Gemma ajustado como prefix-LM (base: google/t5gemma-s-s-prefixlm) |
| Parametros totales | 71.9M (version 3); 57.5M (version 2); 57.4M (version 1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (salida de condicionamiento fija: [64, 2304]) |
| Tipos de cuantizacion | fp16 ONNX (146 MB); otros formatos de cuantizacion no disponibles |
| Idiomas soportados | Ingles (prompts); idiomas adicionales no disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX |
| Tamano del repositorio | 2.3 GB |
| Tokenizer | Vocabulario de 85.895 filas en la tabla de embeddings (version 3) |
| Requiere trust_remote_code | Si (custom_code) |
| Pipeline declarado | feature-extraction |

## Arquitectura y entrenamiento
El modelo deriva de google/t5gemma-s-s-prefixlm, un T5Gemma pequeno entrenado con objetivo prefix-LM y posteriormente ajustado (finetune) para replicar las representaciones del encoder de google/t5gemma-2b-2b-ul2, su modelo profesor. La salida es un tensor de condicionamiento `[64, 2304]` que el generador de pixel art Solstice 62M consume directamente.

El entrenamiento es de destilacion supervisada sobre las codificaciones del profesor para subtitulos del conjunto de entrenamiento de Solstice. La version 3, del 25 de diciembre de 2026, re-destilo el modelo sobre los subtitulos del conjunto de entrenamiento mas reciente con un vocabulario mucho mayor: la tabla de embeddings paso de 57.785 a 85.895 filas, conservando las entradas de la version 2 y anadiendo los tokens de los subtitulos nuevos mas las 50.000 palabras inglesas mas frecuentes en minuscula y con mayuscula inicial. Las filas nuevas se inicializaron con los embeddings propios de T5Gemma. Un quinto de cada lote de entrenamiento contenia subtitulos con cambios de mayusculas o errores tipograficos, codificados tal cual por el profesor. Los tokens `<unused0>` a `<unused31>` de Gemma cuentan con fila propia y se reservan como disparadores para LoRA y fine-tunes; no han sido entrenados y no tienen significado hasta que un ajuste los ensene.

## Capacidades
- Codificacion de prompts de texto en condicionamiento `[64, 2304]` para el modelo Solstice 62M.
- Extraccion de caracteristicas (feature-extraction) sobre texto en ingles.
- Ejecucion en navegador mediante ONNX y WebGPU con transformers.js.
- Ejecucion en CPU o junto al modelo de imagen en una GPU pequena.
- Tolerancia a prompts cortos, a reordenacion de clausulas, a mayusculas y a errores tipograficos, entrenada explicitamente en la version 3.
- Vocabulario ampliado para objetos nuevos en fine-tunes y LoRA (85.895 filas).
- Tokens disparadores reservados `<unused0>` a `<unused31>` para LoRA y fine-tunes.
- No es un modelo generador: no mantiene conversacion, no razona paso a paso ni soporta tool calling.

## Casos de uso
- Generacion de pixel art en navegador: encodear el prompt del usuario con Prism en WebGPU y pasar el condicionamiento a Solstice 62M, sin necesidad de descargar T5Gemma-2b completo (gated).
- Demos y Spaces: el modelo ocupa 146 MB en fp16 ONNX, por lo que cabe en espacios de Hugging Face con CPU o con GPU pequena y arranca con tiempos de carga reducidos.
- Fine-tunes y LoRA sobre Solstice: el vocabulario ampliado de la version 3 cubre objetos nuevos de los subtitulos y las 50.000 palabras inglesas mas comunes; los tokens `<unused0>` a `<unused31>` sirven como disparadores especificos de cada LoRA.
- Aplicaciones de escritorio o moviles con inferencia local: al ser un encoder de 71.9M parametros en ONNX, puede integrarse en pipelines de pixel art offline en dispositivos con recursos limitados.
- Evaluacion de pipelines de destilacion como referencia abierta: los datos de similitud del coseno con el profesor permiten medir la fidelidad de sustitutos pequenos frente a un encoder de mayor tamano.
- Deteccion de contaminacion de vocabulario: las filas nuevas se inicializan con los embeddings de T5Gemma y se entrenan con conjuntos de palabras y frases cortas, util para prototipar codificadores minimos con cobertura de vocabulario desplegable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye datos de similitud del coseno por token entre Prism 60M y T5Gemma-2b (version 2 → version 3):

| Conjunto de prueba | Prism 60M v2 → v3 |
|---|---|
| Subtitulos con mayusculas, tal cual | 0.925 → 0.934 |
| Subtitulos con errores tipograficos | 0.943 → 0.946 |
| Los mismos subtitulos en minuscula | 0.967 → 0.968 |
| 346 prompts de prueba no vistos | 0.961 → 0.964 |
| Subtitulos reservados, clausulas en orden | 0.956 → 0.962 |
| Sujeto principal desplazado al final | 0.948 → 0.952 |
| Prompts cortos para objetos no vistos | 0.980 → 0.979 |

El solapamiento de sprites con los de T5Gemma sobre los prompts de prueba no vistos paso de 0.892 a 0.893.

## Requisitos de hardware
- Almacenamiento del repositorio: 2.3 GB; el ONNX fp16 pesa 146 MB (cifra de la model card, no verificada).
- VRAM estimada para inferencia: no disponible explicitamente; con 71.9M parametros en fp16, el uso de pesos es del orden de cientos de MB y dominara el sobrecoste de activaciones del contexto.
- Cabe en CPU y en navegador via ONNX/WebGPU; cabe en GPUs de consumo como RTX 3060, RTX 4090 y cualquier GPU integrada compatible con WebGPU.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), transformers.js con ONNX y WebGPU, vLLM o llama.cpp no aplicables (no es un modelo generador).
- Latencia y throughput estimados: no disponibles.
- Alternativa: la variante solstice-prism-140m-t5gemma2b (159.0M parametros) para mayor calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-prism-t5gemma2b (v3) | 71.9M | no disponible | coseno 0.964 con T5Gemma-2b en prompts no vistos | Gemma Terms | ONNX + safetensors, no gated |
| ThalisAI/solstice-prism-140m-t5gemma2b | 159.0M | no disponible | no disponible | Gemma Terms | HF, con badge en la model card |
| google/t5gemma-2b-2b-ul2 (encoder, profesor) | ~2B (no verificado) | no disponible | referencia del destilado | Gemma Terms | HF, descarga con control de acceso segun la model card |
| ThalisAI/solstice-62m-pixel-art | 62M (no verificado) | no disponible | generador de imagen; entrada [64, 2304] | Gemma Terms (segun upstream) | HF |

## Limitaciones y advertencias
- Es un codificador de texto, no un modelo de lenguaje: no genera texto, no conversa y no admite tool calling ni razonamiento multi-paso.
- Solo se documenta soporte de prompts en ingles; otros idiomas no estan disponibles.
- El nombre comercial "60M" no coincide con el recuento real de 71.9M parametros en la version 3.
- Los datos de similitud con el profesor muestran una ligera perdida (0.980 → 0.979) en prompts cortos para objetos no vistos en la version 3.
- Los tokens `<unused0>` a `<unused31>` no estan entrenados y no tienen significado hasta que un LoRA o fine-tune los ensene; otros tokens `<unusedN>` se leen como desconocidos.
- El uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de cumplimiento.
- Requiere `trust_remote_code=True` para cargar con transformers, lo que implica ejecutar codigo del autor del repositorio.
- Para fijar la version 2 hay que usar `revision="35ab16711e1751835c33e092f5b39c610b326849"` en modelo y tokenizer.
- La model card es autoreportada; no se han publicado benchmarks independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-t5gemma2b
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-prism-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Variante de 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Modelo profesor: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Punto de partida: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Licencia: https://ai.google.dev/gemma/terms
