# WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer.all

## Resumen

Looped-Qwen4-35B-A3B-Adapter-NInfer.all es un adaptador de bucle recurrente (recurrent-depth) para el modelo Qwen4-35B-A3B, publicado por el usuario WaveCut en Hugging Face. No se trata de un modelo completo, sino de un overlay de 51.261.440 bytes (aproximadamente 0,05 GiB) que se acopla en tiempo de arranque a un artefacto base Qwen4-35B-A3B cuantizado en formato GGUF y hace que las capas centrales 12-27 se ejecuten tres veces por token.

El adaptador proviene del trabajo de Jason Titus (sliderforthewin/Looped-Qwen4-35B-A3B) y se distribuye aquí en el formato propietario `.ninfer` para NInfer-all, el fork de NInfer mantenido por iamwavecut. Su función es introducir profundidad recurrente sin modificar los pesos de ninguna capa: cada pasada adicional reentra en el núcleo desde el estado que dejó la pasada anterior, mediante una entrada y un mezclador antes de cada una de las cuatro capas de atención dispersa del núcleo, sobre la pila de hiperconexiones de cuatro flujos.

Es relevante porque demuestra una vía de escalado en profundidad de inferencia (más pasadas por token) sobre un modelo MoE ya entrenado, con un coste de parámetros adicionales mínimo (12,8M en el checkpoint original, 46 tensores FP32 en el adaptador convertido) y sin reentrenar los pesos base. El repositorio registra 608 descargas y 2 likes, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de transformer con profundidad recurrente (looped transformer) sobre Qwen4-35B-A3B (MoE) |
| Parametros totales | Adaptador: 12,8M FP32 en el checkpoint original; 46 tensores FP32 en el `.ninfer` convertido (0,05 GiB). Modelo base: no disponible en la informacion proporcionada |
| Parametros activos | No disponible (el modelo base es MoE segun los tags, pero no se detalla el numero de activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador es FP32; los artefactos base compatibles son UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M (bloques GGUF dinamicos de Unsloth) y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario de NInfer); bases en GGUF (Unsloth Dynamic GGUF blocks y Q8_0) |

## Arquitectura y entrenamiento

El adaptador implementa un mecanismo de profundidad recurrente sobre las capas 12-27 del modelo base Qwen4-35B-A3B. En concreto, el núcleo (capas 12-27) se ejecuta tres veces por token; cada pasada posterior reentra en el núcleo desde el estado residual de la pasada anterior a través de una entrada de rango 128 sobre la pila de 8.192 valores y un mezclador entre pasadas de rango 128 antes de cada una de las capas 15, 19, 23 y 27, con sus normas y puertas condicionadas por la pasada. Todo ello opera sobre la pila de hiperconexiones de cuatro flujos del modelo base. Cada delta que añade el adaptador se escala al flujo que actualiza y ningún peso de capa cambia, de modo que cada pasada usa los propios kernels del artefacto base.

El adaptador contiene 46 tensores FP32 (la entrada, los cuatro mezcladores entre pasadas y sus normas y puertas). El checkpoint original de Titus tenía 684 tensores de actualización de bajo rango (13,3M parámetros), pero se omiten en la conversión porque la matriz B de cada actualización es cero en `ckpt_best`, por lo que añadiría ceros exactos. Por defecto se usan tres pasadas y no se aplica LoopCD. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se empleó RLHF o DPO para el adaptador ni para el modelo base.

## Capacidades

- Generación de texto y razonamiento: el adaptador está etiquetado con el tag `reasoning` y está pensado para aumentar la profundidad de cómputo por token mediante pasadas recurrentes.
- Profundidad recurrente configurable: el núcleo se ejecuta tres veces por token por defecto, con la opción de LoopCD desactivada por defecto.
- Compatibilidad con las capacidades del modelo base: los artefactos base compatibles conservan MTP (multi-token prediction) y visión.
- Atención dispersa: el núcleo del modelo base emplea cuatro capas de atención dispersa sobre las que actúan los mezcladores del adaptador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el tag `reasoning` sugiere orientación a tareas de razonamiento, pero no se detalla.
- Capacidades multilingües: no disponible.
- Capacidades especiales: el adaptador no añade visión ni audio por sí mismo; hereda lo que ofrezca el artefacto base (MTP y visión según la tabla de bases).

## Casos de uso

