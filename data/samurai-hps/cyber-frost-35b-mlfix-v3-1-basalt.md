# samurai-hps/Cyber-Frost-35B-MLfix-v3.1-Basalt

## Resumen

Cyber-Frost-35B-MLfix-v3.1-Basalt es un paquete de inferencia en formato Basalt (versión 0.7.1 o superior) publicado por el usuario samurai-hps, que empaqueta el modelo Cyber-Frost-35B de Blackfrost-AI, un fine-tune de Qwen4-35B-A3B, junto con el adaptador Multilingual Fix LoRA v3.1 de LPFchan fusionado en la cabeza de salida. El paquete está cuantizado en NVFP4 para los expertos enrutados y en int8 por filas para las proyecciones densas, con el objetivo de reducir el peso en disco a unos 41,6 GiB y permitir la ejecución completa en una GPU de 32 GB.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35B parámetros totales con aproximadamente 3B parámetros activos, que procesa texto, imágenes y vídeo (pipeline image-text-to-text). Incluye dos mecanismos de decodificación especulativa: la cabeza MTP propia del modelo y un drafter DFlash 2 entrenado específicamente, lo que acelera la generación sin alterar la salida verificada. El contexto máximo configurado en el ejemplo de despliegue es de 524.288 tokens, con soporte documentado de hasta 1.048.576 tokens.

La relevancia actual de este paquete radica en que demuestra un flujo de conversión completo y reproducible para modelos MoE multimodales de gran tamaño en hardware de consumo profesional, combinando cuantización agresiva de expertos, fusión de LoRA sin entrenamiento y decodificación especulativa en un único archivo. Es una conversión no oficial de la comunidad, no un lanzamiento del autor original del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B, con capas de atención, GDN, QSA, expertos compartidos, indexador, hyper-connections y cabeza MTP |
| Parámetros totales | 35B (según denominación del modelo base) |
| Parámetros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | 524.288 tokens en la configuración de ejemplo; hasta 1.048.576 tokens según la guía de Basalt |
| Tipos de cuantización | NVFP4 (expertos enrutados), int8 por filas (proyecciones densas y cabeza de salida), FP8 E4M3 (hyper-connections), BF16 (router, GDN alpha/beta, torre de visión), Q8_0 (tabla n-gram, embeddings, drafter MTP), Q2_0 (expertos del drafter MTP) |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el adaptador MLfix menciona corrección de fugas en más de 60 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo único `.basalt`, 44.624.659.363 bytes / 41,6 GiB) |

## Arquitectura y entrenamiento

El modelo base es Cyber-Frost-35B, un fine-tune de Qwen4-35B-A3B, que emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, con top-8 activos. Además de los expertos enrutados, incorpora proyecciones de atención, GDN (probablemente Global Depthwise/Grouped Depthwise Network o similar, no detallado), QSA, expertos compartidos e indexador. La conversión a Basalt almacena cada tensor una sola vez con el formato adecuado: los expertos enrutados se redondean una vez desde el checkpoint FP8 por bloques a NVFP4 con escala UE4M3 por cada 16 valores (sin conjunto de calibración), las proyecciones densas y la cabeza de salida se cuantizan a int8 por filas con una escala FP32 por fila, las hyper-connections a FP8 E4M3, y el router y los parámetros GDN alpha/beta permanecen en BF16.

El adaptador Multilingual Fix LoRA v3.1 de LPFchan es un LoRA de rango 37 aplicado únicamente sobre `lm_head`, entrenado sin ajuste adicional, que amortigua fugas de caracteres chinos (Hanzi), mezcla de escrituras y palabras en inglés infiltradas en más de 60 idiomas. Como Basalt no carga adaptadores LoRA en tiempo de ejecución, el script `repro/merge_mlfix.py` fusiona el adaptador en el `lm_head` BF16 del checkpoint FP8 antes de la conversión: cada fila se convierte en `W + (alpha / r) · B·A`, calculado en FP32 y redondeado a BF16 (round to nearest even), con `alpha / r = 37 / 37 = 1`. Solo se reescribe el shard que contiene `lm_head`; el resto de tensores permanece byte a byte idéntico y los demás shards son enlaces duros. El 89,4% de los valores de la cabeza cambian tras la fusión. Posteriormente la cabeza se redondea a int8 por filas.

