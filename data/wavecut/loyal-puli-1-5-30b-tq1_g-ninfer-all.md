# WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all

## Resumen
Loyal Puli 1.5 30B TQ1_G-NInfer-all es una conversión independiente del modelo Loyal Puli 1.5 30B de LoyalAI, realizada por el usuario WaveCut, empaquetada en el formato propietario NInfer v4 para su uso exclusivo con el runtime NInfer-all. El modelo parte del archivo GGUF TQ1_G (7.603.581.504 bytes) y se convierte en un único archivo `.ninfer` de 9.461.284.096 bytes (8,81 GiB) que incorpora además un asistente drafter DFlash2 de Meta, originalmente entrenado para Muse Glimmer.

La conversión preserva los 312 matrices ternarias en bloques de 58 bytes, mantiene los factores de entrada y salida en FP32 y almacena las 104 matrices de clave y valor con bloques Q8_0, mientras que el embedding y la cabeza de salida usan Q4_1. Según las mediciones del autor, la conversión alcanza un 99,4% de coincidencia en el token de mayor probabilidad y un KL medio de 0,0002 frente a la decodificación de 16 bits del modelo empaquetado, cifras notablemente mejores que las del GGUF Q4_K_M.

El modelo resuelve el problema de ejecutar un modelo de 30B con matrices ternarias y decodificación especulativa integrada mediante un asistente, reduciendo el peso total a menos de 9 GiB. Su relevancia es limitada: solo funciona en NInfer-all (PR #1383), cuenta con 0 descargas y 0 likes, y no dispone de documentación sobre idiomas, benchmarks ni arquitectura más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con matrices ternarias (TQ1_G), factores FP32 y bloques Q8_0 en 104 matrices clave/valor; decodificación especulativa con asistente DFlash2 de Meta |
| Parametros totales | modelo base de 30B (etiqueta "30B" del nombre); recuento exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria en bloques de 58 bytes (matrices TQ1_G), Q8_0 (kv), Q4_1 (embedding y output head), FP32 (factores de entrada/salida y escalas de canal), NVFP4 en el asistente de origen |
| Idiomas soportados | no disponible |
| Licencia | No Anthropic License v1.0 (NoAnthropic License v1.0) para los cambios de Loyal; Apache-2.0 para el modelo base y el drafter de Meta |
| Formato de pesos | `.ninfer` (NInfer v4) de archivo único con modelo de texto y drafter; GGUF de origen TQ1_G |

## Arquitectura y entrenamiento
El modelo base es Loyal Puli 1.5 30B, desarrollado por Loyal (loyal.ai), del que la model card no detalla datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO. La conversión de WaveCut conserva los 312 matrices ternarias en bloques de 58 bytes, mantiene los factores de entrada y salida en FP32 y verifica todas las 54 matrices Hadamard normalizadas antes de representarlas por su ancho de bloque de 512. Las 104 matrices de clave y valor se almacenan con bloques Q8_0 (Loyal describe la precisión subyacente como de cuatro bits), y el embedding y la cabeza de salida usan Q4_1. Todos los 1.357 tensores de texto almacenados coincidieron byte a byte con la fuente tras contabilizar el orden de filas de query y key, los factores de query y 64 filas de padding en las dos tablas de vocabulario.

La innovación principal de este paquete es la integración del drafter DFlash2 de Meta como decodificación especulativa, aunque la model card advierte de que Meta lo entrenó para Muse Glimmer y no ha recibido entrenamiento alguno sobre Puli. El archivo resultante acepta únicamente texto: no soporta imágenes ni vídeo. El proceso corre exclusivamente en NInfer-all, un runtime desarrollado por el mismo autor de la conversión, con compilaciones para Linux y Windows, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta).

