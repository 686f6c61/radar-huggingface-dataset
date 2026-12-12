# ThalisAI/solstice-prism-140m-t5gemma2b

## Resumen

Solstice Prism 140M es un codificador de texto ligero desarrollado por ThalisAI, concebido como componente auxiliar del generador de pixel art Solstice 80M. Su función es convertir una descripción textual de un sprite (por ejemplo, "green slime with a blue wizard hat") en una representación de condicionamiento de forma `[64, 2304]` que el modelo de imagen consume directamente. Sustituye al codificador del modelo T5Gemma-2b original con el que se entrenó Solstice, aproximándolo con aproximadamente el 5 % de su tamaño.

Técnicamente es un fine-tune destilado del modelo `google/t5gemma-b-b-prefixlm`, con 137.407.488 parámetros reales (277 MB en ONNX fp16) y una tabla de embeddings ampliada a 57.785 filas en su versión 2. La salida es un tensor de tokens de 64 posiciones por 2304 dimensiones más un vector agregado (pool) de 2304 dimensiones, con un prompt vacío que devuelve ceros.

Su relevancia radica en que permite ejecutar el pipeline completo de condicionamiento de Solstice en un navegador mediante WebGPU y transformers.js, sin descargas con gating y con una huella de memoria muy reducida. La versión 2 (11 de diciembre de 2026) mejora la robustez ante prompts cortos y reordenados respecto a la versión 1 (9 de diciembre de 2026), que permanece en el historial del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder derivado de T5Gemma (fine-tune de `google/t5gemma-b-b-prefixlm`), usado como codificador de texto |
| Parametros totales | 137.407.488 (137,2 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (salida fija de 64 tokens de condicionamiento) |
| Tipos de cuantizacion | fp16 (ONNX, 277 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles (tokenizador Gemma; entrenado sobre captions en inglés) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX (con soporte WebGPU / transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de `google/t5gemma-b-b-prefixlm` y se entrena mediante destilación del codificador de `google/t5gemma-2b-2b-ul2`, que actúa como profesor. La tarea es de regresión sobre las representaciones internas: el alumno debe producir un condicionamiento `[64, 2304]` lo más próximo posible al del profesor para el mismo prompt. La interfaz es fija: mismo tokenizador Gemma, salida de 64 posiciones por 2304 dimensiones y un vector pool de 2304 dimensiones; el prompt vacío devuelve ceros.

La versión 2 introduce dos cambios de entrenamiento. Por un lado, amplía la tabla de embeddings de 57.437 a 57.785 filas para cubrir 348 tokens que aparecían en los captions y prompts de prueba más recientes (por ejemplo, *paintball*, *copier*, *mediterranean*, *guesthouse*, *macchiato*), inicializando esas filas desde los embeddings originales de T5Gemma. Por otro, un tercio del entrenamiento emplea variantes codificadas por el profesor: cláusulas reordenadas con el sujeto principal al principio o desplazado, listas reordenadas, permutaciones del tipo "wearing A, holding B" frente a "holding B, wearing A" y formas cortas como "iron sword". No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Codificación de texto a condicionamiento latente: transforma un prompt de sprite en un tensor `[64, 2304]` y un vector pool de 2304 dimensiones.
- Extracción de características (`feature-extraction`): pipeline declarado en la model card.
- Robustez ante prompts cortos y reordenados (mejora principal de la versión 2).
- Manejo de vocabulario ampliado respecto a la versión 1 (348 tokens nuevos).
- Inferencia en navegador mediante WebGPU y transformers.js, con ONNX Runtime.
- Integración directa con el generador Solstice 80M sin cambios de código en el pipeline de imagen.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un codificador.

## Casos de uso

- Generación de pixel art en el navegador: el modelo codifica el prompt del usuario y alimenta a Solstice 80M en una demo WebGPU, sin instalación ni descarga con gating.
- Sustitución del codificador T5Gemma-2b en pipelines existentes de Solstice: al compartir tokenizador, forma de salida y código de carga, se puede intercambiar sin reentrenar el modelo de imagen.
- Prototipado rápido de interfaces de creación de sprites: con 277 MB en fp16 y salida determinista, permite iterar sobre prompts en tiempo real en un portátil.
- Despliegue en entornos con recursos limitados: útil donde T5Gemma-2b no cabe pero se dispone de GPU modesta o de WebGPU en el cliente.
- Investigación sobre destilación de codificadores de texto: el repositorio documenta métricas de similitud coseno entre alumno y profesor, útil como referencia metodológica.
- Aplicaciones educativas o demos interactivas de IA generativa: la huella reducida y la licencia Gemma permiten distribuir la demo junto con el modelo de imagen.
- Preprocesado por lotes de captions de sprites: codificar grandes volúmenes de descripciones a condicionamientos almacenables para generación posterior sin cargar el profesor de 2B.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas de fidelidad de destilación medidas como similitud coseno de tokens frente a T5Gemma-2b y solapamiento de sprites generados.

| Metrica | Prism 140M v1 | Prism 140M v2 | Prism 60M |
|---|---:|---:|---:|
| Coseno, captions con palabras nuevas | 0,900 | 0,978 | no disponible |
| Coseno, prompts retenidos con palabras nuevas | 0,863 | 0,932 | no disponible |
| Coseno, sujeto principal desplazado | 0,945 | 0,957 | no disponible |
| Coseno, cláusulas "wearing/holding" intercambiadas | 0,947 | 0,961 | no disponible |
| Caída al mover el sujeto principal | −0,017 | −0,010 | no disponible |
| Coseno, captions retenidos de v1 | 0,9686 | 0,9699 | no disponible |
| Solapamiento de sprites, 391 prompts de prueba | 0,905 | no disponible | 0,893 |
| Solapamiento de sprites, prompts libres | 0,867 | no disponible | 0,860 |

Las cifras de solapamiento de sprites corresponden a la versión 1; la model card indica que las tablas de benchmarks se generaron con esa versión.

## Requisitos de hardware

- VRAM estimada: unos 277 MB en fp16 para los pesos ONNX; en la práctica, menos de 1 GB contando activaciones y buffers de inferencia.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el despliegue en navegador; en servidor, GPUs de gama baja o media son suficientes dado el tamaño.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 y similares; también en iGPU modernas con WebGPU.
- Despliegue: Transformers (con `trust_remote_code=True`), ONNX Runtime en Python, transformers.js con WebGPU en navegador; no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Solstice Prism 140M | 137,2 M | `[64, 2304]` | no disponible | Gemma Terms of Use | Hugging Face, ONNX, WebGPU |
| Solstice Prism 60M | 57,3 M | `[64, 2304]` | no disponible | Gemma Terms of Use | Hugging Face, ONNX, WebGPU |
| T5Gemma-2b (profesor) | 2 B | `[64, 2304]` | no disponible | Gemma Terms of Use | Hugging Face, con gating |

Prism 140M ofrece mayor fidelidad que Prism 60M (solapamiento de sprites 0,905 frente a 0,893 en los 391 prompts de prueba) a costa de duplicar aproximadamente el tamaño. Frente a T5Gemma-2b, la pérdida de fidelidad es notable en detalles y paleta, aunque el sujeto y la disposición suelen coincidir; a cambio, el tamaño se reduce a cerca del 5 %.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo produce condicionamientos para Solstice; no genera texto ni responde preguntas.
- Fidelidad imperfecta: los sprites generados con Prism suelen diferir de los de T5Gemma en detalles y paleta, aunque coincidan en sujeto y composición.
- Sensibilidad al orden de las palabras: parte de la dependencia reside en el propio modelo de imagen; la versión 2 la reduce pero no la elimina (caída de −0,010 al mover el sujeto principal).
- Entrenado sobre captions en inglés; el comportamiento en otros idiomas no está documentado.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de condicionamientos poco fieles ante prompts fuera de distribución.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución; revisar antes de producción.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar código del repositorio.
- Las métricas publicadas corresponden mayoritariamente a la versión 1; la versión 2 solo documenta similitud coseno.
- No se documentan cuantizaciones más allá de fp16 ni soporte en runtimes de servidor de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Modelo de imagen Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Versión pequeña Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Demo en navegador (Space WebGPU): https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Profesor T5Gemma-2b-2b-ul2: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Punto de partida t5gemma-b-b-prefixlm: https://huggingface.co/google/t5gemma-b-b-prefixlm
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
