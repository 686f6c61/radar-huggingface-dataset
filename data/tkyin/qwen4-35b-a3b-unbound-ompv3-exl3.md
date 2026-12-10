# tkyin/Qwen4-35B-A3B-Unbound-ompv3-exl3

## Resumen

Qwen4-35B-A3B-Unbound-ompv3-exl3 es una cuantizacion EXL3 del modelo Qwen4-35B-A3B-Unbound, publicado por el usuario tkyin. Se trata de un modelo MoE (mixture of experts) de 35.000 millones de parametros totales y 3.000 millones activos, basado en Qwen4-35B-A3B de Alibaba Cloud, al que se le ha aplicado un proceso de "desbloqueo" (eliminacion de la capa de seguridad) por parte de nokeep y sobre el que se ha fusionado un LoRA de codificacion agentica desarrollado por wolfiesch (omp-v3).

La relevancia de esta publicacion es doble: por un lado, ofrece una version cuantizada en EXL3 (5,13 y 6,08 bits por peso) del modelo fusionado, lista para su uso con ExLlamaV3 v1.7.1 o superior; por otro, documenta con detalle el proceso de fusion del LoRA y la eleccion de la cabeza MTP (multi-token prediction) para decodificacion especulativa. El modelo conserva la torre de vision del original (pipeline image-text-to-text) y esta pensado para tareas de codificacion agentica sin restricciones de seguridad.

El autor advierte explicitamente de que la combinacion LoRA + Unbound no ha sido validada: el LoRA se entreno sobre el modelo base original, no sobre la version Unbound, y los resultados de ambos (SWE-bench Verified del LoRA, y las metricas de rechazo y calidad de escritura de Unbound) no se han vuelto a medir sobre esta fusion. Es, por tanto, un modelo experimental orientado a entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (atencion completa + atencion lineal) y cabeza MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B-A3B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 5,13 bpw (H6, NG8) y 6,08 bpw (H6, NG8) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (requiere ExLlamaV3 v1.7.1 o superior) |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B emplea una arquitectura MoE con capas de atencion completa combinadas con capas de atencion lineal, ademas de una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. Sobre el modelo base, nokeep aplico modificaciones orientadas a eliminar la capa de rechazo (modelo "Unbound"), y posteriormente wolfiesch entreno un LoRA de rango 16 con alpha 32 (escala 2,0) sobre 250 modulos: atencion q/k/v/o, proyecciones de la atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y las compuertas y proyecciones del experto compartido (gate/up/down).