## Capacidades
- Generación de texto: pipeline `text-generation`; el archivo no acepta imágenes ni vídeo.
- Decodificación especulativa integrada mediante el asistente DFlash2 de Meta (sin entrenamiento específico sobre Puli).
- Conversión verificada tensor a tensor (1.357 tensores de texto coincidentes con el GGUF de origen).
- Capacidades multilingües: no disponibles.
- Tool calling, function calling y agentes: no disponible en la información proporcionada.
- Razonamiento, código, matemáticas y thinking mode: no disponible en la información proporcionada.
- Uso exclusivo en NInfer-all (build con PR #1383); no apto para vLLM, llama.cpp, TGI u Ollama.

## Casos de uso
- Inferencia local de un modelo de 30B en formato ternario: el archivo de 8,81 GiB permite cargar el modelo completo en una GPU de consumo con 10-12 GiB de VRAM, usando NInfer-all como único runtime compatible; adecuado para experimentación con modelos ternarios sin infraestructura de datacenter.
- Decodificación especulativa en producción experimental: el drafter DFlash2 integrado puede reducir la latencia de generación en NInfer-all; conviene medirlo porque el asistente fue entrenado para Muse Glimmer y no para Puli.
- Pruebas de fidelidad de cuantización: el paquete conserva el 99,4% de coincidencia en el token de mayor probabilidad y un KL medio de 0,0002 frente a la decodificación de 16 bits, por lo que sirve como referencia para comparar `TQ1_G` frente a `Q4_K_M` (93,8%, KL 0,0196) en el mismo runtime.
- Generación de texto en pipelines internos con atribución obligatoria: cualquier uso debe incluir la credibilidad exigida («Based on Loyal Puli 1.5 by Loyal — NInfer-all TQ1_G con Meta DFlash2») en la interfaz, en el CLI o en las cabeceras de cada respuesta, usando NInfer-all como motor.
- Complemento a un servidor HTTP propio: `ninfer-serve` no añade la atribución automáticamente, así que la capa de servicio debe inyectar la cadena de crédito en las cabeceras o metadatos de cada respuesta y en la documentación de la API.
- Investigación sobre cuantización ternaria y bloques Hadamard: la model card publica informe de conversión y SHA256SUMS, lo que permite validar el proceso de conversión de GGUF a NInfer v4 y reproducir las comprobaciones de normalización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos publicados son las mediciones de fidelidad frente a la decodificación de 16 bits del modelo empaquetado, realizadas por Loyal sobre 24 fragmentos de 512 tokens de chat:

| Archivo | GGUF de origen | NInfer v4 con DFlash2 | Mismo token superior | KL media |
|---|---:|---:|---:|---:|
| TQ1_G | 7,6 GB | 9.461.284.096 bytes (8,81 GiB) | 99,4% | 0,0002 |
| Q4_K_M | 16,9 GB | 18.821.300.992 bytes (17,53 GiB) | 93,8% | 0,0196 |

Las ejecuciones con NInfer-all son pruebas separadas según la model card.

## Requisitos de hardware
- VRAM estimada: el archivo es de 8,81 GiB en disco, por lo que se necesita al menos una GPU con unos 10-12 GiB de VRAM contando caché KV y overhead; el paquete Q4_K_M del mismo autor ocupa 17,53 GiB y requiere aproximadamente el doble.
- GPU recomendadas: no se especifican modelos concretos; NInfer-all publica compilaciones CUDA 13.4 y CUDA 12.9 específicamente para arquitecturas Pascal y Volta.
- GPU de consumo: por tamaño encajaría en tarjetas con 12 GiB o más (por ejemplo, RTX 3060 12 GB, RTX 4070 o superiores), aunque la model card no ofrece confirmación explícita.
- Despliegue: exclusivamente NInfer-all (build con PR #1383), binarios para Linux y Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` / `cuda12.9`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica cifras. El paquete incluye el drafter DFlash2, que puede mejorar la latencia mediante decodificación especulativa, pero sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-Puli-1.5-30B-TQ1_G-NInfer-all (este) | 30B (etiqueta) | no disponible | 99,4% mismo token, KL 0,0002 frente a FP16 (24×512 tokens) | No Anthropic License v1.0 + Apache-2.0 | 0 descargas, solo NInfer-all |
| Loyal-Puli-1.5-30B-GGUF (TQ1_G) | 30B (etiqueta) | no disponible | 99,4% mismo token, KL 0,0002 | No Anthropic License v1.0 | GGUF de origen de esta conversión |
| Loyal-Puli-1.5-30B-NInfer-all (Q4_K_M) | 30B (etiqueta) | no disponible | 93,8% mismo token, KL 0,0196, 17,53 GiB | No Anthropic License v1.0 | Mismo autor, WaveCut |
| Modelos de 30B comparables de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias
- Dependencia total del runtime: solo funciona en NInfer-all con el PR #1383; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- El drafter DFlash2 de Meta fue entrenado para Muse Glimmer y no tiene entrenamiento sobre Puli; su contribución real a la calidad o velocidad no está medida en la model card.
- Modelo solo texto: el archivo «does not accept images or video».
- Licencia restrictiva: la No Anthropic License v1.0 (cambios de Loyal) exige leer las secciones 10 y 11 antes de cualquier uso, incluido el uso privado, y restringe el uso por parte de Anthropic y la integración automatizada descrita en la sección 11; además existe una política de uso separada (USAGE_POLICY.md).
- Atribución obligatoria: la cadena «Based on Loyal Puli 1.5 by Loyal — NInfer-all TQ1_G con Meta DFlash2» debe mostrarse junto al selector o la salida, al arrancar el CLI o en cada resultado y en el log/metadatos de cada ejecución desatendida; `ninfer-serve` no la añade, así que hay que inyectarla en la capa de servicio.
- Loyal no avala esta conversión independiente.
- Sin documentación de idiomas, sesgos, riesgo de alucinación ni contexto máximo; no hay benchmarks de la tarea de generación.
- Adopción nula: 0 descargas y 0 likes; el autor solicita patrocinadores para mantener los alquileres de GPU de NInfer-all, lo que supone un riesgo de continuidad.
- El modelo base de Loyal depende de una licencia personalizada; confirmar compatibilidad antes de uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- GGUF de origen: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF/tree/1942c4667ec1ac4ba2c64513739f3b99390ab983
- Variante Q4_K_M del mismo autor: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all
- Asistente DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Release base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Pull request #1383: https://github.com/iamwavecut/ninfer-all/pull/1383
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Archivo `.ninfer`: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all/resolve/main/Loyal-Puli-1.5-30B-TQ1_G-ninferall-v4.ninfer
- Licencia NAL: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all/blob/main/LICENSE-NAL.txt
- Política de uso: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all/blob/main/USAGE_POLICY.md
- Aviso legal: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all/blob/main/NOTICE
- Informe de conversión: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all/blob/main/Loyal-Puli-1.5-30B-TQ1_G-ninferall-v4.ninfer.conversion.json
- Checksums: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-TQ1_G-NInfer-all/blob/main/SHA256SUMS
- Web de Loyal: https://loyal.ai
- Contacto del autor para patrocinio: https://selit.ski/#contact
