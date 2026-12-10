# xand3r40r93/Qwen4-35B-A3B-Cyber-UD-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-UD-GGUF es una cuantizacion en formato GGUF del modelo sergiogmn/Qwen4-35B-A3B-Cyber, un ajuste fino de tipo cyber sobre la arquitectura Qwen4-35B-A3B. El modelo lo publica el usuario xand3r40r93 y se distribuye con licencia Apache 2.0. Se trata de una variante de tipo Mixture of Experts (MoE) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones de parametros activos por token (de ahi la denominacion A3B), lo que permite un equilibrio entre capacidad y coste de inferencia.

La particularidad de esta publicacion es el metodo de construccion: no se ha re-cuantizado el modelo completo desde cero, sino que se ha partido de la cuantizacion UD-Q4_K_XL de unsloth y se han sustituido in-place los 84 tensores (de un total de 1466) que difieren entre el modelo base Qwen4-35B-A3B y la variante Cyber. Esos tensores se convirtieron desde BF16 con convert_hf_to_gguf.py y se cuantizaron con llama-quantize a los mismos tipos que usa unsloth (Q8_0, Q5_K, Q6_K), usando una imatrix propia del autor.

El resultado es un GGUF de unos 37,1 GB en el repositorio que carga y genera en llama.cpp (verificado en Apple M5 Pro con Metal). Es relevante para quienes quieran probar la variante Cyber sin disponer de la version BF16 completa y prefieran un formato listo para llama.cpp u Ollama. No se han publicado benchmarks ni datos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun tags del modelo base Qwen4 |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (la denominacion A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (mezcla de tipos: Q8_0, Q5_K, Q6_K en los 84 tensores editados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 archivos split) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts segun los tags del repositorio (qwen4, moe). La variante Cyber introduce cambios en exactamente 84 de los 1466 tensores del modelo original, concentrados en las capas 8 a 35, segun la comparacion byte a byte documentada en la model card. Esos 84 tensores son los mismos que recoge el LoRA del autor (Qwen4-35B-A3B-Cyber-LoRA.gguf), lo que sugiere que el ajuste Cyber se aplico mediante un LoRA fusionado sobre el modelo base.

El proceso de cuantizacion de esta publicacion parte de la cuantizacion UD-Q4_K_XL de unsloth (2 archivos split), conserva su metadata sin cambios (incluido general.name) y sobrescribe in-place los bytes de los 84 tensores afectados. Para ello se convirtio el BF16 de Cyber con convert_hf_to_gguf.py (llama.cpp, 2026-12-10) y se cuantizo con llama-quantize a los tipos Q8_0, Q5_K y Q6_K usando la imatrix Qwen4-35B-A3B-Cyber-imatrix.gguf del autor. Las comprobaciones indican 912 tensores GGUF con nombres, tipos y formas identicos a unsloth UD-Q4_K_XL, y que por sha256 solo difieren los 84 tensores editados. No se detalla la composicion del dataset de entrenamiento del ajuste Cyber ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (tag conversational en el repositorio).
- Razonamiento y respuesta multi-turno, heredado del modelo base Qwen4.
- Especializacion en dominio cyber por el ajuste fino del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Inferencia local en llama.cpp y ecosistema GGUF (Ollama, LM Studio, etc.).
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling, agentes, vision o audio: no disponibles en la informacion.

## Casos de uso

- Analisis de seguridad en local: el modelo puede desplegarse en llama.cpp sobre hardware de consumo para tareas de revision de configuraciones, logs o texto tecnico de seguridad, sin enviar datos a la nube.
- Asistente de soporte tecnico especializado: la variante Cyber permite conversaciones multi-turno sobre incidencias de seguridad, aunque se desconoce la ventana de contexto exacta.
- Prototipado rapido en estaciones de trabajo: al ser un GGUF de ~37 GB, se puede cargar en llama.cpp o Ollama para pruebas de concepto sin infraestructura GPU dedicada.
- Generacion de documentacion tecnica de seguridad: redaccion de guias, politicas y resumenes a partir de notas internas.
- Evaluacion comparativa de ajustes finos: util para investigadores que quieran comparar la variante Cyber frente al Qwen4-35B-A3B original en el mismo formato de cuantizacion.
- Integracion en pipelines locales con endpoints compatibles: el tag endpoints_compatible facilita exponerlo mediante una API compatible con OpenAI en despliegues autoalojados.
- Educacion y formacion: explicacion de conceptos de ciberseguridad en un entorno controlado y sin dependencia de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecutaron benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 37,1 GB en GGUF UD-Q4_K_XL; se necesita al menos esa cantidad de memoria unificada o VRAM, mas overhead de contexto.
- GPU recomendadas: no disponibles en la informacion; por tamano, encaja en GPU con 48 GB o mas (A6000, A100 80 GB, H100) o en equipos con memoria unificada amplia.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o menos con esta cuantizacion; verificado en Apple M5 Pro con Metal (memoria unificada).
- Opciones de despliegue: llama.cpp (verificado), Ollama y otras herramientas compatibles con GGUF; vLLM y TGI no se mencionan para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| xand3r40r93/Qwen4-35B-A3B-Cyber-UD-GGUF | 56,4B totales (MoE) | no disponible | GGUF UD-Q4_K_XL | apache-2.0 | Cuantizacion in-place de la variante Cyber |
| sergiogmn/Qwen4-35B-A3B-Cyber | no disponible | no disponible | BF16 (presumiblemente) | no disponible | Modelo base del ajuste Cyber |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales (MoE) | no disponible | GGUF UD-Q4_K_XL | no disponible | Origen de la cuantizacion y layout de tensores |
| Qwen/Qwen4-35B-A3B | 56,4B totales (MoE) | no disponible | safetensors | no disponible | Modelo original sin ajuste Cyber |

## Limitaciones y advertencias

- No se han ejecutado benchmarks: el rendimiento real de la variante Cyber no esta validado.
- La cuantizacion se ha construido editando in-place 84 tensores sobre la cuantizacion de unsloth; aunque las comprobaciones de sha256 y shapes son correctas, no hay evaluacion de calidad frente al BF16 original.
- La metadata del GGUF se mantiene sin cambios (incluido general.name), por lo que algunas herramientas pueden mostrar el nombre del modelo de unsloth en lugar del de esta variante.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: no cuantificado; aplicable el riesgo habitual de los modelos generativos.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del ajuste Cyber, no detalladas aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Uso responsable: al ser un ajuste orientado a ciberseguridad, debe emplearse en contextos autorizados y con supervision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xand3r40r93/Qwen4-35B-A3B-Cyber-UD-GGUF
- Modelo base del ajuste: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Cuantizacion de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
