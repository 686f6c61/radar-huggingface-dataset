# sfxnz/DeepSeek-V4.1-Flash-EXL3

## Resumen

DeepSeek-V4.1-Flash-EXL3 es un empaquetado cuantizado del modelo DeepSeek-V4.1-Flash, desarrollado originalmente por DeepSeek y cuantizado por el usuario sfxnz. Se trata de una versión EXL3 a 2,0 bits por peso (bpw) con codebook MCG, pensada para servir el modelo en configuraciones de hardware modestas. El problema que resuelve es concreto: los pesos nativos en MXFP4/MXFP8 ocupan unos 511 GB, lo que no cabe en la memoria unificada de dos NVIDIA DGX Spark (GB10) en paralelo de tensores 2. Esta cuantización reduce el tamaño en disco a unos 357 GB (333 GiB), haciendo viable el despliegue en ese hardware.

El pack mantiene la arquitectura del modelo base, un transformer con mezcla de expertos (MoE) según se deduce de la presencia de 46.080 tensores de expertos enrutados. La revisión principal, `2.0bpw-mcg-viterbi-lmhead-mxfp8`, re-codifica los expertos con Viterbi de cola mordida (tail-biting) y un reajuste de escalas, mientras que el `lm_head` se guarda en MXFP8. El resto de tensores conservan los tipos del modelo fuente.

La relevancia actual del pack radica en que demuestra que un modelo de gran tamaño puede servirse en dos nodos DGX Spark con una pérdida de calidad medida y acotada: el NLL con teacher forcing sobre 40 pasajes fijos baja de 0,243 a 0,139 nats/token respecto a la revisión anterior. Además, incluye un cookbook público de despliegue con vLLM y exllamav3 para esa configuración de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base DeepSeek-V4.1-Flash |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,0 bpw con codebook MCG; lm_head en MXFP8; expertos enrutados re-codificados con Viterbi tail-biting; resto de tensores en dtypes del origen |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del modelo); vllm-exl3 es AGPL-3.0 |
| Formato de pesos | safetensors (48 shards, `model-00001-of-00048.safetensors` a `model-00048-of-00048.safetensors`); librería exllamav3 |
| Tamano en disco | unos 357 GB (333 GiB) |
| Tamano del repo | 502,3 GB |
| Commit del modelo base | `dba1be0a40aa45a94ad051997016db3960a90277` |
| Tensores de expertos enrutados | 46.080 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo DeepSeek-V4.1-Flash, un transformer con mezcla de expertos. El pack no reentrena el modelo: parte del commit `dba1be0a40aa45a94ad051997016db3960a90277` del modelo base y aplica cuantización EXL3 a 2,0 bpw con codebook MCG. Los 46.080 tensores de expertos enrutados se re-codifican desde el origen MXFP4 mediante Viterbi de cola mordida de exllamav3 1.5.1 más un reajuste de escalas (`refit_scales`), manteniendo el formato MCG K=2 y el mismo número de bytes. El error relativo medio baja de 0,378 a 0,262 con esta re-codificación.

