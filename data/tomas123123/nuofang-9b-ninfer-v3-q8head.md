# tomas123123/nuofang-9B-ninfer-v3-q8head

## Resumen

nuofang-9B-ninfer-v3-q8head es un contenedor de pesos cuantizados en formato NInfer v3, derivado del modelo de fusión por SLERP nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored. No se trata de un modelo nuevo ni de un fine-tuning: el autor (tomas123123) ha realizado una conversión 1:1 de los pesos BF16 originales a un contenedor con cuantización mixta por grupos, sin datos nuevos, sin reentrenamiento y sin alineación adicional. El resultado es un artefacto de 6,06 GiB con un peso medio de 5,65 bits por parámetro, pensado para ejecutarse en una única GPU de 24 GB abriendo la ventana de contexto completa de 262.144 tokens.

El modelo subyacente es un Qwen3.5-9B híbrido de 32 capas (24 de atención lineal GDN y 8 de atención completa), con 9.200 millones de parámetros, hidden de 4.096 y vocabulario de 248.320 entradas. La cadena de ascendencia incluye un destilado de Qwen3.8 sobre arquitectura de 9B, una pasada de eliminación de censura (heretic) y una fusión SLERP con un modelo especializado en escritura creativa. El resultado está orientado a narrativa larga en chino, roleplay y contenido para adultos (NSFW), con soporte secundario de inglés.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de cuantización mixta selectiva (Q8 en la pareja de embeddings y cabeza de salida, Q4/Q5 en las matrices de proyección) para preservar calidad en el vocabulario; por otro, ilustra las dependencias ocultas entre el artefacto cuantizado y la tabla de formas del motor de inferencia, un problema poco documentado que condiciona qué build puede cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B hybrid: 32 capas (24 GDN de atención lineal + 8 de atención completa) |
| Parametros totales | 9.197.093.888 (9,20 B), 403 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (capacidad posicional; ventana lógica declarada) |
| Tipos de cuantizacion | q4_g64_fp16, q5_g64_fp16, q8_g32_fp16, bf16, fp32 (5,65 bit/parámetro efectivos) |
| Idiomas soportados | Chino (principal), inglés |
| Licencia | other (el repositorio upstream no declara licencia explícita) |
| Formato de pesos | Contenedor propietario NInfer v3 (`.ninfer`), 6.508.003.584 bytes (6,06 GiB) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.5-9B base: un transformer híbrido de 32 capas en el que 24 capas emplean Gated DeltaNet (GDN, atención lineal con estado recurrente) y solo 8 usan atención completa. Esta proporción 3:1 reduce el coste de memoria KV y permite sostener contextos de 262.144 tokens en una sola tarjeta de 24 GB con KV en int8. El hidden es de 4.096 y el vocabulario de 248.320 entradas, lo que explica que la pareja embedding/cabeza de salida concentre 2.000 millones de parámetros. El contenedor incluye además un componente MTP (multi-token prediction) en Q8, utilizable con decodificación especulativa mediante el flag `--spec mtp`.

No hay entrenamiento ni ajuste en este artefacto: la model card es explícita en que la conversión no introduce datos nuevos, no aplica RLHF/DPO y no altera la alineación. El pipeline upstream sí incluye destilación desde un profesor Qwen3.8, una pasada de eliminación de censura y una fusión SLERP con un modelo de escritura creativa, pero esos procesos pertenecen a los repositorios padre, no a este. La innovación técnica del artefacto es la asignación diferenciada de precisión: Q4 para las matrices gate-up del MLP, Q5 para salidas de atención, down del MLP y salidas GDN, Q8 para embeddings y cabeza de salida, bf16 para normas y proyecciones GDN, y fp32 para `a_log` y `dt_bias` del GDN.

## Capacidades

- Generación de texto narrativo largo en chino, incluyendo continuación de novelas y web novels.
- Roleplay multi-turno con personajes, orientado a contenido para adultos.
- Escritura creativa en inglés como idioma secundario.
- Razonamiento y generación de código: no evaluado ni documentado en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo de pensamiento se desactiva con `--no-thinking` en la configuración de referencia.
- Capacidades multimodales: ninguna; el contenedor incluye solo los componentes text y mtp, sin torre de visión.
- Decodificación especulativa mediante el componente MTP incluido.

## Casos de uso

- Continuación de novelas por entregas: con 262.144 tokens de contexto se puede mantener en memoria un arco narrativo completo (decenas de capítulos) y continuar con coherencia de personajes y tramas sin resúmenes intermedios.
- Roleplay de larga duración: la ventana completa permite conservar el historial íntegro de una conversación de rol de varias horas, con KV en int8 para que quepa en 24 GB.
- Generación de ficción para adultos en chino: el modelo está explícitamente desbloqueado para contenido NSFW, lo que lo hace adecuado para plataformas de ficción interactiva que requieran ese registro.
- Servicio local de escritura asistida: despliegue en una RTX 3090 con el servidor NInfer expuesto en `127.0.0.1:19300` y API compatible con `/v1`, integrándose en editores o frontends tipo chat.
- Procesamiento de documentos largos en chino: clasificación, resumen o reescritura de textos que superen los 100.000 tokens en una sola pasada, aprovechando el prefill de 2,23k tok/s medido a ventana completa.
- Prototipado de investigación sobre cuantización: el artefacto sirve como caso de estudio de asignación selectiva de bits (Q8 en vocabulario frente a Q4/Q5 en proyecciones) y de su impacto en el arranque del motor.
- Generación especulativa de bajo coste: con `--spec mtp` se puede acelerar la decodificación en escenarios de escritura interactiva donde la latencia percibida importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia, medidos sobre la variante Q6 head del mismo peso y motor en una RTX 3090 de 24 GB con KV int8 y modo de pensamiento desactivado:

