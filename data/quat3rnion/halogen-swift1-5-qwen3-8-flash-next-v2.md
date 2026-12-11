# Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2

## Resumen

Halogen Swift 1.5 Qwen3.8-Flash-Next v2 es una conversión al formato propietario `.hgn` del modelo Swift 1.5, un derivado de Qwen3.8-Flash-Next. Lo publica el usuario Quat3rnion y está pensado para ejecutarse exclusivamente con el motor halogen-flash-server, no con transformers, vLLM, llama.cpp, Ollama ni LM Studio. El repositorio contiene pesos cuantizados a 4 bits en un formato nativo propio, orientado a hardware AMD con soporte ROCm y arquitectura Strix Halo (gfx1151).

El modelo se distribuye como un artefacto de conversión: el autor indica explícitamente que el fichero principal no ha sido cargado ni cualificado para inferencia. La model card distingue entre el resultado de la conversión actual (verificación de fidelidad de tensores) y los benchmarks históricos de una versión anterior (un transplante de 300 tensores), que no deben atribuirse al fichero actual. Esta distinción es crítica para cualquier evaluación.

La relevancia es acotada: se trata de un derivado no oficial, no respaldado por UkisAI, Peonist ni Qwen, con licencia swift-open-license-1.0 y dependencias de runtime (tabla n-gram, tokenizer/config, torre de visión) que no están publicadas en este repositorio. Es un artefacto de interés para quienes trabajan con el ecosistema Halogen en AMD, no una opción de despliegue generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) heredada de Qwen3.8-Flash-Next; conversión a formato `.hgn` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card advierte que las descripciones de contexto del upstream no son evidencia de funcionamiento en este fichero) |
| Tipos de cuantización | 4 bits (etiqueta `4-bit`); conversión nativa BF16 disponible en fichero HT43 |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiqueta `other`) |
| Formato de pesos | `.hgn` (formato propietario Halogen); no compatible con safetensors, GGUF ni otros formatos estándar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer con arquitectura MoE según las etiquetas del repositorio. Sobre él se aplica Swift 1.5, un derivado de UkisAI orientado a razonamiento eficiente ("efficient-thinking"). La conversión actual es una conversión nativa v2 completa desde el snapshot BF16 de Swift 1.5 fijado en el commit `0bd4fe22431372cdad1979267d3ab45aa7e6150a`, sin edición de abliteración. Se generaron también activos MTP, n-gram, visión y tokenizer/config a partir de la fuente Swift, aunque solo se publica el checkpoint principal.

El proceso de conversión usó `bf16-to-hgn` con perfil v2, semilla 0, dos hilos de CPU y HT beam 128; los codificadores HT e I4R emplearon backend HIP y Q4CP usó CPU. La verificación de origen comprobó la identidad de los shards fijados y validó 1.658 tensores de origen frente a 2.349 tensores de salida generados. El autor subraya que estas son comprobaciones de conversión y fidelidad, no de cualificación para inferencia. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: el modelo base y el derivativo Swift 1.5 están orientados a razonamiento; la etiqueta `efficient-thinking` sugiere un modo de pensamiento con longitud controlada.
- Razonamiento multi-paso: la arquitectura MoE y las etiquetas `reasoning` y `efficient-thinking` apuntan a este uso, aunque no hay cualificación de inferencia publicada para el fichero actual.
- Tool calling / function calling: no disponible como capacidad verificada para este fichero; la model card indica que no hay resultados nuevos de tool-use.
- Capacidades de agente: no verificadas en el fichero actual.
- Capacidades multilingües: no disponibles; el campo de idiomas está vacío.
- Visión: la conversión generó una torre de visión desde la fuente Swift, pero el fichero de visión (aproximadamente 52 GB junto con la tabla n-gram) no está publicado y su compatibilidad no ha sido validada.
- Contexto largo: etiqueta presente, pero la model card advierte que no hay resultados de long-context para este fichero.
- MTP (multi-token prediction): los datos MTP del fichero principal provienen de la fuente Swift, no de una cabeza MTP estándar sin modificar; comportamiento no cualificado.

## Casos de uso

