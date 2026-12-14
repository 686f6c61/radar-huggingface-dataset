# zviratko/Qwen4-35B-A3B-Unbound-oQ3h-fp16-ngram-mtp

## Resumen

`zviratko/Qwen4-35B-A3B-Unbound-oQ3h-fp16-ngram-mtp` es una cuantizacion de 3 bits con codificacion trellis (formato oQh) del modelo `nokeepai/Qwen4-35B-A3B-Unbound`, un fine-tune sin censura ("Unbound") del Qwen4 35B A3B de Qwen. El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, de tipo vision-language (pipeline `image-text-to-text`), y esta preparado para ejecutarse en Apple Silicon mediante el runtime oMLX.

La cuantizacion mantiene en precision completa (FP16) la torre de vision, la cabeza de prediccion multi-token (MTP) y la tabla de embeddings n-gram (PLE), lo que la hace especialmente relevante para Macs con memoria limitada que quieran conservar capacidades multimodales y decodificacion especulativa. Es la variante "pequena" de la familia oQ4h del mismo autor, pensada para equipos con menos RAM.

En el momento de redactar esta ficha, el autor indica que los resultados de evaluacion estan "siendo medidos" y que el modelo debe tratarse como no probado mas alla de la carga inicial. El repositorio ocupa 59,9 GB y la mayor parte corresponde a la tabla n-gram, que puede descargarse a SSD mediante `qwen4_ple_ssd_offload`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (vision-language) con cabeza MTP y tabla PLE n-gram; cuantizacion trellis oQh de 3 bits |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 3 bits (trellis, imatrix, Hadamard rotation, group size 64); torre de vision, cabeza MTP y tabla n-gram en FP16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato oQh compatible con oMLX; no cargable en mlx-lm ni mlx-vlm estandar) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos, con soporte de vision (pipeline `image-text-to-text`) y una cabeza de prediccion multi-token (MTP) que acelera la decodificacion. El fine-tune "Unbound" de nokeepai elimina las restricciones de seguridad del modelo original, de modo que el modelo sigue instrucciones potencialmente dañinas cuando el modo de razonamiento esta desactivado.