El `lm_head` se re-codifica en MXFP8 (archivo `model-00043`), lo que aportó una mejora del 5,9 % en la métrica L.A.I.L en la ronda 33 según la model card. Las tablas Engram permanecen en NVMe en tiempo de servicio, lo que implica que el despliegue necesita almacenamiento local rápido además de la memoria unificada. La model card documenta que el pack existe específicamente para servir el modelo en 2× NVIDIA DGX Spark (GB10) con tensor-parallel 2, ya que los pesos nativos MXFP4/MXFP8 (unos 511 GB) no caben en la UMA de dos Spark. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation` y el modelo base es de propósito general.
- Razonamiento y matemáticas: la model card reporta resultados en GSM8K-100 (97/97 en la revisión Viterbi), lo que indica capacidad de resolución de problemas aritméticos de varios pasos.
- Conocimiento general: se reportan resultados en MMLU (206/204 en la comparación 4×57), lo que sugiere cobertura amplia de conocimiento.
- Tool calling / function calling: la model card mide "tool-call exact args" con 88/88 aciertos en argumentos exactos, lo que confirma soporte de llamadas a funciones.
- Decodificación especulativa: el rendimiento de decodificación se ve afectado por la aceptación especulativa (prose_long +7,0 %, L.A.I.L prose −2,4 % en la comparación reportada).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en clústeres de dos DGX Spark: el caso de uso principal documentado. El pack permite servir DeepSeek-V4.1-Flash con tensor-parallel 2 en dos nodos GB10 usando el cookbook de vLLM y exllamav3, algo imposible con los pesos nativos de 511 GB.
- Asistentes de código en producción: el soporte de tool calling con 88/88 argumentos exactos permite integrar el modelo en pipelines de CI/CD para generación y revisión de parches, invocando herramientas externas de compilación y test.
- Automatización de atención al cliente: la capacidad de tool calling y el conocimiento general medido en MMLU lo hacen adecuado para agentes conversacionales que consultan APIs de pedidos o bases de conocimiento mediante funciones.
- Razonamiento matemático asistido: los resultados en GSM8K-100 (97/97) permiten usar el modelo en herramientas de resolución de problemas aritméticos paso a paso, por ejemplo en plataformas educativas.
- Evaluación de calidad de cuantizaciones: el pack incluye tres revisiones (`2.0bpw-mcg`, `2.0bpw-mcg-lmhead-mxfp8` y `2.0bpw-mcg-viterbi-lmhead-mxfp8`) con métricas NLL, GSM8K, MMLU y tool-call, lo que lo convierte en un banco de pruebas para estudiar el impacto de la re-codificación Viterbi en modelos MoE.
- Investigación sobre decodificación especulativa: la model card separa el coste por paso de decodificación del efecto de la aceptación especulativa, lo que permite usar el pack para medir el impacto de distintas estrategias de draft en un MoE cuantizado a 2,0 bpw.
- Prototipado con presupuesto de memoria ajustado: con 333 GiB en disco y 48 shards, el pack permite experimentar con un modelo grande en entornos con memoria unificada limitada, manteniendo el `lm_head` en MXFP8 para preservar calidad.

## Benchmarks y rendimiento

Los datos provienen de la comparación intercalada 2+2 documentada en la model card (ronda 35 P4), que enfrenta la revisión Viterbi contra `2.0bpw-mcg-lmhead-mxfp8`.

| Metrica | Viterbi (revision principal) | Revision anterior |
|---|---|---|
| NLL teacher-forced (40 pasajes fijos) | 0,139 nats/token | 0,243 nats/token |
| Pasajes con NLL menor | 39 de 40 | — |
| GSM8K-100 | 97/97 | 95/94 |
| MMLU 4×57 | 206/204 | 196/198 |
| Tool-call exact args | 88/88 | 84/88 |
| Error relativo medio de expertos | 0,262 | 0,378 |
| Decode (ms por paso) | sin cambios | sin cambios |
| Velocidad prose_long | +7,0 % | referencia |
| Velocidad L.A.I.L prose | −2,4 % | referencia |

No se han publicado resultados de benchmarks adicionales (MMLU completo, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/UMA estimada: el pack ocupa unos 357 GB (333 GiB) en disco; el despliegue objetivo es 2× NVIDIA DGX Spark (GB10) con memoria unificada, en tensor-parallel 2.
- GPU recomendadas: 2× DGX Spark GB10 es la configuración documentada y validada. No hay datos de despliegue en A100, H100 o RTX 4090.
- GPU de consumo: no cabe en una GPU de consumo individual; el tamaño de 333 GiB excede cualquier VRAM consumer actual.
- Almacenamiento: las tablas Engram permanecen en NVMe en tiempo de servicio; se necesitan dos shards Engram de unos 95 GiB cada uno y almacenamiento local rápido.
- Opciones de despliegue: vLLM con `vllm-exl3` (AGPL-3.0) y exllamav3; el cookbook `sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark` documenta el build de la imagen en ambos nodos y la ejecución con `./run.sh`.
- Descarga: `hf download sfxnz/DeepSeek-V4.1-Flash-EXL3 --revision 2.0bpw-mcg-viterbi-lmhead-mxfp8`, manteniendo Hugging Face xet habilitado (no definir `HF_HUB_DISABLE_XET`).
- Latencia y throughput: la model card solo indica que los milisegundos por paso de decodificación no cambian entre revisiones; no se publican cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-EXL3 (este pack) | no disponible | no disponible | EXL3 2,0 bpw MCG, 333 GiB | MIT (pesos); vllm-exl3 AGPL-3.0 | Hugging Face, 27 descargas |
| DeepSeek-V4.1-Flash (modelo base) | no disponible | no disponible | MXFP4/MXFP8 nativo, unos 511 GB | MIT | Hugging Face (DeepSeek) |
| Revision `2.0bpw-mcg` del mismo pack | no disponible | no disponible | EXL3 2,0 bpw MCG sin re-codificacion Viterbi | MIT | Hugging Face |
| Revision `2.0bpw-mcg-lmhead-mxfp8` | no disponible | no disponible | EXL3 2,0 bpw MCG con lm_head MXFP8 | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,0 bpw introduce pérdida de calidad medible: el NLL teacher-forced es de 0,139 nats/token frente al modelo sin cuantizar, y la model card advierte de que subir bits o cambiar el codebook (MUL1 + p2b `cb=2`) degrada la decodificación de prosa (23,52 frente a 27,98).
- El rendimiento depende de la aceptación especulativa: la velocidad de decodificación no mejora por paso, y el efecto neto varía según la carga (prose_long +7,0 %, L.A.I.L prose −2,4 %).
- El despliegue requiere hardware específico (2× DGX Spark GB10) y almacenamiento NVMe para las tablas Engram; no es un pack portable a configuraciones genéricas.
- La licencia de los pesos es MIT, pero `vllm-exl3` es AGPL-3.0, lo que puede condicionar el uso comercial del stack de servicio.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del pack; deben evaluarse sobre el modelo base.
- El repo tiene 27 descargas y 3 likes, lo que indica validación comunitaria limitada; conviene verificar la integridad de los 48 shards tras la descarga.
- Las revisiones del pack cambian el pin de servicio; usar una revisión distinta de `2.0bpw-mcg-viterbi-lmhead-mxfp8` puede desactivar la ruta MXFP8 del `lm_head` o el camino fusionado.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Cookbook de despliegue en 2× DGX Spark: https://github.com/sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark
- Librería exllamav3: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
