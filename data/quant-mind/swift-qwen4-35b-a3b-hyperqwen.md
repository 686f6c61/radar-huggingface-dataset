# quant-mind/Swift-Qwen4-35B-A3B-HyperQwen

## Resumen

Swift-Qwen4-35B-A3B-HyperQwen es una cuantización del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por quant-mind. El modelo base emplea la arquitectura Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 56.376.690.595 parámetros totales almacenados en safetensors y 35B de parámetros nominales en la nomenclatura del modelo. Esta versión cuantizada reproduce exactamente el layout de syvai/Qwen4-35B-A3B-HyperQwen (127.279 tensores con nombres, formas y dtypes idénticos), de modo que funciona como reemplazo directo en el stack vLLM `qwen4/` de HyperQwen sobre GPUs Ampere, en particular la RTX 3090.

La diferencia principal respecto a la versión de syvai es el método de cuantización de los expertos enrutados: mientras syvai usa un paso NVFP4 round-to-nearest de RadixArk, esta versión aplica GPTQ calibrado sobre datos. El resultado es una reducción del error de reconstrucción por capa de 1,5 a 3,4 veces frente a round-to-nearest en la salida de los expertos, y de 2 a 10 veces en las proyecciones GDN, con una KL de 0,1946 frente a 0,2149 del receta round-to-nearest.

El interés actual del modelo reside en que permite servir un MoE de gran tamaño con decodificación especulativa a velocidades de 409-439 tok/s en decodificación sobre dos RTX 3090 con conexión PCIe (sin NVLink), con un pico de VRAM de 16,7 GiB por tarjeta, y con ventana de contexto de 256k tokens. Está pensado para desarrolladores que quieran ejecutar cargas de agentes y código en hardware de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Qwen4-35B-A3B), con capas densas y proyecciones GDN |
| Parametros totales | 56.376.690.595 |
| Parametros activos | 35B (nomenclatura A3B del modelo base; no se detalla el reparto exacto por token) |
| Longitud de contexto | 262.144 tokens (256k, configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | NVFP4 (grupo 16, escalas de bloque FP8 E4M3, escala global FP32) con GPTQ en expertos enrutados; int4 grupo 32 con GPTQ y act-order en proyecciones GDN; int8 grupo 128 en capas densas; NVFP4 en embedding; int8 en `lm_head`; FP8 en tabla n-gram PLE |
| Idiomas soportados | No disponible en la información proporcionada (la calibración incluye Wikipedia en 8 idiomas, con portugués ponderado al alza) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con sidecar `w4_gptq.safetensors` para GDN y `ple-ngram.safetensors`); servido con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4-35B-A3B, con capas densas, expertos enrutados y proyecciones GDN (atención lineal de tipo Gated Delta Net, según la nomenclatura de las capas `linear_attn`). La cuantización se realizó capa por capa sobre el checkpoint BF16 con transformers 5.25.1, en una sola A100 de 40 GB durante unos 55 minutos. Los expertos enrutados se cuantizaron con GPTQ hacia la rejilla NVFP4: cada grupo de 16 elige su escala de bloque entre max->6 y max->4 según el error de reconstrucción, las matrices Hessianas se ponderan por el cuadrado del peso de enrutamiento y los expertos poco enrutados reciben un prior (la Hessiana media de la capa con un peso de 512 tokens) para que ninguna columna quede sin calibrar. Las Hessianas de `down_proj` se recogen a través de `gate_up_proj` ya cuantizado, y los estados ocultos se propagan por cada capa cuantizada.

