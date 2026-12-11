# staccs/qwen4-tfq-lane

## Resumen

Qwen4-35B-A3B TFQ es una adaptación del modelo Qwen4-35B-A3B de Alibaba (Qwen) realizada por el usuario staccs, que lo empaqueta en el formato de cuantización propietario TFQ (TensorFold Quantization) para su ejecución en hardware AMD consumer, concretamente en la GPU integrada Radeon 8060S del sistema Strix Halo con arquitectura gfx1151 bajo backend HIP/ROCm sobre Windows. El modelo original es un transformer de tipo Mixture of Experts con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un MoE de 35B en una única máquina de escritorio sin clúster ni nube, alcanzando 33,8 tokens por segundo en decodificación y unos 750 tokens por segundo en prefill con una ventana de contexto de 131.072 tokens y 25 GiB de memoria residente. El paquete TFQ ocupa entre 34 GB (TFQ-2.00) y 44 GB (TFQ-4.60) en disco.

Se trata de un artefacto muy especializado: no es un modelo nuevo entrenado desde cero, sino una conversión de pesos con un motor de inferencia concreto (TensorFold, escrito en Zig) y unas instrucciones de despliegue específicas. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 131.072 tokens (4 streams × 3,44 GiB KV) |
| Tipos de cuantizacion | TFQ6, variantes TFQ-2.00 (34 GB) y TFQ-4.60 (44 GB) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFQ (TensorFold Quantization), shards TFQ6; no safetensors ni GGUF |
| Libreria de inferencia | tensorfold (motor TensorFold, build native-hip) |
| Backend | HIP / ROCm, arquitectura gfx1151 (Strix Halo) |
| Plataforma | Windows, GPU integrada Radeon 8060S |
| Huella en dispositivo | 25 GiB residentes de un pool de 115,8 GB (TF_RESIDENT_GIB=44) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts con 35B de parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token a cambio de mantener una capacidad de representación elevada. Esta ficha no documenta los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO), por lo que dichos datos se consideran no disponibles en la información proporcionada.

