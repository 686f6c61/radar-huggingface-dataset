# periclinelabs/Trickle-1.0-291M-22M-Core-Base

## Resumen

Trickle 1.0 291M (22M core) Base es el primer modelo publicado por Pericline Labs, un proyecto de investigación centrado en arquitecturas eficientes para dispositivos de borde. Se trata de un modelo base de tipo byte-level y sin tokenizer que combina un núcleo Mamba-2 híbrido de 22,3M de parámetros con tablas de embeddings de n-gramas hasheados que concentran 268,4M de parámetros adicionales, sumando 290,7M en total. La entrada y la salida son bytes UTF-8 puros (vocabulario de 256), lo que elimina la dependencia de un tokenizer y facilita el multilingüismo y la copia exacta de texto.

La arquitectura sigue un diseño jerárquico en "reloj de arena" inspirado en H-net: una etapa de bytes agrupa la entrada en chunks de hasta 16 bytes mediante reglas deterministas (espacios, saltos de línea, indentaciones de 4 espacios e inicios de secuencia UTF-8), un núcleo de 12 capas procesa esos chunks y una etapa de decodificación los expande de vuelta a bytes. El modelo fue preentrenado sobre unos 185 GB de datos centrados en matemáticas, física, razonamiento, contenido educativo y uso de herramientas, con secuencias de hasta 64 KB.

Es relevante ahora como pieza de investigación abierta: Pericline Labs ha declarado que no publicará versiones post-entrenadas de Trickle 1.0 porque ya trabaja en Trickle 2.0, y libera este modelo como banco de pruebas para quien quiera experimentar con arquitecturas byte-level híbridas Mamba-2/atención en el rango de los cientos de millones de parámetros. No está pensado para trabajo de conocimiento serio, sino como subagente rápido o implementador tras un post-entrenamiento adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida byte-level tipo "hourglass": etapa de bytes con Mamba-2 y Canon layers, núcleo híbrido Mamba-2 + atención (NoPE) cada 4 capas, MLP SwiGLU |
| Parametros totales | 290.709.598 (290,7M): 268,4M en tablas de embeddings de n-gramas hasheados y 22,3M en el resto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con secuencias de hasta 64 KB; la extensión a 4 MB (~1M tokens equivalentes) fue descartada |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en, de, fr, es (según la model card); el enfoque byte-level permite en principio cualquier idioma UTF-8 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, ~1,2 GB), con código personalizado (`custom_code`, módulo `trickle`) |

## Arquitectura y entrenamiento

El modelo se organiza en tres bloques. La etapa de bytes tiene anchura 256, con 3 capas de encoder y 3 de decoder, mezcladores Mamba-2 con Canon layers y un esquema de chunking basado en reglas (espacios, saltos de línea, indentaciones de 4 espacios e inicios de UTF-8) que produce chunks de 16 bytes como máximo. El núcleo tiene anchura 320, 12 capas y un diseño híbrido: bloques Mamba-2 con una capa de atención sin positional encoding (NoPE) cada 4 capas, más un MLP SwiGLU de dimensión 896. Sobre la embedding de bytes se suman tablas de n-gramas hasheados de 3, 4, 5 y 6 bytes, con 262.144 slots cada una, y la expansión chunk-a-byte se hace mediante upsampling por offset de 16 posiciones. Un byte `0x00` marca el inicio de documento y ni la atención ni el estado recurrente lo cruzan.

El preentrenamiento usó una mezcla de datasets abiertos (FineWeb-Edu, Swallow-maths, Swallow-code, artículos de dominio público y enciclopedias, entre otros) orientada a matemáticas, física, razonamiento, contenido educativo y uso de herramientas, con unos 185 GB de datos y un coste de cómputo en el rango de 1e18 a 1e19 FLOPs sobre GPUs individuales y nodos de varias TPUs. Se emplearon los optimizadores Muon y AdamW, con varios cambios de learning rate durante el entrenamiento por problemas de deriva. La pérdida de validación final fue de aproximadamente 0,92 bits por byte (bpb) sobre un split reservado del corpus. No se documenta RLHF ni DPO: es un modelo exclusivamente preentrenado.

## Capacidades

- Generación de texto byte a byte (entrada y salida en UTF-8, vocabulario de 256), sin tokenizer.
- Razonamiento y contenido matemático y físico como foco declarado del corpus de entrenamiento.
- Uso de herramientas y agentes como caso de uso previsto, aunque sin post-entrenamiento específico de tool calling.
- Codificación ligera (el corpus incluye Swallow-code).
- Capacidades multilingües por diseño byte-level, con idiomas declarados en, de, fr y es.
- Copia exacta de texto y manejo de secuencias arbitrarias de bytes, incluida la decodificación en streaming con estado cacheado (`ByteDecoder`).
- Modo de decodificación con estado recurrente y de atención, un paso por byte.
- No dispone de visión, audio ni modo thinking.

## Casos de uso

