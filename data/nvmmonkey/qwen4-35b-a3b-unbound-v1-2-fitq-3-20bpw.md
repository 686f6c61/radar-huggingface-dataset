# nvmmonkey/Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.20bpw

## Resumen

Qwen4-35B-A3B-Unbound v1.2 FITQ 3.20 bpw es una cuantización de tercera generación del modelo Qwen4-35B-A3B-Unbound, publicado por el usuario nvmmonkey. El modelo base es obra de nokeepai, a su vez derivado del Qwen4-35B-A3B oficial de Alibaba. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.000 millones de parámetros totales y 3.000 millones activos por token, cuantizado a 3,20 bits por peso mediante la herramienta FITQ (Morrowmake) y el motor de inferencia TensorFold.

El objetivo declarado del autor es hacer viable un modelo de 35B en una única GPU de 24 GB (clase RTX 3090), manteniendo una calidad cercana al BF16 original. La cuantización emplea mapas de asignación de bits publicados por Morrowmake, Hessianos de dos caras y una tabla de n-gramas PLE re-cuantizada a IQ4_NL con rotación de Hadamard, lo que reduce el tamaño del repositorio de 36,2 GB a 26,9 GB en la variante `iq4nlc/`.

La relevancia actual radica en que demuestra que es posible servir un MoE de 35B con contexto de hasta 655.360 tokens en hardware de consumo, con velocidades de 258-624 tok/s según escenario, superando en varios casos a llama.cpp con el mismo modelo base. No obstante, requiere parches específicos del fork de TensorFold y una configuración de memoria host cuidadosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 655.360 tokens (1 usuario) o 2 × 327.680 (con KV int8 y parche de anillo de claves del indexador); receta estándar: 524.288 / 2 × 262.144 |
| Tipos de cuantizacion | FITQ 3,20 bpw (mapa de bits de Morrowmake); tabla PLE en int8row o IQ4_NL-C |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario de TensorFold), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: 35B parámetros totales con 3B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B. Incluye una cabeza MTP (multi-token prediction) que el cuantizador ha omitido deliberadamente en esta versión. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo RLHF/DPO; esa información correspondería a la documentación de Qwen/Qwen4-35B-A3B, no incluida aquí.

La innovación técnica de esta ficha es el proceso de cuantización: FITQ con Hessianos H_out de dos caras y esfuerzo de búsqueda duplicado, usando el texto de calibración incluido en la herramienta. La variante `iq4nlc/` aplica además un volteo de signo aleatorio por fila y una rotación de Hadamard de 128 puntos sobre la tabla PLE de n-gramas antes de cuantizarla a IQ4_NL (bloque 32, codebook de llama.cpp), con la rotación inversa aplicada por fila consultada. El autor reporta que esta rotación reduce la degradación de perplejidad de +0,50 % a +0,08 % frente a la tabla int8row.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think) activable.
- Generación de código, incluyendo edición de código de hasta 200 líneas con salida exacta.
- Razonamiento matemático y multistep (heredado del modelo base, no verificado en esta cuantización).
- Capacidades multilingües: la model card incluye pruebas en chino con 338 tok/s, lo que confirma soporte al menos de chino e inglés.
- Contexto largo: needle-in-a-haystack superado 5/5 a 131.500 tokens.
- Procesamiento paralelo: 2 peticiones concurrentes con 327.680 tokens de contexto cada una.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente: no confirmadas explícitamente; el modo thinking y el contexto largo son compatibles con flujos agénticos.
- Visión y audio: no disponibles en esta variante (modelo de texto).

## Casos de uso

- Asistente de código en local para una sola GPU: con 369 tok/s en código y 624 tok/s en edición de 200 líneas, es adecuado para autocompletado y refactorización en un puesto de trabajo con RTX 3090, sin depender de la nube.
- Análisis de repositorios completos: el contexto de 655.360 tokens permite cargar bases de código medianas y responder preguntas sobre ellas; el needle-in-a-haystack a 131.500 tokens valida la recuperación en pasajes largos.
- Razonamiento con modo thinking para tareas de planificación: 258 tok/s en modo razonamiento lo hacen viable para generar cadenas de pensamiento largas en tiempo interactivo.
- Atención al cliente multilingüe: el soporte de chino a 338 tok/s y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso e historial de producto.
- Servicio de inferencia para dos usuarios concurrentes: la configuración 2 × 327.680 tokens con 494 tok/s agregados en código permite desplegar un endpoint pequeño en una sola máquina.
- Procesamiento de documentos largos (contratos, informes): el prefill de 6.005 tok/s a 140K tokens permite ingerir documentos extensos en segundos y hacer preguntas sobre ellos.
- Edición precisa de código en pipelines: la métrica de "200-line code edit (output exact)" a 624 tok/s sugiere uso en herramientas de parcheo automático o CI/CD, aunque requeriría validación adicional.

