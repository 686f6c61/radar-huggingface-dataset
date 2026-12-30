# sync-strata/Balt-v2-M

## Resumen

Balt-v2-M es un pack de solo expertos re-cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral-5-Nano), una arquitectura MoE de 95.000 millones de parametros totales con 7.000 millones activos. Lo publica el usuario sync-strata bajo el codec proprietario FITQ v2.0.0 con un ratio de compresion de 2,25 bits por peso (bpw), FP32 en `s_row` y bloque A8 de tamano 128, con el objetivo de ejecutar el modelo en una unica GPU de consumo con 32 GB de RAM recomendada.

La relevancia de esta publicacion es que demuestra una via de cuantizacion extrema para modelos MoE de gran tamano: al comprimir solo los expertos enrutados a 2,25 bpw, el payload completo baja a 25,37 GB (23,63 GiB), lo que permite cargar el modelo en hardware de consumo usando el runtime Sync-Strata v0.3.0 o posterior. No es un GGUF independiente: no carga en llama.cpp ni en Strata upstream, y requiere descargar aparte el pack compartido sync-strata/Balt-v2-shared, que se reutiliza entre las variantes S, M, L y XL.

La ficha refleja un modelo recien publicado (29 de diciembre de 2026) con 0 descargas y 0 likes en Hugging Face, sin informacion publicada sobre benchmarks, idiomas o datos de entrenamiento. La licencia es la Mistral 5 Ecosystem Open-Weight License, con aviso de atribucion "2026 - Mistral".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), modelo base NemoChonk-Nano-95B-A7B-Preview de la familia Mistral-5-Nano |
| Parametros totales | No disponible en la informacion proporcionada (el sufijo 95B del modelo base apunta a 95.000 millones) |
| Parametros activos | No disponible en la informacion proporcionada (el sufijo A7B del modelo base apunta a 7.000 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ v2.0.0: 2,25 bpw, `s_row` en FP32, bloque A8 de tamano 128; metadatos de rotacion Hadamard y tabla por experto de bit-width / codebook (`experts_k.txt`) |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con aviso de atribucion "2026 - Mistral") |
| Formato de pesos | Pack de expertos FITQ v2.0.0 (`experts.v3.bin`) con ficheros de metadatos; no es GGUF ni safetensors |
| Tamano del repo | 25,4 GB (payload 25.367.729.406 bytes / 23,63 GiB) |
| RAM recomendada | 32 GB |
| Runtime requerido | Sync-Strata v0.3.0 o posterior (fork de Strata, MIT) |
| Pack compartido | sync-strata/Balt-v2-shared (descarga unica, reutilizable en S / M / L / XL) |
| Nombre de carpeta local | `balt-v2-m` |
| Fecha de creacion | 2026-12-29 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo Mixture of Experts: el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview combina 95.000 millones de parametros totales con 7.000 millones activos por token, lo que justifica la denominacion A7B y sitúa el coste de inferencia en el orden de un modelo denso de 7B. Esta publicacion no contiene los pesos originales: contiene unicamente los expertos enrutados re-cuantizados, empaquetados con el codec FITQ v2.0.0.

El proceso de cuantizacion aplica un ratio de 2,25 bits por peso, produce un factor `s_row` en FP32, usa bloques A8 de tamano 128 y aplica una rotacion Hadamard registrada en `hadamard.txt`. El pack incluye ademas una tabla por experto de bit-width y codebook (`experts_k.txt`), un perfil por defecto de uso de expertos (`expert-profile.bin`), un perfil de fallo MTP (`w8mtp.txt`) y un perfil de expertos fijados (`w8pin.txt`) para el runtime Balt. La compresion de solo los expertos reduce el payload a 23,62 GiB, a costa de exigir el runtime Sync-Strata y el pack compartido.

No se ha publicado informacion sobre los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni sobre innovaciones tecnicas del modelo base en la informacion disponible. El uso de decodificacion especulativa o prediccion multi-token no se puede confirmar: los ficheros `w8mtp.txt` (MTP miss profile) sugieren soporte de MTP en el runtime, pero la informacion proporcionada no lo detalla.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE, por herencia del modelo base Mistral-5-Nano (NemoChonk-Nano-95B-A7B-Preview).
- Razonamiento de proposito general y tareas de conocimiento: no hay evaluaciones publicadas que lo confirmen en la informacion disponible.
- Generacion de codigo, matematicas y tareas multilingues: no disponibles en los datos proporcionados.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Perfil de expertos fijados (`w8pin.txt`) y perfil de expertos por defecto (`expert-profile.bin`): mecanismo del runtime Balt para controlar el enrutamiento de expertos.
- Perfil de fallo MTP (`w8mtp.txt`): soporte de prediccion multi-token en el runtime Balt, no documentado en detalle.
- Capacidades de vision y audio: no disponibles.

## Casos de uso

