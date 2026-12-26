# wrldsuksgo2mars/Hy4.1-flash-FITQ2-K4

## Resumen

Hy4.1-flash-FITQ2-K4 es una cuantificacion del modelo multimodal tencent/Hy4.1-flash realizada por el usuario wrldsuksgo2mars, publicada el 25 de diciembre de 2026. Emplea el formato de codificacion FITQ 2.0 con una asignacion fija de bits: 4 bits por peso para todos los expertos enrutados y 6 bits para el nucleo denso, lo que da una media global de 4,08 bits por peso sobre las matrices codificadas. El paquete pesa 210,62 GB repartidos en 27 ficheros safetensors, de los cuales 126,72 GB corresponden a las tablas Engram, que se conservan en BF16 sin redondeo.

El modelo base es un Mixture-of-Experts con 85.492.676.329 parametros totales segun los metadatos del Hub, orientado a tareas image-text-to-text y conversacionales. La cuantificacion esta construida especificamente para el runtime CuteAFD: ni Transformers ni vLLM pueden cargar este repositorio, por lo que solo es utilizable con una build de desarrollo de la rama `dev` de CuteAFD posterior al 26 de diciembre de 2026. El autor recomienda en su lugar la variante Hy4.1-flash-FITQ2-4bpw, algo mas pequena y mas cercana al original en la mayoria de sus pruebas.

Su relevancia es acotada pero tecnica: documenta con detalle un esquema de cuantificacion a 4 bits uniforme por experto, con verificaciones de integridad (65.113 sumas de comprobacion correctas) y mediciones de divergencia KL frente al modelo original. Es un artefacto de investigacion para evaluar cuantizacion de MoE de gran tamano, no un paquete listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con 42 capas de atencion y 41 capas de expertos enrutados (512 expertos por capa); incluye torre de vision, indexer y drafter DFly |
| Parametros totales | 85.492.676.329 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor indica espacio para 1,20 millones de tokens en la cache KV en una GPU de 96 GB, pero no se especifica la ventana oficial del modelo) |
| Tipos de cuantizacion | FITQ 2.0: `fq4` (4 bits) en expertos enrutados, `fq6` (6 bits) en el nucleo denso y expertos compartidos, BF16 en embeddings, `lm_head`, `kv_a_proj_with_mqa`, tablas Engram y tensores pequenos; media de 4,08 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license |
| Formato de pesos | safetensors (27 ficheros, 210,62 GB totales; 126,72 GB en tablas Engram sin cambios) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con dos tipos de capas diferenciadas: 42 capas de atencion cuyos proyectores (`q_a_proj`, `q_b_proj`, `kv_proj`, `linear_gate`, `o_proj`, 210 matrices en total) se codifican en `fq6`, y 41 capas de expertos enrutados con 512 expertos cada una, donde gate, up y down se almacenan por separado (62.976 matrices) en `fq4`. Los expertos compartidos y los `routed_expert_down_proj` / `routed_expert_up_proj` de las capas 1 a 41 (205 matrices) van en `fq6`, al igual que el MLP denso de la capa 0 (3 matrices). `kv_a_proj_with_mqa`, `lm_head` y los embeddings de tokens permanecen en BF16 como en el modelo fuente.

La cuantificacion se genero con el conversor `quantization/mcq` de CuteAFD y el codificador FITQ 2.0 de un fork de GPTQModel mantenido por el autor, no con el conversor propio de FITQ. La calibracion uso el dataset agentic-quant-panel-v5, con 2.322 textos y 1.952.809 tokens, calibrando cada capa sobre las activaciones del modelo original. Todas las 1.468 matrices no codificadas son identicas byte a byte a las del modelo fuente. No hay informacion en la model card sobre el numero de tokens de preentrenamiento del modelo base, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con el modelo base tencent/Hy4.1-flash.
- Entrada multimodal image-text-to-text, segun el `pipeline_tag` del repositorio; el autor advierte que la entrada de imagen no se ha probado en esta cuantificacion.
- Razonamiento con drafter DFly para decodificacion especulativa: en la prueba del autor, 46,2% de los tokens propuestos fueron aceptados y 8 textos de 256 tokens a temperatura 0 produjeron la misma salida con y sin drafter.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada, aunque el dataset de calibracion se denomina agentic-quant-panel-v5.
- Capacidades multilingues: no disponible.
- No se documentan modos especiales como thinking mode, vision activada o audio.

## Casos de uso

- Evaluacion experimental de cuantizacion de MoE: el paquete permite comparar una asignacion uniforme de 4 bits por experto frente a asignaciones adaptativas como las de Hy4.1-flash-FITQ2-4bpw, midiendo divergencia KL y coincidencia de primera eleccion frente al modelo original en el runtime CuteAFD.
- Investigacion en runtime CuteAFD: sirve para validar builds de desarrollo de la rama `dev` del 26 de diciembre de 2026 o posteriores, incluyendo la verificacion de carga de 27 safetensors con suma de comprobacion mediante `fitq verify`.
- Pruebas de decodificacion especulativa: el drafter DFly incluido permite medir tasas de aceptacion (46,2% en la prueba publicada) y comparar latencia con y sin el en una GPU de 96 GB.
- Benchmarking de memoria y cache KV: con 96.912 MiB ocupados en una RTX PRO 6000 se puede estudiar el comportamiento de la cache KV con ventanas de hasta 1,20 millones de tokens.
- Estudio de la sensibilidad por capa: al fijar todos los expertos a `fq4`, el paquete aita a medir el impacto de no subir bits en capas concretas (el autor observa que `main` de 4bpw sube las capas 1 a 3 a 2 bits y obtiene menor error).
- Linea base de comparacion en articulos tecnicos: las tablas de KL en prefill y decode con 35 ventanas de 512 posiciones aportan cifras reproducibles para comparar metodos de cuantizacion de modelos de 85.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de divergencia frente al modelo original en F32:

En CuteAFD, una RTX PRO 6000, KL media y porcentaje de posiciones con la misma primera eleccion que el original:

| Texto | Paso | Posiciones | Este paquete | `main` | `fitq-allocation` |
|---|---|---:|---:|---:|---:|
| Respuestas escritas por Hy4.1-flash | Decode | 11.667 | 0,0076 / 96,6% | 0,0058 / 97,0% | 0,0060 / 97,0% |
| Respuestas escritas por Hy4.1-flash | Prefill | 11.549 | 0,0078 / 96,6% | 0,0058 / 97,1% | 0,0061 / 97,0% |
| Texto solo dado al modelo | Decode | 6.253 | 0,40 / 88,1% | 0,44 / 88,2% | 0,46 / 87,8% |
| Texto solo dado al modelo | Prefill | 6.371 | 0,32 / 89,0% | 0,34 / 88,8% | 0,35 / 89,1% |

Con el codigo oficial de Transformers en BF16 frente al original en F32 (expertos fijados a los elegidos por el original):

| Conjunto | Posiciones | KL este paquete | KL `main` | KL `fitq-allocation` | Loss este paquete | Loss `main` | Loss `fitq-allocation` | Loss original |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 textos planos sin formato chat | 5.955 | 0,0339 | 0,0251 | 0,0425 | 2,860 | 2,854 | 2,836 | 2,833 |
| Los mismos 10 textos como respuestas | 5.955 | 0,0116 | 0,0052 | 0,0055 | 2,136 | 2,135 | 2,135 | 2,129 |
| 5 respuestas escritas por el modelo | 5.121 | 0,0084 | 0,0033 | 0,0033 | 0,447 | 0,445 | 0,444 | 0,4 |

Codigos FITQ: error relativo mediano frente al original de 0,088 para `fq4` y 0,021 para `fq6` en una muestra de 12 matrices por codigo. El autor advierte que las diferencias frente a 4bpw no pueden atribuirse solo a la asignacion de bits, porque tambien cambian el nucleo, el codificador y la calibracion.

## Requisitos de hardware

- VRAM: el autor reporta 96.912 MiB con drafter y 96.340 MiB sin el en una unica RTX PRO 6000 de 96 GB, con espacio para 1,20 y 1,42 millones de tokens en la cache KV respectivamente.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la unica configuracion probada. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: el paquete de 210,62 GB no cabe en GPUs de consumo como la RTX 4090; las configuraciones de dos tarjetas no se han probado.
- Despliegue: exclusivamente CuteAFD con build de desarrollo de la rama `dev` del 26 de diciembre de 2026 o posterior. Transformers, vLLM y otros runtimes no pueden cargar el repositorio.
- Latencia y throughput: no medidos ("Speed has not been measured").
- Configuracion de prueba: matrices codificadas en INT8, atencion en BF16, cache KV en INT8 y drafter desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-FITQ2-K4 (este) | 85.492.676.329 | no disponible | KL 0,0076 en decode sobre respuestas propias; 4,08 bpw | tencent-hy-license | CuteAFD dev; 27 safetensors, 210,62 GB |
| Hy4.1-flash-FITQ2-4bpw (`main` / `fitq-allocation`) | modelo base identico; 3,94 bpw en `main` | no disponible | KL 0,0058 / 0,0060 en las mismas pruebas | tencent-hy-license | CuteAFD; tamano ligeramente menor |
| tencent/Hy4.1-flash (original) | 85.492.676.329 | no disponible | referencia BF16/F32 | tencent-hy-license | Hugging Face, Transformers y runtimes estandar |

## Limitaciones y advertencias

- Compatibilidad muy restringida: no carga en Transformers ni en vLLM y requiere una build no publicada de CuteAFD; no existe release que pueda cargarlo.
- Solo se ha probado en una GPU de 96 GB; las configuraciones multi-GPU, el modo Sparks y la entrada de imagen no se han verificado.
- No se ha medido velocidad ni latencia, lo que impide estimar rendimiento en produccion.
- Licencia `tencent-hy-license` (categoria `other`): hay que revisar sus terminos antes de cualquier uso comercial, especialmente en un paquete derivado de un modelo de terceros.
- Los datos de calidad muestran una divergencia mayor que la variante 4bpw en las respuestas generadas: 24 de 30 ventanas en decode y 23 de 29 en prefill contra `fitq-allocation`. Las mejoras en texto dado al modelo (9 de 17 ventanas en decode) no constituyen una ventaja clara.
- El autor declara explicitamente que las diferencias frente a 4bpw no se deben solo a la asignacion de bits, porque cambian el nucleo, el codificador y el protocolo de calibracion.
- Riesgo de alucinacion y sesgos: no hay evaluacion publicada en la informacion disponible; al tratarse de un modelo cuantificado a 4 bits, la perdida adicional de precision respecto al original es medible (KL 0,0339 en textos planos).
- Idiomas soportados no disponibles; la calibracion se hizo sobre 2.322 textos de origen y composicion lingüistica no detallada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrldsuksgo2mars/Hy4.1-flash-FITQ2-K4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/0db369642c550cab91645d0c4a6bc1739da2ac0c/LICENSE
- Variante recomendada por el autor: https://huggingface.co/wrldsuksgo2mars/Hy4.1-flash-FITQ2-4bpw
- Runtime CuteAFD: https://github.com/tpurtell/cuteafd
- Conversor de cuantizacion: https://github.com/tpurtell/cuteafd/tree/dev/quantization
- Fork de GPTQModel con el codificador FITQ 2.0: https://github.com/tpurtell/GPTQModel
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v5
