# periclinelabs/Trickle-1.0-291M-22M-Core-Base

## Resumen

Trickle 1.0 291M (22M core) Base es el primer modelo publicado por Pericline Labs, un laboratorio de investigación que lo describe como un proyecto de investigación y banco de pruebas para su arquitectura posterior, Trickle 2.0. Se trata de un modelo base de generación de texto que opera directamente sobre bytes UTF-8 en lugar de tokens, eliminando por completo el tokenizador. Su diseño jerárquico en forma de reloj de arena agrupa los bytes en fragmentos de tamaño variable antes de procesarlos con un núcleo Mamba-2 híbrido.

La arquitectura combina una etapa de bytes con mezcladores Mamba-2 y capas Canon, un mecanismo de agrupación basado en reglas (espacios, saltos de línea, indentaciones de cuatro espacios e inicios de secuencias UTF-8) y un núcleo de 12 capas con anchura 320 que alterna bloques Mamba-2 con un bloque de atención sin codificación posicional (NoPE) cada cuatro capas. De los 290,7 millones de parámetros totales, solo 22,3 millones corresponden al núcleo propiamente dicho; los 268,4 millones restantes residen en tablas de embeddings de n-gramas con hashing (3, 4, 5 y 6-gramas de bytes, 262.144 ranuras cada una).

El modelo fue preentrenado con aproximadamente 185 GB de datos centrados en matemáticas, física, razonamiento, contenido educativo y uso de herramientas, con secuencias de hasta 64 KB. No ha recibido entrenamiento de instrucciones ni ajuste por preferencias, y el autor ha declarado explícitamente que no publicará versiones post-entrenadas de esta generación. Su relevancia actual es fundamentalmente investigadora: demuestra una alternativa tokenizer-free sobre bytes con un núcleo muy pequeño, orientada a dispositivos de borde y a su uso como subagente rápido tras un post-entrenamiento por parte de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 con atención NoPE cada 4 capas, diseño jerárquico "hourglass" sobre bytes UTF-8 |
| Parametros totales | 290.709.598 (290,7 M) |
| Parametros activos | No aplica (no es MoE); 22,3 M en el núcleo, 268,4 M en embeddings de n-gramas con hashing |
| Longitud de contexto | Secuencias de preentrenamiento de hasta 64 KB de bytes; extensión a 4 MB planificada pero descartada |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (declarado); el uso de bytes UTF-8 permite en principio cualquier idioma, sin evaluación publicada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, ~1,2 GB) |

## Arquitectura y entrenamiento

Trickle 1.0 procesa texto como bytes UTF-8 con un vocabulario de 256 símbolos. La entrada pasa primero por una etapa de bytes de anchura 256 con tres capas de codificador y tres de decodificador, usando mezcladores Mamba-2 con capas Canon. Un mecanismo de agrupación basado en reglas corta el flujo en fragmentos de como máximo 16 bytes en fronteras determinadas por espacios, saltos de línea, indentaciones de cuatro espacios e inicios de secuencias UTF-8. El núcleo, de anchura 320 y 12 capas, combina bloques Mamba-2 con un bloque de atención sin codificación posicional cada cuarta capa, más un MLP SwiGLU de dimensión 896. Los embeddings de n-gramas de bytes (3, 4, 5 y 6-gramas, 262.144 ranuras cada uno) se suman al embedding de byte, y un mecanismo de upsampling por desplazamiento de fragmento a byte reparte la información del núcleo de vuelta a la resolución de byte. Un byte `0x00` marca el inicio de documento y bloquea la propagación de estado y atención entre documentos.

El preentrenamiento utilizó aproximadamente 185 GB de datos con mezcla de FineWeb-Edu, Swallow-maths, Swallow-code, artículos de dominio público, enciclopedias y conjuntos multilingües pequeños y de razonamiento. El cómputo se situó en el rango de 1e18 a 1e19 FLOPs, ejecutado en configuraciones de una sola GPU y nodos de varias TPU. Se emplearon los optimizadores Muon y AdamW, con varios cambios de tasa de aprendizaje durante la ejecución por problemas de deriva. La pérdida de validación final fue de aproximadamente 0,92 bits por byte sobre una partición reservada del corpus. No se aplicó RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de byte con decodificación UTF-8, sin tokenizador intermedio.
- Modelado de lenguaje base: continuación de texto y cálculo de logits por byte y de bits por byte para compresión.
- Razonamiento y matemáticas elementales como dominio de preentrenamiento declarado, sin ajuste de instrucciones.
- Uso de herramientas como área de entrenamiento prevista, aunque no evaluada por falta de post-entrenamiento.
- Copia exacta de texto y manejo de cadenas poco frecuentes gracias a la representación en bytes.
- Cobertura multilingüe potencial por la vía de UTF-8, sin evaluación publicada más allá del inglés.
- Decodificación en streaming con estado recurrente y de atención cacheado (`trickle.ByteDecoder`), con coste de un paso por byte.
- Separación de documentos mediante el byte `0x00`, que impide que la atención y el estado crucen fronteras.
- No dispone de modo de razonamiento explícito, visión, audio ni capacidades de agente entrenadas.

