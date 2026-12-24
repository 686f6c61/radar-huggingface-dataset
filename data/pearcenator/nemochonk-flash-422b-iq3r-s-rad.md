# Pearcenator/NemoChonk-Flash-422B-IQ3R-S-RAD

## Resumen
NemoChonk-Flash-422B-IQ3R-S-RAD es un contenedor de cuantizacion de tipo `IQ3R-S` publicado por el usuario Pearcenator sobre el modelo base Mistral 5 Flash Preview (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), un transformer Mixture of Experts de 422,1 mil millones de parametros totales con 24,1 mil millones activos. El trabajo de Packer que aqui se presenta no es un modelo nuevo, sino un empaquetado optimizado para rocm y AMD RDNA4 (`gfx1201`) con formato propietario `.rad` de la libreria Radiance, pensado para servir sincronizacion de pesos en TP4 sobre cuatro GPU R9700 de 32 GB.

El contenedor aplica cuantizacion `IQ3R` en los expertos MoE con doble nivel de cuantizacion (`IQR-V4`, `tcq=16`, `tcq_code=mad`, `fwht128`), combinada con un tronco `IQ8R` rotado, una cabeza LM `output.weight` en int8 sin rotar y vision de 30 capas Pixtral. El autor indica que el repositorio ha sido redirigido a un release posterior sin perdida (`NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD`, 165,60 GiB) y conserva este como referencia sin poda (`176,27 GiB`).

Su relevancia radica en que permite ejecutar un modelo MoE de 422B en 4 tarjetas consumer/pro de 32 GB mediante placement híbrido entre VRAM y DDR4 (`expert_tiered`), aunque con un stack de software especifico (Radiance `v2.10.1`, `RAD_ABI_VERSION` 51) muy poco habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), variante Mistral 5 Flash, con vision Pixtral de 30 capas y cabeza MTP |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 256K por defecto; 1M con `--kv-streaming on` en configuracion de 8 carriles; 131K con 4x 32 GB + 128 GB RAM |
| Tipos de cuantizacion | Expertos `IQ3R` (`IQR-V4`, `tcq=16`, `tcq_code=mad`, `fwht128`, `u4` en bandas de entrada/salida `blk.1..11` y `blk.82..91`, `u3` en capas intermedias `blk.12..81`); tronco `IQ8R` rotado (`group=128` en `gdp_out`); LM head int8 (`group=128`); vision Pixtral incluida |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (license: other) |
| Formato de pesos | `.rad` (contenedor Radiance), fichero unico `nemochonk-flash-422b-iq3r-s.rad` de 176,27 GiB (`189,270,589,440` B) |

Datos adicionales del contenedor: fichero auxiliar `nemochonk-draft-vocab.txt` de 1.720.082 B (vocabulario Tekken v15 de 262.144 tokens, con slice de servicio de 49.152 tokens); SHA-256 del contenedor principal `139fd326e46b6824b2c8accd8fd15d8eab17df59dca89016c173730802e85f9c`; tamano del repositorio 378,5 GB.

## Arquitectura y entrenamiento
El modelo subyacente es un transformer MoE de tipo Mistral 5 Flash con 422,1B de parametros totales y 24,1B activos, cabeza de prediccion multi-token (MTP) y torre visual Pixtral de 30 capas. El pipeline declarado es `image-text-to-text`, lo que implica soporte multimodal imagen-texto ademas del texto estandar. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La aportacion de esta publicacion es exclusivamente de cuantizacion y empaquetado. Los expertos usan cuantizacion `IQ3R` con doble nivel de cuantizacion `IQR-V4` (codigos de 16 niveles, codebook `mad`, transformada FWHT de 128 puntos) y asignacion de precision por bandas: `u4` en las capas de entrada y salida (`blk.1..11` y `blk.82..91`) y `u3` en el rango central (`blk.12..81`). El tronco se cuantiza con `IQ8R` rotado con `group=128` en `gdp_out` para TP4, y la cabeza LM `output.weight` queda en int8 sin rotar con `group=128`. El autor indica que la calibracion de expertos se realizo con Hessian (`EXPCALIB`) contra el oraculo nativo MXFP4. El contenedor usa una sola cohorte de capas (`single-cohort layer-banded`) y un presupuesto medio de 3,52 bpw en texto y 3,59 bpw en total.

Se incluye un shortlist de vocabulario compartido (`nemochonk-draft-vocab.txt`) para decodificacion especulativa con MTP, que reduce ~10,7x las lecturas de la cabeza draft al operar sobre 49.152 filas.

## Capacidades
- Generacion de texto y conversacion multi-turno con prompts largos (ventana de 256K por defecto, hasta 1M en configuracion de 8 carriles con KV streaming).
- Procesamiento de imagenes y texto (`image-text-to-text`) mediante torre Pixtral de 30 capas.
- Soporte de decodificacion especulativa con MTP (`num-speculative-tokens: 3`), con paridad greedy verificada frente a `spec: 0`.
- Perfil de uso con cargas diversas medidas en el benchmark BetterBench 0.6.1: matematicas, JSON, edicion de ficheros, resumen, codigo, razonamiento, chat y prosa.
- Despliegue tensor-parallel TP4 sobre GPU AMD RDNA4 (`gfx1201`), con placement híbrido VRAM y DDR4 (`expert_tiered`).
- No se documenta en la informacion disponible soporte de tool calling, function calling ni modo agente.

