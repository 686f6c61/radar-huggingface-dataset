# sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF

## Resumen

Tess-Qwen4-35B-A3B-FLE-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario sirfyyn. El modelo base es un transformer Mixture-of-Experts (MoE) de 35.896.231.808 parámetros totales con capacidades multimodales (pipeline image-text-to-text) y vision activada en todas las tallas. Esta versión ha sido sometida a "abliteration", es decir, se ha eliminado la dirección de rechazo en los pesos antes de cuantizarlos, de modo que el modelo deja de negarse a peticiones por motivos de seguridad.

La relevancia práctica reside en su diseño para inferencia local en GPU de consumo: se ofrecen cuantizaciones de 22,9 GiB (para tarjetas de 32 GB) y 19,6 GiB (para tarjetas de 24 y 16 GB), junto con una tabla n-gram (PLE) en BF16 de 38,1 GiB que se lee desde disco vía mmap en lugar de residir en VRAM, y cabezas MTP (Multi-Token Prediction) propias que aceleran la decodificación especulativa. El autor reporta 239,5 tok/s en una tarjeta de 32 GB, 244,0 tok/s en 24 GB y 76,1 tok/s en 16 GB en tareas de agente, con métricas publicadas de divergencia KL frente al modelo original en BF16.

La model card está vinculada a una versión posterior denominada Tess v2 (`sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp`), y los ficheros de esta versión v1 se mantienen disponibles para su seguimiento con FLE Link 0.1.x. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con tabla n-gram (PLE) y cabeza MTP |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (el nombre indica A3B, sin cifra oficial en la ficha) |
| Longitud de contexto | 64k en las mediciones de 32 GB y 24 GB; 40k medido en 16 GB |
| Tipos de cuantizacion | `mix-ramp-g23-hc16` (32 GB, 22,9 GiB), `mix-iq4xs-hc16` (24/16 GB, 19,6 GiB), Q8_0 (cabezas MTP), BF16 (tabla PLE y proyector de visión) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts de aproximadamente 35.900 millones de parámetros totales, con una gran tabla n-gram (PLE) que en esta publicación se distribuye sin cambios en BF16 (38,1 GiB) para ser leída desde disco mediante mmap con el flag `--ple`. El proyector de visión (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 0,8 GiB) procede de bartowski/Qwen4-35B-A3B-GGUF y está bajo Apache-2.0. El soporte de Qwen4 en llama.cpp proviene de upstream (PRs #33380 y #33626), y los conmutadores de aceleración residen en el motor FLE v1.5.0.

El proceso de construcción consta de tres pasos documentados: eliminación de la dirección de rechazo (abliteration), cuantización con imatrix y mezclas de precisión variables (`mix-ramp-g23-hc16` y `mix-iq4xs-hc16`), y entrenamiento de una cabeza MTP (Multi-Token Prediction) propia sobre las salidas del propio Tess, que se emplea para decodificación especulativa con tres tokens de borrador. El autor indica que esta cabeza MTP rinde entre un 15 % y un 26 % por encima de la cabeza MTP original de Qwen. No se especifican datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional en el pipeline image-text-to-text.
- Razonamiento multimodal: visión activada en todas las tallas de cuantización, con el proyector en BF16.
- Razonamiento y matemáticas: el modelo base Qwen4-35B-A3B es de tipo conversacional; no hay datos de evaluación detallados.
- Codificación: el autor referencia cuatro tipos de texto para la medición KL, entre ellos documentación de Python y de Kubernetes; se infiere capacidad de texto técnico y código sin métricas específicas publicadas.
- Soporte de tool calling y función: heredado del modelo base Qwen4, según el pipeline y los tags de la ficha.
- Soporte de agentes y razonamiento multi-paso: explícitamente probado en las mediciones con "24 real agent tasks con prompts de 8k a 33k tokens".
- Capacidades multilingües: no disponibles en la ficha; los tipos de texto usados para KL incluyen alemán (Wikipedia y documentación de Kubernetes), lo que sugiere cobertura de al menos inglés y alemán.
- Modo "sin rechazo": abliterated, no se niega a peticiones que el original rechazaría por seguridad.
- Decodificación especulativa con cabeza MTP propia (MTP v2 para Tess v1; MTP v3 para Tess v2 con FLE 2.1.0 o superior).

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con ventanas de hasta 64k tokens, lo que permite arrastrar el historial completo de la sesión sin truncado agresivo, y su cabeza MTP acelera la respuesta en tiempo real.
- Generación de código en producción: el soporte de tool calling y el tamaño de 35B MoE lo hacen adecuado para integrarse en pipelines de CI/CD que generen, revisen y parcheen código, con la ventaja de ejecutarse íntegramente en una tarjeta de 24 o 32 GB sin depender de APIs externas.
- Asistentes de agente autónomo local: las mediciones del autor se han realizado sobre 24 tareas de agente reales con prompts largos (8k-33k tokens), por lo que el modelo está calibrado para flujos de tool use encadenados y razonamiento multi-paso.
- Análisis de documentos e imágenes en local: gracias al proyector de visión en BF16 y al contexto de 64k, puede procesar capturas de pantalla, diagramas o documentos escaneados con texto asociado en tareas de extracción y resumen.
- Inferencia en tarjetas de 16 GB con offload parcial: la cuantización de 19,6 GiB permite, con expertos enrutados en memoria del sistema y una caché de 9,5 GB en la tarjeta, ejecutar el modelo a 76 tok/s en un escenario de escritorio de gama alta.
- Servidores de chat y asistencia de código sobre un único acelerador: con 239-244 tok/s de decodificación en tarjetas de 24-32 GB, es viable atender varios usuarios concurrentes con una latencia por token muy baja.
- Investigación de alineación y seguridad: la versión abliterated permite estudiar el comportamiento del modelo sin refusals, útil para auditorías de sesgos o experimentos de robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas propias de calidad (divergencia KL frente al modelo en BF16) y velocidad de decodificación:

| Cuantizacion | Pesos en tarjeta | Tabla n-gram | KL divergence |
|---|---|---|---|
| Tess 32 GB (`mix-ramp-g23-hc16`), tal cual | 22,9 GiB | BF16, 38 GiB | 0,0370 |
| Tess 32 GB con tabla de unsloth | 22,9 GiB | ~4-bit, 10,7 GiB | 0,0433 |
| unsloth UD-Q4_K_XL | 23,0 GiB | ~4-bit, 10,7 GiB | 0,0439 |

| Tarjeta | Modo | Decode | Frente a MTP de Qwen |
|---|---|---|---|
| 32 GB, RTX PRO 4500 | todo en la tarjeta, 64k | 239,5 tok/s | 189,5 → 239,5 (+26,4 %) |
| 24 GB (simulada en la de 32) | 64k, proyector en CPU | 244,0 tok/s | 194,5 → 244,0 (+25,4 %) |
| 16 GB, RTX PRO 2000 | expertos en RAM, caché 9,5 GB, 40k | 76,1 tok/s | 66,0 → 76,1 (+15,4 %) |

Las mediciones se realizaron con FLE v1.5.0 sobre temperatura 1.0, ejecuciones pareadas A-B-B-A y tres tokens de borrador.

## Requisitos de hardware

- VRAM estimada: 22,9 GiB para el fichero de 32 GB y 19,6 GiB para el de 24/16 GB, más el proyector de visión (0,8 GiB si se carga en tarjeta) y la cabeza MTP (1,9 GiB). La tabla PLE (38,1 GiB en BF16) se lee desde disco vía mmap, no ocupa VRAM pero exige NVMe rápido.
- GPU recomendadas: RTX PRO 4500 (validada para 32 GB), RTX 4090 para la talla de 24 GB (validada en simulación con un pico de 23,7 GB), RTX PRO 2000 para 16 GB; cualquier GPU con ≥ 32 / 24 / 16 GB de VRAM es un candidato.
- ¿Cabe en consumer GPU? Sí: la talla de 24 GB cabe en una RTX 4090 y la de 16 GB en tarjetas de 16 GB con offload de expertos en RAM del sistema.
- Opciones de despliegue: llama.cpp (con soporte upstream de Qwen4), FLE v1.5.0 (motor propio, liberado en GitHub) y FLE Link (instalador que verifica la máquina y descarga los ficheros); el tag `endpoints_compatible` indica compatibilidad con endpoints.
- Latencia y throughput: 239,5 tok/s en 32 GB y 244,0 tok/s en 24 GB sobre tareas de agente (prompts de 8k a 33k tokens); 76,1 tok/s en 16 GB con expertos offloaded. No se publican latencias de primer token ni P99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-Qwen4-35B-A3B-FLE-GGUF | 35,9B MoE | 64k (32/24 GB), 40k (16 GB) | KL 0,0370; 239-244 tok/s en 24-32 GB; 76 tok/s en 16 GB | Apache-2.0 | Hugging Face (GGUF) |
| unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | 35,9B MoE | no disponible | KL 0,0439 | Apache-2.0 | Hugging Face |
| bartowski/Qwen4-35B-A3B-GGUF | 35,9B MoE | no disponible | no disponible | Apache-2.0 | Hugging Face (proyector de visión reutilizado) |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35,9B MoE | no disponible | referencia (BF16) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Cuantización con pérdida: no es el modelo BF16 original; la divergencia KL frente al original es de 0,037 en la variante de 32 GB.
- Abliterated: la dirección de rechazo se elimina antes de cuantizar, por lo que el modelo no se negará a peticiones que el original rechazaría por seguridad. El autor declara explícitamente que la responsabilidad del uso recae sobre el usuario.
- Sesgos conocidos: no se documentan, pero hereda los sesgos del modelo base y no se han publicado evaluaciones de sesgo de la versión abliterated.
- Riesgo de alucinación: no hay datos cuantificados; el entorno conversacional y la ventana de 64k pueden amplificar afirmaciones no verificadas en dominios abiertos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la eliminación de la dirección de rechazo puede chocar con políticas internas de seguridad o con los términos de uso del modelo base; conviene revisar las condiciones del modelo original.
- Dependencia de disco: la tabla PLE BF16 (38,1 GiB) se lee mediante mmap y requiere almacenamiento NVMe rápido; en discos lentos el rendimiento se degrada.
- Requisito de motor: las ventajas de rendimiento (hasta +26 %) dependen de FLE v1.5.0 y de la cabeza MTP entrenada, no disponibles en llama.cpp estándar sin conmutadores adicionales.
- MTP v3 no es compatible con Tess v1: los ficheros v1 usan MTP v2; la versión v2 del modelo (`Tess-Qwen4-35B-A3B-GGUF-SpedUp`) requiere FLE 2.1.0 o superior.
- Idiomas: la ficha no declara lista de idiomas soportados; la evidencia de las pruebas KL solo cubre inglés y alemán.
- Medición de 24 GB simulada: el dato de 24 GB se obtuvo limitando una tarjeta de 32 GB, no sobre una RTX 4090 real.

## Enlaces

- Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tess v2: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Tess v2 Abliterated: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Repositorio FLE: https://github.com/sirfyyn/FastLocalExperts
- Release FLE v2.0.0: https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.0.0
- FLE Link: https://flelink.run
- Vídeo sobre construcción y comparativa: https://youtu.be/ebNRToIBq8o
- Proyector de visión (bartowski): https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