## Casos de uso

- Investigación en modelos tokenizer-free: permite estudiar el comportamiento de un modelo sobre bytes UTF-8 puros y comparar con arquitecturas basadas en tokenizador en tareas controladas.
- Subagente rápido en dispositivos de borde: con 22,3 M de parámetros en el núcleo y pesos fp32 de ~1,2 GB, puede ejecutarse en CPU o GPU de gama baja tras un post-entrenamiento específico para la tarea.
- Post-entrenamiento por terceros: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado orientado a instrucciones o a uso de herramientas.
- Motor de compresión y modelado de bytes: la función `bits_per_byte` permite usarlo como estimador de compresibilidad de texto en pipelines de investigación.
- Prototipado de agentes de búsqueda web: su preentrenamiento incluye uso de herramientas y contenido educativo, lo que lo hace adecuado como banco de pruebas para integrar llamadas a buscadores, siempre con un harness propio.
- Evaluación de arquitecturas híbridas Mamba-2 con atención NoPE: útil para comparar el equilibrio entre estado recurrente y atención en modelos pequeños.
- Generación de texto en streaming con estado cacheado: el decodificador por byte permite alimentar fragmentos de cualquier tamaño y mantener el estado, útil en aplicaciones interactivas de bajo coste.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados sin herramientas:

| Benchmark | Trickle 1.0 291M (22M core) Base |
|---|---|
| HellaSwag | 28,5 |
| ARC-Easy | 35,4 |
| ARC-Challenge | 21,5 |
| PIQA | 55,7 |
| Winogrande | 51,3 |
| LAMBADA | 17,4 |
| MMLU | 25,1 |
| GSM8K | 1,1 |

El autor indica que el modelo se evaluó sin herramientas, en contra de su caso de uso previsto, por tratarse de un modelo base sin post-entrenamiento para seguimiento de instrucciones. El rendimiento en tareas de conocimiento se sitúa cerca del azar. En pruebas internas con un motor de inferencia propio no publicado se alcanzaron más de 1 KB por segundo de decodificación con batch 1.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan ~1,2 GB; en bf16 cabría en torno a 0,6 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el autor menciona ejecución en CUDA con bf16 y compilación opcional del paso de un byte en Triton.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060 o superiores, y también en CPU.
- Opciones de despliegue: el repositorio incluye un paquete `trickle` propio con `load`, `generate`, `logits`, `bits_per_byte` y `ByteDecoder`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: Python 3.10+, `torch>=2.4`, `safetensors` y `huggingface_hub`; Triton es opcional.
- Latencia y throughput: más de 1 KB/s con batch 1 en un motor propio no publicado; no hay cifras oficiales para despliegues estándar.
- El autor recomienda desarrollar un harness y motor de inferencia propios para trabajos prolongados o evaluaciones largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trickle 1.0 291M (22M core) Base | 290,7 M totales (22,3 M en núcleo) | 64 KB de bytes en preentrenamiento | Mamba-2 híbrido, byte-level, sin tokenizador | Apache 2.0 | Hugging Face |
| Alternativas de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (tokenizer-free sobre bytes con núcleo Mamba-2 de tamaño reducido) con datos verificables de parámetros, contexto y rendimiento. Cualquier comparación numérica requeriría consultar fuentes adicionales no incluidas en esta ficha.

## Limitaciones y advertencias

- Es un modelo base sin entrenamiento de instrucciones ni ajuste por preferencias; para uso práctico requiere post-entrenamiento.
- El rendimiento en tareas de conocimiento es cercano al azar (MMLU 25,1; GSM8K 1,1), por lo que no es adecuado para trabajo de conocimiento serio.
- Riesgo elevado de alucinación y de generación incoherente en usos conversacionales sin ajuste previo.
- La ventana de contexto efectiva está limitada a secuencias de hasta 64 KB de bytes; la extensión a 4 MB fue descartada por resultados insuficientes.
- El único idioma declarado es el inglés; el soporte multilingüe derivado de UTF-8 no está evaluado.
- No se publican variantes cuantizadas ni motores de inferencia optimizados; el rendimiento práctico depende de un harness propio.
- El autor no publicará versiones post-entrenadas de esta generación, lo que limita su evolución oficial.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantías de calidad ni soporte; el modelo se ofrece como proyecto de investigación.
- Los embeddings de n-gramas con hashing concentran el 92 % de los parámetros, lo que puede introducir colisiones y un comportamiento difícil de interpretar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/periclinelabs/Trickle-1.0-291M-22M-Core-Base
- Repositorio del modelo (incluye `trickle`, `generate.py` y utilidades): https://huggingface.co/periclinelabs/Trickle-1.0-291M-22M-Core-Base/tree/main
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios independientes o demos.
