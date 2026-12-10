# steampunque/Qwen3.8-27B-MP-GGUF

## Resumen

Qwen3.8-27B-MP-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen3.8-27B desarrollado por Qwen (Alibaba). El trabajo de cuantización lo firma el usuario steampunque, que publica una versión híbrida por capas orientada a mantener un tamaño de fichero contenido (16,8 GB, aproximadamente 4 bits por peso) sin sacrificar de forma apreciable la calidad de razonamiento. El modelo base es un transformer denso de 27.320.697.856 parámetros con capacidades de visión, entrenado con RL, y esta cuantización conserva la capa MTP (multi-token prediction) y el proyector multimodal mmproj.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 27B en hardware de consumo (el autor reporta 24-70 tokens por segundo en una configuración de 2x RTX 4070 con RPC) manteniendo un comportamiento de razonamiento controlado. El autor documenta que el modelo decide por sí mismo si emitir un bloque de razonamiento y que, en su batería de pruebas con muestreo greedy, no entra en bucles de repetición, un problema habitual en modelos entrenados con RL.

La cuantización emplea exclusivamente tipos K (Q4_K, Q5_K, Q6_K) para evitar la lentitud de los cuantos IQ en CPU y GPUs antiguas, y define una asignación de bits por capa que reserva mayor precisión a las capas iniciales y finales. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (esquema de atención con rollback), capa MTP (multi-token prediction), proyector multimodal para visión |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada; las pruebas del autor usan ventanas de 16k y hasta más de 140k tokens con caché KV cuantizada |
| Tipos de cuantización | GGUF mixta por capas: Q4_K, Q5_K, Q6_K; embedding Q4_K; tensor de salida Q6_K; caché KV en F16 o Q8_0 |
| Idiomas soportados | no disponible (el autor sugiere, sin confirmarlo, un entrenamiento más intensivo en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj separado para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27,3B parámetros entrenado con aprendizaje por refuerzo (RL) y con capacidades de visión, según indica la model card del cuantizador. Incluye una capa MTP (multi-token prediction) en la posición 64, que esta cuantización conserva; si el loader no soporta MTP, emite avisos sobre tensores no usados pero el modelo funciona correctamente. El esquema de atención empleado requiere cargar el contexto con capacidad de rollback para que la decodificación especulativa sea eficiente: al fallar un token especulado, el modelo objetivo debe restaurar su estado a un punto anterior, lo que incrementa el uso de VRAM.

La cuantización es el elemento técnico diferencial. Se define una tabla de tipos por capa (64 capas más la MTP) en la que las capas 0 y 1 usan Q5_K, las capas 62 y la 63 suben a Q5_K y Q6_K respectivamente, y el resto se mantiene en Q4_K con variantes de 4 a 6 bits por submódulo (atención Q/K/V/O, SSM, FFN y sus proyecciones G/U/D). El objetivo declarado es aproximadamente Q4_K_M bits por peso, pero con una distribución que reduce la pérdida de entropía en las capas más sensibles. El autor reporta una perplejidad de 7,3 frente a 7,2 del Q4_K_M estándar, con el mismo tamaño de 16,8e9 bytes, y señala que esa perplejidad es notablemente inferior a la de la serie Qwen 3.5/3.6, lo que atribuye a un entrenamiento más intensivo en inglés o a un mejor ajuste sobre wikitext.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento autónomo: el modelo decide si emitir un bloque de pensamiento o responder directamente con un bloque vacío.
- Procesamiento de imágenes junto con texto mediante el proyector multimodal mmproj incluido en el repositorio.
- Generación de código, con mejora de throughput documentada cuando se desactiva el razonamiento (70 tps en una prueba de código frente a 43 tps con razonamiento activo).
- Razonamiento matemático y lógico, incluyendo pruebas de CI y acertijos.
- Decodificación especulativa compatible, probada por el autor con Qwen3 0.6B como modelo borrador y traducción dinámica de vocabulario.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles; el autor especula con un sesgo hacia el inglés.
- Modo de pensamiento forzable mediante la inyección de la etiqueta think de apertura tras el turno del asistente.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: con 16,8 GB de pesos en Q4 y una ventana de 16k tokens, cabe en una sola GPU de 24 GB y permite iterar sobre problemas de lógica y matemáticas sin depender de APIs externas.
- Análisis de documentos e imágenes en escritorio: el fichero mmproj permite pasar capturas, diagramas o páginas escaneadas junto con instrucciones de texto, útil para extracción de datos de facturas o revisión de interfaces.
- Generación de código en pipelines de CI: el autor mide 70 tps con el razonamiento desactivado en una prueba de código, lo que hace viable la generación de parches y tests en un runner con dos GPUs de consumo.
- Servicio de chat multi-turno con contexto largo: las pruebas del autor cubren cachés KV de más de 140k tokens con cuantización Q8_0, adecuado para conversaciones con historial extenso o análisis de repositorios completos.
- Despliegue en estaciones de trabajo con múltiples GPUs de consumo: la configuración 2x RTX 4070 con RPC documentada por el autor sirve como referencia para equipos pequeños que quieran servir el modelo a varios usuarios.
- Evaluación comparativa de cuantizaciones: la tabla de perplejidad y la definición por capas publicadas permiten reproducir el experimento y medir el impacto de cada nivel de cuantización en tareas de razonamiento.
- Prototipado de decodificación especulativa: el soporte de rollback y la compatibilidad con un modelo borrador pequeño lo convierten en banco de pruebas para técnicas de aceleración.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos cuantitativos disponibles son de perplejidad y de throughput:

| Métrica | Q4_K_M estándar | Q4_E_H (esta cuantización) |
|---|---|---|
| Tamaño | 16,8e9 bytes | 16,8e9 bytes |
| Perplejidad | 7,2 | 7,3 |
| Capa MTP incluida | Sí (~0,3B) | Sí (~0,3B) |

Rendimiento medido en 2x RTX 4070 con RPC y backend CUDA, sin MTP ni mmproj:

| Cuantización | Caché KV | Contexto | Tokens de borrador | Generación (tps) | Nota |
|---|---|---|---|---|---|
| Q4_E_H | F16 | 90k+ | 0 | 24 | |
| Q4_E_H | Q8_0 | 140k+ | 0 | 23 | |
| Q4_E_H | F16 | 16k | 4 | 43 | prompt de razonamiento |
| Q4_E_H | F16 | 16k | 3 | 45 | |
| Q4_E_H | F16 | 16k | 2 | 40 | |
| Q4_E_H | F16 | 16k | 4 | 70 | prompt de código, razonamiento desactivado |

El autor reporta además una tasa de acierto del 100% en su conjunto curado de prompts de razonamiento con muestreo greedy determinista, sin sobrepensamiento ni bucles de repetición.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 16,8 GB; con caché KV en F16 y ventanas de 16k tokens hay que sumar varios GB adicionales, por lo que se recomienda un mínimo de 24 GB para contexto corto.
- Contexto largo: con caché KV en Q8_0 el autor alcanza más de 140k tokens en 2x RTX 4070 (24 GB en total sumando ambas GPUs), lo que da una idea del coste de la caché cuantizada.
- GPUs recomendadas: RTX 4090 (24 GB) para contexto moderado en una sola tarjeta; 2x RTX 4070 o 2x RTX 3090 para contexto largo; A100 o H100 para servicio con concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con contexto limitado; en 16 GB no cabe sin reducir contexto o recurrir a memoria del sistema.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) son el destino natural del formato GGUF; el autor menciona que el rollback para especulación debería configurarse automáticamente en llama.cpp junto con MTP, aunque ninguna de las dos funciones ha sido evaluada en upstream. vLLM y TGI no soportan GGUF de forma nativa para este modelo según la información disponible.
- Latencia y throughput: 23-24 tps sin especulación en contexto largo y 40-70 tps con especulación en contexto de 16k, según las mediciones del autor en 2x RTX 4070.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-MP-GGUF (este) | 27,3B | no disponible | GGUF mixto Q4_K/Q5_K/Q6_K | Apache 2.0 | Visión, MTP, 16,8 GB, PPL 7,3 |
| Qwen3.8-27B (base) | 27,3B | no disponible | safetensors | Apache 2.0 | Pesos originales sin cuantizar; requiere mucha más VRAM |
| Q4_K_M estándar de Qwen3.8-27B | 27,3B | no disponible | GGUF Q4_K_M | Apache 2.0 | 16,8 GB, PPL 7,2; sin ajuste por capas |
| Qwen3 0.6B | 0,6B | no disponible | varios | Apache 2.0 | Usado por el autor como modelo borrador para especulación, no como alternativa directa |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- La cuantización introduce una pérdida de calidad medible: la perplejidad sube de 7,2 a 7,3 respecto al Q4_K_M estándar, y los cuantos de 4 bits pueden degradar tareas de razonamiento fino no cubiertas por el conjunto de pruebas del autor.
- El conjunto de pruebas del autor es curado y pequeño; la tasa de acierto del 100% no es un benchmark representativo y no debe extrapolarse a producción.
- El autor documenta al menos un caso en el que el modelo falló una prueba de CI por decidir no emitir bloque de razonamiento; forzar la etiqueta think de apertura corrigió la respuesta. En producción conviene evaluar si forzar el razonamiento mejora la fiabilidad en la tarea concreta.
- El sesgo hacia el inglés es una hipótesis del autor basada en la perplejidad sobre wikitext; no hay evaluación multilingüe publicada, por lo que el rendimiento en castellano u otros idiomas es incierto.
- La capa MTP en la posición 64 provoca avisos de tensores no usados en loaders que no la soportan; no rompe la ejecución pero conviene verificar la versión de llama.cpp.
- La decodificación especulativa requiere rollback de contexto y aumenta el consumo de VRAM; el soporte en upstream no ha sido evaluado según el autor.
- El modelo base es un modelo RL con modo de pensamiento autónomo; aunque el autor no observó bucles de repetición, este tipo de modelos puede sobrepensar en prompts ambiguos y consumir muchos tokens antes de responder.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las obligaciones de atribución y las posibles restricciones del modelo base, que deben verificarse en su model card original.
- Riesgo de alucinación inherente a los modelos de 27B, no cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/steampunque/Qwen3.8-27B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