La calibración usó 512 filas de 2.048 tokens renderizadas con la plantilla de chat del propio modelo base y con esfuerzos de razonamiento aleatorios: trayectorias de agente OpenHands de SWE-rebench, uso de herramientas de post-entrenamiento Nemotron, código, matemáticas, STEM, chat y Wikipedia en 8 idiomas. Cada decimosexto lote se reservó fuera de las Hessianas para reportar errores honestos. La conversión final se hizo con `convert_q4.py SRC OUT --mtp quant --lm-head int8 --embed nvfp4 --dense int8` del stack HyperQwen.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (`reasoning_effort` con valores como `low`, `xhigh` y `off`).
- Generación de código y tareas de agente de programación (se mencionan tareas del agente de código pi con 378-414 tok/s).
- Uso de herramientas y function calling: el ejemplo de servicio activa `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y trayectorias de agente (calibrado con trayectorias OpenHands de SWE-rebench y datos de uso de herramientas de Nemotron).
- Capacidades matemáticas y STEM (evaluado en GSM8K con 194/200 en modo `low`).
- Capacidades multilingües: la calibración incluye Wikipedia en 8 idiomas, aunque no se detalla la lista de idiomas soportados.
- Copia literal verificada (verbatim copy 3/3).
- Decodificación especulativa compatible con el drafter DFlash2 (24 tokens especulativos).

## Casos de uso

- Agentes de programación autónomos: con el drafter DFlash2 y el stack HyperQwen, las tareas del agente pi se ejecutan a 378-414 tok/s de extremo a extremo, lo que permite ciclos de edición-compilación-prueba con latencia interactiva en dos RTX 3090.
- Servicio de chat multi-turno con contexto largo: la ventana de 262.144 tokens permite mantener conversaciones o documentos extensos en memoria, con decodificación sostenida de 409-439 tok/s según el contexto.
- Generación de código en producción: el soporte de tool calling y el parser `qwen4` permiten integrar el modelo en pipelines que invocan funciones externas, con cuantización int8 en capas densas para reducir el coste de memoria.
- Razonamiento matemático y STEM: el modo `reasoning_effort=xhigh` con temperatura 1,0, top-p 0,95 y top-k 20 está recomendado por el autor del modelo base para tareas de razonamiento profundo.
- Asistencia en investigación con recuperación de contexto: la ventana de 256k y la tabla n-gram PLE en FP8 permiten procesar documentación técnica extensa y responder con citas literales (verbatim copy verificado).
- Despliegue en hardware de consumo profesional: con un pico de 16,7 GiB por tarjeta en TP2 sobre RTX 3090, es viable montar un servicio de inferencia en estaciones de trabajo con dos GPUs Ampere sin NVLink.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye scripts de reproducción (`build_calib.py`, `calib_gptq.py`, `ref_eval.py`, `ref_final.py`) para comparar la calidad de la cuantización GPTQ frente a round-to-nearest.

## Benchmarks y rendimiento

Calidad frente al modelo base en BF16, sobre 64 filas reservadas de 2.048 tokens (KL de vocabulario completo, acuerdo top-1 y perplejidad; PPL del BF16: 8,815):

| Expertos enrutados | KL | Acuerdo top-1 | PPL |
|---|---|---|---|
| Round-to-nearest, max->6 (receta RadixArk / syvai) | 0,2149 | 86,47% | 8,712 |
| Four-over-Six | 0,2084 | 86,68% | 8,763 |
| GPTQ (este checkpoint) | 0,1946 | 87,41% | 8,815 |

Reducción de KL frente a round-to-nearest por fuente: código -27%, matemáticas -26%, portugués -20%, STEM -17%, chat -11%, trayectorias de agente SWE -8%.

Rendimiento servido (HyperQwen, TP2 sobre dos RTX 3090, contexto 256k, decodificación especulativa DFlash2 con 24 tokens, un solo flujo):

| Contexto | Decodificación (tok/s) | Prefill en frío (tok/s) |
|---|---|---|
| 0 | 439 | - |
| 8k | 432 | 8.911 |
| 32k | 413 | - |
| 96k | 409 | - |

GSM8K con `reasoning_effort=low` y decodificación greedy: 194/200 (el modelo base Qwen4 de syvai en el mismo runtime obtiene 197; prueba exacta de McNemar p = 0,375; 3 de los 4 fallos exclusivos de Swift se resuelven en `xhigh`). Copia literal: 3/3.

## Requisitos de hardware

- VRAM estimada: pico de 16,7 GiB por tarjeta en configuración TP2 sobre dos RTX 3090 con contexto de 256k y caché KV en FP8.
- GPU recomendadas: dos RTX 3090 (Ampere, PCIe sin NVLink) para el despliegue de referencia; una A100 de 40 GB se usó para la calibración capa por capa.
- Cabe en GPU de consumo: sí, en dos RTX 3090; no se documenta un despliegue en una sola GPU de consumo.
- Opciones de despliegue: vLLM con el stack `qwen4/` de HyperQwen, backend MoE Marlin, tensor-parallel 2, `--kv-cache-dtype fp8`, `--language-model-only`, `--trust-remote-code`, parser de razonamiento y de tool calling `qwen4`.
- Decodificación especulativa: drafter `quant-mind/Swift-Qwen4-35B-A3B-Dflash2-Agent` con 24 tokens especulativos y `draft_sample_method: probabilistic`.
- Latencia y throughput: 439 tok/s de decodificación a contexto 0, 409 tok/s a 96k, y 8.911 tok/s de prefill en frío a 8k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización de expertos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-HyperQwen (este) | 56,38B totales | 262.144 | NVFP4 con GPTQ | Apache-2.0 | Hugging Face, vLLM |
| syvai/Qwen4-35B-A3B-HyperQwen | No disponible | No disponible | NVFP4 round-to-nearest (RadixArk) | No disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (base) | No disponible | No disponible | BF16 (sin cuantizar) | Apache-2.0 (según el modelo derivado) | Hugging Face |

La comparación de rendimiento entre este checkpoint y la receta round-to-nearest de syvai está en la tabla de benchmarks (KL 0,1946 frente a 0,2149; acuerdo top-1 87,41% frente a 86,47%). No se dispone de datos de benchmarks del modelo base en BF16 más allá de la PPL de referencia (8,815).

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: la KL frente al BF16 es de 0,1946 y el acuerdo top-1 es del 87,41%, por lo que no es equivalente al modelo sin cuantizar.
- El rendimiento en GSM8K es ligeramente inferior al del modelo base de syvai en el mismo runtime (194 frente a 197 sobre 200), aunque la diferencia no es estadísticamente significativa (p = 0,375).
- El modelo está calibrado y pensado para el stack `qwen4/` de HyperQwen sobre GPUs Ampere; no se documenta compatibilidad con otras plataformas o backends.
- El uso de `enable_thinking=false` entra en conflicto con el esfuerzo de razonamiento por defecto y el encoder lo rechaza; para desactivar el razonamiento debe usarse `reasoning_effort: "off"`.
- No se detalla la lista de idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- La licencia Apache-2.0 se hereda del modelo base; deben revisarse las condiciones del modelo base y del tokenizador, plantilla de chat y ficheros de configuración, que son de Swift.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Swift-Qwen4-35B-A3B-HyperQwen
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Checkpoint de referencia de layout: https://huggingface.co/syvai/Qwen4-35B-A3B-HyperQwen
- Stack HyperQwen: https://github.com/syv-ai/HyperQwen
- Drafter DFlash2: https://huggingface.co/quant-mind/Swift-Qwen4-35B-A3B-Dflash2-Agent