La cuantizacion oQh de nivel 3 se construyo con imatrix sobre el dataset `oqe_code_multilingual`, rotacion de Hadamard y tamano de grupo 64, en dtype FP16. La tabla n-gram (PLE) se almacena en FP16 y, segun el autor, el 99,998% de los valores convierten de forma exacta sin desbordamientos. La cabeza MTP del modelo fuente es byte-identica a la cabeza "1207" actualizada de Qwen. El proceso de construccion se realizo con una build de desarrollo de oMLX (2026-12-13, commit upstream 99817e05 con parches no fusionados) en un M5 Max, usando una RTX PRO 6000 alquilada en Runpod como ayudante de busqueda CUDA, con un tiempo total de 2 h 12 min. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO del fine-tune.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento (etiquetas think) activable.
- Comprension de imagenes y texto (vision-language) gracias a la torre de vision preservada en FP16.
- Decodificacion acelerada mediante prediccion multi-token (MTP) y tabla n-gram en precision completa.
- Soporte de tool calling y uso en agentes segun la documentacion del modelo base (el autor remite a las tarjetas oQ4h para detalles de seguridad en tool-use).
- Fine-tune "Unbound" sin censura: sigue instrucciones del propietario, incluidas las dañinas, cuando el razonamiento esta desactivado.
- Capacidades multilingues limitadas al ingles segun el campo `language`.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imagenes y texto en un equipo Apple Silicon con memoria limitada gracias a la cuantizacion de 3 bits y al offload de la tabla n-gram a SSD.
- Automatizacion de agentes con tool calling: usar el modo de pensamiento activado y puertas de aprobacion para tareas de varios pasos, aprovechando la cabeza MTP para reducir latencia.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de capturas, formularios o figuras en flujos internos donde no se quiera enviar datos a la nube.
- Generacion de codigo en pipelines locales: el dataset de calibracion `oqe_code_multilingual` sugiere un enfoque hacia codigo, aunque el autor no ha publicado evaluaciones al respecto.
- Prototipado de investigacion sobre cuantizacion trellis: el modelo sirve como caso de estudio de oQh de 3 bits frente a las variantes oQ4h del mismo autor.
- Evaluacion comparativa de decodificacion especulativa: la presencia de MTP y tabla n-gram en FP16 permite medir el impacto de estas tecnicas en throughput sobre Apple Silicon.
- Despliegue en entornos con requisitos de privacidad estrictos: al ejecutarse en local con oMLX, no requiere conexion externa para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las mediciones (cercania al modelo BF16, precision, longitud de razonamiento, idiomas y seguridad en tool-use frente a las builds oQ4h) estan pendientes y que el modelo debe tratarse como no probado mas alla de la carga.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 59,9 GB en disco, pero la mayor parte es la tabla n-gram, que puede residir en SSD con `qwen4_ple_ssd_offload`. El autor indica que el modelo completo debe caber en memoria porque el offload de expertos MoE de oMLX no soporta expertos oQh. No se proporciona una cifra exacta de RAM necesaria.
- GPU recomendadas: Apple Silicon (el autor lo construyo y probo en un M5 Max); no hay soporte documentado para CUDA en inferencia, solo se uso una RTX PRO 6000 como ayudante de busqueda durante la construccion.
- Cabe en GPU consumer: no hay datos para GPUs NVIDIA consumer; en Apple Silicon esta pensado para Macs con menos memoria que las builds oQ4h.
- Opciones de despliegue: exclusivamente oMLX con soporte oQh v2 (pesos con codificacion trellis, jundot/omlx#6211). Stock mlx-lm y mlx-vlm no pueden cargarlo. Requiere `trust_remote_code` para los ficheros del tokenizer de Qwen4.
- Latencia y throughput: no disponibles; el autor recomienda activar MTP para acelerar la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zviratko/Qwen4-35B-A3B-Unbound-oQ3h-fp16-ngram-mtp | 35B totales / 3B activos | no disponible | oQh 3 bits, MTP y n-gram en FP16 | apache-2.0 | Hugging Face, runtime oMLX |
| zviratko/Qwen4-35B-A3B-Unbound-oQ4h-fp16-ngram-mtp | 35B totales / 3B activos | no disponible | oQh 4 bits, MTP y n-gram en FP16 | apache-2.0 | Hugging Face, runtime oMLX |
| zviratko/Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp | 35B totales / 3B activos | no disponible | oQh 4 bits, n-gram y MTP (sin FP16 indicado) | apache-2.0 | Hugging Face, runtime oMLX |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | BF16 (modelo base) | apache-2.0 | Hugging Face |

Las tres variantes de zviratko comparten arquitectura y modelo base; la diferencia principal es el nivel de cuantizacion (3 frente a 4 bits) y el uso de FP16 para MTP y n-gram. La oQ3h ocupa menos memoria a costa de mayor perdida de precision, y el autor aun no ha publicado comparativas de calidad entre ellas.

## Limitaciones y advertencias

- Modelo "Unbound" sin censura: sigue instrucciones dañinas cuando el razonamiento esta desactivado. El autor recomienda mantener el modo de pensamiento activado en tareas de agentes y usar puertas de aprobacion.
- Estado de validacion: el autor lo describe como no probado mas alla de la carga; no hay benchmarks publicados.
- Compatibilidad restringida: solo funciona con oMLX con soporte oQh v2; mlx-lm y mlx-vlm estandar no pueden cargarlo.
- Memoria: el offload de expertos MoE de oMLX no soporta expertos oQh, por lo que el modelo completo debe residir en memoria; la tabla n-gram puede ir a SSD con `qwen4_ple_ssd_offload`.
- Idioma: solo ingles segun el campo `language`; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no evaluado; al ser una cuantizacion de 3 bits con fine-tune sin censura, la fiabilidad en produccion no esta garantizada.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones del fine-tune "Unbound" para aplicaciones sensibles deben evaluarse por el usuario.
- Fecha de creacion (2026-12-14) y dependencia de una build de desarrollo de oMLX con parches no fusionados implican riesgo de inestabilidad en el runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Unbound-oQ3h-fp16-ngram-mtp
- Modelo base (fine-tune Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Hermano oQ4h con FP16: https://huggingface.co/zviratko/Qwen4-35B-A3B-Unbound-oQ4h-fp16-ngram-mtp
- Hermano oQ4h sin FP16: https://huggingface.co/zviratko/Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Issue de soporte oQh v2: jundot/omlx#6211
