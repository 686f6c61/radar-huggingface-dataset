# Thepagan/Qwen4-35B-A3B-Rebel-Think-RY-4Bit-mlx

## Resumen

Qwen4-35B-A3B-Rebel-Think-RY-4Bit-mlx es una cuantizacion a 4 bits en formato MLX del modelo richardyoung/Qwen4-35B-A3B-Rebel-Think, un ablacion de investigacion derivado de Qwen/Qwen4-35B-A3B. El modelo base emplea una arquitectura hibrida MoE (mixture-of-experts) con atencion dispersa y atencion linear, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, y acepta entrada de texto e imagen.

El proposito del modelo original Rebel-Think es reducir el comportamiento de rechazo (refusal) mediante la edicion de menos del 1% de los pesos de los expertos, manteniendo la capacidad general. Esta version concreta, publicada por el usuario Thepagan, repaqueta esos pesos en cuantizacion afin de 4 bits (tamano de grupo 64) para su ejecucion local en Apple Silicon con runtimes basados en MLX.

Es relevante ahora porque permite ejecutar un modelo MoE de 35.000 millones de parametros en equipos Apple con memoria unificada de 64 GB o superior, algo inviable en bf16, y porque la comunidad de investigacion sobre seguridad puede experimentar localmente con un modelo de guardarrailes reducidos sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated-DeltaNet + Qwen Sparse Attention (atencion dispersa y linear), con vision encoder |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit affine, group size 64 (aproximadamente 4,6 bits por peso); router (mlp.gate) y vision encoder en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 con restricciones de uso OpenRAIL++ heredadas del repositorio fuente |
| Formato de pesos | MLX safetensors (aproximadamente 30 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion linear (Gated-DeltaNet) con capas de Qwen Sparse Attention en una arquitectura MoE dispersa, con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El modelo acepta texto e imagen como entrada. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante Rebel-Think se obtuvo mediante una ablacion de edicion de expertos sobre el modelo base, modificando menos del 1% de los pesos de los expertos con el objetivo explicito de reducir las trayectorias de rechazo. Segun las cifras auditadas del autor original, el modelo alcanza una tasa de rechazo del 2,0% global y del 1,2% con el modo de razonamiento activado, con un coste de capacidad pequeno frente al base sin modificar.

Esta cuantizacion concreta anade tres cambios respecto al modelo fuente: cuantizacion afin de 4 bits (con error de cuantizacion no despreciable), eliminacion de la cabeza MTP (multi-token prediction), lo que desactiva la decodificacion especulativa pero no reduce capacidad, y eliminacion del soporte de entrada de video (se mantienen texto e imagen unica). Tambien se normaliza el campo `layer_types` de `config.json` de `indexed_attention` a `full_attention` por compatibilidad con parsers que no reconocen el alias.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento configurable (reasoning effort alto por defecto, ajustable a bajo o desactivable mediante la plantilla de chat).
- Entrada de imagen unica junto con texto (pipeline image-text-to-text); el video no esta soportado en esta conversion.
- Capacidad de codigo y matematicas heredada del modelo base Qwen4-35B-A3B, sin datos especificos de evaluacion en esta conversion.
- Comportamiento de rechazo reducido de forma deliberada (tasa del 2,0% global y 1,2% con razonamiento activado segun el modelo fuente en bf16).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el modelo permite medir tasas de refusal y estudiar que prompts activan o evitan los guardarrailes, ejecutandose localmente en un Mac con 64 GB o mas de memoria unificada.
- Red-team y experimentacion de seguridad local: investigadores pueden probar ataques y sondear robustez de guardarrailes en hardware propio, sin enviar prompts sensibles a servicios externos.
- Evaluacion del efecto de la cuantizacion en el comportamiento: comparar esta version 4-bit con el modelo fuente en bf16 permite cuantificar como la cuantizacion desplaza la frontera de rechazo y degrada casos limite.
- Desarrollo de pipelines de vision-lenguaje en local: la entrada de imagen unica permite prototipar tareas de descripcion de imagenes y respuesta visual en Apple Silicon con MLX.
- Experimentos academicos reproducibles: la model card recomienda fijar commit y temperatura 0 para replicar evaluaciones, lo que encaja en estudios con requisitos de reproducibilidad.
- Pruebas de integracion con runtimes MLX: sirve para validar el soporte de la arquitectura `qwen4_exp` en `mlx-lm`, oMLX y LM Studio antes de que llegue a una release estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint. El autor indica explicitamente que no se ejecutaron evaluaciones sobre esta cuantizacion; las cifras del modelo fuente (tasa de rechazo del 2,0% global y 1,2% con razonamiento) corresponden a pesos bf16 y no son transferibles sin medir este checkpoint.

## Requisitos de hardware

- VRAM/memoria: presupuesto de aproximadamente 41 GB de memoria unificada para servir el modelo; los pesos ocupan aproximadamente 30 GiB en disco. La conversion 4-bit del base sin modificar publicada por mlx-community alcanzo un pico de unos 33 GB en una prueba corta con imagen en un M3 Ultra. La longitud de contexto y el batching aumentan este consumo.
- GPU recomendadas: Apple Silicon con memoria unificada; los Mac de 64 GB son comodos, los de 32 GB no son suficientes. No hay soporte para GPU NVIDIA en este formato MLX.
- Cabe en GPU consumer: si, en Mac con 64 GB o mas de memoria unificada (M2/M3/M4 Max o Ultra).
- Opciones de despliegue: `mlx-lm` (requiere la rama del PR #2141, commit fijado `9e1accb77`), oMLX (copiando el directorio a `~/.omlx/models/`), LM Studio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Thepagan/Qwen4-35B-A3B-Rebel-Think-RY-4Bit-mlx | 35B totales / ~3B activos | No disponible | Apache-2.0 + OpenRAIL++ | MLX 4-bit | Cuantizacion 4-bit del Rebel-Think, sin cabeza MTP, sin video |
| richardyoung/Qwen4-35B-A3B-Rebel-Think | 35B totales / ~3B activos | No disponible | Apache-2.0 + OpenRAIL++ | Safetensors bf16 | Modelo fuente; tasa de rechazo auditada del 2,0% (1,2% con razonamiento) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Apache-2.0 | Safetensors | Modelo base sin edicion de expertos; guardarrailes estandar |
| Conversion 4-bit de mlx-community del base | 35B totales / ~3B activos | No disponible | Apache-2.0 | MLX 4-bit | Referencia del recetario de conversion (router/vision en bf16, sin MTP) |

## Limitaciones y advertencias

- Modelo de investigacion con guardarrailes reducidos: responde a prompts que los modelos convencionales rechazan. No debe desplegarse sin supervision hacia usuarios finales ni sustituir al modelo base en aplicaciones donde los guardarrailes importan.
- Error de cuantizacion: la cuantizacion afin de 4 bits no es sin perdidas; cabe esperar degradacion medible en casos limite y posible desplazamiento de la frontera de rechazo respecto a bf16. Las cifras del modelo fuente no son validas para este checkpoint.
- Sin cabeza MTP: la decodificacion especulativa no esta disponible en esta conversion.
- Sin soporte de video: solo texto e imagen unica.
- Idiomas soportados y contexto maximo no disponibles en la informacion proporcionada.
- Licencia: Apache-2.0 para los pesos, con las restricciones de uso OpenRAIL++ del repositorio fuente adjuntas y heredadas; la licencia base prevalece en caso de conflicto. Revisar `LICENSE_OpenRAIL++.md` del repositorio fuente antes de uso comercial.
- Requiere la rama no estable de `mlx-lm` (PR #2141), lo que implica riesgo de incompatibilidad con versiones futuras.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sin benchmarks publicados sobre este checkpoint; cualquier afirmacion de rendimiento exige evaluacion propia a temperatura 0 contra un commit fijado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thepagan/Qwen4-35B-A3B-Rebel-Think-RY-4Bit-mlx
- Modelo fuente Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm con soporte `qwen4_exp`: https://github.com/ml-explore/mlx-lm/pull/2141
- Issue de oMLX sobre el alias `indexed_attention`: https://github.com/jundot/omlx/issues/6176
