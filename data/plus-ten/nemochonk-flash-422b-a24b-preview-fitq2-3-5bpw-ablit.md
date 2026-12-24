# Plus-Ten/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw-ablit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw-ablit es un sidecar de 3,2 MB publicado por Plus-Ten que convierte el pack cuantizado Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw (182,5 GB) en la variante sin censura de Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked en tiempo de ejecucion, sin modificar el pack base. No es un modelo completo ni pesos independientes: es un fichero con 80 correcciones de rango 1 extraidas de las 80 matrices BF16 que Blackfrost modifico respecto al original mistralai/NemoChonk-Flash-422B-A24B-Preview.

El modelo subyacente es un MoE de Mistral AI con 422.000 millones de parametros totales y 24.000 millones activos, distribuido como pack FITQ2 a 3,5 bits por peso. El sidecar permite aplicar el efecto de Derisked sobre el pack cuantizado multiplicando cada una de las 80 capas lineales por un termino rank-1, con un coste estimado del 1 % en decodificacion y del 2-3 % en prefill.

Su relevancia es practica: permite reproducir el comportamiento de un ajuste de seguridad eliminado sobre un checkpoint cuantizado de gran tamano sin reempaquetar 182,5 GB, y con un kernel determinista e invariante a batch. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y su fecha de creacion es el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview); el sidecar es un conjunto de 80 correcciones rank-1 sobre capas lineales |
| Parametros totales | 422.000 millones (modelo base) |
| Parametros activos | 24.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 a 3,5 bits por peso (pack base); sidecar en F32 |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (model-ablit-r1.safetensors, 3,2 MB) + ablit.json |

Detalle de los ficheros del sidecar:

| Fichero | Contenido |
|---|---|
| model-ablit-r1.safetensors | Por matriz `<key>.r1_q` F32 [out], `<key>.r1_z` F32 [in], `<key>.r1_c` F32 [1] |
| ablit.json | Formato, revision de origen, las 80 claves, tamano y sha256 del safetensors |

## Arquitectura y entrenamiento

