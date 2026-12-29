# ThalisAI/solstice-prism-60m-t5gemma2b

## Resumen
Solstice Prism 60M es un codificador de texto (text encoder) desarrollado por ThalisAI, concebido como componente de la familia Solstice para generación de pixel art. Transforma un prompt en una condición de `[64, 2304]` que consume el modelo de imagen Solstice 62M, aproximando el comportamiento del encoder de T5Gemma-2b con alrededor del 3 % de su tamaño. El modelo parte de `google/t5gemma-s-s-prefixlm` y se ha afinado mediante destilación, alcanzando 72.176.128 parámetros según los metadatos del Hub (71.9M según la model card).

Aunque su nombre conserva la etiqueta "60M" de la versión 1, la versión 3 (25 de diciembre de 2026) amplió la tabla de embeddings de 57.785 a 85.895 filas, incorporando el vocabulario de las nuevas leyendas de entrenamiento y las 50.000 palabras inglesas más frecuentes, lo que elevó el tamaño real a 71,9M de parámetros. El modelo se distribuye en formatos safetensors y ONNX (146 MB en fp16 ONNX) y está orientado a inferencia en navegador mediante WebGPU y transformers.js, sin descargas sujetas a control de acceso.

Su relevancia radica en ofrecer una alternativa ligera y sin dependencia de descargas restringidas al encoder original de T5Gemma-2b: mantiene la misma interfaz de salida (`[64, 2304]`), el mismo tokenizador y los mismos inputs/outputs ONNX, y alcanza una similitud de coseno de tokens de 0,964 frente al profesor sobre 346 prompts de prueba no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (transformer encoder, base `google/t5gemma-s-s-prefixlm`) |
| Parametros totales | 72.176.128 (metadatos Hub); 71,9M en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ONNX en fp16: 146 MB) |
| Idiomas soportados | no disponible (vocabulario orientado al ingles) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo es un codificador transformer de tipo T5Gemma, derivado de `google/t5gemma-s-s-prefixlm`, con salida de condición `[64, 2304]`. Se entrenó por destilación (distillation) a partir del encoder del profesor `google/t5gemma-2b-2b-ul2`, con el objetivo de reproducir su espacio de embeddings de texto para prompts de sprites. La versión 3 se destiló sobre las leyendas del conjunto de entrenamiento más reciente de Solstice con un vocabulario mucho mayor: la tabla de embeddings creció de 57.785 a 85.895 filas, manteniendo todas las filas de la versión 2 y añadiendo tokens de las leyendas nuevas y de las 50.000 palabras inglesas más comunes, en minúscula y con inicial mayúscula. Las filas nuevas se inicializan con los propios embeddings de T5Gemma y se entrenan con un conjunto codificado por el profesor de palabras sueltas y frases cortas.

Un quinto de cada lote de entrenamiento consistió en leyendas con cambios de mayúsculas o errores tipográficos, codificadas por el profesor tal como se escribían. Los tokens reservados `<unused0>` a `<unused31>` de Gemma disponen de fila propia para usarse como triggers en LoRAs y fine-tunes; cada uno es un único token y no están entrenados hasta que un LoRA o un fine-tune los enseñe. El modelo usa un tokenizador común y la misma interfaz de carga y de ONNX que las versiones anteriores.

## Capacidades
- Extracción de características y encoding de texto en prompts de pixel art, con salida de condición `[64, 2304]`.
- Ejecución en navegador mediante WebGPU y transformers.js, y en CPU o GPU pequeña junto al modelo de imagen.
- Soporte de prompts con mayúsculas, errores tipográficos y reordenación de sujetos, entrenado específicamente para esto.
- Vocabulario ampliado para términos nuevos en fine-tunes y LoRAs (85.895 filas).
- Tokens trigger reservados `<unused0>` a `<unused31>` para LoRAs y fine-tunes.
- No es un modelo generador de texto: su función es producir condicionamiento para modelos de imagen.

