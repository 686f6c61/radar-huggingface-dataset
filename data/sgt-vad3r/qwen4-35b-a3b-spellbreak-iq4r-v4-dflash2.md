# sgt-vad3r/Qwen4-35B-A3B-Spellbreak-IQ4R-V4-DFlash2

## Resumen
Qwen4-35B-A3B-Spellbreak-IQ4R-V4-DFlash2 es un contenedor autocontenido en formato Radiance (`.rad`) que empaqueta un ajuste fino «uncensored» del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos, 256 expertos enrutados más uno compartido y una ventana de contexto nativa de 1M de tokens. Lo publica el usuario sgt-vad3r a partir de dos modelos base: `spellbreak/Qwen4-35B-A3B-uncensored` (v2) y el borrador especulativo `RadixArk/Qwen4-35B-A3B-Dflash2`. Incluye torre de visión completa en BF16 y una tabla de n-gramas PLE, todo cuantizado con el esquema IQR-V4 (rango IQ4R).

La relevancia principal es de despliegue: el contenedor está dimensionado para ejecutarse en una única GPU AMD Radeon AI PRO R9700 de 32 GB (`gfx1201`, RDNA4) con la librería Radiance 2.14.0 sobre ROCm, combinando cuantización de 4 bits con decodificación especulativa DFlash2 para mantener un rendimiento de unos 125 tokens por segundo por flujo con 8 peticiones concurrentes. El modelo resultante conserva las capacidades multimodales (image-text-to-text) y de razonamiento del Qwen4 original, con edición de atención en 100 de sus 1.466 tensores para eliminar los mecanismos de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp`), 40 capas (10 de atención y 30 con módulos SSM), 256 expertos enrutados + 1 compartido, cabezal MTP, torre de visión y tabla PLE de n-gramas |
| Parametros totales | ~35.000 millones (nombre del modelo); 21.685 pesos en el contenedor RAD2 |
| Parametros activos | ~3.000 millones (A3B) |
| Longitud de contexto | 1M tokens nativa; la configuración de servicio recomendada usa `max-model-len: 262144` para caber en 32 GB |
| Tipos de cuantizacion | IQR-V4 / IQ4R: códigos trellis GPTQ (u4 / i8) con rotación FWHT de 128, 32 expertos super-outlier en BF16, tabla PLE E4M3 exacta (19,07 GiB) y torre de visión completa en BF16; borrador DFlash2 en MXFP4 + cabezal draft de 2 bits (u2, grupo 128) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (formato RAD2), 40,52 GiB y 248.077 tokens de vocabulario |

## Arquitectura y entrenamiento
El modelo deriva de `Qwen/Qwen4-35B-A3B`, un transformer MoE con 40 capas: 10 de atención y 30 con módulos SSM (`ssm_inz` / `ssm_out`), además de «hyper-connections» y una tabla PLE de n-gramas para memorización. El ajuste uncensored de `spellbreak` v2 solo modificó 100 de los 1.466 tensores originales (las proyecciones lineales de atención); los otros 1.366 tensores (expertos enrutados, expertos compartidos, routers, hyper-connections, embeddings PLE, torre de visión y cabezal MTP) son idénticos byte a byte al modelo original. Sobre ese resultado se ha fusionado el borrador DFlash2 de 5 capas con tamaño de bloque 8, que habilita decodificación especulativa.

La cuantización se realizó con Radiance 2.14.0 (`rad-convert`) partiendo del checkpoint BF16 de Spellbreak. La calibración es parcial: se registraron 81 matrices de Hessian (proyecciones `attn_qkv` y `attn_output` de las 10 capas de atención y `ssm_inz`/`ssm_out` de las otras 30, más la cabeza de salida) sobre un corpus público de 596 documentos y 1.694.569 tokens. Las matrices de expertos enrutados y el borrador DFlash2 no tuvieron datos de calibración y usan el redondeo más próximo de la receta. Al comparar con los contenedores del autor StillDeadcode, que se calibraron con 12,32 millones de tokens BF16, cabe esperar una divergencia KL algo mayor.

## Capacidades
- Generación de texto y razonamiento multiturno, con niveles de esfuerzo de razonamiento configurables (`minimal`/`low`/`high`/`max`/`xhigh`).
- Razonamiento matemático y generación de código verificable, con respuestas finales en formatos como `\boxed{}` y ejecución de tests en HumanEval.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante una torre de visión completa en BF16 con hasta 16.384 parches.
- Decodificación especulativa integrada con DFlash2, con `num-speculative-tokens: 3`, ventana adaptativa y acoplamiento del borrador.
- Capacidades multimodales limitadas a imagen y texto; no se documenta audio.
- Modelo «uncensored»/«abliterated»: se eliminó parcialmente la respuesta de rechazo en proyecciones de atención.
- Contexto de 1M tokens nativo, registrado como 262.144 en la configuración de despliegue.
- Soporte multilingüe no disponible: solo se declara inglés.
- No se documenta en la información disponible soporte explícito de tool calling ni de function calling.

## Casos de uso
- Atención al cliente automatizada: conversaciones de varios turnos con documentos extensos, con una ventana nativa de 1M tokens y 262.144 tokens configurados, manteniendo servicios concurrentes a unos 125 tokens/s por flujo.
- Generación de código en producción: banco de pruebas de HumanEval con ejecución de tests y 92,7-93,3% de acierto (152-153 de 164 tareas), útil para asistencia de programación con verificación automática.
- Resolución de problemas matemáticos: 98% en GSM8K y 87% en MATH-500 con esfuerzo de razonamiento alto y temperatura 0; adecuado para tutoría o verificación automática de ejercicios.
- Procesamiento de documentos con imágenes: entrada multimodales image-text-to-text, con la torre de visión en BF16 y hasta 16.384 parches por imagen.
- Despliegue local en estación de trabajo: ejecución en una única GPU AMD Radeon AI PRO R9700 de 32 GB con ROCm, alternativa para entornos sin GPU NVIDIA o con presupuesto de 32 GB.
- Evaluación de modelos «uncensored»: banco de pruebas para comparar el efecto de la edición de atención en benchmarks estándar; el propio autor reporta que no hay efecto medible en GSM8K, MATH-500 y HumanEval.
- Investigación en decodificación especulativa: el contenedor integra el borrador DFlash2 y permite medir el impacto de `num-speculative-tokens` y ventana adaptativa en latencia y throughput.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B base (IQ4R-V4) | Este contenedor (Spellbreak) |
|---|---:|---:|
| GSM8K (200) | 194/200 = 97,0% | 196/200 = 98,0% |
| MATH-500 (100) | 87/100 = 87,0% | 87/100 = 87,0% |
| HumanEval (164) | 153/164 = 93,3% | 152/164 = 92,7% |

Evaluación con `reasoning_effort=high`, temperatura 0 y 8 peticiones concurrentes. Los tamaños de muestra son pequeños (n=100/164), por lo que una diferencia de pocos puntos equivale aproximadamente a una sigma.

| Métrica de rendimiento | Base Qwen4-35B-A3B | Este contenedor |
|---|---:|---:|
| Decode t/s por flujo (media) | 127,0 | 125,3 |
| Mediana / p10 / p90 | 126,7 / 111,1 / 142,6 | 124,8 / 110,2 / 141,1 |
| TTFT ms (media / mediana) | 79 / 73 | 78 / 72 |
| Tokens generados (464 peticiones) | 290.459 | 289.953 |
| Tiempo total de decoder | 2.431 s | 2.442 s |

Datos medidos en una Radeon AI PRO R9700 con límite de potencia de 250 W. También se probó el cálculo `17 * 23` con respuesta 391.

## Requisitos de hardware
- VRAM: contenedor `.rad` de 40,52 GiB; la tabla PLE de 19,07 GiB se sirve desde disco con `ngram-placement: disk` y la torre de visión se coloca en RAM con `vision-tower-placement: ram`, lo que permite ajustar todo a 32 GB.
- GPU recomendada: AMD Radeon AI PRO R9700 de 32 GB (`gfx1201`, RDNA4) con ROCm. No hay datos de precio ni de rendimiento en otras GPU.
- GPU de consumo: las tarjetas de 24 GB (RTX 4090, RTX 3090) no podrían alojar el contenedor en su configuración actual; no se documenta una configuración viable en ese tamaño.
- Opciones de despliegue: Radiance 2.14.0 o superior, con `rad-convert` y servidor propio; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 125,3 tokens/s de media por flujo con 8 peticiones concurrentes; TTFT medio de 78 ms; con `num-speculative-tokens: 3`, `max-num-seqs: 8`, `max-num-batched-tokens: 4096` y caché KV `i8`.
- Requisito adicional: `ngram-placement: disk` obligatorio; la tabla PLE se transmite desde el archivo en disco, por lo que se necesita almacenamiento de lectura rápida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K / MATH-500 / HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este contenedor (Spellbreak IQ4R-V4) | 35B total, 3B activos, MoE | 1M nativo, 262.144 configurado | 98,0% / 87,0% / 92,7% | Apache 2.0 | Contenedor `.rad` en HF |
| Qwen4-35B-A3B base (`StillDeadcode` iq4r-v4) | 35B total, 3B activos, MoE | 1M | 97,0% / 87,0% / 93,3% | no disponible en la ficha | HF |
| `spellbreak/Qwen4-35B-A3B-uncensored` (v2) | 35B total, 3B activos | no disponible | no disponible | no disponible en la ficha | HF |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Borrador DFlash2, 5 capas | no disponible | no disponible (es borrador especulativo) | no disponible en la ficha | HF |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Modelo «uncensored»/«abliterated»: se eliminaron parcialmente los mecanismos de rechazo mediante edición de atención, lo que puede aumentar el riesgo de respuestas inadecuadas o alucinadas en contextos sensibles. El autor no reporta un impacto medible en los tres benchmarks evaluados.
- Calibración incompleta: solo 81 matrices de Hessian frente a los 12,32 millones de tokens de la calibración de StillDeadcode; los expertos enrutados y el borrador no se calibraron, por lo que la divergencia KL puede ser mayor.
- Solo inglés declarado (`en`); el rendimiento en castellano no está documentado.
- Los resultados de benchmark usan muestras pequeñas (200, 100 y 164 casos) y no permiten afirmar mejoras de calidad fiables.
- Licencia Apache 2.0 del contenedor, pero las licencias de los modelos base (`spellbreak/Qwen4-35B-A3B-uncensored` y `RadixArk/Qwen4-35B-A3B-Dflash2`) no están documentadas en la ficha; conviene verificarlas antes de uso comercial.
- El modelo base declara 1M de contexto, pero la configuración recomendada limita a 262.144 tokens por el presupuesto de VRAM; contextos mayores no están verificados.
- Requiere hardware AMD con ROCm y la librería Radiance 2.14.0; no hay soporte documentado para NVIDIA ni para otros tiempos de ejecución.
- La tabla PLE de 19,07 GiB debe servirse desde disco, lo que introduce dependencia de almacenamiento local y de IO.
- Creado el 2027-01-01, con 0 descargas y 0 «likes» en el momento de redactar la ficha: no hay validación comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/sgt-vad3r/Qwen4-35B-A3B-Spellbreak-IQ4R-V4-DFlash2
- Modelo base (fix uncensored): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo base (drafter): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta y layout del contenedor: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