El paquete incluye dos drafters para decodificación especulativa: la cabeza MTP propia del modelo (con Q8_0 y BF16 denso, expertos Q2_0 y vocabulario de borrador) y el drafter DFlash 2 de Blackfrost-AI/Cyber-Frost-35B-DFlash2. Cada token borrador es verificado por el modelo completo, por lo que los drafters afectan a la velocidad, no a la salida. Con una sola tarjeta gráfica, Basalt usa DFlash 2 como drafter por defecto; con varias tarjetas, usa el MTP.

## Capacidades

- Generación de texto y razonamiento en modo conversacional y de instrucciones.
- Procesamiento de imágenes (image-text-to-text): descripción y comprensión de imágenes.
- Procesamiento de vídeo: entrada de vídeo con codificador de visión dedicado; requiere bibliotecas compartidas de FFmpeg 6 a 9.
- Generación de código: verificado con una función Python de números primos correcta.
- Decodificación especulativa con dos drafters (MTP y DFlash 2), con verificación por el modelo completo.
- Soporte multilingüe mejorado mediante la fusión del adaptador MLfix v3.1, orientado a reducir fugas de chino e inglés en más de 60 idiomas.
- Contexto largo: hasta 524.288 tokens en la configuración de ejemplo y hasta 1.048.576 tokens según la guía de Basalt.
- Soporte de salida estructurada (structured output) verificado en las pruebas del autor.
- No se menciona soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Atención al cliente multilingüe automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 524.288 tokens en la configuración de ejemplo) y, gracias a la fusión de MLfix v3.1, reducir las fugas de caracteres chinos o palabras en inglés en respuestas en más de 60 idiomas, lo que es crítico en soporte en producción.
- Análisis de documentos e imágenes técnicas: con el pipeline image-text-to-text y la torre de visión BF16, el modelo puede describir imágenes y extraer información de capturas, diagramas o documentos escaneados; las pruebas del autor confirman la descripción correcta de una imagen de prueba con un círculo rojo y el número 7391.
- Procesamiento de vídeo para moderación o anotación: el soporte de entrada de vídeo (con FFmpeg 6-9) permite clasificar o describir clips, aunque no se han publicado métricas de calidad en vídeo.
- Generación de código en producción: el modelo produce funciones correctas (verificado con una función Python de primos) y soporta salida estructurada, lo que facilita su integración en pipelines de CI/CD o asistentes de código; el rendimiento medido fue de 371 tok/s con DFlash 2 en salida estructurada.
- Asistentes de razonamiento con contexto largo: para tareas que requieren mantener documentos extensos en contexto (hasta 1M de tokens según la guía de Basalt), el modelo puede responder preguntas sobre corpus grandes sin truncar.
- Despliegue en hardware de consumo profesional: al caber en una GPU de 32 GB (los expertos ocupan 16,9 GiB; con 512K de contexto y KV int8 se usaron 23,7 GB), es adecuado para entornos de desarrollo, prototipado y servidores locales con una sola tarjeta.
- Traducción y corrección multilingüe: el adaptador MLfix v3.1 está específicamente diseñado para dampen mezclas de escrituras y fugas de inglés en lenguas de escritura latina, lo que lo hace útil en tareas de traducción y localización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas proporcionadas son comprobaciones rápidas del autor, no una evaluación formal:

| Comprobación | Resultado |
|---|---|
| Tiempo de carga (contexto 512K, KV int8, visión en segunda tarjeta) | 30 a 40 s |
| Velocidad de generación de código con DFlash 2 en salida estructurada | 371 tok/s |
| Descripción de imagen de prueba (círculo rojo y número 7391) | Correcta |
| Respuesta técnica en portugués (SQL injection) | Sin fugas de chino ni inglés |
| Calidad frente a BF16 (KLD, top-1) | No medida |
| Efecto de MLfix | No medido en este paquete (las cifras del autor del adaptador se midieron en Qwen4 estándar en llama.cpp) |

## Requisitos de hardware

