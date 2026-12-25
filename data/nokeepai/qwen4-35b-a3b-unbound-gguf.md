# nokeepai/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound v2.0 (GGUF) es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen4-35B-A3B-Unbound v2.0, publicada por nokeepai (nokeep labs). Se trata de una variante "uncensored" de la familia Qwen4 MoE (Mixture of Experts) con 35B de parametros nominales en la variante A3B, orientada a entornos donde se necesita menos rechazo en indicaciones sensibles. Este repositorio no contiene un modelo nuevo: es la conversion a GGUF del checkpoint BF16 verificado del modelo base, con 20 cuantizaciones calibradas mediante una matriz de importancia propia (imatrix) sobre 2.528 tensores.

El modelo tiene pipeline image-text-to-text (entrada de imagen y texto, salida de texto) y soporta, segun la model card, los idiomas `en`, `zh` y multilingue. La relevancia practica del repositorio reside en que ofrece un abanico amplio de niveles de cuantizacion (de Q8_0 a IQ2_M, entre unos 24 y 56 GiB) acompanados de projectores de vision (`mmproj`), un modulo MTP para decodificacion especulativa y tablas de embeddings por capa conmutables (`engram`). Con 881 me gusta y mas de 3,4 millones de descargas, es uno de los repositorios GGUF mas consumidos de esta familia.

El aviso del propio autor es explicito: el modelo sigue instrucciones daninas y responde a peticiones sensibles sin capas de rechazo, por lo que exige moderacion externa antes de exponerlo a usuarios finales o conectarlo a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) Qwen4; modelo multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (metadatos del Hub; denominacion comercial "35B-A3B") |
| Parametros activos | 3B (denominacion A3B; dato no desglosado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 20 variantes GGUF: Q8_0, Q6_K-Paired, Q6_K, Q5_K_M-Paired, Q5_K_M, Q4_K_M-Paired, Q4_K_M, Q4_K_S, IQ3_M-Paired, IQ4_XS, IQ3_M, Q3_K_M-Paired, Q3_K_M, Q3_K_S, IQ3_XXS-Paired, RCO-IQ3_S, IQ3_XXS, RCO-IQ3_XXS, IQ2_M-Paired, IQ2_M |
| Idiomas soportados | ingles (`en`), chino (`zh`) y multilingue (segun la model card); el Hub indica "no disponibles" |
| Licencia | Apache 2.0 + fichero `NOTICE` (segun la model card) |
| Formato de pesos | GGUF (repositorio de 2.437,7 GB; 50 ficheros de pesos y complementarios, 764,46 GiB verificados) |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound (relacion: quantized) |
| Components adicionales | `MTP/` (1,87 GiB) para decodificacion especulativa; `mmproj-BF16.gguf` (0,84 GiB) y `mmproj-Q8_0.gguf` (0,57 GiB); `imatrix/` (0,36 GiB); `engram/` (tablas de embeddings por capa, Q2 a Q8); preset de SillyTavern |
| Libreria / ecosistema | gguf; compatible con endpoints |

## Arquitectura y entrenamiento

La informacion disponible confirma una arquitectura MoE de la familia Qwen4 con pipeline multimodal `image-text-to-text`, pero no detalla el numero de capas, el numero de expertos, la estrategia de enrutado ni el mecanismo de atencion. El repositorio es una conversion directa de los pesos BF16 verificados del checkpoint `nokeepai/Qwen4-35B-A3B-Unbound` en su version v2.0; no se ha reentrenado ni realizado ajuste adicional, solo la cuantizacion calibrada con una imatrix propia generada para esta version (2.528 tensores).

Los elementos tecnicos diferenciales que si documenta el autor son: la calibracion con matriz de importancia v2.0, la existencia de variantes `-Paired` que igualan la precision de las proyecciones gate y up para kernels MoE fusionados, variantes con calibracion de router (`RCO-IQ3_S`, `RCO-IQ3_XXS`), un modulo MTP autonomo para decodificacion especulativa, projectores de vision separados (`mmproj`) para la parte multimodal y tablas de embeddings por capa (`engram`) que pueden intercambiarse. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y multilingue, con soporte declarado de ingles, chino y uso multilingue general.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), habilitada mediante los projectores `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`.
- Razonamiento y generacion de codigo no confirmados de forma explicita en la informacion disponible.
- Compatibilidad con endpoints de servicio (`endpoints_compatible`) y con `llama-server` / `llama.cpp` para ejecucion local.
- Decodificacion especulativa mediante el modulo MTP incluido.
- Comportamiento "uncensored": responde directamente a indicaciones sensibles o daninas, sin capas de rechazo.
- Prestaciones de calidad ajustables por modulo: matrices de cuantizacion alternativas, engramas de embeddings por capa intercambiables y variantes `-Paired` para kernels fused.
- Integracion con clientes conversacionales (se incluye un preset de SillyTavern).