- Investigación en profundidad recurrente: el adaptador permite experimentar con ejecución de tres pasadas por token sobre un MoE de 35B sin reentrenar pesos, útil para estudiar el compromiso entre coste de inferencia y calidad en tareas de razonamiento.
- Evaluación comparativa de looped transformers: al poder activarse o desactivarse con `--loop-adapter` (sin la opción, la base se comporta como el modelo base), sirve para medir el efecto aislado de la profundidad recurrente en benchmarks propios.
- Despliegue en entornos con VRAM limitada: al combinarse con bases cuantizadas UD-IQ1_S o UD-IQ4_XS, permite probar un modelo de 35B en GPUs de consumo o de gama media, aunque el requisito de la tabla n-gram de 38,15 GiB en BF16 condiciona el almacenamiento.
- Razonamiento con mayor presupuesto de cómputo por token: para tareas donde interesa gastar más cómputo en cada token (matemáticas, análisis de código, planificación) sin cambiar de modelo, las tres pasadas del núcleo ofrecen una vía de escalado en profundidad.
- Integración en pipelines de NInfer-all: equipos que ya usan el fork de iamwavecut pueden añadir el adaptador a un artefacto Qwen4-35B-A3B existente mediante `--loop-adapter` y el build con el pull request #634, sin modificar el resto del stack.
- Prototipado de técnicas de hiperconexión: el adaptador opera sobre la pila de cuatro flujos de hiperconexiones del modelo base, por lo que es un caso de estudio para quienes investigan arquitecturas con múltiples flujos residuales.
- Reproducción de resultados de Titus: el repositorio incluye el comando de conversión y los hashes, lo que facilita reproducir el adaptador a partir de `ckpt_best.safetensors` y verificar su integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: despreciable por sí mismo (0,05 GiB en FP32); el consumo real lo determina el artefacto base Qwen4-35B-A3B elegido.
- VRAM del modelo base: no disponible en la información proporcionada; depende de la cuantización (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M o Q8_0).
- Almacenamiento adicional obligatorio: tabla n-gram en BF16 de 38,15 GiB por artefacto base; las tablas Q8_0 e IQ4_NL del mismo repositorio no se recomiendan salvo falta de disco.
- GPU recomendadas: no disponible. El tamaño de 35B en MoE sugiere GPUs de datacenter (A100, H100) para las cuantizaciones altas, pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo?: no disponible; las cuantizaciones UD-IQ1_S e IQ4_XS podrían reducir la huella, pero no se especifica.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), build con el pull request #634 o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream y releases antiguas no leen el adaptador.
- Latencia y throughput: no disponibles. El diseño ejecuta el núcleo tres veces por token, lo que implica un coste de cómputo mayor que el modelo base sin adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-Adapter-NInfer.all (este) | Adaptador de bucle recurrente sobre Qwen4-35B-A3B | 12,8M en el adaptador; base 35B MoE (activos no disponibles) | No disponible | MIT | Hugging Face, solo NInfer-all |
| sliderforthewin/Looped-Qwen4-35B-A3B | Checkpoint original del adaptador (safetensors) | 13,3M en tensores de actualización (según la card) | No disponible | No disponible en la información | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base MoE sin bucle | 35B (activos no disponibles) | No disponible | No disponible en la información | Hugging Face |
| Qwen3.8-Flash-Next | Modelo base alternativo mencionado | No disponible | No disponible | No disponible | No compatible con el adaptador (pila de 4 × 2560 frente a 4 × 2048) |

## Limitaciones y advertencias

- Dependencia fuerte del runtime: el adaptador solo funciona en NInfer-all, el fork de iamwavecut; NInfer upstream y las releases anteriores no lo leen. Requiere un build con el pull request #634 o la imagen Docker indicada.
- Incompatibilidad con otros modelos: un artefacto Qwen3.8-Flash-Next rechaza el overlay porque su pila tiene 4 × 2560 valores frente a los 4 × 2048 del adaptador.
- Requisito de almacenamiento elevado: cada artefacto base necesita una tabla n-gram de 38,15 GiB en BF16; las tablas Q8_0 e IQ4_NL no se recomiendan.
- Coste de inferencia: el núcleo se ejecuta tres veces por token, lo que incrementa el cómputo frente al modelo base sin adaptador; no hay mediciones publicadas de latencia o throughput.
- No es un modelo autónomo: no contiene pesos base ni tokenizador; sin un artefacto Qwen4-35B-A3B compatible no es utilizable.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos, tasas de alucinación ni evaluación de seguridad del adaptador ni del modelo base.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingüe ni ventanas largas sin verificación.
- Licencia: el adaptador es MIT, pero el uso comercial del modelo base Qwen4-35B-A3B depende de la licencia de Qwen, que no se detalla en la información proporcionada.
- Madurez del proyecto: el repositorio tiene 608 descargas y 2 likes, y el autor solicita patrocinio para costear las GPU de NInfer-all; conviene evaluar el soporte a largo plazo antes de usarlo en producción.
- Verificación de integridad: el archivo `.ninfer` tiene SHA-256 `74b678ac7b68370579e732f41f7239de60ed56d6ec780ad671b10ef4198e3807`; conviene comprobarlo tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer.all
- Modelo base del adaptador (checkpoint original): https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Pull request #634: https://github.com/iamwavecut/ninfer-all/pull/634
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen4-35b-a3b
- Artefacto base UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all
- Artefacto base UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all
- Artefacto base UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all
- Artefacto base Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all
- Tabla n-gram BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all
- Contacto del autor para patrocinio: https://selit.ski/#contact
