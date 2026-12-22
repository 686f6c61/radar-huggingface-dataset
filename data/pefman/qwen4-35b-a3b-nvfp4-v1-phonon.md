# pefman/qwen4-35b-a3b-nvfp4-v1-phonon

## Resumen

`pefman/qwen4-35b-a3b-nvfp4-v1-phonon` es un empaquetado en formato Phonon v1 del modelo cuantizado `nvidia/Qwen4-35B-A3B-NVFP4`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, cuantizado en NVFP4 (formato de coma flotante de 4 bits optimizado para las GPU Blackwell de NVIDIA) y preparado para ejecutarse con el motor de inferencia Phonon, escrito en Rust.

El pack esta marcado como archivado y superseded por la version v2 (`pefman/qwen4-35b-a3b-nvfp4-v2-phonon`), que reduce el tamano de 41,75 GiB a 31,27 GiB e incluye un drafter de decodificacion especulativa DFlash 2. Se mantiene online sin cambios para que los enlaces existentes sigan funcionando, pero no recibe actualizaciones. Su relevancia actual es limitada: sirve como referencia historica del formato v1 y para despliegues que dependan de Phonon v1.0.0.

El modelo base tiene una ventana de contexto de 131.072 tokens segun el ejemplo de arranque del propio autor, licencia Apache-2.0 y soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, cuantizada en NVFP4 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 131.072 tokens (segun el comando de ejemplo de la model card) |
| Tipos de cuantizacion | NVFP4 (4 bits, optimizado para GPU NVIDIA Blackwell); formato de empaquetado Phonon v1 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (pesos); motor Phonon bajo licencia MIT |
| Formato de pesos | `.phonon` (formato propietario del motor Phonon v1); tamano del fichero 41,75 GiB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad de almacenamiento de un 35B. Los pesos estan cuantizados en NVFP4, un formato de 4 bits con escalado por bloques disenado por NVIDIA para aprovechar los tensor cores de las GPU Blackwell (serie RTX 50 y B200). El empaquetado Phonon v1 anade metadatos de integridad (hashes BLAKE3 y SHA-256 documentados en `quality-card.json`) y una estructura de fichero unica de 41,75 GiB.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de la propia cuantizacion NVFP4 y del empaquetado Phonon. La version v2 del pack incorpora un drafter de decodificacion especulativa (DFlash 2), pero la v1 aqui descrita no lo incluye.

## Capacidades

- Generacion de texto y conversacion multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen4, aunque no se detallan en la model card.
- Ventana de contexto larga de hasta 131.072 tokens, adecuada para documentos extensos y conversaciones con historial amplio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Integridad verificable: el pack incluye una quality card con hashes BLAKE3 y SHA-256 de cada seccion del fichero `.phonon`.

## Casos de uso

- Inferencia local en GPU Blackwell: el formato NVFP4 esta pensado para ejecutarse en RTX 50 o B200 con el motor Phonon; un unico fichero de 41,75 GiB cabe en GPU de 48 GB o superiores y permite servir el modelo con `phonon serve --context 131072`.
- Procesamiento de documentos largos en ingles: la ventana de 131.072 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Asistentes conversacionales en ingles: el tag `conversational` y la arquitectura MoE de 3B activos ofrecen latencia baja para chat multi-turno con historial extenso.
- Evaluacion de cuantizacion NVFP4: util como referencia para comparar la perdida de calidad de NVFP4 frente al modelo original Qwen4-35B-A3B en tareas de generacion y razonamiento.
- Reproduccion de pipelines existentes: al estar archivado y fijado a Phonon v1.0.0, sirve para reproducir experimentos o despliegues que dependan de esa version concreta del motor y del formato.
- Generacion de codigo en entornos con GPU Blackwell: si se confirman las capacidades de codigo de la familia Qwen4, el modelo puede integrarse en asistentes de programacion locales con coste de inferencia reducido gracias a los 3B parametros activos.
- Base para fine-tuning o destilacion: los pesos Apache-2.0 permiten uso comercial y adaptacion, aunque la cuantizacion NVFP4 limita el fine-tuning directo y requeriria partir del modelo base en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.phonon` ocupa 41,75 GiB, por lo que se necesita una GPU con al menos 48 GB de VRAM para cargarlo completo junto con la cache KV para contexto largo.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 5090/5080 de 32 GB no bastan para el fichero completo; seria necesario el pack v2 de 31,27 GiB o sharding). El formato NVFP4 requiere soporte de tensor cores Blackwell; no es ejecutable en Ampere o Ada sin conversion.
- Cabe en consumer GPU: solo en RTX 5090 (32 GB) si se usa el pack v2 de 31,27 GiB con contexto reducido; la v1 de 41,75 GiB no cabe en ninguna consumer GPU actual.
- Opciones de despliegue: exclusivamente el motor Phonon (v1.0.0 para este pack), compilado desde fuente con `cargo build --release` y servido con `phonon serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La arquitectura MoE con 3B activos y la cuantizacion NVFP4 sugieren un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pefman/qwen4-35b-a3b-nvfp4-v1-phonon` | 35B totales / 3B activos | 131.072 | NVFP4 (Phonon v1) | Apache-2.0 | Archivado, 118 descargas |
| `pefman/qwen4-35b-a3b-nvfp4-v2-phonon` | 35B totales / 3B activos | no disponible | NVFP4 (Phonon v2, 31,27 GiB) | Apache-2.0 | Activo, incluye drafter DFlash 2 |
| `nvidia/Qwen4-35B-A3B-NVFP4` | 35B totales / 3B activos | no disponible | NVFP4 | Apache-2.0 | Modelo base de NVIDIA |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos | no disponible | BF16/FP16 (original) | Apache-2.0 | Modelo original de Qwen |

El pack v2 es la alternativa directa recomendada: mismo modelo, menor tamano y decodificacion especulativa. Frente al modelo base de NVIDIA, este pack solo anade el empaquetado Phonon y la quality card con hashes; frente al Qwen4 original, la diferencia es la cuantizacion a 4 bits.

## Limitaciones y advertencias

- Pack archivado y superseded: no recibe actualizaciones y el autor recomienda migrar a la version v2 con Phonon 2.0.0 o superior.
- Incompatibilidad de versiones: el pack v1 solo funciona con Phonon v1.0.0; Phonon 2.0.0 y posteriores estan construidos y probados para el formato v2.
- Solo ingles: el campo `language` declara unicamente `en`; el rendimiento en castellano u otros idiomas no esta garantizado.
- Dependencia de hardware Blackwell: NVFP4 requiere GPU NVIDIA Blackwell; no hay ruta de ejecucion documentada en hardware anterior ni en CPU.
- Dependencia de un motor no estandar: solo Phonon soporta el formato `.phonon`; no hay integracion con vLLM, llama.cpp, Ollama o TGI, lo que limita su adopcion en produccion.
- Riesgo de alucinacion: no se documenta en la model card; aplican los riesgos habituales de los modelos de lenguaje.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el motor Phonon es MIT, por lo que hay que respetar ambas licencias.
- Sin benchmarks publicados: no hay datos que permitan estimar la perdida de calidad de la cuantizacion NVFP4 frente al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/pefman/qwen4-35b-a3b-nvfp4-v1-phonon
- Version v2 recomendada: https://huggingface.co/pefman/qwen4-35b-a3b-nvfp4-v2-phonon
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Phonon: https://github.com/pefman/phonon
- Release Phonon v1.0.0: https://github.com/pefman/phonon/releases/tag/v1.0.0
