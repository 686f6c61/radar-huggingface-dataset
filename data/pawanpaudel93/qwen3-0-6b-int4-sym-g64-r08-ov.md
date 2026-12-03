# pawanpaudel93/Qwen3-0.6B-int4-sym-g64-r08-ov

## Resumen

Qwen3-0.6B-int4-sym-g64-r08-ov es una exportación a formato OpenVINO IR del modelo Qwen3-0.6B de Alibaba Qwen, cuantizada a int4 simétrico (grupo 64) para el 80% de los pesos y a int8 simétrico por canal para el resto. La publica el usuario pawanpaudel93 con licencia Apache-2.0, y su propósito es resolver un problema concreto de despliegue en CPU Arm: la cuantización asimétrica que usa el export oficial de OpenVINO obliga al plugin de CPU a expandir a f32 parte de los pesos en tiempo de carga, mientras que esta versión mantiene todos los pesos MatMul en i4 o i8 para que las kernels KleidiAI los consuman comprimidos.

El modelo base Qwen3-0.6B es un transformer denso de 0,6 mil millones de parámetros con ventana de contexto de 32.768 tokens y modo de razonamiento (etiquetas think). Esta exportación conserva la plantilla de chat original y el tokenizador, y está pensada para inferencia en dispositivos Arm de recursos limitados, donde el ahorro de memoria al cargar es determinante: según las mediciones del autor, el pico de memoria en carga baja de 3523 MiB a 1176 MiB frente al export int4 oficial, y el throughput en un invitado Armv8 emulado sube de 1,09 a 1,48 tokens por segundo.

