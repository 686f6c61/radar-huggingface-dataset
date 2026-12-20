# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8` es una cuantización de `ibm-granite/granite-4.2-8b` realizada por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix (familia Blackhole y Wormhole). El modelo base es un transformer de 8.000 millones de parámetros de IBM, y esta variante redistribuye sus pesos en formatos de coma flotante por bloques (block floating point) propios del hardware Tensix: `bfloat8_b` y `bfloat4_b`.

El objetivo es doble: reducir el peso en disco (de unos 16 GB en BF16 a 10,1 GB en `bfp8-packed` y 6,1 GB en `bfp4-packed`) y aprovechar los formatos nativos de la matriz Tensix, donde las operaciones en bloque son más eficientes que en FP16/BF16 convencional. La cuantización se aplica solo a las capas de atención y MLP; el resto de pesos permanece en BF16.

Es relevante porque demuestra la viabilidad de ejecutar modelos de 8B en aceleradores no-GPU con un coste energético muy contenido (67 W en una sola chip Blackhole para `bfp4-packed`, 30 tok/s sostenidos) y con una degradación de calidad medible (KL media de 0,00487 para BFP8 y 0,13995 para BFP4 sobre 16.216 posiciones de texto en inglés y coreano). El modelo conserva la licencia Apache 2.0 del original y soporta los 12 idiomas de la familia Granite 4.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Granite 4.2 8B) |
| Parámetros totales | 8.000 millones (según el nombre del modelo base; no verificado en esta ficha) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | BFP8 (`bfloat8_b` en atención y MLP, resto BF16) y BFP4 (`bfloat4_b` en atención y MLP, resto BF16) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetado en carpetas `bfp8-packed/` y `bfp4-packed/` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del modelo base `ibm-granite/granite-4.2-8b`. La arquitectura subyacente es la del Granite 4.2 8B original (transformer decoder-only con atención estándar), pero los detalles concretos de capas, número de cabezas, dimensión de embedding y datos de entrenamiento no se documentan en la model card de esta variante.

La innovación técnica de esta ficha es el formato de cuantización: en lugar de cuantizar a enteros de 8 o 4 bits (INT8/INT4), se utilizan bloques en coma flotante (`bfloat8_b` y `bfloat4_b`) que comparten exponente dentro de cada bloque de valores. Este formato es el que consumen de forma nativa los núcleos Tensix de Tenstorrent, lo que evita conversiones en tiempo de ejecución y permite mantener rangos dinámicos mayores que en cuantización entera. La cuantización se limita a las capas de atención y MLP; el resto del modelo (embeddings, normalizaciones, cabezas) permanece en BF16. La calidad de la cuantización se mide con la divergencia KL frente al modelo en BF16 sobre 16.216 posiciones de WikiText-2 y Wikipedia en coreano, obteniendo 0,00487 para BFP8 y 0,13995 para BFP4. No se documenta si hubo calibración con datos adicionales, ni qué algoritmo exacto (GPTQ, AWQ u otro) se empleó; el repositorio asociado se llama `tensix-bfp-gptq`, lo que sugiere GPTQ, pero no se confirma en la model card.

## Capacidades