## Casos de uso
- Servicio de chat y copiloto con contexto largo en infraestructura AMD: con 256K tokens por defecto y hasta 1M en 8 carriles, el modelo permite sesiones de conversacion con documentacion extensa cargada en contexto sin romper la ventana. El perfil `chat` mide 123,2 tok/s y `summarization` 149,1 tok/s en 4x R9700.
- Edicion de ficheros y tareas de JSON estructurado sobre flujos de trabajo internos: el benchmark registra 153,4 tok/s en `file_edit` y 154,1 tok/s en `json`, lo que lo hace util en tareas de extraccion de datos y modificacion automatizada de documentos estructurados.
- Resolucion de problemas matematicos y razonamiento tecnico: es la carga con mayor rendimiento medido (163,6 tok/s en `math` y 127,3 tok/s en `reasoning`), adecuada para asistencia en analisis cuantitativo.
- Generacion de codigo en entorno de desarrollo: 139,3 tok/s en la categoria `code` con TTFT p50 de 127 ms, dentro de rangos utilizables para autocompletado interactivo.
- Procesamiento multimodal documental: al soportar image-text-to-text con torre Pixtral, el modelo puede consumir paginas escaneadas o capturas junto a texto para tareas de extraccion y resumen.
- Evaluacion e investigacion de tecnicas de cuantizacion y serving en rocm: el contenedor incluye recetas de conversion, plantilla de chat y presets TP4, y se usa como referencia sin poda para comparar con el release `Pruned-IQ3R-GPTQ`.
- Servicio con concurrencia moderada en un nodo de 4x R9700: con `c4` el agregado alcanza 193,2 tok/s y 52,7 tok/s medianos por peticion; con `c8` alcanza 221,8 tok/s y 31,6 tok/s por peticion, apto para despliegues de un equipo.

## Benchmarks y rendimiento
Metricas de calidad declaradas por el autor frente al oraculo nativo MXFP4 de 224,5 GiB (`kld_paired.py`, 16 documentos multi-dominio, vocabulario completo de 262.144 tokens, `tp=4`):

| Metrica | Valor |
|---|---|
| KLD mediana vs oraculo Tier-0 MXFP4 | 0,009472 nats (3,7x por debajo del umbral de calidad de 0,035) |
| KLD media / p99 | 0,015013 / 0,087173 nats (338 posiciones limpias, 0 NaN) |
| Perplejidad (16/16 documentos) | 11,7768 |
| Determinismo greedy TP4 | 300/300 respuestas bit-identicas |
| Paridad de decodificacion especulativa | `num-speculative-tokens: 3` coincide token a token con `spec: 0` |

Rendimiento medido en 4x AMD Radeon AI PRO R9700 (`gfx1201`, 32 GiB GDDR6, PCIe 4.0 x16, 210 W, -70 mV) con BetterBench 0.6.1 (29 prompts en 8 categorias, 2 de calentamiento + 5 pasadas medidas, `temp=1.0`, cache de prefijo fria):

| Metrica (TP4, 4x R9700) | Valor |
|---|---:|
| Decodificacion single-stream (mediana ponderada) | 138,4 tok/s |
| `math` / `json` / `file_edit` / `summarization` | 163,6 / 154,1 / 153,4 / 149,1 tok/s |
| `code` / `reasoning` / `chat` / `prose` | 139,3 / 127,3 / 123,2 / 118,8 tok/s |
| TTFT p50 / update p99 | 127 ms / 22,1 ms |
| Agregado c1 / c4 / c8 / c16 | 118,0 / 193,2 / 221,8 / 218,7 tok/s |
| Decode mediano por peticion c4 / c8 / c16 | 52,7 / 31,6 / 16,1 tok/s |
| Prefill frio 8K / 16K / 32K / 64K (mediana) | 3.112 / 3.097 / 3.174 / 3.405 tok/s |

El release posterior `Pruned-IQ3R-GPTQ-RAD` declara 145,2 tok/s en decode, 4.580 tok/s en prefill 16K y 4,04 GiB/tarjeta de KV en TP4, ademas de 50,0 tok/s con 7,83 GiB/tarjeta de KV en TP2 sobre 192 GiB.

