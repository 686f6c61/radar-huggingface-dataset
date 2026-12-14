# Trecto/Qwen4-35B-A3B-BCQ

## Resumen

Qwen4-35B-A3B-BCQ es una cuantización del modelo base Qwen4-35B-A3B (desarrollado por Alibaba Qwen) publicada por el usuario Trecto. No se trata de un modelo nuevo, sino de un empaquetado de pesos en el formato propietario BCQ (BC-250-native Quantization), diseñado específicamente para ejecutarse en la GPU integrada AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada) mediante el runtime PreonStar (p36). El objetivo es hacer viable un modelo MoE de gran tamaño en hardware de gama baja con memoria unificada.

El modelo base Qwen4-35B-A3B es un transformer híbrido con 40 capas que combinan GatedDeltaNet y Qwen Sparse Attention, 256 expertos enrutados y hyper-connections de 4 flujos. La versión BCQ comprime el modelo completo a 11,81 GiB de pesos residentes en GPU más 10,13 GiB de tabla PLE n-gram mapeada en host, lo que permite su ejecución íntegra en la BC-250.

La relevancia de esta ficha radica en que documenta un caso poco habitual: una cuantización agresiva (2,670 bpw en expertos) con evaluación rigurosa de calidad (KL, top-1, top-5) frente al profesor BF16, y con requisitos de runtime muy específicos. Es útil para quienes evalúan despliegues en hardware AMD con memoria unificada y para entender los compromisos de calidad de formatos de cuantización no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas GatedDeltaNet + Qwen Sparse Attention, 256 expertos enrutados, hyper-connections de 4 flujos, tabla PLE n-gram de 160M filas |
| Parametros totales | 20.480.458.752 (según metadatos del Hub) |
| Parametros activos | 35B-A3B (3B activos según denominación del modelo base) |
| Longitud de contexto | no disponible (los benchmarks usan 2K) |
| Tipos de cuantizacion | BCQ: expertos a 2,670 bpw con mezcla de tiers pv2/pv25/pv3/nf4b; escalas de grupo u8 + super-escala f16; lm_head con filas calientes q8r y frías nf4b |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ (formato propietario para PreonStar/p36); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas GatedDeltaNet (atención lineal con estado recurrente) y capas de Qwen Sparse Attention, con 256 expertos enrutados en un esquema MoE y hyper-connections de 4 flujos. Incluye además una tabla PLE n-gram de 160 millones de filas que en esta cuantización reside en host (10,13 GiB) y se mapea en memoria.

La cuantización BCQ no reentrena el modelo: parte de los pesos del modelo base y los comprime con un esquema de tiers por grupos de 128 pesos (pv2, pv25, pv3, nf4b), escalas de grupo en u8 con super-escala f16 por fila, y un lm_head con bucketing por frecuencia (filas calientes en q8r, frías en nf4b, con permutación U32 para reconstruir el orden del vocabulario). La versión v3.0 mantiene expertos, tronco, cabeza MTP y tabla PLE idénticos a v2.0; solo cambia la cabeza de salida. No se documentan datos de entrenamiento ni procesos de RLHF/DPO en la información disponible, ya que se trata de una cuantización, no de un entrenamiento.

## Capacidades

- Generación de texto y razonamiento en dominios evaluados: herramientas (tools), código agéntico (agentic_code), matemáticas y chat.
- Soporte de tool calling: el dominio "tools" se evalúa explícitamente con KL de 0,0306 y top-1 de 96,85 %, lo que indica preservación de la capacidad de invocar funciones.
- Razonamiento agéntico multi-paso: el dominio "agentic_code" muestra KL de 0,0587 y top-1 de 92,41 %.
- Capacidades matemáticas: dominio "math" con KL de 0,0665 y top-1 de 94,75 %.
- Multilingüismo: calibración y evaluación en pt, es, zh, ja, ru, ar, ko además de en; KL multilingüe de 0,0021 frente a v2.0.
- Cabeza MTP (multi-token prediction) para decodificación especulativa, con ganancia de velocidad al activarla (143,6 t/s frente a 94,2 t/s a 2K).
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Despliegue en hardware AMD BC-250: el formato BCQ está diseñado nativamente para la GPU BC-250 con 15,34 GiB de memoria unificada, permitiendo ejecutar un MoE de 35B en un único dispositivo de gama baja sin GPU dedicada.
- Inferencia de código agéntico en local: con KL de 0,0587 y top-1 de 92,41 % en agentic_code, es adecuado para pipelines de generación y edición de código con llamadas a herramientas en entornos con recursos limitados.
- Asistente conversacional multilingüe: la calibración multilingüe (KL 0,0021 en 7 idiomas) y el soporte de 8 idiomas lo hacen viable para chat en producción en castellano, portugués, chino, japonés, ruso, árabe y coreano.
- Automatización de tareas con tool calling: el bajo KL en el dominio tools (0,0306) y el top-1 de 96,85 % permiten integrarlo en flujos de function calling donde la fidelidad de la salida estructurada es crítica.
- Razonamiento matemático asistido: con top-1 de 94,75 % en math, sirve para resolución de problemas y verificación en entornos educativos o de análisis con hardware modesto.
- Prototipado e investigación en cuantización: el repositorio incluye scripts de evaluación (bcq_eval6.py, tests/eval6/ml/) y herramientas de empaquetado (bcq_pack_head_bucket.py), útiles para estudiar compromisos de calidad en formatos no estándar.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP permite alcanzar 143,6 t/s a 2K en la BC-250, adecuado para aplicaciones interactivas de baja latencia en ese hardware.

