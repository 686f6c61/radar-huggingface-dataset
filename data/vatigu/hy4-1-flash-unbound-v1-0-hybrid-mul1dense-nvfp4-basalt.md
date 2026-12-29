# Vatigu/Hy4.1-flash-Unbound-v1.0-HYBRID-MUL1dense-NVFP4-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0 HYBRID-MUL1dense-NVFP4-Basalt es un empaquetado cuantizado en un unico archivo `.basalt` del modelo `nokeepai/Hy4.1-flash-Unbound-v1.0`, una version abliterada y sin censura de `tencent/Hy4.1-flash` realizada por nokeep labs. El modelo subyacente es un MoE multimodal de aproximadamente 220.000 millones de parametros totales y 11.300 millones activos, complementado con un modulo Engram de 63.500 millones de parametros y un codificador de vision SigLIP2, con capacidad de procesamiento de texto e imagen a texto.

Lo relevante de este repositorio no es el modelo en si, sino la mezcla de formatos de cuantizacion: los expertos enrutados (41 capas x 512 expertos) se mantienen en NVFP4 sin modificar, mientras que 430 tensores densos se convierten a EXL3 `mul1` de 8 bits por peso (tipo 240). El pack tambien incluye un borrador especulativo DFly2.1. El resultado es un archivo de 158.429.524.937 bytes (147,55 GiB) con una huella cargada de 85,1 GiB, orientado a inferencia de alta velocidad de prefill en hardware Blackwell con el motor basalt.

El modelo se publica bajo licencia `tencent-hy-license` (categorizada como "other") y soporta los idiomas ingles y chino. Su orientacion "uncensored/abliterated", la etiqueta `nsfw` y `not-for-all-audiences` lo situan en un nicho muy concreto de uso creativo y de rol sin filtros de seguridad aplicados por el desarrollador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (hibrido denso + expertos enrutados) con modulo Engram y vision SigLIP2; borrador especulativo DFly2.1 |
| Parametros totales | ~220B (MoE) + ~63,5B (Engram), segun la model card del modelo base |
| Parametros activos | ~11,3B |
| Longitud de contexto | No disponible en la informacion proporcionada (la configuracion de KV cache menciona pools de hasta 4M tokens) |
| Tipos de cuantizacion | Expertos enrutados NVFP4 (tipo 40, layout v6); 430 tensores densos EXL3 `mul1` 8 bpw (tipo 240); densos restantes Q8_0; Engram en F8_E4M3 nativo; `lm_head` en BF16 (convertido a Q8_0 al cargar); KV cache en fp8 o nvfp4 segun configuracion |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | `tencent-hy-license` (other) |
| Formato de pesos | `.basalt` (single-file pack, motor basalt) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal que combina un tronco transformer con expertos enrutados（41 capas x 512 expertos), un modulo Engram de gran tamano (63,36 GB de pesos en F8_E4M3) y un codificador de vision SigLIP2 integrado via `mmproj`. La abliteracion y la eliminacion de censura fueron realizadas por nokeep labs sobre la version BF16; este repositorio no afirma ningun merito en ese proceso y solo ejecuta la cuantizacion y el reempaquetado.

El proceso de construccion parte del BF16 de `nokeepai/Hy4.1-flash-Unbound-v1.0`, exporta un GGUF de texto de 14,9 GiB (1256 tensores) y un mmproj de 1,0 GiB (441 tensores) con llama.cpp, genera un pack NVFP4 base con `basalt convert.py`, convierte densos a EXL3 `mul1` 8 bpw con exllamav3 1.7.5 y ensambla la mezcla final sustituyendo los bytes Q8_0 de los 430 tensores densos (5,90 GB descartados). La verificacion reporta NMSE medio frente al BF16 maestro de 3,25e-5 (maximo 3,77e-5) y coseno >= 0,999981 en 13 tensores muestreados; la paridad de kernel en decodificacion `dense_mul1` arroja un rel_rms de 2,2-2,5e-7.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y modo "thinking" (etiquetas think) para tareas de razonamiento многопaso.
- Generacion y comprension de codigo, con soporte de tool calling y function calling.
- Capacidad multimodal de imagen a texto mediante el proyector SigLIP2.
- Escritura creativa y roleplay, sin las restricciones de seguridad del modelo original (abliterated, sin censura declarada).
- Soporte para agentes y razonamiento multi-paso mediante tool calling.
- Decodificacion especulativa incluida mediante el borrador DFly2.1 empaquetado en el mismo archivo.

## Casos de uso

