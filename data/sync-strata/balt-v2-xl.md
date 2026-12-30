# sync-strata/Balt-v2-XL

## Resumen

Balt-v2-XL es un paquete de expertos enrutados re-cuantizado en formato FITQ v2.0.0 (4,00 bits por peso) del modelo Mistral-5-Nano (NemoChonk-Nano-95B-A7B-Preview), mantenido por el usuario sync-strata. Con 95 000 millones de parámetros totales y unos 7 000 millones activos por token, el modelo base es una mezcla de expertos disenada para inferencia en un unico GPU de consumo; el paquete de 45,10 GB reduce el peso de los expertos para hacerlo viable en ese escenario.

No es un GGUF autonomo: requiere el runtime Sync-Strata v0.3.0 o superior (fork de Strata) y el repositorio complementario Balt-v2-shared. El codec FITQ v2.0.0 emplea FP32 para la fila de escala (`s_row`) y bloques A8 de tamano 128, e incluye metadatos de perfil de uso de expertos pensados para el mecanismo de prediccion de expertos en el runtime.

Su relevancia es de nicho: permite ejecutar un MoE de 95B en una sola GPU de consumo con 64 GB de RAM y perfil de experts cacheado, a costa de depender de un formato propietario y de un runtime poco extendido. Los pesos no son exportables a llama.cpp ni a Strata original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base; formato de pesos FITQ v2.0.0 con rotacion Hadamard |
| Parametros totales | 95 000 millones (según nombre del modelo base, NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | 7 000 millones (según nombre del modelo base, A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0 a 4,00 bpw; `srow_dtype=fp32`; `a8_block_size=128`; tabla de bit-width por experto (`experts_k.txt`) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (otro) |
| Formato de pesos | FITQ v2.0.0 propietario (`experts.v3.bin`, DMTP-5); no carga en llama.cpp ni en Strata original |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Tamano total | 45,10 GB (42,00 GiB), 45 097 735 549 bytes |
| Fichero principal | `experts.v3.bin` (45 096 960 000 B) |
| RAM recomendada | 64 GB o mas |
| Dependencia externa | sync-strata/Balt-v2-shared (descargar una vez y reutilizar en S / M / L / XL) |
| Nombre de carpeta local | `balt-v2-xl` |
| Runtime requerido | Sync-Strata v0.3.0+ (fork de Strata) |
| Otros ficheros | `experts_k.txt` (tabla de bit-width y codebook por experto), `hadamard.txt` (metadatos de rotacion), `fitq_pack_meta.json` (codec y verificacion), `conversions.json`, `expert-profile.bin`, `w8mtp.txt`, `w8pin.txt` |
| Verificacion | sumas SHA-256 en `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El paquete no describe la arquitectura del modelo base mas alla de su nombre: mezcla de expertos con 95B totales y 7B activos (NemoChonk-Nano-95B-A7B-Preview de mistralai). Los unicos componentes tecnicos propios de esta publicacion son los del codec FITQ v2.0.0 aplicado a los expertos enrutados: cuantizacion a 4,00 bits por peso con la fila de escala en FP32 y bloques A8 de 128 elementos, mas una rotacion Hadamard documentada en `hadamard.txt` (metadatos de 6 614 bytes) y una tabla por experto de anchos de bit y codebooks en `experts_k.txt` (223 325 bytes).

El resto de pesos (atencion, embeddings, capas no expertas) no esta en este repositorio y proviene del repo complementario Balt-v2-shared, por lo que el modelo solo es ejecutable combinando ambos paquetes. Se incluyen perfiles auxiliares para el runtime: un perfil de uso por defecto de expertos (`expert-profile.bin`), un perfil de fallos MTP (`w8mtp.txt`) y un perfil de expertos fijados (`w8pin.txt`), lo que indica que el runtime realiza prediccion o fijacion de expertos para mitigar accesos a disco o memoria. No hay informacion sobre tokens de entrenamiento, composicion de datos, RLHF/DPO ni procesos de alineacion, porque este es un artefacto de cuantizacion y no de entrenamiento.

## Capacidades

- No se documentan capacidades especificas en la model card mas alla de las heredadas del modelo base, que no se detallan.
- Inferencia MoE de 95B con 7B activos, orientada a un unico GPU de consumo.
- Carga parcial por expertos: el runtime puede predecir, fijar (pin) y cachear expertos usando `w8pin.txt`, `w8mtp.txt` y `expert-profile.bin`.
- Reutilizacion de piezas comunes entre los paquetes S, M, L y XL mediante Balt-v2-shared.
- Soporte de tool calling, agentes, vision, audio, modo pensamiento o multilingue: no disponible.

## Casos de uso

- Evaluacion local de un MoE de 95B en un unico GPU de consumo: el paquete de 45,10 GB permite cargar los expertos con el runtime Sync-Strata y 64 GB de RAM, donde un BF16 de 95B requeriria varios centenares de gigabytes.
- Experimentacion con decodificacion especulativa y prediccion de expertos: los ficheros `w8mtp.txt` y `expert-profile.bin` estan pensados para probar estrategias de fixado y pre-carga de expertos y medir su impacto en latencia.
- Banco de pruebas de cuantizacion a 4 bpw: comparacion de la calidad frente al modelo base Mistral-5-Nano sin cuantizar mediante los checksums y las verificaciones incluidas en `fitq_pack_meta.json`.
- Nodos de investigacion con un solo GPU y mucha RAM: entornos donde no hay acceso a multi-GPU, aprovechando el perfil de expertos pinedos para mantener en memoria los expertos mas usados.
- Servicio de inferencia offline por lotes: procesos de generacion no interactivos donde el cuello de botella de carga de expertos desde disco se amortiza con el perfil de uso.
- Integracion en pipelines internos sobre el runtime Sync-Strata: el modelo se puede exponer en un fork de Strata, lo que permite experimentar con el servidor y su API sin salir del formato.
- Reproduccion de resultados: las sumas SHA-256 publicadas permiten verificar la integridad de la carga en entornos de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica de calidad, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el payload de expertos es de 45,10 GB (42,00 GiB); a ello se suman los pesos de Balt-v2-shared, cuyo tamano no se indica, y las estructuras del runtime, por lo que la cifra exacta de VRAM no esta disponible.
- RAM recomendada por el autor: 64 GB o mas.
- GPU compatibles: no se especifican modelos concretos; el escenario declarado es un unico GPU de consumo con capacidad suficiente para 45+ GB junto al resto de pesos.
- Cabe en GPU de consumo: si, siempre que la GPU y el sistema tengan capacidad para la carga combinada de XL y Balt-v2-shared; no se garantiza en tarjetas de 24 GB como la RTX 4090 sin descarga a RAM/disco.
- Opciones de despliegue: Sync-Strata v0.3.0 o superior (fork de Strata). No es compatible con llama.cpp, Ollama, TGI ni con Strata original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sync-strata/Balt-v2-XL | 95B totales / 7B activos (segun nombre del base) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere Balt-v2-shared y Sync-Strata |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (segun nombre) | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo base, pesos sin cuantizar) |
| Paquetes Balt-v2 S, M y L | no disponible | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face; comparten Balt-v2-shared |

El modelo base es la alternativa directa; S, M y L son variantes del mismo autor con distinto nivel de compresion y comparten el repositorio de piezas comunes. No hay datos de benchmarks para comparar calidad entre ellos.

## Limitaciones y advertencias

- Formato propietario FITQ v2.0.0: no se puede cargar en llama.cpp, Ollama ni Strata original; solo funciona con Sync-Strata v0.3.0 o posterior.
- Dependencia obligatoria de otro repositorio (sync-strata/Balt-v2-shared); el pack de XL por si solo esta incompleto.
- Consumo de recursos alto: 64 GB de RAM recomendados y 45,10 GB solo para los expertos.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con aviso de atribucion exigido (`2026 - Mistral`). Las condiciones concretas de uso comercial, redistribucion y restricciones no estan detalladas en la informacion disponible; es necesario revisar `LICENSE-Mistral-5-Ecosystem-Open-Weight.md` antes de usarlo en produccion.
- Cuantizacion a 4,00 bpw: existe perdida de calidad esperada frente al modelo base en BF16; no se aportan evaluaciones que la cuantifiquen.
- Riesgo de alucinacion y sesgos: no se documentan caracteristicas del modelo base, por lo que no se pueden evaluar desde esta ficha.
- Idiomas y longitud de contexto: no disponibles; hay que consultar la ficha del modelo base.
- Proyecto sin traccion visible: 0 descargas y 0 "likes" en el momento de la consulta; el soporte de la comunidad y la vigencia del runtime son riesgos operativos.
- Requiere confiar en el runtime de terceros (fork de Strata, licencia MIT) y en los perfiles de expertos publicados por el autor.
- No hay ningun dato de latencia, throughput ni benchmarks, por lo que no se puede validar la afirmacion de inferencia en un unico GPU de consumo sin pruebas propias.

## Enlaces

- Repositorio del modelo: https://huggingface.co/sync-strata/Balt-v2-XL
- Repositorio complementario obligatorio: https://huggingface.co/sync-strata/Balt-v2-shared
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Strata original: https://github.com/Niko1221/Strata
- Licencia: https://huggingface.co/sync-strata/Balt-v2-XL/blob/main/LICENSE-Mistral-5-Ecosystem-Open-Weight.md
- Checksums: https://huggingface.co/sync-strata/Balt-v2-XL/blob/main/SHA256SUMS.txt
