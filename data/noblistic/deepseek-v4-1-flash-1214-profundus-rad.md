# Noblistic/DeepSeek-V4.1-Flash-1214-Profundus-RAD

## Resumen

Profundus Native 1.1 (build 307b) es un contenedor nativo en formato RAD2 del modelo DeepSeek-V4.1-Flash-1214 (checkpoint del 14 de diciembre de 2026), empaquetado por el autor Noblistic para el motor de inferencia Radiance (C++/HIP) sobre GPU AMD RDNA4 (gfx1201). Es un modelo multimodal de arquitectura MoE dispersa con 763.000 millones de parametros totales y aproximadamente 32.000 millones activos, con torre de vision nativa y un drafter DSpark de 3 capas para decodificacion especulativa.

El proposito del contenedor no es reentrenar ni re-cuantizar el modelo, sino ofrecer los pesos "tal cual" se almacenan en el checkpoint (FP8 E4M3 con escalas E8M0 en el tronco denso y MXFP4 en los expertos enrutados) para ejecutarlos en hardware AMD de consumo profesional con configuraciones tensor-parallel TP4 y TP2. Resulta relevante porque cubre un hueco habitual en el ecosistema open source: la mayoria de los despliegues de modelos MoE frontera asumen CUDA, mientras que este contenedor habilita inferencia a 512.000 tokens de contexto sobre 4x Radeon AI PRO R9700 de 32 GB con 256 GB de RAM de host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa: MLA dispersa de 40 capas + 384 expertos con top-6 enrutados y 1 compartido, tabla Engram, torre de vision nativa |
| Parametros totales | 763B |
| Parametros activos | ~32B |
| Longitud de contexto | 512.000 tokens (YaRN x16 incluido en los pesos); config de referencia con `max-model-len: 500000` |
| Tipos de cuantizacion | Nativa, sin re-cuantizar: FP8 E4M3 con escalas E8M0 (bloques 32x32) en tronco, atencion y expertos compartidos; MXFP4 (`fp4_e2m1`, escalas de grupo 32) en expertos enrutados; tabla Engram en E4M3 con escalas de grupo 32; embeddings, cabeza, normas, router, indexer y compresor en BF16/F32; KV cache en FP8 E4M3 |
| Idiomas soportados | No disponible |
| Licencia | MIT (contenedor y modelo base); el codigo fuente del motor Radiance es Apache-2.0 |
| Formato de pesos | RAD2 (contenedor nativo `.rad`), archivo `Profundus-v1-native.rad` de 475,25 GiB (510.299.095.040 bytes); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base combina atencion MLA dispersa de 40 capas con un MoE de 384 expertos por capa (top-6 enrutados mas uno compartido). Los pesos se sirven tal como los almacena el checkpoint: 33.008 de los 33.010 pesos se conservan sin tocar, y las dos reglas de la receta de conversion solo fuerzan a f32 el producto exacto de las dos puertas Engram (`blk.1.engram_gate.weight` y `blk.14.engram_gate.weight`). No hay re-cuantizacion IQ1 ni q6_K/IQ8R ni conversiones con perdida adicionales.

La innovacion principal es la tabla Engram, de 188,83 GiB (768.022.850 x 256 filas en codigos E4M3 mas escalas E8M0 de grupo 32), que se transmite desde NVMe local y nunca se cuantiza. Sobre esa base, el contenedor incorpora un drafter DSpark de 3 capas con block size 5, 128 expertos MXFP4 enrutados top-3 y Markov de rango 256, con profundidad adaptativa 1-2 y verificacion por recorrido, para decodificacion especulativa. La torre de vision ocupa 0,90 GiB en BF16 y reside en RAM de host compartida entre rangos de tensor-parallel, con cache de imagenes entre turnos. La build 307b del motor anade la fusion de operaciones del ViT de DeepSeek-V4.1, la correccion de orden del cuantizador MXFP4 de entrada a expertos y la gestion dinamica de slabs de expertos. No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de larga duracion, con ventana efectiva de hasta 512.000 tokens.
- Comprension de imagenes y texto (pipeline `image-text-to-text`) mediante torre de vision nativa, con cache de imagenes entre turnos.
- Codigo y matematicas: el MoE de 384 expertos con ~32B activos esta orientado a cargas de trabajo intensivas en razonamiento y programacion.
- Decodificacion especulativa integrada mediante drafter DSpark (block size 5, profundidad adaptativa 1-2).
- Ahorro de memoria mediante MLA dispersa y KV cache en FP8 E4M3, cuantizacion sellada por arquitectura para DeepSeek-V4.1.
- Soporte de tool calling y de agentes multi-paso: no disponible (no se declara en la informacion proporcionada).
- Capacidades multilingues: no disponible.
- Mode de razonamiento extendido con etiquetas think: no disponible en la documentacion consultada.
- Optimizacion de prompt compartido mediante cache de prefijos (4 GiB reservados en la configuracion de referencia).

## Casos de uso