## Requisitos de hardware
- Tamano del contenedor: 176,27 GiB en disco (`189,270,589,440` B), mas 1,7 MB del shortlist `nemochonk-draft-vocab.txt`.
- Configuracion recomendada por el autor: 4x 32 GB R9700 + 256 GB de RAM con `expert_tiered`, sin NVMe; el reparto es aproximadamente 118 GiB de VRAM activa mas ~58 GiB en DDR4 fijada.
- Configuracion minima: 4x 32 GB R9700 + 128 GB de RAM, con contexto limitado a 131K y 0 B de NVMe.
- GPU concretas citadas: AMD Radeon AI PRO R9700 (`gfx1201`, RDNA4, 32 GiB GDDR6) en arreglos de 4 unidades en TP4. No se documentan configuraciones en A100, H100 ni RTX 4090; la informacion disponible no permite afirmar que el contenedor `.rad` sea compatible con CUDA.
- No cabe en GPU consumer de un solo dispositivo: el peso del contenedor excede los 32 GB de una unica tarjeta.
- Stack de despliegue: Radiance `v2.10.1` (`RAD_ABI_VERSION` 51) con `Pearcenator/RadianceTP4-Lab` (los PR [#1](https://github.com/constantix/radiance-nemochonk/pull/1) y [#2](https://github.com/constantix/radiance-nemochonk/pull/2) sobre `constantix/radiance-nemochonk`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Parametros de serving medidos: `tp-wire: exact`, `placement: expert_tiered`, `weights-disk-tier: false`, `host-pool-mib: 81920`, `embedding-placement: ram`, `kv-cache-dtype: fp8`, `expert-split: width`, `shortcut-overlap: off`, `weight-prefetch: off`, `prefill-span: 4`, `num-speculative-tokens: 3`, `draft-vocab-rows: 49152`.
- Latencia y throughput medidos: TTFT p50 de 127 ms, update p99 de 22,1 ms, 138,4 tok/s single-stream y 3.112-3.405 tok/s de prefill frio entre 8K y 64K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-IQ3R-S-RAD (este) | 422,1B totales / 24,1B activos | 256K (hasta 1M en 8 carriles) | `.rad` (Radiance), 176,27 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 8 likes |
| NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD | 422,1B sobre base, 165,60 GiB | no disponible | GPTQ `.rad` | mistral-5-ecosystem-open-weight-license | Hugging Face; release recomendado por el autor |
| NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD | 95B (familia Nano) | no disponible | `.rad` TP4, 54,93 GiB | no disponible | Hugging Face; 100% en 4x 32 GB |
| Mistral 5 Flash Preview (base) | 422,1B totales / 24,1B activos | no disponible en la informacion proporcionada | nativo MXFP4, ~224,5 GiB | licencia del ecosistema Mistral | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos con modelos de terceros de la misma categoria en la informacion proporcionada. La unica comparacion cuantitativa interna es la KLD frente al oraculo nativo MXFP4 del propio modelo base.

## Limitaciones y advertencias
- El repositorio esta marcado como MOVED/DEPRECATED por el autor: se recomienda el contenedor posterior sin perdida `NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD` (165,60 GiB), lo que implica que este contenedor puede no recibir mantenimiento.
- Dependencia estricta de Radiance `v2.10.1` (`RAD_ABI_VERSION` 51): no es compatible con los runners estandar (vLLM, llama.cpp, Ollama, TGI) segun la informacion disponible, lo que limita su portabilidad.
- Requiere hardware AMD RDNA4 (`gfx1201`) y configuracion TP4: no hay soporte documentado para CUDA ni para configuraciones de una o dos GPU.
- El reparto `expert_tiered` usa memoria del sistema (~58 GiB de DDR4 fijada), por lo que el rendimiento depende de la RAM y del ancho de banda del host.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar `LICENSE.md` antes de cualquier uso comercial; no se detallan las restricciones concretas en la informacion proporcionada.
- El AVISO de la model card indica conservar `shortcut-overlap: off` para el ajuste en RDNA4; activarlo sin validar puede degradar el rendimiento o la correccion.
- Hay riesgo de confusion con el numero de parametros: 422,1B totales pero solo 24,1B activos, de modo que el coste de computo por token es mucho menor que el de un modelo denso equivalente, pero el footprint en memoria sigue siendo el del total.
- El idioma de los prompts no esta documentado; los resultados de BetterBench se han obtenido presumiblemente en ingles (no disponible en la informacion).
- El repositorio pesa 378,5 GB en disco, muy por encima del tamano del contenedor principal.
- La cuantizacion `IQ3R` con precision `u3` en las capas centrales introduce perdida respecto al modelo base; el autor la acota con KLD mediana de 0,009472 nats, pero no se reporta evaluacion en tareas agente ni tool calling.
- Riesgo de alucinacion: no hay mediciones especificas de tasas de alucinacion en la informacion proporcionada.

## Enlaces
- Hugging Face (este contenedor): https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-S-RAD
- Release recomendado por el autor: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante Nano 95B-A7B: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Repositorio de serving TP4: https://github.com/Pearcenator/RadianceTP4-Lab
- Radiance (codeberg): https://codeberg.org/StillDeadcode/radiance
- Repositorio de conversion: https://github.com/constantix/radiance-nemochonk
- PRs asociados: https://github.com/constantix/radiance-nemochonk/pull/1 y https://github.com/constantix/radiance-nemochonk/pull/2
