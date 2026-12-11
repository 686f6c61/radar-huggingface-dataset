# oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF

## Resumen

Qwen3.8-27B-DFlash2-RedHatAI-GGUF es un modelo borrador (draft model) en formato GGUF para decodificacion especulativa sobre el modelo objetivo Qwen/Qwen3.8-27B. No es un modelo generativo autonomo: es el conversor a GGUF del speculator RedHatAI/Qwen3.8-27B-speculator.dflash2 (block_size=8), publicado por oneiron-dev para su uso directo en llama.cpp upstream. Su funcion es acelerar la decodificacion del modelo grande prediciendo bloques de tokens en paralelo que el target verifica en una sola pasada forward.

El modelo tiene 1.976.834.560 parametros (aproximadamente 2B) y emplea cinco capas con ventana deslizante de 2048 tokens, lo que mantiene acotada la memoria KV del borrador incluso con prompts largos. Comparte embeddings y lm_head con el modelo objetivo, por lo que debe cargarse junto a una cuantizacion de Qwen3.8-27B (el autor recomienda Qwen3.8-27B-UD-Q4_K_M.gguf) mediante el flag -md y el tipo de especulacion --spec-type draft-dflash2.

Su relevancia es practica: en una RTX 4090 con llama.cpp, el borrador Q4_K_M eleva el throughput de un solo usuario de 47,62 tok/s (decodificacion plana) a 126,66 tok/s, un multiplicador de 2,651x, con un pico de 18.624 MiB de VRAM incluyendo target, borrador y cache KV q8_0. No requiere parches ni cambios en el cliente, solo una version de llama.cpp igual o superior a b12377.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa (DFlash2, block_size=8), 5 capas con sliding window de 2048 tokens |
| Parametros totales | 1.976.834.560 (aproximadamente 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens en las 5 capas del borrador; el contexto efectivo depende del modelo objetivo Qwen3.8-27B |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El borrador es un transformer ligero de aproximadamente 2B parametros con cinco capas, todas ellas con atencion de ventana deslizante de 2048 tokens. Esta decision de diseno acota la memoria KV del draft en prompts largos, de modo que el coste de especulacion no crece con la longitud de la entrada. Comparte los embeddings y la cabeza lm_head con Qwen3.8-27B, lo que reduce el numero de parametros propios y garantiza consistencia en el espacio de vocabulario entre borrador y target. El block_size de 8 implica que el borrador propone bloques de hasta 8 tokens que el modelo objetivo verifica en una unica pasada forward (multi-row verification).

No se dispone de informacion sobre el dataset de entrenamiento del speculator, el numero de tokens utilizados ni si hubo tecnicas de alineacion como RLHF o DPO. El modelo base del speculator es RedHatAI/Qwen3.8-27B-speculator.dflash2, y esta publicacion es unicamente su conversion a GGUF con verificacion y medicion por parte de Oneiron. La innovacion destacable es la verificacion multi-fila: el target evalua en paralelo los tokens propuestos y acepta el prefijo correcto, con una longitud media de aceptacion (live acc. len) de 4,09 en el benchmark del autor.

## Capacidades

- Aceleracion de decodificacion especulativa: predice bloques de tokens para que Qwen3.8-27B los verifique, multiplicando el throughput de un solo usuario.
- Generacion de texto asistida en cargas de codigo, matematicas, razonamiento, extraccion, humanidades, roleplay, stem y escritura (categorias medidas en el benchmark).
- Funcionamiento con decodificacion greedy y con muestreo no greedy (anadiendo --spec-draft-sampling probabilistic).
- Integracion nativa en llama.cpp upstream mediante --spec-type draft-dflash2, sin parches ni cambios de cliente.
- Compatibilidad con servidor llama-server y flags de gestion de cache KV (q8_0, --cache-ram, --no-cache-idle-slots).
- Soporte multilingue: no disponible (la model card declara solo en; la cobertura real depende del target Qwen3.8-27B).
- No es un modelo de chat ni de instrucciones por si mismo: no genera respuestas finales sin el modelo objetivo.

## Casos de uso

- Inferencia local mono-GPU acelerada: cargar el borrador Q4_K_M junto a Qwen3.8-27B-UD-Q4_K_M en una RTX 4090 permite pasar de 47,62 a 126,66 tok/s en un solo usuario, adecuado para asistentes interactivos de baja latencia.
- Generacion de codigo en estacion de trabajo: la categoria coding alcanza 2,426x frente a decodificacion plana, util para autocompletado y refactorizacion en IDE sobre hardware de consumo.
- Razonamiento matematico y stem: las categorias math (3,276x) y stem (2,377x) se benefician especialmente de la verificacion por bloques, apropiado para resolucion de problemas paso a paso.
- Extraccion de informacion estructurada: con 3,247x y una longitud de aceptacion de 5,02, es el escenario mas favorable para pipelines de parsing de documentos y formularios.
- Chat conversacional y roleplay: multiplicadores de 2,525x con ventana deslizante que mantiene acotada la memoria en conversaciones de contexto largo.
- Despliegue en GPUs de menor VRAM: el borrador de aproximadamente 2B cabe en tarjetas mas pequenas que el target, permitiendo configuraciones hibridas donde solo el draft reside en la GPU secundaria.
- Servicio multiusuario moderado: con los ajustes documentados (-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4) puede sostener de dos a cuatro slots concurrentes, aunque el autor advierte que con batching intenso la decodificacion plana es mas rapida.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con llama.cpp upstream, run NE-084-qwen38-27b-redhatai-mtbench80-v3, sobre 80 prompts held-out en 8 categorias balanceadas, decodificacion greedy, un solo usuario, -c 4096 y cache KV q8_0:

| Arm | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 47,62 | baseline | — |
| ngram-mod | 49,51 | 1,040x | — |
| Unsloth MTP | 100,59 | 2,112x | 3,11 |
| IncoAI DFlash2 | 125,62 | 2,638x | 3,99 |
| RedHatAI DFlash2 Q4_K_M | 126,66 | 2,651x [2,543; 2,771] | 4,09 |
| RedHatAI DFlash2 Q8_0 | 122,00 | 2,554x [2,445; 2,676] | 4,09 |

Desglose por categoria para RedHatAI DFlash2 Q4_K_M:

| Categoria | vs Plain | Live acc. len |
|---|---:|---:|
| coding | 2,426x | 3,71 |
| extraction | 3,247x | 5,02 |
| humanities | 2,197x | 3,36 |
| math | 3,276x | 5,11 |
| reasoning | 2,899x | 4,68 |
| roleplay | 2,525x | 3,88 |
| stem | 2,377x | 3,62 |
| writing | 2,692x | 4,12 |

Pico de VRAM con target Qwen3.8-27B-UD-Q4_K_M, borrador ganador y cache KV q8_0 a -c 4096: 18.624 MiB. La dispersion entre las dos ejecuciones planas en frio fue del 2,12%.

## Requisitos de hardware

- VRAM estimada: 18.624 MiB en el escenario medido (target Q4_K_M + borrador Q4_K_M + cache KV q8_0 a contexto 4096).
- GPU recomendadas: RTX 4090 (24 GB) como referencia del autor; GPUs de 24 GB o mas para la configuracion completa con target de 27B.
- El borrador por si solo ocupa aproximadamente 1,17 GB (Q4_K_M) o 2,11 GB (Q8_0), por lo que cabe en tarjetas de consumo pequenas si se usa como componente auxiliar.
- Opciones de despliegue: llama.cpp upstream b12377 o superior, con llama-server y los flags -md, --spec-type draft-dflash2, --spec-draft-n-max, --spec-draft-p-min, --spec-draft-sampling y gestion de cache KV.
- Throughput medido: 126,66 tok/s (Q4_K_M) y 122,00 tok/s (Q8_0) frente a 47,62 tok/s en decodificacion plana, en un solo usuario.
- Latencia: no disponible de forma absoluta; el autor solo publica throughput agregado ponderado y multiplicadores relativos.
- Concurrencia: con dos a cuatro slots se recomienda -kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4; con batching intenso la decodificacion plana supera a la especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Throughput (RTX 4090) | Licencia |
|---|---|---:|---|---|
| RedHatAI DFlash2 Q4_K_M (esta ficha) | ~2B | Draft DFlash2, block_size=8, sliding window 2048 | 126,66 tok/s (2,651x) | apache-2.0 |
| IncoAI DFlash2 | no disponible | Draft DFlash2 | 125,62 tok/s (2,638x) | no disponible |
| Unsloth MTP | no disponible | Multi-token prediction | 100,59 tok/s (2,112x) | no disponible |
| ngram-mod | n/a | Especulacion basada en n-gramas | 49,51 tok/s (1,040x) | n/a (integrado en llama.cpp) |

La comparativa se limita a los brazos medidos en el mismo benchmark del autor; no se dispone de datos de otros borradores para Qwen3.8-27B ni de comparaciones con modelos de la misma categoria fuera de este conjunto.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen3.8-27B como target y no produce respuestas por si solo.
- Alta concurrencia: con batching intenso, la decodificacion plana del target es mas rapida que la especulativa; el autor documenta ajustes especificos para 2-4 slots.
- Empates cercanos en greedy: la verificacion multi-fila puede invertir argmax casi empatados en matmuls cuantizados. El autor replico secuencialmente cada prompt divergente y confirmo 0 divergencias con margen de logit superior a 0,50, pero el riesgo persiste en casos limite.
- Dependencia de version: requiere llama.cpp b12377 o superior; versiones anteriores no soportan --spec-type draft-dflash2.
- Idioma: la model card declara unicamente en; el rendimiento multilingue depende del target y no esta medido para el borrador.
- Sesgos y alucinacion: no disponible; no se documentan evaluaciones de sesgo ni de tasa de alucinacion para este borrador.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del target Qwen3.8-27B y del speculator original antes de desplegar en produccion.
- Los datos de sesiones de investigacion de agentes detras de la publicacion pueden licenciarse por separado; no forman parte del modelo.
- El benchmark procede de un unico servidor, una unica GPU y un conjunto de 80 prompts; la extrapolacion a otras cargas no esta validada.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Speculator original: https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dflash2
- Cuantizacion del target recomendada: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Sitio del autor: https://oneiron.dev
- Contacto del autor: contact@oneiron.dev