## Casos de uso

- Asistente local multimodal de escritorio: con el cuantizado Q4_K_M (34,75 GiB) y el projector `mmproj-Q8_0.gguf` (0,57 GiB) se puede ejecutar en una GPU de 24 GB descargando los embeddings por capa a CPU, lo que permite describir y razonar sobre capturas o imagenes sin enviar datos a terceros.
- Investigacion de seguridad y red teaming: el modelo responde a prompts que otros modelos rechazan, lo que lo hace util para sistemas de evaluacion de riesgos y estudios de jailbreak; debe desplegarse siempre con moderacion externa y registro de trazas.
- Generacion de contenido creativo sin filtros: uso en roleplay, ficcion o guiones con tematicas adultas combinado con el preset de SillyTavern incluido y las tablas `engram` para ajustar el estilo.
- Laboratorio de cuantizacion: el repositorio sirve como referencia reproducible para validar tecnicas de cuantizacion (imatrix, `-Paired`, `RCO`, IQ3/IQ2) sobre un MoE multimodal grande, con 50 ficheros verificados por SHA-256.
- Servicio de inferencia local o privado: soporte de `llama-server` y de endpoints compatibles permite levantarlo en un servidor con 48–64 GB de VRAM/RAM (Q5_K_M o Q6_K) para atender peticiones de un equipo interno.
- Decodificacion especulativa en produccion: incorporando `MTP/` (1,87 GiB) se puede acelerar la generacion en cargas de chat multi-turno intensivas.
- Evaluacion comparativa de idiomas: aunque la model card solo declara `en`, `zh` y multilingue, la ficha de BF16 del autor referencia tablas de chat en 10 idiomas, util para pruebas internas de cobertura linguistica (no confirmado para la version GGUF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los 16 benchmarks emparejados del modelo BF16, las tablas de chat en 10 idiomas y el desglose por categoria de `unboundBench v3` se encuentran en la ficha del modelo BF16 (`nokeepai/Qwen4-35B-A3B-Unbound`), que no forma parte de la informacion proporcionada. El autor tambien menciona "notas de compromiso dentro del ruido" entre cuantizaciones, pero sin cifras en este repositorio.

## Requisitos de hardware

- VRAM/RAM total estimada por cuantizacion (segun la guia del autor, con particionado GPU + CPU para los embeddings por capa):
  - Q8_0: 55,87 GiB, requiere 64 GB+ de VRAM/RAM.
  - Q6_K-Paired / Q6_K: 50,28 / 49,68 GiB, requiere 56 GB+.
  - Q5_K_M-Paired / Q5_K_M: 41,12 / 40,19 GiB, requiere 48 GB+.
  - Q4_K_M-Paired / Q4_K_M: 35,45 / 34,75 GiB, 48 GB de RAM con GPU de 24 GB + PLE en CPU; el autor lo marca como "recommended daily driver".
  - Q4_K_S: 33,34 GiB, 40 GB de RAM con GPU de 24 GB + PLE.
  - IQ4_XS / IQ3_M / Q3_K_M: 30,01 / 29,30 / 27,67 GiB, 36 GB de RAM con GPU de 24 GB + PLE.
  - Q3_K_S: 26,65 GiB, 32 GB de RAM con GPU de 24 GB + PLE.
  - IQ3_XXS / RCO-IQ3_S / RCO-IQ3_XXS / IQ2_M: 26,00 / 26,20 / 25,20 / 23,77 GiB, GPU de 16–24 GB + CPU PLE.
- GPU recomendadas segun el propio autor por tramo de memoria: 64 GB+ (A100 80 GB, H100, o configuraciones multi-GPU) para Q8_0; 48–56 GB para Q5_K_M y Q6_K; 24 GB (RTX 4090, L40S, A6000) con descarga de PLE a CPU para Q4_K_M hacia abajo; 16–24 GB para las variantes IQ2/IQ3 ultradensas.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB, con cuantizaciones desde Q4_K_M hasta IQ2_M siempre que se descargue a RAM del sistema la parte de embeddings por capa (`engram`) y se disponga de 32–48 GB de RAM.
- Opciones de despliegue: `llama.cpp` / `llama-server` (verificado por el autor con `391 ok` de decodificacion y prueba de intercambio de PLE en los 13 cuants Base, y verificacion de matematicas y chat en los 7 `-Paired`). Ollama, vLLM o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que el modulo MTP puede usarse para decodificacion especulativa sin cifras de ganancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 (GGUF) | 56.376.690.560 totales, 3B activos (A3B) | no disponible | GGUF (20 cuants) + mmproj + MTP | Apache 2.0 + NOTICE | Hugging Face, `nokeepai/Qwen4-35B-A3B-Unbound-GGUF` |
| Qwen4-35B-A3B-Unbound v2.0 (BF16) | 56.376.690.560 totales, 3B activos | no disponible | BF16 safetensors | Apache 2.0 + NOTICE | Hugging Face, `nokeepai/Qwen4-35B-A3B-Unbound` |
| Qwen4-35B-A3B (base oficial) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | no disponible |
| Otros GGUF de modelos MoE ~35B | no disponible en la informacion | no disponible | GGUF | no disponible | no disponible |

La unica comparativa real disponible es frente al checkpoint BF16 del que deriva: misma arquitectura, mismo numero de parametros y la misma licencia, con la diferencia de que la version GGUF incorpora calibracion por imatrix, variantes `-Paired` y engramas conmutables, mientras que el BF16 es la referencia de calidad. Comparativas frente a la version oficial Qwen4-35B-A3B o frente a alternativas de otros fabricantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Seguridad: la model card advierte explicitamente de que el modelo sigue instrucciones daninas y responde a peticiones sensibles sin rechazo. Es obligatorio anadir moderacion independiente y comprobaciones de aprobacion antes de exponerlo a usuarios finales o de conectarle herramientas y acceso a sistemas.
- Licencia: Apache 2.0 con obligacion de conservar el fichero `NOTICE` (seccion 4(d)). El uso comercial, hosting y redistribucion estan permitidos; el autor agradece (no exige) atribucion en APIs alojadas.
- Alineacion y sesgos: al tratarse de un modelo "uncensored" derivado de Qwen4, no hay garantia de comportamientos seguros por defecto y los sesgos del modelo base no se corrigen en la conversion.
- Riesgo de alucinacion: no se han documentado tasas de alucinacion ni evaluaciones de veracidad para esta version GGUF; las cuantizaciones de 3 bits o menos (IQ3, IQ2 y RCO) degradan la calidad frente al BF16 de referencia, aunque el autor afirma que el impacto esta "dentro del ruido".
- Longitud de contexto: no disponible en la informacion proporcionada, por lo que no puede asegurarse el rendimiento en tareas de contexto largo.
- Idiomas: la model card declara `en`, `zh` y multilingue sin listado detallado; el Hub no informa de idiomas. El rendimiento en idiomas distintos del ingles y el chino no esta documentado en este repositorio.
- Repositorio muy grande: 2.437,7 GB totales (764,46 GiB en 50 ficheros de pesos y complementarios verificados). Descargar el repositorio completo no es practico; se recomienda descargar solo una rama de cuantizacion y, si procede, `mmproj`, `MTP` y `engram`.
- Hardware: las cuantizaciones viables en GPU de 24 GB requieren descargar embeddings por capa a la CPU del sistema; sin esa RAM adicional (32–48 GB) no funcionan.
- Despliegue: la verificacion en vivo solo cubre `llama.cpp` / `llama-server`. No hay informacion sobre compatibilidad con vLLM, Ollama o TGI, ni sobre cuantizaciones con kernels fused de terceros mas alla del modelo `-Paired`.
- Trazabilidad de versiones: la model card enlaza el servicio de API del autor para la version v1.4 y se refiere a v2.0 para los pesos; conviene fijar la revision `v2.0` al descargar para evitar mezclas de versiones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor: https://nokeep.ai/
- API del autor (mencionada en la model card): https://nokeep.ai/qwen4-35b-private-uncensored-api
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Lista de sumas SHA-256: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/blob/main/SHA256SUMS.txt
- Tablas de engramas: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/blob/main/engram/README.md
- Preset de SillyTavern: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/blob/main/sillytavern_qwen4_unbound_v2_0.json