La fusion se realizo en BF16 mediante la formula `W + 2,0 · (B @ A)` para cada uno de los 250 modulos, calculada en FP32 y almacenada en BF16, verificandose que los 250 modulos coincidian bit a bit y que ningun otro tensor no-MTP se modificaba. La cabeza MTP utilizada es la propia de Unbound (la cabeza "1207" de Qwen tal como se distribuye en el BF16 de Unbound), que segun el autor genero borradores mas rapidos que la cabeza ajustada de omp-v3; esta ultima fue evaluada pero no se incluye. La cuantizacion se realizo con ExLlamaV3 v1.7.1 siguiendo la receta de turboderp, con calibracion autogenerada y la tabla de embeddings de n-gramas (NG8) copiada byte a byte del quant de turboderp.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo Qwen4-35B-A3B.
- Codificacion agentica: el LoRA omp-v3 esta especificamente entrenado para tareas de agente de codigo (agentic coding).
- Procesamiento de imagen y texto (pipeline image-text-to-text): conserva la torre de vision del modelo original.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion.
- Soporte multilingue: ingles, chino y otros idiomas (etiqueta "multilingual").
- Capacidad de seguir instrucciones daninas que el modelo original rechaza (modelo "uncensored").
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Codificacion agentica en pipelines de CI/CD: el LoRA omp-v3 esta entrenado para tareas de agente de codigo, por lo que el modelo puede integrarse en flujos de generacion y revision de parches, ejecucion de herramientas y correccion iterativa de errores.
- Investigacion sobre alineacion y seguridad: al ser un modelo "desbloqueado", sirve para estudiar el comportamiento de modelos sin capa de rechazo y para evaluar tecnicas de moderacion externas.
- Generacion de codigo en produccion controlada: con cuantizacion EXL3 de 5,13 bpw (43 GB) o 6,08 bpw (47 GB), puede desplegarse en GPUs de gama alta para asistencia de programacion con contexto de repositorio.
- Procesamiento de documentos con imagenes: la capacidad image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o documentacion escaneada.
- Desarrollo de agentes multi-paso: la cabeza MTP y la arquitectura MoE permiten iteraciones rapidas en bucles de razonamiento y uso de herramientas.
- Traduccion y generacion multilingue: el soporte de ingles, chino y otros idiomas lo hace util para contenidos bilingues o localizacion.
- Experimentacion con decodificacion especulativa: el modelo documenta el uso de cabezas MTP, sirviendo como banco de pruebas para tecnicas de aceleracion de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que ni los resultados de SWE-bench Verified de wolfiesch ni las metricas de rechazo, filtraciones CJK, calidad de escritura y supresion de bucles de nokeep se han vuelto a medir sobre esta fusion, por lo que deben considerarse no verificados para este modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 43 GB para el quant de 5,13 bpw y 47 GB para el de 6,08 bpw, mas el overhead de contexto y de la cache KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. El quant de 5,13 bpw puede caber en una RTX 4090 de 24 GB solo con offloading parcial a RAM, lo que degrada el rendimiento.
- No cabe en GPUs de consumo de 24 GB o menos sin offloading.
- Opciones de despliegue: ExLlamaV3 v1.7.1 o superior es obligatorio (formato EXL3). No es compatible con llama.cpp, Ollama ni vLLM en formato nativo.
- Latencia y throughput: no disponibles. La cabeza MTP habilita decodificacion especulativa, que segun el autor genero borradores mas rapidos que la alternativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tkyin/Qwen4-35B-A3B-Unbound-ompv3-exl3 | 35B totales / 3B activos (aprox.) | no disponible | Apache-2.0 | EXL3 | Fusion LoRA omp-v3 sobre Unbound, cuantizado |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos (aprox.) | no disponible | Apache-2.0 | BF16 | Modelo base sin capa de seguridad, sin LoRA de codigo |
| tkyin/Qwen4-35B-A3B-Unbound-exl3 | 35B totales / 3B activos (aprox.) | no disponible | Apache-2.0 | EXL3 | Cuantizacion EXL3 de Unbound sin el LoRA omp-v3 |
| turboderp/Qwen4-35B-A3B-exl3 | 35B totales / 3B activos (aprox.) | no disponible | Apache-2.0 | EXL3 | Cuantizacion EXL3 del Qwen4-35B-A3B original (con capa de seguridad) |

## Limitaciones y advertencias

- Modelo sin capa de seguridad: sigue instrucciones daninas que el Qwen4-35B-A3B original rechaza. No debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- Combinacion no validada: el LoRA omp-v3 se entreno sobre el modelo base original, no sobre Unbound, y modifica los mismos pesos de atencion y experto compartido que las ediciones de Unbound. Los resultados de ambos no se han re-medido sobre esta fusion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta version.
- Filtraciones de CJK y supresion de bucles: las mejoras de Unbound en estos aspectos no estan verificadas en la fusion.
- Contexto e idiomas: la longitud de contexto no se especifica en la informacion disponible; el soporte multilingue esta declarado pero no cuantificado.
- Licencia Apache-2.0: permite uso comercial, pero el autor incluye un aviso de seguridad (NOTICE) que conviene revisar.
- Dependencia estricta de ExLlamaV3 v1.7.1 o superior; no funciona con otros motores de inferencia en su formato nativo.
- Modelo experimental con cero descargas y cero likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkyin/Qwen4-35B-A3B-Unbound-ompv3-exl3
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- LoRA omp-v3: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Cabeza MTP alternativa (no incluida): https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-mtp-GGUF
- Cuantizacion EXL3 de Unbound sin LoRA: https://huggingface.co/tkyin/Qwen4-35B-A3B-Unbound-exl3
- Receta de cuantizacion de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Sitio de nokeep: https://nokeep.ai