- Subagente rápido en dispositivos de borde: con 22,3M de parámetros en el núcleo y pesos fp32 de ~1,2 GB puede ejecutarse en CPU o GPU modesta, integrándose como pieza ligera dentro de un pipeline mayor de agentes.
- Búsqueda web asistida tras post-entrenamiento: el autor lo orienta explícitamente a uso con herramientas de búsqueda, de modo que el modelo formularía consultas y resumiría resultados en lugar de almacenar conocimiento propio.
- Investigación en arquitecturas byte-level: sirve como banco de pruebas reproducible para estudiar chunking jerárquico, n-gramas hasheados y mezclas Mamba-2/atención sin coste de tokenizer.
- Medición de compresión lingüística: la función `bits_per_byte` permite usar el modelo como estimador de entropía de texto por byte, útil en evaluación de corpus y de modelos de lenguaje.
- Generación de texto educativo y de razonamiento matemático elemental tras un ajuste supervisado, aprovechando el sesgo del corpus hacia matemáticas, física y contenido educativo.
- Prototipado de decodificación en streaming: el `ByteDecoder` con estado cacheado facilita experimentos de generación incremental byte a byte en aplicaciones interactivas de baja latencia.
- Base para post-entrenamiento propio: al ser un modelo base con licencia Apache 2.0, un equipo puede aplicarle SFT o DPO para una tarea concreta y comparar su comportamiento con el de modelos tokenizados del mismo tamaño.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sin herramientas y sobre un modelo base sin post-entrenamiento:

| Benchmark | Trickle 1.0 291M (22M core) |
|---|---|
| HellaSwag | 28,5 |
| ARC-Easy | 35,4 |
| ARC-Challenge | 21,5 |
| PIQA | 55,7 |
| Winogrande | 51,3 |
| LAMBADA | 17,4 |
| MMLU | 25,1 |
| GSM8K | 1,1 |

El autor señala que estas cifras quedan cerca del azar en tareas de conocimiento y que no reflejan el caso de uso previsto (con herramientas), al carecer el modelo de entrenamiento de instrucciones. En sus pruebas alcanzaron más de 1 KB por segundo de decodificación con batch 1, pero sobre un motor de inferencia propio no publicado y optimizado para su hardware.

## Requisitos de hardware

- Pesos en fp32 de aproximadamente 1,2 GB; en bf16 cabría en torno a 0,6 GB, aunque no se publican variantes cuantizadas.
- Ejecutable en CPU y en GPU; el decoder en CUDA funciona en bf16 y puede compilar el paso de un byte en el primer uso (uno o dos minutos).
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, 4060, 4090) e incluso en dispositivos de borde, que es el objetivo declarado.
- Dependencias: Python 3.10+, `torch>=2.4`, `safetensors` y `huggingface_hub`; Triton es opcional.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el autor recomienda desarrollar un harness y motor de inferencia propios para trabajo prolongado.
- Throughput de referencia: más de 1 KB/s en batch 1 con el motor interno del autor (no liberado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Trickle 1.0 291M (22M core) | 290,7M totales (22,3M en el núcleo) | 64 KB de entrenamiento | Byte-level híbrido Mamba-2/atención, base sin post-entrenar | Apache 2.0 |
| Mamba-2 de referencia (por ejemplo, 130M) | ~130M | Variable según implementación | SSM puro | Apache 2.0 |
| GPT-2 small | 124M | 1.024 tokens | Transformer denso tokenizado | MIT |
| H-net (referencia arquitectónica) | No disponible | No disponible | Jerárquico multi-escala | No disponible |

No se dispone de comparaciones directas publicadas entre Trickle 1.0 y estos modelos en los mismos benchmarks dentro de la información disponible.

## Limitaciones y advertencias

- Es un modelo exclusivamente preentrenado: no sigue instrucciones ni soporta tool calling sin un post-entrenamiento previo.
- Rendimiento cercano al azar en tareas de conocimiento (MMLU 25,1; GSM8K 1,1), coherente con el escaso énfasis del autor en conocimiento factual.
- La ventana de contexto efectiva está limitada a las secuencias de 64 KB usadas en entrenamiento; la extensión a 4 MB se descartó por resultados insuficientes.
- Riesgo elevado de alucinación y de texto incoherente en usos fuera del dominio previsto.
- No se documentan sesgos específicos, pero el corpus (FineWeb-Edu, artículos y enciclopedias) puede introducir sesgos de dominio y de idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye "tal cual" y el autor no ofrece garantías ni soporte.
- El código requiere `custom_code` y no hay integración con ecosistemas estándar de inferencia, lo que complica el despliegue en producción.
- El autor no publicará versiones post-entrenadas de esta generación, por lo que la comunidad asume todo el trabajo de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/periclinelabs/Trickle-1.0-291M-22M-Core-Base
- Repositorio del autor en Hugging Face: https://huggingface.co/periclinelabs
- Paper de referencia de la arquitectura H-net: no disponible en la información proporcionada
- Blog o anuncio de Pericline Labs: no disponible en la información proporcionada
- Repositorio de código independiente: no disponible en la información proporcionada