- Atencion al cliente automatizada en chino e ingles: el modelo gestiona conversaciones multi-turno con una ventana de KV configurable hasta pools de 4M tokens (21,62 GiB en nvfp4 frente a 32,36 GiB en fp8), adecuado para historiales largos de soporte.
- Generacion de codigo en produccion: el soporte de tool calling y el rendimiento de 97,0% en HumanEval-164 (159/164) lo hacen viable en pipelines de asistencia de codigo y automatizacion de CI/CD.
- Agentes autonomos con acceso a herramientas: el modo de razonamiento con etiquetas think y el tool calling permiten cadenas de acciones multi-paso sobre APIs y sistemas externos.
- Analisis de imagenes con descripcion textual: integracion del codificador SigLIP2 para tareas de image-text-to-text, como extraccion de informacion de capturas o documentos escaneados.
- Escritura creativa y roleplay sin filtros: dirigido a usuarios que necesitan narrativa o personajes sin las restricciones de alineacion del modelo original, con advertencia de la etiqueta `nsfw`.
- Investigacion sobre abliteracion y cuantizacion: el pack sirve como referencia reproducible de mezcla NVFP4 + EXL3 con verificacion de NMSE y paridad de kernel documentada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| HumanEval-164 | 159/164 = 97,0% |
| Prefill 8k (kv fp8) | 4800 t/s |
| Prefill 32k (kv fp8) | 6729 t/s |
| Prefill 128k (kv fp8) | 6608 t/s |
| NMSE vs BF16 maestro (13 tensores) | media 3,25e-5, maximo 3,77e-5 |
| Coseno vs BF16 maestro | >= 0,999981 |
| Paridad kernel dense_mul1 (decode) | rel_rms 2,2-2,5e-7 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Huella cargada: 85,1 GiB (84,7 GiB en cuda0 + 0,4 GiB en RAM), segun la medicion del autor.
- GPU objetivo de las mediciones: una RTX PRO 6000 Blackwell (la model card se corta en la descripcion del hardware); no se dispone de datos para A100, H100 o RTX 4090.
- No cabe en GPU de consumo de 24 GB en esta configuracion; requiere al menos 85 GiB de VRAM util o descarga a RAM/offload parcial no documentada.
- Motor de despliegue: basalt, en el commit `e0ddfca7e` como minimo.
- Prefill medido: 4800 t/s a 8k, 6729 t/s a 32k y 6608 t/s a 128k (kv fp8).
- No se han publicado datos de latencia de decodificacion ni throughput de generacion en la informacion disponible.
- Alternativa de menor huella: el pack hermano `FULLMUL1-8bpw-dense-EXL3-3.5bpw-DFly2.1-Basalt`, con 68,16 GiB cargados y prefill mas lento (4356/5245/5188 t/s).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Huella cargada | Prefill 8k/32k/128k | HumanEval-164 | Licencia |
|---|---|---|---|---|---|---|
| HYBRID-MUL1dense-NVFP4 (este) | ~220B total / ~11,3B activos | NVFP4 expertos + EXL3 8bpw densos | 85,1 GiB | 4800 / 6729 / 6608 t/s | 97,0% | tencent-hy-license |
| FULLMUL1-8bpw-dense-EXL3-3.5bpw | ~220B total / ~11,3B activos | EXL3 3,5bpw expertos + EXL3 8bpw densos | 68,16 GiB | 4356 / 5245 / 5188 t/s | no ejecutado | tencent-hy-license |
| `nokeepai/Hy4.1-flash-Unbound-v1.0` (BF16) | ~220B total / ~11,3B activos | BF16 | no disponible | no disponible | no disponible | tencent-hy-license |
| `tencent/Hy4.1-flash` (modelo original) | ~220B total / ~11,3B activos | BF16 | no disponible | no disponible | no disponible | tencent-hy-license |

No se dispone de datos de benchmarks comparativos con otros MoE de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterado y calificado como `uncensored` / `not-for-all-audiences`: puede generar contenido sensible, sexual o danino sin las salvaguardas del modelo original; los responsables del despliegue deben aplicar sus propias politicas.
- La licencia `tencent-hy-license` ("other") impone restricciones de uso comercial que no se detallan en la informacion proporcionada; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Solo se declaran soporte para ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion propio de los modelos de lenguaje; la abliteracion puede degradar la coherencia y la adherencia a instructivos.
- Requiere hardware Blackwell y el motor basalt en un commit concreto (`e0ddfca7e`): no es desplegable con vLLM, llama.cpp ni Ollama en esta forma empaquetada.
- La huella de 85,1 GiB impide su uso en GPU de consumo; no hay datos de offload documentados.
- Las mediciones proceden del autor y de una unica GPU; no hay validacion independiente.
- El proceso de cuantizacion usa herramientas locales del autor no incluidas en el repositorio, lo que limita la reproducibilidad completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vatigu/Hy4.1-flash-Unbound-v1.0-HYBRID-MUL1dense-NVFP4-Basalt
- Modelo base (abliterado): https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Pack hermano FULLMUL1-8bpw-dense-EXL3-3.5bpw: https://huggingface.co/Vatigu/Hy4.1-flash-Unbound-v1.0-FULLMUL1-8bpw-dense-EXL3-3.5bpw-DFly2.1-Basalt
- nokeep labs: https://nokeep.ai
- Modelo original de Tencent: `tencent/Hy4.1-flash` (referenciado en la model card; sin enlace directo en la informacion proporcionada)