La innovación técnica de este artefacto no reside en el entrenamiento sino en el empaquetado y el motor de inferencia: la cuantización TFQ6 con rangos de 2,00 a 4,60 bits, el motor TensorFold compilado para HIP en gfx1151 y una gestión de memoria residente controlada por la variable `TF_RESIDENT_GIB`. Según la model card, fijar esa variable al tamaño del paquete en GiB evita el streaming desde disco y multiplica el rendimiento (de 14,9 a 33,8 tok/s). En esta build, TFQ6 omite el drafting MTP, por lo que la decodificación es especulativa-libre. El modo de razonamiento (thinking) está activado por defecto y la cadena de pensamiento se entrega en el campo `reasoning_content`.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones en inglés.
- Razonamiento multi-paso con modo thinking activado por defecto (cadena de pensamiento en `reasoning_content`); se puede desactivar con `chat_template_kwargs: {"enable_thinking": false}`.
- Aritmética básica verificada en la model card (12+31 → 43; 7*6 → 42) y conocimiento factual simple (capital de Francia → París).
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`) a través de `tensorfold serve`.
- Soporte de múltiples streams concurrentes (`--parallel 4`) con caché de prefijo (4,8× en un prefijo repetido).
- Capacidad de contexto largo: ventana de 131.072 tokens, requisito para clientes como Hermes que rechazan ventanas inferiores a 64k.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni agentes multi-paso más allá del modo thinking.

## Casos de uso

- Asistente conversacional local sin nube: el modelo se sirve desde una única máquina de escritorio con GPU integrada, lo que permite conversaciones multi-turno con contexto largo (131k tokens) sin depender de APIs externas ni de clústeres.
- Procesamiento de documentos largos en local: con 131.072 tokens de ventana se pueden ingerir contratos, informes o bases de código extensas en una sola pasada, aprovechando el prefill de ~750 tok/s para reducir el tiempo de carga inicial.
- Prototipado y evaluación de modelos MoE en hardware AMD consumer: sirve como banco de pruebas para desarrolladores que quieran medir el rendimiento real de un 35B-A3B en gfx1151 antes de invertir en infraestructura mayor.
- Atención al cliente automatizada en despliegues de borde: la API compatible con OpenAI permite integrarlo en backends existentes, con caché de prefijo que abarata las conversaciones con system prompt repetido.
- Generación de código y razonamiento técnico asistido: el modo thinking por defecto favorece tareas de razonamiento; se puede desactivar para respuestas breves en pipelines de baja latencia.
- Investigación sobre cuantización y motores de inferencia: el paquete TFQ y el motor TensorFold permiten estudiar el impacto de la cuantización de 2,00 a 4,60 bits y del streaming desde disco frente a la residencia en memoria.
- Despliegue educativo o de laboratorio: el arranque en frío de 12-15 s hasta tener la API lista facilita sesiones de demostración y experimentación sin infraestructura dedicada.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento de inferencia del propio autor, no benchmarks académicos estandarizados (MMLU, HumanEval, GSM8K). Se presentan tal cual:

| Metrica | Valor |
|---|---|
| Decodificacion (warm) | 33,8 tok/s (400 tokens en 11,8 s) |
| Prefill | ~750 tok/s (4.529 tokens en 6,0 s) |
| Cache de prefijo | 4,8× en prefijo repetido (5,63 s → 1,17 s; 4.480/4.532 cacheados) |
| Contexto | 131.072 tokens (4 streams × 3,44 GiB KV) |
| Huella en dispositivo | 25 GiB residentes de un pool de 115,8 GB |
| Arranque en frio | 12-15 s hasta API de servicio |
| Decodificacion sin residencia | 14,9 tok/s (streaming desde disco) |
| Comprobaciones funcionales | 12+31 → 43; 7*6 → 42; capital de Francia → Paris |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 25 GiB residentes en el dispositivo con `TF_RESIDENT_GIB=44`; el pool total del sistema Strix Halo es de 115,8 GB de memoria unificada. Sin esa variable, solo ~15 GiB permanecen en el dispositivo y el resto se transmite desde disco.
- Disco: 44 GB para el paquete TFQ-4.60 y 34 GB para TFQ-2.00.
- GPU recomendada: Radeon 8060S (Strix Halo, gfx1151) con backend HIP/ROCm. No se documenta compatibilidad con otras GPU en la información disponible.
- GPU consumer: el caso documentado es una GPU integrada de escritorio; no se confirma funcionamiento en RTX 4090, A100 o H100, que requerirían un backend distinto al `native-hip` descrito.
- Despliegue: motor TensorFold compilado con `zig build native-hip -Dhip=true -Dhip-arch=gfx1151`, servido con `tensorfold serve --context 131072 --parallel 4`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 33,8 tok/s, prefill de ~750 tok/s, arranque en frío de 12-15 s. El rendimiento depende críticamente de `TF_RESIDENT_GIB`.
- Nota de descarga: el autor advierte de que `tensorfold pull` y `hf download` se atascan en ficheros pequeños no LFS y que conviene usar HTTP paralelo por rangos, verificando el SHA-256 de cada fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B TFQ (este) | 35B totales, ~3B activos | 131.072 | Apache 2.0 | Paquete TFQ en HF | Optimizado para gfx1151/Windows; 33,8 tok/s en Radeon 8060S |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible en esta ficha | Apache 2.0 | Pesos originales en HF | Requiere motor compatible con safetensors; sin cuantización TFQ |
| DeepSeek-V4.1-Flash-1017 abliterated (ds41-tensorfold-amd) | no disponible | no disponible | no disponible | Paquete TensorFold en HF | Mismo motor y lane; 99 GB residentes, orientado a hardware de mayor capacidad |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto altamente específico de plataforma: solo se documenta funcionamiento en gfx1151 (Strix Halo) con backend HIP sobre Windows; no hay garantía de portabilidad a otras GPU o sistemas operativos.
- Dependencia de un motor propietario y de un formato de pesos no estándar (TFQ6), lo que limita la interoperabilidad con el ecosistema habitual (safetensors, GGUF, vLLM, llama.cpp).
- El rendimiento cae de 33,8 a 14,9 tok/s si no se configura `TF_RESIDENT_GIB` al tamaño del paquete; el ajuste incorrecto degrada gravemente la experiencia.
- TFQ6 omite el drafting MTP en esta build, por lo que no se aprovecha decodificación especulativa.
- El modo thinking está activado por defecto y `max_tokens` cuenta los tokens de razonamiento, lo que puede agotar el presupuesto de salida en respuestas largas si no se ajusta.
- Clientes como Hermes rechazan ventanas inferiores a 64k y leen `providers.<name>.context_length` antes de consultar al servidor; hay que mantener coherentes el `--context` del servidor y la configuración del cliente (131072).
- Riesgo de alucinación inherente a los modelos generativos; la model card solo verifica operaciones aritméticas y un dato factual simple.
- Idiomas: la model card declara únicamente inglés; no se documenta soporte de castellano ni de otros idiomas.
- Sesgos conocidos del modelo base: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del motor TensorFold por separado.
- La descarga mediante herramientas estándar puede corromper los shards (`InvalidTfq6Shard`) si se intercalan escritores con tamaños de chunk distintos; es obligatorio verificar SHA-256 antes de servir.
- Sin descargas ni likes en el momento de la consulta: ecosistema de usuarios muy reducido, lo que implica escaso soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/qwen4-tfq-lane
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor TensorFold (repositorio): https://github.com/staccDOTsol/TensorFold
- Lane hermana DeepSeek-V4.1 en TensorFold: https://huggingface.co/staccs/ds41-tensorfold-amd
- Pesos empaquetados: TensorFold/Qwen4-35B-A3B-TFQ-2.00 … 4.60 (referenciados en la model card; no se proporciona URL directa)