- Evaluación del ecosistema Halogen en AMD: el modelo sirve para probar el motor halogen-flash-server y el formato `.hgn` en GPUs Strix Halo (gfx1151) con ROCm, verificando la cadena de conversión y carga en hardware concreto.
- Investigación sobre formatos de cuantización propietarios: permite estudiar cómo se comporta una conversión 4-bit nativa frente a BF16 (fichero HT43) en términos de fidelidad de pesos, aunque sin métricas de calidad publicadas.
- Reproducción de pipelines de conversión: el repositorio documenta comandos, semillas y hashes que permiten reproducir el proceso `bf16-to-hgn` con perfil v2 y comparar los 2.349 tensores de salida.
- Desarrollo de tooling de verificación: los scripts de comprobación de shards y fingerprints pueden reutilizarse para auditar otras conversiones del mismo ecosistema.
- Pruebas de integración de dependencias de runtime: útil para validar si la tabla n-gram, el tokenizer/config y la torre de visión de Peonist son compatibles con este checkpoint, algo que el autor declara no validado.
- Comparación de linajes de derivados: permite contrastar la conversión nativa v2 con el transplante histórico de 300 tensores y con la variante HT43, todos derivados del mismo snapshot de Swift 1.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para el fichero actual. La model card indica explícitamente que no hay nuevos resultados de velocidad, perplejidad, longitud de pensamiento, rechazo, MTP, tool-use, visión ni contexto largo. Los datos históricos del transplante anterior (aproximadamente 52–57 tok/s, perplejidad WikiText-2 de 3.181 y un 58% de reducción en longitud de pensamiento) corresponden a un fichero distinto y no deben atribuirse a esta conversión.

| Benchmark | Este fichero | Transplante histórico (no atribuible) |
|---|---|---|
| WikiText-2 (perplejidad) | no disponible | 3.181 |
| Throughput | no disponible | ~52–57 tok/s |
| Longitud de pensamiento | no disponible | ~58% más corta |
| MMLU / HumanEval / GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible. El fichero principal ocupa 66.687.678.432 bytes (unos 66,7 GB) y el HT43 nativo 57.618.253.792 bytes (unos 57,6 GB); el autor advierte que la verificación de origen no establece requisitos de memoria en runtime.
- GPU recomendadas: el repositorio apunta a AMD Strix Halo (gfx1151) con ROCm; no se documentan requisitos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del fichero supera la VRAM de la mayoría de GPUs de consumo, aunque el formato `.hgn` podría permitir estrategias de offload no documentadas.
- Opciones de despliegue: exclusivamente halogen-flash-server. No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni transformers.
- Latencia y throughput: no disponibles para el fichero actual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Halogen Swift 1.5 Qwen3.8-Flash-Next v2 | no disponible (MoE, 4-bit) | no disponible | `.hgn` | swift-open-license-1.0 | Conversión sin cualificar |
| ukisai/Swift1.5-Qwen3.8-Flash-Next | no disponible | no disponible | BF16 (upstream) | no disponible | Fuente del derivado |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors (estándar) | no disponible | Modelo base original |
| Quat3rnion halogen-...-abliterated | no disponible | no disponible | `.hgn` | swift-open-license-1.0 | Variante separada, no modificada por esta release |

La comparación cuantitativa con alternativas de la misma categoría no está disponible: no se publican parámetros, contexto ni rendimiento del fichero actual, y los modelos de referencia (Swift 1.5 y Qwen3.8-Flash-Next) tampoco aportan cifras en la información proporcionada.

## Limitaciones y advertencias

- El fichero actual no ha sido cargado ni cualificado para inferencia; no hay evidencia de que funcione en runtime.
- Los benchmarks históricos pertenecen a un transplante de 300 tensores distinto y no son atribuibles a esta conversión.
- Las dependencias de runtime (tabla n-gram, tokenizer/config, torre de visión, aproximadamente 52 GB) no están publicadas; sin ellas no hay un setup ejecutable.
- La compatibilidad de las dependencias estándar de Peonist con este checkpoint no ha sido validada por hash ni por inferencia.
- El modelo es un derivado no oficial, no respaldado por UkisAI, Peonist ni Qwen.
- El formato `.hgn` es propietario y limita la portabilidad; no hay soporte en herramientas estándar.
- No hay datos de sesgos, tasas de alucinación ni comportamiento multilingüe para este fichero.
- La licencia swift-open-license-1.0 debe revisarse antes de cualquier uso comercial; el repositorio la etiqueta como `other`.
- El campo de idiomas está vacío y no se documenta cobertura lingüística.
- No se proporciona quick start ejecutable para el fichero actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2
- Modelo base Swift 1.5 (commit fijado): https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/tree/0bd4fe22431372cdad1979267d3ab45aa7e6150a
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante abliterada: https://huggingface.co/Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2-abliterated
- Motor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Licencia: https://huggingface.co/Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2/blob/main/LICENSE
- Model card histórica (revisión fijada): https://huggingface.co/Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2/blob/2f77baa4b1c65bf9520e8c7f2568f405d5efd210/README.md