## Benchmarks y rendimiento

| Medición | Resultado |
|---|---|
| KL media / p99 KL (`model.fitq` vs BF16 v1.2, conjunto held-out) | 0,075 / 0,87 |
| Tabla IQ4_NL-C vs int8row (PPL) | +0,08 % |
| Tabla IQ4_NL-C vs int8row (KL) | 0,035 |
| Tabla IQ4_NL-C vs int8row (top-1) | 94,4 % |
| IQ4_NL sin rotación (referencia) | PPL +0,50 %, KL 0,041 |
| Velocidad razonamiento (think) | 258 tok/s |
| Velocidad chino | 338 tok/s |
| Velocidad código | 369 tok/s |
| Edición de 200 líneas (salida exacta) | 624 tok/s |
| 2 peticiones paralelas (total) | 494 tok/s (código) / 297 tok/s (prosa) |
| Prefill 140K tokens | 6.005 tok/s |
| Decode 140K tokens | 167 tok/s |
| Needle-in-a-haystack 131,5K | 5/5 (22 s) |

Referencia comparativa del mismo equipo con llama.cpp (Qwen4-35B-A3B UD-IQ4_XS + MTP/n-gram, 294.912 contexto): razonamiento ~195 tok/s, chino ~191 tok/s, código ~241 tok/s, edición ~645 tok/s, prefill 140K ~2.625 tok/s, decode ~147 tok/s. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 24,1 GB en pico con 2 × 327.680 tokens de contexto (sin espacio para otros procesos en la GPU); una sola RTX 3090 de 24 GB es el objetivo declarado.
- RAM host: 30 GB recomendados; el RSS del host es de 0,5 GB tras la carga y ~12,5 GB tras prompts de 140K. Con la tabla int8row (19,4 GiB) se necesitan ~32 GB o más de RAM libre para velocidad completa; con 30 GB se opera al 60-85 % de velocidad.
- GPU recomendadas: RTX 3090 (24 GB) como mínimo validado; A100/H100 no probados en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 3090; no se confirma en GPUs de 16 GB o menos.
- Despliegue: exclusivamente TensorFold con los parches de Morrowmake para Qwen4 FITQ; la variante `iq4nlc/` requiere además un parche local de tabla descrito en el issue del repositorio. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: ver tabla de benchmarks; ruido entre ejecuciones del ±10-20 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FITQ 3.20 bpw) | 35B totales / 3B activos | 655.360 (1 usuario) | Apache-2.0 | `model.fitq` (TensorFold) | Hugging Face, requiere parches |
| Qwen4-35B-A3B (BF16, base) | 35B / 3B activos | no disponible | Apache-2.0 | safetensors | Hugging Face oficial |
| Qwen4-35B-A3B UD-IQ4_XS (llama.cpp) | 35B / 3B activos | 294.912 | Apache-2.0 | GGUF | llama.cpp |
| Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw (drafter) | no disponible | no disponible | Apache-2.0 | FITQ | Hugging Face (Morrowmake) |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye alternativas de otros fabricantes con parámetros y contexto verificables. El modelo cuantizado sacrifica compatibilidad de ecosistema (solo TensorFold) a cambio de velocidad y contexto superiores frente a llama.cpp en la mayoría de escenarios, con la excepción de la edición de código (624 vs ~645 tok/s).

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo carga con TensorFold y los parches de Morrowmake; la variante `iq4nlc/` exige un parche adicional no incluido en la receta estándar.
- La cabeza MTP fue omitida en la cuantización, lo que puede afectar a la decodificación especulativa nativa del modelo base.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en esta variante.
- Sesgos: no documentados en la información disponible; heredados del modelo base Qwen4.
- Idiomas: solo se confirman inglés y chino por las pruebas de velocidad; el resto no está verificado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no es el titular original y no ofrece garantías; se incluyen LICENSE y NOTICE del modelo base.
- VRAM al límite: 24,1 GB en pico no deja margen para otros procesos en la GPU; en producción habría que reservar la GPU en exclusiva.
- Dependencia de RAM host: con menos de 32 GB libres, el rendimiento cae al 60-85 % por desalojo de la tabla PLE.
- Ruido de medición del ±10-20 % entre ejecuciones; las cifras de velocidad son de una sola ejecución por escenario.
- Repositorio de 63,2 GB con dos variantes; la descarga y el almacenamiento requieren planificación.
- Fecha de creación futura (2026-12-10) en los metadatos, lo que puede indicar un artefacto de publicación o un modelo especulativo; conviene verificar la integridad con `model.fitq.sha256`.

## Enlaces

- Hugging Face: https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.2-FITQ-3.20bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversor FITQ: https://github.com/Morrowmake/fitq
- Receta TensorFold para RTX 3090: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold
- Issue del parche de tabla: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold/issues/2
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