- Inferencia local en GPU de consumo: con un payload de 23,63 GiB y 32 GB de RAM recomendada, el modelo cabe en tarjetas de gama alta como una RTX 4090 de 24 GB o una RTX 5090 de 32 GB, permitiendo ejecutar un modelo equivalente a 95B MoE sin servidores dedicados.
- Prototipado e investigacion en MoE cuantizado: el pack permite estudiar el efecto de 2,25 bpw, la rotacion Hadamard y los bloques A8 de 128 sobre el enrutamiento de expertos, comparando variantes S / M / L / XL sobre el mismo pack compartido.
- Despliegue con runtime Sync-Strata: integrado como backend de inferencia en un fork propio o en un pipeline interno que use Sync-Strata v0.3.0 o superior, replicando el setup en varios nodos sin volver a descargar el pack compartido.
- Evaluacion de viabilidad de modelos Mistral-5-Nano: permite probar el modelo base con presupuesto de memoria de consumo antes de invertir en una infraestructura con pesos completos en safetensors.
- Experimentacion con perfiles de expertos: los ficheros `w8pin.txt` y `expert-profile.bin` permiten al runtime fijar o priorizar expertos concretos, util para experimentos de sesgo en el enrutamiento o de latencia por experto.
- Pruebas de decodificacion multi-token: el perfil `w8mtp.txt` habilita experimentos de MTP miss tuning dentro del runtime Balt, para medir el impacto en throughput frente a la decodificacion autorregresiva estandar.
- Reproducibilidad de empaquetados FITQ: los metadatos (`fitq_pack_meta.json`, `conversions.json`, `SHA256SUMS.txt`) permiten verificar el pack y replicar el proceso de conversion de otros MoE Mistral-5 con el mismo codec.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No existen datos en la informacion proporcionada sobre MMLU, HumanEval, GSM8K ni otros conjuntos de evaluacion para este pack ni para el modelo base. Tampoco se publican mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el payload de pesos es de 23,62 GiB, por lo que se necesita al menos esa cantidad de VRAM mas la memoria de la cache KV y de activaciones. La model card recomienda 32 GB de RAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por capacidad de memoria, las tarjetas de 32 GB o mas (por ejemplo, RTX 5090 de 32 GB o GPUs de centro de datos con 40-80 GB) son las candidatas tecnicamente viables; las de 24 GB (RTX 4090) quedan por debajo del payload de pesos y solo podrian encajar con memory mapping sobre RAM del sistema.
- Cabe en GPU de consumo: si, en tarjetas con al menos 32 GB de VRAM; el modelo base en precision completa no. No se especifica el modelo concreto de GPU.
- Opciones de despliegue: Sync-Strata v0.3.0 o posterior, con el pack dorado `balt-v2-m` y el pack compartido `sync-strata/Balt-v2-shared`. No es compatible con llama.cpp, GGUF ni Strata upstream.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- RAM del sistema: 32 GB recomendados, necesarios si parte de los expertos se mapea en lugar de residir por completo en VRAM.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas. Se ofrece una comparativa estructural con modelos de la misma categoria (MoE de ~95B totales con ~7B activos):

| Modelo | Parametros totales | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sync-strata/Balt-v2-M | No disponible | No disponible | No disponible | Pack FITQ v2.0.0 (no GGUF) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, requiere runtime Sync-Strata |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | No disponible | No disponible | No disponible | no disponible | no disponible | Hugging Face |
| Otras alternativas MoE de ~95B/A7B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es compatible con llama.cpp, GGUF ni Strata upstream: el formato FITQ v2.0.0 y el pack de solo expertos obligan a usar Sync-Strata v0.3.0 o posterior.
- Requiere descargar aparte sync-strata/Balt-v2-shared; sin el pack compartido, el pack de expertos no es autosuficiente.
- El modelo base es una version Preview (NemoChonk-Nano-95B-A7B-Preview), por lo que puede existir una version estable posterior con cambios de comportamiento.
- Sin datos publicados de benchmarks, idiomas, ventana de contexto ni datos de entrenamiento: no se puede verificar el rendimiento real ni el sesgo del modelo.
- La cuantizacion a 2,25 bpw introduce perdida de precision frente a los pesos originales; el impacto cualitativo no esta medido en la informacion disponible.
- Licencia Mistral 5 Ecosystem Open-Weight License con aviso de atribucion "2026 - Mistral": hay que revisar el texto completo en el repositorio antes de usar el modelo en produccion o con fines comerciales.
- Riesgo de alucinacion: no evaluado para este pack; como cualquier modelo generativo, existe, pero no hay mediciones publicadas.
- El repositorio se ha publicado hace apenas un dia (29 de diciembre de 2026), con 0 descargas y 0 likes: el codigo de los ficheros y el proyecto no estan contrastados por la comunidad.
- La model card no indica si el pack incluye los pesos de atencion, embeddings y cabeza de salida: al ser un pack por expertos, se depende del pack compartido para esas piezas.

## Enlaces

- Hugging Face: https://huggingface.co/sync-strata/Balt-v2-M
- Pack compartido: https://huggingface.co/sync-strata/Balt-v2-shared
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Strata (proyecto original): https://github.com/Niko1221/Strata
- Licencia: https://huggingface.co/sync-strata/Balt-v2-M/blob/main/LICENSE-Mistral-5-Ecosystem-Open-Weight.md
- Checksums: https://huggingface.co/sync-strata/Balt-v2-M/blob/main/SHA256SUMS.txt
