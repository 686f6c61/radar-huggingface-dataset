# ThalisAI/solstice-prism-t5gemma2b

## Resumen

Solstice Prism 60M es un encoder de texto pequeno desarrollado por ThalisAI, afinado a partir de `google/t5gemma-s-s-prefixlm` y destilado del encoder del modelo `google/t5gemma-2b-2b-ul2`. Su proposito es convertir un prompt de texto descriptivo de sprites ("sprite prompt") en una condicionamiento tensorial de dimensión `[64, 2304]` que consume el modelo de generación de imágenes pixel-art Solstice 62M. Aproxima el comportamiento del encoder original de T5Gemma-2b con aproximadamente el 3 % de su tamaño.

Los metadatos del Hub indican 72.176.128 parámetros totales (la model card menciona 71,9M en la version 3) y un repositorio de 2,3 GB que incluye pesos en safetensors y exportaciones ONNX. La version 3, publicada el 25 de diciembre de 2026, amplia la tabla de embeddings de 57.785 a 85.895 filas para cubrir vocabulario en minúsculas y con inicial mayúscula de palabras comunes en inglés y tokens reservados (`<unused0>` a `<unused31>`) destinados a LoRAs y fine-tunes.

Su relevancia practica radica en que puede ejecutarse en navegador (WebGPU, transformers.js), CPU o junto al modelo de imagen en una GPU modesta, sin necesidad de descargas con acceso restringido (gated). No es un modelo generativo de texto: su pipeline es `feature-extraction` y su salida es una representacion condicionada, no una secuencia de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia T5Gemma), con `custom_code` |
| Parametros totales | 72.176.128 (metadatos Hub); 71,9M en version 3 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye ONNX; la model card cita fp16 de 146 MB para el ONNX) |
| Idiomas soportados | No disponible en metadatos; la model card menciona vocabulario de ingles y 50.000 palabras comunes en ingles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder T5Gemma afinado desde la variante `google/t5gemma-s-s-prefixlm`, usada como punto de partida. Se destilo para reproducir la condicion de salida del encoder de `google/t5gemma-2b-2b-ul2` (modelo profesor) con solo un ~3 % de sus parametros. La salida tiene forma fija `[64, 2304]`.

La version 3 se redistilo sobre los captions del conjunto de entrenamiento mas reciente de Solstice, con mayor vocabulario. La tabla de embeddings crecio de 57.785 a 85.895 filas: conserva las filas de la version 2, añade tokens de los captions nuevos y de las 50.000 palabras comunes en ingles en minuscula y con inicial mayuscula, e inicializa las filas nuevas desde los embeddings propios de T5Gemma. Un quinto de cada lote de entrenamiento contiene captions con cambios de mayuscula o erratas, codificados por el profesor tal como estan escritos. Los tokens `<unused0>` a `<unused31>` de Gemma tienen fila propia, son tokens unicos y no estan entrenados (sirven para triggers de LoRA o fine-tunes). No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Codificacion de prompts de texto para generacion de pixel-art: produce la condicion `[64, 2304]` que consume Solstice 62M.
- Feature extraction: el pipeline declarado es `feature-extraction`.
- Ejecucion en navegador mediante ONNX, WebGPU y transformers.js (Space de demostracion disponible).
- Ejecucion en CPU o en una GPU pequena junto al modelo de imagen (146 MB en fp16 ONNX).
- Soporte de codigo personalizado (`trust_remote_code=True`).
- Manejo de mayusculas y erratas en prompts (entrenado con un quinto del lote con cambios de caja y errores tipograficos).
- Tokens reservados `<unused0>` a `<unused31>` para LoRA/fine-tunes con significado entrenable.
- No es un modelo de generacion de texto, razonamiento, codigo, matematicas ni vision; no se documenta tool calling ni capacidades de agente.

## Casos de uso