| Contexto | Prefill | Decode | VRAM |
|---|---:|---:|---:|
| 903 tokens | 1,75k tok/s | 132,4 tok/s | no disponible |
| 29.033 tokens | 3,39k tok/s | 122,4 tok/s | no disponible |
| 253.783 tokens (ventana completa) | 2,23k tok/s (TTFT 1m54s) | 79,3 tok/s | 10,1 GB |

La variante Q8 head de esta ficha no dispone de registro de velocidad propio; el autor advierte que, al pesar 1,5 GiB más, las cifras de ventana completa variarán ligeramente y no las replica.

## Requisitos de hardware

- VRAM estimada: el contenedor pesa 6,06 GiB; con KV int8 a 262.144 tokens la variante Q6 head reportó 10,1 GB en uso, por lo que la Q8 head debería situarse en torno a 11,5-12 GB.
- GPU verificada: RTX 3090 (sm_86) con 24 GB, única arquitectura probada por el autor.
- GPU no verificadas: Ada (RTX 4090, L40S) y Blackwell (RTX 5090, B200) no han sido validadas.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más; en 16 GB el margen con ventana completa es insuficiente según los datos de la variante Q6.
- Motor de despliegue: exclusivamente NInfer v3 (`ninfer-serve-86.exe`), no compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- Requisito crítico del build: la tabla de formas q8 del motor debe incluir la forma `n248320_k4096`; de lo contrario el arranque falla con `q8 linear: unsupported shape`. En ese caso debe usarse la variante Q6 head.
- Throughput de referencia (variante Q6): 132,4 tok/s a contexto corto y 79,3 tok/s a ventana completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuofang-9B-ninfer-v3-q8head (este) | 9,20 B | 262.144 | NInfer v3, 6,06 GiB, 5,65 bpw | other (upstream sin declarar) | Hugging Face, 35 descargas |
| tomas123123/nuofang-9b-ninfer-v3-q6head | 9,20 B | 262.144 | NInfer v3, 5,93 GiB, 5,15 bpw | other | Hugging Face |
| nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored | 9,20 B | 262.144 (heredado) | BF16 (safetensors presumiblemente) | no declarada | Hugging Face |
| Qwen/Qwen3.5-9B | 9,20 B | 262.144 | safetensors, transformers/vLLM | Apache 2.0 (modelo base) | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de 9B para escritura creativa sin censura) no está disponible en la información proporcionada: no hay datos de benchmarks que permitan situar este artefacto frente a otros modelos del segmento.

## Limitaciones y advertencias

- Contenido NSFW explícito: el modelo está desbloqueado para material para adultos; su uso debe restringirse a jurisdicciones y contextos donde sea legal, y requiere verificación de edad en cualquier producto orientado a usuarios finales.
- Licencia ambigua: el repositorio upstream no declara licencia y este contenedor se etiqueta como `other`. Antes de cualquier uso comercial o redistribución es obligatorio verificar los términos con el autor original.
- Dependencia dura del motor: no funciona en ecosistemas estándar (transformers, vLLM, llama.cpp). El formato `.ninfer` ata el artefacto a builds concretos de NInfer v3, y la variante Q8 head exige una tabla de formas q8 que incluya `n248320_k4096`.
- Validación limitada: solo se ha probado en sm_86 (RTX 3090); no hay verificación en Ada ni Blackwell.
- Sin evaluación de alineación ni de tasa de rechazo: no se han medido comportamientos de seguridad, sesgos ni Robustez frente a prompts adversarios.
- Deriva de cuantización no cuantificada: el autor no ha medido la diferencia de distribución entre el BF16 original y el contenedor cuantizado; solo garantiza la recodificación de tensores según la precisión asignada.
- Idiomas: el soporte real se limita a chino e inglés; el rendimiento en castellano no está documentado y previsiblemente será deficiente.
- Riesgo de alucinación: inherente a los modelos de 9B sin alineación específica; en tareas factuales requiere verificación externa.
- Modo de pensamiento desactivado por defecto en la configuración de referencia (`--no-thinking`), lo que reduce el rendimiento en tareas de razonamiento complejo si no se reactiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tomas123123/nuofang-9B-ninfer-v3-q8head
- Variante Q6 head: https://huggingface.co/tomas123123/nuofang-9b-ninfer-v3-q6head
- Modelo base directo: https://huggingface.co/nuofang/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored
- Padre de fusión A: https://huggingface.co/petruhonk/Qwen3.8-9B-Distill-uncensored-heretic
- Padre de fusión B: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Bradbury-F451-Pro-Writer-Uncensored-Heretic
- Fuente de destilación: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Arquitectura base: https://huggingface.co/Qwen/Qwen3.5-9B