- Generación de texto en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Razonamiento y respuesta a instrucciones conversacionales, con plantilla de chat (la model card menciona "chat template").
- Decodificación autoregresiva estándar; no se documenta modo thinking, tool calling ni function calling en esta variante.
- Ejecución en NPUs Tenstorrent Tensix mediante `tensix-runner`, con soporte de tensor parallelism (TP4 mediante `FABRIC_1D_RING`).
- Compatibilidad con el pipeline `text-generation` de Hugging Face y la librería `transformers` (aunque la ejecución práctica recomendada es con `tensix-runner`).
- Desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack` para inspección o conversión.
- No se documentan capacidades de visión, audio ni agentes multi-paso.

## Casos de uso

- Inferencia de bajo consumo en edge o servidores con NPUs Tenstorrent: el modelo `bfp4-packed` corre en una sola chip Blackhole p300c a 67 W y 30 tok/s sostenidos, lo que lo hace adecuado para despliegues donde la eficiencia energética (2,22 J/tok) es más crítica que el pico de rendimiento.
- Servicio de chat multilingüe en entornos con aceleradores Tenstorrent: los 12 idiomas soportados y la plantilla de chat permiten atender consultas en español, alemán, francés, japonés, coreano, árabe, checo, neerlandés, italiano, portugués, chino e inglés desde un único modelo.
- Prototipado y validación de pipelines de cuantización BFP: el par de carpetas `bfp8-packed` y `bfp4-packed` con métricas KL publicadas sirve como referencia para evaluar el compromiso calidad/tamaño en formatos de coma flotante por bloques.
- Evaluación de tensor parallelism en NPUs: la configuración TP4 con `FABRIC_1D_RING` sobre 4 chips Blackhole (5.357 tok/s en pp512, 34,09 tok/s sostenidos) permite estudiar escalado de throughput y latencia en clústeres Tensix.
- Generación de texto por lotes en entornos de investigación con acceso a TT-QuietBox 2: el throughput de prefill (4.176-5.411 tok/s en pp512) es adecuado para procesar documentos largos antes de generar respuestas cortas.
- Integración en pipelines de CI/CD para verificación de modelos cuantizados: el script de desmpaquetado a BF16 y las métricas de paridad (min layer PCC 0,999865, 30+2/32 greedy parity) permiten comprobar regresiones numéricas tras cambios en el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de rendimiento de inferencia en hardware Tenstorrent Blackhole p300c (batch 1, decodificación trazada sin MTP, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.176,00 | 31,80 | 29,20 | 30,27 | 67,1 | 2,220 |
| `bfp8-packed/` | 1 | 4.348,24 | 28,00 | 26,38 | 27,92 | 69,7 | 2,497 |
| `bfp8-packed/` | 2 | 5.411,88 | 30,92 | 28,82 | 30,63 | 101,4 | 3,309 |
| `bfp8-packed/` | 4 | 5.357,07 | 34,31 | 31,75 | 34,09 | 180,9 | 5,307 |

Métricas de calidad de la cuantización (KL media frente a BF16 sobre 16.216 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto BF16 | 6,135 | 0,13995 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 10,119 | 0,00487 |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual, ya que el modelo está diseñado para NPUs Tenstorrent, no para GPU. El tamaño empaquetado es de 6,135 GB (`bfp4-packed`) y 10,119 GB (`bfp8-packed`); el repositorio completo ocupa 14,6 GB.
- Hardware objetivo: chips Tenstorrent Blackhole p300c (TT-QuietBox 2). Se mencionan también Wormhole y Tensix como familia de destino, aunque las mediciones publicadas son solo sobre Blackhole.
- Configuraciones validadas: 1 chip (`bfp4-packed` y `bfp8-packed`), 2 chips y 4 chips con TP4 y `FABRIC_1D_RING` (solo `bfp8-packed`).
- GPU consumer: no se documenta soporte para GPU NVIDIA/AMD en esta variante; el formato BFP es específico de Tensix. Para GPU habría que usar el modelo base `ibm-granite/granite-4.2-8b` en BF16 o una cuantización GGUF/AWQ/GPTQ estándar.
- Opciones de despliegue: `tensix-runner` (versión `2b70968` o posterior) es la vía recomendada. El modelo también está etiquetado con `transformers`, pero la ejecución práctica en Tensix requiere el runtime específico. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. En una sola chip Blackhole, `bfp4-packed` alcanza 30,27 tok/s sostenidos a 67,1 W; `bfp8-packed` en 4 chips llega a 34,09 tok/s sostenidos a 180,9 W.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otras cuantizaciones del mismo modelo base (por ejemplo, variantes GGUF, AWQ o GPTQ de `granite-4.2-8b`) en la información proporcionada. La comparativa interna entre las dos carpetas de esta ficha es la siguiente:

| Variante | Tamaño (GB) | KL media | Throughput sostenido 1 chip (tok/s) | Potencia 1 chip (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed` | 6,135 | 0,13995 | 30,27 | 67,1 | 2,220 |
| `bfp8-packed` | 10,119 | 0,00487 | 27,92 | 69,7 | 2,497 |

`bfp4-packed` ocupa un 39 % menos de espacio y consume un 11 % menos de energía por token, a costa de una KL media 28 veces mayor. `bfp8-packed` es la opción conservadora en calidad y escala mejor con tensor parallelism (hasta 4 chips).

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible (KL media 0,13995 frente a 0,00487 en BFP8); para tareas sensibles a la fidelidad numérica conviene usar `bfp8-packed` o el modelo base en BF16.
- El modelo está optimizado exclusivamente para NPUs Tenstorrent Tensix; no es ejecutable directamente en GPU sin desmpaquetar a BF16 y recurrir a un runtime estándar.
- No se documentan datos de entrenamiento, contexto máximo, ni evaluación en benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que el rendimiento en razonamiento, código o matemáticas no está verificado en esta ficha.
- El modelo base Granite 4.2 8B puede presentar sesgos y alucinaciones propios de los modelos de lenguaje de su tamaño; la cuantización puede amplificarlos ligeramente.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Las métricas de rendimiento publicadas son sobre Blackhole p300c con `ttnn 0.83.0` y `tensix-runner 2b70968`; versiones distintas del runtime o de `ttnn` pueden alterar los resultados.
- El repositorio tiene muy poca tracción (63 descargas, 0 likes en el momento de la consulta), lo que limita la validación comunitaria.
- El aviso de la model card indica que el recuento de parámetros no está verificado y que no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado (referenciado en la model card): `BENCHMARKS.md` dentro del repositorio del modelo.