- Generacion de sprites en navegador: el modelo puede ejecutarse via WebGPU y transformers.js para codificar prompts de sprites en el cliente, sin instalar software ni descargar modelos gated, junto a Solstice 62M.
- Demos interactivas de pixel-art: el Space de demostracion codifica prompts de texto libre con Prism en un entorno sin instalacion, adecuado para exhibir generacion de sprites.
- Inferencia en CPU o GPU pequena: al ocupar 146 MB en fp16 ONNX, permite co-alojar el encoder y el modelo de imagen en equipos modestos.
- Integracion en pipelines offline de generacion de sprites: sustituye al encoder T5Gemma-2b de ~3 % del tamano manteniendo una coseno promedio de tokens de 0,964 en 346 prompts de test no vistos.
- Fine-tunes y LoRA: los tokens reservados `<unused0>` a `<unused31>` con fila propia permiten enseñar triggers sin significado previo en LoRA/fine-tunes de sprites.
- Evaluacion reproducible con revision fijada: la model card documenta commits de versiones 1 y 2 para mantener resultados reproducibles.
- Exploracion de embeddings y prompts: los atlas y bibliotecas enlazados por el autor (Embedding Atlas, Prompt Library, LoRA Atlas) permiten explorar y buscar prompts sin descargar el modelo.

## Benchmarks y rendimiento

La model card publica similitud coseno de tokens frente a T5Gemma-2b (mayor es mas cercano) para la version 2 y la version 3:

| Test set | Prism 60M (v2 → v3) |
|---|---|
| Captions con mayusculas, tal cual | 0,925 → 0,934 |
| Captions con erratas | 0,943 → 0,946 |
| Mismos captions en minuscula | 0,967 → 0,968 |
| 346 prompts de test no vistos | 0,961 → 0,964 |
| Captions held-out, clausulas en orden de caption | 0,956 → 0,962 |
| Sujeto principal movido mas tarde en el prompt | 0,948 → 0,952 |
| Prompts cortos para objetos no vistos | 0,980 → 0,979 |

Solapamiento de sprites con T5Gemma en prompts de test no vistos: 0,892 → 0,893. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 146 MB en fp16 ONNX; muy baja en comparativa por su tamano de 71,9M parametros.
- GPU recomendadas: no disponible; el autor indica que puede ejecutarse en GPU pequena junto al modelo de imagen, en CPU o en navegador.
- Cabe en GPU consumer: si, dado el tamano del modelo (146 MB fp16 ONNX); no se especifican modelos concretos de GPU.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), ONNX, WebGPU, transformers.js; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Prism 60M (este) | 71,9M (72,2M en Hub) | Encoder de condicionamiento para Solstice 62M | Gemma | Hugging Face + Space WebGPU |
| Solstice Prism 140M | 159,0M | Encoder de condicionamiento (version mayor) | Gemma | Hugging Face |
| T5Gemma-2b (profesor) | 2b | Encoder de condicionamiento original | Gemma | Hugging Face |
| T5Gemma-s-s-prefixlm | no disponible | Punto de partida del afinado | Gemma | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no deberia usarse para texto, codigo, razonamiento ni matematicas; su salida es un tensor de condicionamiento.
- Solo esta validado para el pipeline de pixel-art Solstice; su rendimiento fuera de ese dominio no se ha documentado.
- Idiomas: los metadatos no indican idiomas; la model card menciona vocabulario en ingles, lo que limita prompts fuera de ese idioma.
- Dependencia de codigo personalizado: requiere `trust_remote_code=True`, con los riesgos de seguridad asociados.
- Licencia Gemma Terms of Use: impone restricciones de uso (incluidas condiciones de uso comercial); revisar los terminos antes de producción.
- Los tokens `<unused0>` a `<unused31>` no funcionan como en T5Gemma-2b: sus filas en el profesor estan sin entrenar y son casi identicas; solo funcionan con Prism.
- Riesgo de alucinacion: no aplica como modelo generativo, pero la codificacion aproximada introduce desviaciones (coseno 0,934 en captions con mayusculas) que pueden degradar la calidad de los sprites generados.
- Las versiones 1 y 2 difieren de la 3 en tabla de embeddings y tamanos de archivo; hay que fijar `revision` para reproducibilidad.
- No se ha documentado el uso de RLHF/DPO ni la composicion del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-t5gemma2b
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Profesor T5Gemma-2b-2b-ul2: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Punto de partida T5Gemma-s-s-prefixlm: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