Es relevante ahora porque OpenVINO 2026.4 introdujo soporte de pesos comprimidos vía KleidiAI en CPU Arm, y esta ficha documenta el primer patrón de export reproducible (hash determinista) que aprovecha esa ruta sin expansión de pesos. El repo ocupa 0,5 GB y no requiere GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | int4 simetrico grupo 64 (59% de pesos MatMul) + int8 simetrico por canal (41%) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.bin`, `openvino_model.xml`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer decoder-only denso con atención de causalidad estándar, entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento a gran escala y posteriores fases de alineación (SFT y preferencias). La model card de esta exportación no detalla el número de tokens de entrenamiento ni la composición del dataset; esa información corresponde a la model card del modelo base, no reproducida aquí.

La innovación de esta ficha no está en el entrenamiento sino en la cuantización: se comprimen el 59% de los pesos MatMul (351,3 millones de valores en 139 capas) a int4 simétrico con grupo de tamaño 64, y el 41% restante (244,7 millones en 58 capas) a int8 simétrico por canal. La receta usa `optimum-cli export openvino` con `--weight-format int4 --sym --group-size 64 --ratio 0.8 --backup-precision int8_sym`, sobre openvino 2026.4.1, nncf 3.3.0, optimum-intel 2.3.0, transformers 5.15.1 y torch 2.15.0. El resultado es determinista: dos máquinas distintas generaron el mismo `openvino_model.bin` con sha256 `b350c8f392b71c3258114d3894338753e94ec4098125d9abc2c33912fd5992ca`. Las kernels KleidiAI requieren la extensión `asimddp` (dot-product) de la CPU y la propiedad `DYNAMIC_QUANTIZATION_GROUP_SIZE=18446744073709551615`.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat compatible con el modelo base.
- Razonamiento en modo thinking mediante etiquetas think, heredado de Qwen3.
- Generación de código y resolución de problemas matemáticos básicos, acorde al tamaño de 0,6B.
- Soporte multilingüe: no confirmado en esta exportación (los idiomas figuran como no disponibles); el modelo base Qwen3 es multilingüe.
- Inferencia en CPU Arm con pesos comprimidos vía KleidiAI, sin expansión a f32.
- Compatible con el runtime de OpenVINO y con `optimum-intel` para carga y generación.

## Casos de uso

- Despliegue en dispositivos Arm de borde (Raspberry Pi, placas con CPU Armv8 y dot-product): el modelo cabe en menos de 1,2 GB de pico de memoria al cargar, lo que permite ejecutarlo en equipos con 2-4 GB de RAM.
- Asistentes conversacionales locales sin conexión: la ventana de 32.768 tokens del modelo base permite mantener contextos largos en aplicaciones de chat embebidas.
- Prototipado de pipelines de razonamiento en CPU: el modo thinking permite probar cadenas de razonamiento en hardware sin GPU antes de escalar a modelos mayores.
- Generación de texto en herramientas de línea de comandos y scripts: la integración con OpenVINO y `optimum-intel` facilita invocarlo desde Python en entornos sin acelerador.
- Evaluación de cuantización: sirve como referencia reproducible para comparar perplejidad y throughput entre exportaciones int4 simétricas y asimétricas.
- Servicio de bajo throughput en entornos con restricciones de memoria: con 1,48 tok/s en un Armv8 emulado de 4 CPUs, es adecuado para tareas por lotes o interactivas de baja frecuencia.

## Benchmarks y rendimiento

Perplejidad en wikitext-2-raw-v1 (primeros 64 fragmentos de 512 tokens, últimos 255 tokens de cada fragmento, OpenVINO 2026.4.1 en x86 con inferencia f32):

| Modelo | Perplejidad |
|---|---|
| Qwen3-0.6B sin cuantizar (fp32) | 22,04 |
| Esta exportación | 25,33 |
| OpenVINO/Qwen3-0.6B-int4-ov | 25,07 |
| llama.cpp Q4_0 (llama-perplexity, b12843) | 25,39 |

Generación en invitado Linux Armv8 emulado (unkernel, 4 CPUs, 4096 MiB), greedy, respuesta de 128 tokens:

| Modelo | Pico de memoria en carga | Respuesta larga |
|---|---|---|
| OpenVINO/Qwen3-0.6B-int4-ov | 3523 MiB (matado a 3072 MiB) | 1,09 tok/s |
| Esta exportación | 1176 MiB (1118 MiB a 3072 MiB) | 1,48 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 0,5 GB; el pico de memoria en carga medido es de 1176 MiB en Armv8.
- GPU: no requiere GPU; está diseñado para CPU Arm con extensión dot-product (`asimddp`).
- CPU x86: puede ejecutarse con OpenVINO, aunque la ventaja de KleidiAI aplica a Arm.
- Cabe en placas consumer con 2 GB o más de RAM; no cabe en dispositivos con menos de 1,2 GB libres.
- Despliegue: OpenVINO Runtime 2026.4.1 o superior, `optimum-intel` 2.3.0, `openvino-tokenizers` 2026.4.1.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,48 tok/s en Armv8 emulado de 4 CPUs (greedy, 128 tokens); en hardware Arm real se espera un rendimiento superior, no cuantificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Memoria en carga |
|---|---|---|---|---|---|
| Esta exportación (Qwen3-0.6B int4 sim) | 0,6B | 32.768 | OpenVINO IR | Apache-2.0 | 1176 MiB |
| OpenVINO/Qwen3-0.6B-int4-ov | 0,6B | 32.768 | OpenVINO IR | Apache-2.0 | 3523 MiB |
| Qwen3-0.6B sin cuantizar | 0,6B | 32.768 | safetensors | Apache-2.0 | no disponible |
| llama.cpp Q4_0 de Qwen3-0.6B | 0,6B | 32.768 | GGUF | Apache-2.0 | no disponible |

La diferencia clave frente al export oficial es la memoria en carga (3,0x menor) y el throughput (36% superior en el entorno emulado), a costa de una perplejidad ligeramente mayor (25,33 frente a 25,07). Frente a llama.cpp Q4_0, la perplejidad es prácticamente idéntica (25,33 frente a 25,39), pero el formato y el runtime son distintos.

## Limitaciones y advertencias

- Solo funciona en CPU Arm con extensión dot-product (`asimddp`); sin ella las kernels KleidiAI no se activan y el rendimiento cae.
- Requiere OpenVINO 2026.4.1 o superior y la propiedad `DYNAMIC_QUANTIZATION_GROUP_SIZE=18446744073709551615`; versiones anteriores no soportan esta ruta.
- La perplejidad es un 15% superior a la del modelo fp32 (25,33 frente a 22,04), lo que implica cierta pérdida de calidad.
- Modelo de 0,6B: capacidad limitada para razonamiento complejo, matemáticas avanzadas y código de producción; riesgo de alucinación elevado en tareas abiertas.
- Idiomas soportados no documentados en esta exportación; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y debe revisarse el `LICENSE` incluido.
- El autor no publica resultados de benchmarks estándar ni evaluación de sesgos; no hay garantías de calidad más allá de la perplejidad medida.
- El modelo se publicó el 30 de noviembre de 2026 con 40 descargas y 0 likes: ecosistema y validación comunitaria mínimos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pawanpaudel93/Qwen3-0.6B-int4-sym-g64-r08-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Export oficial de referencia: https://huggingface.co/OpenVINO/Qwen3-0.6B-int4-ov
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/wikitext
- OpenVINO: https://github.com/openvinotoolkit/openvino
- NNCF: https://github.com/openvinotoolkit/nncf
- Optimum Intel: https://github.com/huggingface/optimum-intel