## Benchmarks y rendimiento

Calidad eval6 (tokens de turno asistente, profesor BF16, top-4096, runtime p36 v3.0):

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,444 | 0,0306 | 96,85 % | 99,96 % |
| agentic_code | 10.013 | 2,382 | 2,427 | 0,0587 | 92,41 % | 99,60 % |
| math | 14.916 | 1,846 | 1,840 | 0,0665 | 94,75 % | 99,83 % |
| chat | 17.080 | 3,048 | 3,082 | 0,0797 | 90,06 % | 99,71 % |
| Todos los tokens asistente | 47.398 | 2,268 | 2,285 | 0,0655 | 92,81 % | 99,75 % |

KL multilingüe frente a v2.0 (artículos de Wikipedia no usados en calibración):

| | pt | es | zh | ja | ru | ar | ko | all |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Solo conjunto caliente inglés | 0,0061 | 0,0063 | 0,0096 | 0,0105 | 0,0066 | 0,0148 | 0,0115 | 0,0093 |
| v3.0 | 0,0014 | 0,0010 | 0,0035 | 0,0017 | 0,0015 | 0,0018 | 0,0038 | 0,0021 |

Velocidad en AMD BC-250 (15,34 GiB UMA, p36-bench, 2026-12-10, PreonStar dc0b08f):

| Configuración | 2K ctx |
|---|---:|
| decode, MTP off | 94,2 t/s |
| decode, MTP on | 143,6 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,81 GiB de pesos residentes en GPU (11,80 GiB cargados) más 10,13 GiB de tabla PLE n-gram mapeada en host; total aproximado de 22 GiB entre GPU y host.
- GPU recomendada: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada), único hardware para el que está diseñado el formato BCQ.
- No cabe en GPUs consumer convencionales (RTX 4090, etc.) porque el formato BCQ requiere el runtime PreonStar y el hardware AMD RDNA2/Vulkan UMA; no es compatible con CUDA.
- Opciones de despliegue: exclusivamente PreonStar (p36) commit 4882b3d o superior (tag bcq-v3.0); versiones anteriores rechazan el modelo al cargar. Para runtimes antiguos existen las revisiones v2.0 (requiere 68b1aca+) y v1.0 (carga en cualquier versión).
- Latencia y throughput: 94,2 t/s (MTP off) y 143,6 t/s (MTP on) a contexto 2K en la BC-250; medido con 3 repeticiones intercaladas en el mismo binario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BCQ (esta ficha) | 20,48B totales (3B activos) | no disponible (benchmarks a 2K) | BCQ (PreonStar) | apache-2.0 | AMD BC-250, 15,34 GiB UMA |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | safetensors | apache-2.0 | GPU convencionales |
| Versión v2.0 del mismo pack | 20,48B totales | no disponible | BCQ | apache-2.0 | AMD BC-250 |
| Versión v1.0 del mismo pack | 20,48B totales | no disponible | BCQ | apache-2.0 | AMD BC-250 |

No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del runtime: requiere PreonStar commit 4882b3d o superior; binarios anteriores fallan al cargar con error de forma en lm_head.weight. No es portable a llama.cpp, vLLM, Ollama ni TGI.
- Exclusivo de hardware AMD RDNA2/Vulkan UMA (BC-250); no funciona en GPUs NVIDIA ni en la mayoría de GPUs consumer.
- La cuantización a 2,670 bpw introduce degradación medible: KL de 0,0655 en tokens asistente y top-1 de 92,81 %, con peor comportamiento en chat (KL 0,0797, top-1 90,06 %).
- Las filas frías del lm_head usan nf4b, lo que puede afectar a tokens poco frecuentes; el autor documenta que el conjunto caliente solo en inglés dejaba 63 % de la masa de probabilidad en el bucket frío para texto no inglés.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de factualidad en la información disponible.
- La tabla PLE n-gram reside en host y requiere mmap de 10,13 GiB, lo que condiciona la RAM del sistema anfitrión.
- Licencia apache-2.0 permite uso comercial, pero el formato BCQ y el runtime PreonStar pueden tener sus propias condiciones no detalladas en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- Scripts de evaluación y empaquetado citados: tests/eval6/ml/, bcq_eval6.py, gguf-tools/bcq_pack_head_bucket.py (dentro del repositorio PreonStar)