- VRAM estimada para inferencia: los expertos enrutados ocupan 16,9 GiB; con 512K de contexto y KV int8, una GPU de 32 GB usó 23,7 GB en las pruebas del autor.
- GPU recomendadas: una GPU de 32 GB (por ejemplo, RTX 5090 o similar) puede alojar el modelo completo; para visión en segunda tarjeta se necesitan unos 1,9 GB adicionales, o bien usar `"vision": "dynamic"` para ejecutarla en la tarjeta principal sin VRAM en reposo.
- Cabe en GPU de consumo: sí, en tarjetas de 32 GB; no se indica compatibilidad con tarjetas de 24 GB o menos.
- Opciones de despliegue: Basalt 0.7.1 o superior (servidor `basalt serve` con `basalt_config.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 371 tok/s con DFlash 2 en salida estructurada; tiempo de carga de 30-40 s con 512K de contexto, KV int8 y visión en segunda tarjeta.
- Memoria RAM: la tabla n-gram en Q8_0 ocupa unos 20 GiB de RAM con `ple-io ram`; por defecto (`direct`) se lee desde SSD.
- Requisito adicional para vídeo: bibliotecas compartidas de FFmpeg 6 a 9 junto a `basalt.exe` o en `PATH`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-MLfix-v3.1-Basalt (este) | 35B totales, ~3B activos (MoE) | 524.288 en config; hasta 1.048.576 según guía | Apache 2.0 | Hugging Face, formato Basalt | Conversión no oficial de la comunidad; MLfix v3.1 fusionado; tabla n-gram Q8_0 |
| johnlockejrr/Cyber-Frost-35B-MLfix-Basalt | 35B totales, ~3B activos (MoE) | No disponible | Apache 2.0 (presumible, no confirmado) | Hugging Face, formato Basalt | Usa MLfix v3.0 y tabla n-gram IQ4_NL; convertido desde BF16 en lugar de FP8 |
| Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos (MoE) | No disponible | No disponible | Hugging Face | Modelo original sin fine-tune Cyber-Frost ni MLfix |
| Blackfrost-AI/Cyber-Frost-35B-FP8 | 35B totales, ~3B activos (MoE) | No disponible | No disponible | Hugging Face | Checkpoint FP8 del que se convierte este paquete |

## Limitaciones y advertencias

- Es una conversión no oficial de la comunidad, no un lanzamiento del autor original del modelo base; la calidad puede diferir de la del checkpoint oficial.
- No se ha medido la calidad de este paquete frente al BF16 (KLD, top-1), por lo que se desconoce la pérdida de precisión introducida por la cuantización NVFP4 e int8.
- El efecto del adaptador MLfix no se ha medido en este paquete; las cifras del autor del adaptador se obtuvieron en Qwen4 estándar en llama.cpp, no en esta conversión.
- Los expertos se redondearon a NVFP4 sin conjunto de calibración (`--expert-stats` no usado), lo que puede afectar a la precisión en dominios especializados.
- La model card no enumera los idiomas soportados ni proporciona datos de sesgos conocidos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un fine-tune de Qwen4-35B-A3B, deben verificarse las condiciones de la licencia del modelo base y del adaptador MLfix.
- El despliegue requiere Basalt 0.7.1 o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El procesamiento de vídeo requiere FFmpeg 6 a 9; la tabla n-gram en Q8_0 añade unos 10 GB en disco y unos 20 GiB de RAM con `ple-io ram`.
- El contexto máximo real depende de la VRAM disponible; la cifra de 1.048.576 tokens proviene de la guía de Basalt, no de una medición directa en este paquete.
- No se menciona soporte de tool calling ni de modo de razonamiento extendido, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/samurai-hps/Cyber-Frost-35B-MLfix-v3.1-Basalt
- Modelo base Cyber-Frost-35B-FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Adaptador Multilingual Fix LoRA v3.1: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Notas de versión Basalt 0.10.0: https://github.com/jesdga95/basalt/releases/tag/v0.10.0
- Otro paquete del mismo autor (NemoChonk Nano 95B): https://huggingface.co/samurai-hps/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt
- Otro paquete del mismo autor (Qwen4-35B-A3B): https://huggingface.co/samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt
