# ThalisAI/solstice-prism-60m-t5gemma2b

## Resumen

Solstice Prism 60M es un codificador de texto compacto desarrollado por ThalisAI, concebido como componente de la familia Solstice de generación de sprites pixel-art. Su función es transformar una descripción textual de un sprite en la condicionamiento `[64, 2304]` que consume el modelo de imagen Solstice 80M, aproximando el comportamiento del codificador T5Gemma-2b original con el que se entrenó dicho modelo de imagen, pero con un 2% de su tamaño. Se trata, por tanto, de un modelo de destilación de representaciones, no de un generador de texto ni de un modelo conversacional.

Técnicamente es un fine-tune del checkpoint `google/t5gemma-s-s-prefixlm`, con 57.605.632 parámetros reales según safetensors (la model card redondea a 57,3M) y un tamaño de repositorio de 1,2 GB. La versión 2, publicada el 11 de diciembre de 2026, amplía la tabla de embeddings de 57.437 a 57.785 filas y reentrena con variantes de prompts reordenados y acortados, mejorando la similitud coseno con el profesor T5Gemma-2b en prompts fuera de distribución.

Su relevancia práctica radica en que elimina la dependencia de un codificador grande y con descarga restringida: al distribuirse en ONNX fp16 (117 MB) y safetensors, puede ejecutarse en navegador vía WebGPU y transformers.js, en CPU o junto al modelo de imagen en una GPU modesta, sin necesidad de acceso gateado al repositorio de T5Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5Gemma (variante small), usado como codificador de texto |
| Parametros totales | 57.605.632 (57,3M según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la salida se fija a 64 tokens de condicionamiento) |
| Tipos de cuantizacion | fp16 ONNX; safetensors en precisión de entrenamiento (no se detallan otras cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre captions en inglés de la familia Solstice) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX (fp16) |
| Modelo base | google/t5gemma-s-s-prefixlm |
| Pipeline | feature-extraction |
| Dimension de salida | tokens [64, 2304] y pool [2304] |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/t5gemma-s-s-prefixlm`, un checkpoint de la familia T5Gemma de Google que combina un encoder y un decoder transformer con embeddings compartidos. ThalisAI lo reutiliza exclusivamente como codificador: la salida útil es la secuencia de representaciones de 64 posiciones con dimensión 2304, más un vector pooled de 2304 dimensiones. La destilación se realiza contra el codificador de `google/t5gemma-2b-2b-ul2`, que es el profesor con el que se entrenó Solstice 80M, de modo que el estudiante reproduce el espacio latente del profesor sin necesidad de ejecutarlo.

El entrenamiento de la versión 2 incorpora un tercio de ejemplos generados por el profesor con variaciones controladas: reordenación de cláusulas (sujeto principal al inicio o desplazado), reordenación de listas, permutación de cláusulas "wearing A, holding B" frente a "holding B, wearing A" y formas cortas como "iron sword". Además se amplió la tabla de embeddings con 348 tokens nuevos inicializados a partir de los embeddings de T5Gemma. No se detalla el número total de tokens de entrenamiento ni la composición completa del dataset; tampoco se menciona RLHF ni DPO, lo cual es coherente con una tarea de destilación supervisada de representaciones.

## Capacidades

- Codificación de prompts de sprites a condicionamiento latente de forma `[64, 2304]`.
- Generación de un vector pooled `[2304]` para usos que requieran una representación agregada.
- Manejo de prompts vacíos devolviendo ceros, lo que permite condicionamiento nulo.
- Plantilla de prompt integrada: el método `encode` envuelve automáticamente las captions no vacías.
- Tolerancia a reordenaciones y prompts cortos gracias al entrenamiento con variantes del profesor (versión 2).
- Ejecución en navegador mediante ONNX y WebGPU (transformers.js).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un codificador puro de feature-extraction.
- Capacidad multilingüe no documentada; el entrenamiento se basa en captions en inglés.

## Casos de uso

- Generación de sprites pixel-art en el navegador: Prism 60M codifica el prompt y alimenta a Solstice 80M en una demo WebGPU, permitiendo crear sprites sin instalar nada y sin descargas gateadas.
- Integración en pipelines de juego indie: al ocupar 117 MB en fp16 ONNX, puede empaquetarse junto al motor del juego para generar assets de sprites en tiempo de ejecución en CPU.
- Prototipado rápido de condicionamiento: investigadores que experimentan con el modelo Solstice 80M pueden sustituir el codificador T5Gemma-2b por Prism 60M para iterar más rápido y con menos VRAM.
- Servicios de generación de assets bajo demanda: un backend ligero puede alojar Prism 60M en CPU y delegar la difusión al modelo de imagen en GPU, reduciendo el coste del codificador a prácticamente cero.
- Herramientas de autoría para artistas: un editor que traduzca descripciones libres a condicionamiento en local, con respuesta inmediata y sin latencia de red.
- Evaluación comparativa de codificadores: sirve como referencia de destilación para estudiar cuánto del espacio latente de T5Gemma-2b se preserva con un 2% de parámetros.
- Despliegue en entornos con restricciones de descarga: al no requerir acceso gateado, encaja en CI/CD y en contenedores donde no se puede autenticar contra el repositorio de T5Gemma.

## Benchmarks y rendimiento

La model card proporciona métricas de similitud coseno de tokens frente al profesor T5Gemma-2b y de solapamiento de sprites generados, no benchmarks estándar de NLP.

| Metrica | Prism 60M v1 | Prism 60M v2 |
|---|---|---|
| Coseno, captions con palabras nuevas | 0,899 | 0,967 |
| Coseno, prompts held-out con palabras nuevas | 0,869 | 0,924 |
| Coseno, sujeto principal desplazado | 0,937 | 0,951 |
| Coseno, cláusulas wearing/holding intercambiadas | 0,940 | 0,957 |
| Caída al mover el sujeto principal | −0,020 | −0,010 |
| Coseno, captions held-out de v1 | 0,9640 | 0,9643 |

| Metrica de sprites | Prism 60M | Prism 140M |
|---|---|---|
| Solapamiento, 391 prompts de test | 0,893 | 0,905 |
| Solapamiento, prompts libres | 0,860 | 0,867 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable al tratarse de un codificador de características.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 (117 MB de pesos ONNX más activaciones y tokenizer); en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la demo en navegador; RTX 3060 o superior para ejecución junto a Solstice 80M; A100/H100 innecesarias para este componente.
- Cabe en GPU consumer y en CPU: diseñado explícitamente para CPU, WASM y descargas mínimas.
- Opciones de despliegue: transformers (Python), ONNX Runtime, transformers.js con WebGPU, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que está pensado para ejecutarse junto al modelo de imagen en una GPU pequeña o en CPU sin penalización perceptible.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Prism 60M | 57,3M | [64, 2304] | Gemma Terms | Abierto, sin gate |
| Solstice Prism 140M | 137,2M | [64, 2304] | Gemma Terms | Abierto, sin gate |
| T5Gemma-2b (profesor) | 2B | [64, 2304] | Gemma Terms | Gateado en Hugging Face |
| google/t5gemma-s-s-prefixlm | no disponible | representaciones T5Gemma | Gemma Terms | Abierto |

La comparación relevante es interna a la familia Solstice: Prism 140M ofrece un solapamiento de sprites ligeramente superior (0,905 frente a 0,893) a cambio de 277 MB frente a 117 MB. Frente al profesor T5Gemma-2b, Prism 60M sacrifica fidelidad en detalles y paleta pero reduce el tamaño en un 98% y elimina la necesidad de descarga gateada.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo produce condicionamiento para Solstice 80M; no genera texto, código ni respuestas.
- Sensibilidad al orden de las palabras: aunque la versión 2 la reduce, parte de la sensibilidad reside en el propio modelo de imagen y no puede corregirse solo con el codificador.
- Diferencias de detalle y paleta en los sprites generados respecto a T5Gemma-2b, incluso con prompts dentro de distribución.
- Idiomas no documentados; el entrenamiento se basa en captions en inglés, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de deriva semántica: prompts fuera de distribución pueden producir condicionamientos alejados del profesor.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de producción.
- El repositorio incluye código custom (`trust_remote_code=True`), lo que requiere auditar el código antes de desplegarlo en entornos sensibles.
- La versión 1 permanece en el historial del repositorio; conviene fijar la revisión concreta para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Modelo de imagen Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Variante Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Demo WebGPU en Spaces: https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Modelo base: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Profesor (codificador de T5Gemma-2b): https://huggingface.co/google/t5gemma-2b-2b-ul2
- Licencia Gemma: https://ai.google.dev/gemma/terms