- Analisis de documentos extensos y repositorios completos: con 512.000 tokens de contexto y KV cache en FP8, se pueden procesar bases de codigo o expedientes enteros en una sola pasada sin troceado semantico, evitando perdida de coherencia entre fragmentos.
- Asistente de programacion de gran contexto sobre GPU AMD: el modelo analiza ficheros de proyecto, genera parches y explica cambios con la torre de vision para diagramas de arquitectura, ejecutandose en Radeon AI PRO R9700 sin depender de CUDA.
- Atencion al cliente multimodal: gestiona conversaciones de varios turnos con contexto largo y, gracias a la cache de imagenes entre turnos de la build 307b, el cliente puede subir capturas o fotos de producto y referirse a ellas en turnos posteriores.
- Revision de documentacion tecnica con imagenes: extraccion conjunta de texto y graficos para informes de ingenieria, validacion de esquemas y comprobacion cruzada de tablas y figuras, todo en un pipeline `image-text-to-text`.
- Investigacion en evaluacion de cuantizacion nativa: el contenedor sirve los pesos sin re-cuantizar, por lo que es util como referencia para medir el impacto de FP8, MXFP4 y KV cache FP8 frente al checkpoint original en BF16.
- Servidor de inferencia on-premise con soberania de hardware: despliegue con Radiance en un nodo de 4 GPU AMD y 256 GB de RAM, con la tabla Engram en NVMe, apto para entornos que no quieren depender de NVIDIA ni de API externas.
- Agentes y pipelines de razonamiento con prefijos largos repetidos: la cache de prefijos reservada de 4 GiB reduce el coste de prefill cuando muchas peticiones comparten el mismo prompt de sistema o contexto documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La build si documenta validaciones del motor (no del modelo): 238/238 pruebas de host superadas, 4/4 pruebas especificas de dashboard y un selftest de GPU con 677 comprobaciones correctas y 0 fallos.

## Requisitos de hardware

- TP4 (forma de referencia): 4x AMD Radeon AI PRO R9700 de 32 GB (gfx1201), 128 GB de VRAM totales y 256 GB de RAM de host (247 GiB utiles en el equipo del autor).
- TP2: configuracion soportada, con 2 GPU RDNA4; el reparto de memoria concreta no se detalla en la informacion disponible.
- Presupuesto de memoria con la configuracion base de la build 307b: `host-pool-mib: 204752` y `prefix-cache-mib: 4096`; en el arranque se observan 21,42 GiB en VRAM, 51,99 GiB en el pool de host y 0 B sobre el contenedor en disco, con 291-328 slots de slab moviles.
- La tabla Engram (188,83 GiB) se transmite desde NVMe local, por lo que se necesita almacenamiento rapido y de capacidad suficiente.
- No cabe en GPU de consumo con menos de 32 GB por tarjeta ni en configuraciones de una sola GPU; la VRAM minima por GPU en TP4 es de 32 GB.
- Opciones de despliegue: motor Radiance en imagen `localhost/radiance-prod:v307b-ds41-20261226` con ABI de plugins 54 y objetivo GPU gfx1201. El contenedor RAD2 no es compatible con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion nativa | Motor y hardware | Licencia |
|---|---|---|---|---|---|
| Profundus Native 1.1 (este contenedor) | 763B totales, ~32B activos | 512.000 | FP8 E4M3 + MXFP4 + KV FP8 | Radiance (HIP), AMD RDNA4 gfx1201 | MIT |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (checkpoint original) | 763B totales, ~32B activos | 512.000 | Formato nativo DeepSeek | Distribucion original sin empaquetado para AMD | MIT |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible no documenta modelos comparables de otros proveedores con los que contrastar rendimiento o licencia.

## Limitaciones y advertencias

- Almacenamiento y hardware muy especificos: el contenedor pesa 475,25 GiB en disco, requiere almacenamiento NVMe para la tabla Engram y GPUs AMD gfx1201; no es portable a CUDA con el motor documentado.
- El proceso de prefill aparece truncado en la model card y no se publica throughput ni latencia; hay que validar el rendimiento en el hardware propio antes de planificar capacidad.
- Riesgo de alucinacion: no existe informacion sobre tasas de alucinacion ni sobre evaluaciones de seguridad del modelo base.
- Idiomas soportados y calidad multilingue: no disponibles; conviene verificar el comportamiento en castellano antes de uso en produccion.
- No hay datos publicados sobre sesgos conocidos, datasets de entrenamiento ni alineacion (RLHF/DPO), por lo que no se puede auditar el origen de los datos.
- Maximo practico de 500.000 tokens en la configuracion de referencia frente a los 512.000 soportados por los pesos: hay un margen de reserva que no conviene forzar.
- Licencia MIT en el modelo y contenedor, pero el codigo del motor Radiance es Apache-2.0; revisar las obligaciones de atribucion al redistribuir.
- El aviso de la model card pide a los agentes leer el README antes de servir y validar la configuracion con `radiance --config <file> --check`; no copiar flags de memoria probablemente desactualizadas.
- Las builds anteriores (v305, v304, v303 beta y v300) existen para rollback, pero el contenedor de pesos no ha cambiado: cualquier regresion seria del motor, no de los pesos.

## Enlaces

- Pagina de Hugging Face del modelo: https://huggingface.co/Noblistic/DeepSeek-V4.1-Flash-1214-Profundus-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Notas de version de Profundus Native 1.1, build 307b: https://git.stilldeadco.de/Volteritas/blinding_radiance/src/tag/prod/v307b-20261226/docs/releases/ds41-2.13.0-v307b-release-notes.md
- Notas de version espejo en el repositorio: `RELEASE_NOTES.md` dentro del propio repositorio de Hugging Face