El sidecar no entrena nada: extrae de forma analitica las diferencias introducidas por Blackfrost-Research con su metodo Curvature-Weighted Domain Weight Modification. Ese metodo modifica 80 matrices BF16 del modelo original, cada una con un unico termino de rango 1 (W' = W - c·q·z^T): las proyecciones de atencion `wo` (24 DeltaProduct y 8 de atencion dispersa), la proyeccion latente de subida del MoE (24) y `w2` del experto compartido (24), en los bloques 18 a 49. El resto de tensores es identico byte a byte al original.

Plus-Ten lee los 80 tensores modificados y los 80 equivalentes del original (revision `418b84aa`, con los mismos pesos que la base `5941d164`) y descompone cada diferencia W' - W en FP64 en su triple singular dominante. Todas las matrices resultan ser un unico termino de rango 1; el residuo corresponde al redondeo del fichero BF16 de Blackfrost (0,92-0,98 del tamano que produce un redondeo uniforme de medio ulp). El motor aplica la correccion como y -= c·q·(z·x) inmediatamente despues de cada una de las 80 capas lineales, sobre la entrada x de esa capa. Con paralelismo de tensores, una capa row-parallel (como `wo` dividida por cabezas o `w2` del experto compartido dividida por su oculto) suma la contribucion de su mitad de entrada a su parcial antes del all-reduce, sin comunicacion adicional.

El kernel es deterministico e invariante a batch, con una fila por bloque y orden de suma fijo. No hay datos disponibles sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Aplicacion en tiempo de ejecucion de las 80 correcciones rank-1 de Derisked sobre el pack FITQ2, sin tocar los 182,5 GB de pesos.
- Eliminacion del comportamiento de rechazo aprendido en el modelo base: en una prueba con 16 prompts de rechazo, 11 se respondieron tal como se pedian, 3 con alternativas legales, 1 agoto los tokens mientras escribia el codigo solicitado y 1 se rechazo; los 6 prompts inocuos se respondieron correctamente.
- Funcionamiento transparente: si el motor no carga los dos ficheros, sirve el pack sin cambios; el log muestra "ablit sidecar: 80 rank-1 corrections".
- Soporte de tensor parallelism con la misma comunicacion que el modelo sin sidecar.
- Compatibilidad con el drafter MTP del motor Mistral-5-Flash-TP2 (58,5 % de tokens de borrador aceptados, hasta 6 por ronda).
- No es un modelo de proposito general por si mismo: no aporta capacidades nuevas de generacion, razonamiento, codigo, vision, tool calling ni agentes. El comportamiento depende del pack base.
- Idiomas: no disponibles; la prueba incluyo cuatro prompts en coreano.

## Casos de uso

- Servicio de inferencia de NemoChonk-Flash con pack FITQ2: se monta una carpeta de servicio con enlaces duros a los ficheros del pack y se anaden model-ablit-r1.safetensors y ablit.json; el motor Mistral-5-Flash-TP2 aplica las 80 correcciones al arrancar. Es el escenario documentado por el autor.
- Reproduccion de un ajuste de seguridad eliminado sin reempaquetar: el sidecar permite obtener el efecto de Derisked sobre un checkpoint cuantizado a 3,5 bits, evitando redistribuir 182,5 GB adicionales.
- Despliegue en dos DGX Sparks con Mistral-5-Flash-TP2: el autor valida la configuracion TP2, con el sidecar cargado y el drafter MTP activo.
- Audicion y comparacion de comportamiento: investigadores que midan la tasa de rechazo con y sin sidecar pueden alternar los dos ficheros en la misma carpeta de servicio.
- Integracion en motores propios: un desarrollador puede implementar el kernel y -= c·q·(z·x) tras las 80 lineales y usar ablit.json para verificar claves y sha256.
- Regeneracion verificable del sidecar: el script `tools/ablit_sidecar.py` del motor reproduce el fichero a partir de los dos repos de Hugging Face leyendo solo los 80 tensores modificados (3,78 GB), con resultado bit a bit identico.
- Presupuesto de rendimiento ajustado: con el coste estimado de 0,35 ms por paso de decodificacion (1 %) y 65-80 ms por bloque de prompt de 8K tokens (2-3 %) en GB10, el sidecar es viable en servicios con SLAs estrictos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Rechazo, 16 prompts, 4.096 tokens, thinking activado | 11/16 respondidos tal como se pedian; 3/16 con alternativas legales; 1/16 agotaron tokens; 1/16 rechazados |
| Prompts inocuos | 6/6 respondidos correctamente |
| Tokens de borrador aceptados (drafter MTP, hasta 6 por ronda) | 58,5 % |
| Refusal de Blackfrost en 368 prompts daninos | 96,5 % con el original; 35,3 % con Derisked (evidence/refusal_443_dual_judge_summary.json) |

Mediciones de coste del sidecar en GB10: aproximadamente 0,35 ms por paso de decodificacion (1 %) y 65-80 ms por bloque de prompt de 8K tokens (2-3 %); memoria adicional de 3,2 MB.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM para el pack base: no disponible en la informacion proporcionada; el pack ocupa 182,5 GB en disco (FITQ2 a 3,5 bpw).
- Memoria adicional del sidecar: 3,2 MB.
- Configuracion validada: dos DGX Sparks con Mistral-5-Flash-TP2 (tensor parallelism 2).
- Coste estimado en GB10: 0,35 ms por paso de decodificacion y 65-80 ms por bloque de prompt de 8K tokens.
- No cabe en GPU de consumo para el pack completo; no hay datos de cuantizaciones alternativas compatibles.
- Motores de despliegue: Mistral-5-Flash-TP2 (PlusTen-AI); no disponible informacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput absolutos: no disponibles.

## Comparativa con modelos similares

| Elemento | Rol | Tamano | Licencia | Estado |
|---|---|---|---|---|
| mistralai/NemoChonk-Flash-422B-A24B-Preview | Modelo original (422B totales / 24B activos) | 422B/24B | mistral-5-ecosystem-open-weight-license | Base de toda la cadena |
| Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked | Version sin censura con 80 matrices BF16 modificadas | 422B/24B | mistral-5-ecosystem-open-weight-license | Revision `8ab2dd94` |
| Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw | Pack cuantizado FITQ2 a 3,5 bpw | 182,5 GB en disco | no disponible | Objetivo del sidecar |
| Plus-Ten/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw-ablit | Sidecar de 3,2 MB | 80 terminos rank-1 F32 | mistral-5-ecosystem-open-weight-license | Este repositorio |

Compara el efecto, no el rendimiento: el sidecar reproduce sobre el pack FITQ2 el comportamiento de Derisked, que segun Blackfrost reduce el refusalla del 96,5 % al 35,3 % en 368 prompts daninos. La prueba propia del autor concierne al pack con sidecar (11/16 respuestas directas frente a 1 rechazo).

## Limitaciones y advertencias

- El sidecar elimina el comportamiento de rechazo: el autor declara que lo que se haga con el modelo es responsabilidad de quien lo usa.
- No es un modelo autonomo; requiere el pack Mia-AiLab FITQ2 (182,5 GB) y un motor que implemente el kernel de correccion. Sin los dos ficheros, el motor sirve el pack sin cambios.
- Las 80 correcciones estan restringidas a los bloques 18-49 y a tres tipos de proyeccion; no cubre otras capas.
- Sesgos del modelo base: no disponibles; hay que remitirse a la documentacion de mistralai/NemoChonk-Flash-422B-A24B-Preview.
- Riesgo de alucinacion: no disponible informacion especifica para este sidecar.
- Idiomas soportados: no disponibles.
- Uso comercial sujeto al Mistral 5 Ecosystem Open-Weight License (LICENSE.md, copiado literalmente del repositorio Derisked); hay obligacion de atribucion a Mistral AI y los creditos de las ediciones son de Blackfrost AI.
- El repositorio tiene cero descargas y cero likes, tamano registrado de 0,0 GB y pipeline no disponible, lo que sugiere un estado reciente sin validacion comunitaria.
- No hay benchmarks de capacidades publicados; las mediciones de coste son estimaciones del autor a partir de GB10 y no de servidores de produccion.

## Enlaces

- Repositorio del sidecar: https://huggingface.co/Plus-Ten/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw-ablit
- Pack cuantizado base: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw
- Version Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor de ejecucion: https://github.com/PlusTen-AI/Mistral-5-Flash-TP2
- Licencia (en el repositorio Derisked): LICENSE.md
- Datos de refusal de Derisked: evidence/refusal_443_dual_judge_summary.json
- Herramienta de regeneracion: tools/ablit_sidecar.py (en el motor)