## Casos de uso
- Generación de pixel art en navegador: Prism codifica el prompt en la condición `[64, 2304]` que consume Solstice 62M, lo que permite crear sprites desde una web sin instalar nada y sin descargas bloqueadas.
- Integración en demo web (Space de Hugging Face): el Space `ThalisAI/solstice-62m-webgpu` usa Prism para codificar texto libre en el navegador, lo que simplifica la puesta en marcha de prototipos.
- Fine-tuning y LoRAs de objetos nuevos: el vocabulario ampliado de 85.895 filas y los tokens `<unused0>`-`<unused31>` permiten definir triggers nuevos sin caer en la fila de token desconocido.
- Inferencia en CPU o GPU pequeña: con 146 MB en fp16 ONNX, puede ejecutarse junto al modelo de imagen en una GPU de gama media sin competir por memoria.
- Prompting con variaciones tipográficas: el entrenamiento con un quinto de lotes en mayúsculas o con erratas reduce la degradación cuando el usuario escribe de forma irregular.
- Despliegue en pipelines offline/edge: el formato ONNX y la ausencia de descargas con control de acceso facilitan su distribución en entornos con restricciones de red.

## Benchmarks y rendimiento

| Test set | Prism 60M (coseno de tokens a T5Gemma-2b, v2 → v3) |
|---|---|
| Leyendas con mayúsculas, tal como se escriben | 0,925 → 0,934 |
| Leyendas con erratas | 0,943 → 0,946 |
| Las mismas leyendas en minúscula | 0,967 → 0,968 |
| 346 prompts de prueba no vistos | 0,961 → 0,964 |
| Leyendas held-out, cláusulas en orden de leyenda | 0,956 → 0,962 |
| Sujeto principal movido más tarde en el prompt | 0,948 → 0,952 |
| Prompts cortos para objetos no vistos | 0,980 → 0,979 |

Además, el solapamiento de sprites con los de T5Gemma sobre los prompts de prueba no vistos pasó de 0,892 a 0,893. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 146 MB en fp16 ONNX; el tamaño del repo completo es de 2,3 GB.
- Cabe en cualquier GPU consumer y en CPU; no requiere GPU dedicada.
- GPU recomendadas: cualquiera con soporte WebGPU para el navegador; en servidor no se indica una GPU concreta.
- Opciones de despliegue: transformers (`trust_remote_code=True`), ONNX, WebGPU, transformers.js.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Licencia | Notas |
|---|---|---|---|---|
| Solstice Prism 60M (este) | 72,2M | Text encoder para Solstice | Gemma Terms of Use | ONNX fp16 de 146 MB, ejecución en navegador |
| Solstice Prism 140M | 159,0M | Text encoder para Solstice | Gemma Terms of Use | Hermano mayor de la familia |
| Encoder de google/t5gemma-2b-2b-ul2 | 2B | Text encoder (profesor) | Gemma Terms of Use | Mayor calidad, mucho mayor tamaño |
| google/t5gemma-s-s-prefixlm | no disponible | Punto de partida | Gemma Terms of Use | Base del fine-tuning |

## Limitaciones y advertencias
- Su ámbito es específico: genera condicionamiento para modelos de imagen Solstice, no texto general ni respuestas.
- El vocabulario ampliado está orientado al inglés; los idiomas soportados no están documentados.
- Los tokens `<unused0>` a `<unused31>` no están entrenados y solo funcionan con Prism; otros `<unusedN>` se tratan como desconocidos.
- La versión 3 cambia el tamaño de la tabla de embeddings (85.895 filas) y el tamaño del modelo; para quedarse en la versión 2 hay que fijar el commit `35ab16711e1751835c33e092f5b39c610b326849`.
- Licencia Gemma Terms of Use: hay que revisar las condiciones de uso comercial antes de producción.
- El nombre del repositorio conserva "60M" aunque el modelo tiene 71,9M de parámetros; conviene no usar el nombre como medida del tamaño.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Space de demostración WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Hermano mayor Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Modelo base: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Profesor: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
