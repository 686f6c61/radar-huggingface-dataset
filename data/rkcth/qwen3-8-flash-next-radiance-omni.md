# rkcth/Qwen3.8-Flash-Next-Radiance-Omni

## Resumen

Qwen3.8-Flash-Next-Radiance-Omni es un bundle empaquetado en un unico archivo `.omni` (formato v1.0) del modelo Qwen3.8-Flash-Next, publicado por el usuario rkcth. No es un modelo entrenado desde cero, sino una cuantizacion y optimizacion de inferencia: combina pesos cuantizados en 4 bits mediante `IQR-v4` y GPTQ, la torre de vision del modelo base, un drafter de decodificacion especulativa `DFlash2` de `@incoai` con `tap_mode=hc_mean`, gestion automatica de KV cache `i6r` y cuatro perfiles HATS por peticion (`auto`, `auto_uncensored`, `prose_en`, `prose_de`).

El problema que resuelve es el de la velocidad de inferencia en arquitecturas MoE sobre hardware de consumo y profesional: el autor reporta incrementos de hasta +54.8% en throughput agregado con concurrencia 4 y +37.0% en prefill a 64K respecto a la decodificacion especulativa MTP de serie. El paquete esta orientado a la runtimedRadiance Omni v3.2.0, con soporte declarado para AMD ROCm (RDNA4) y NVIDIA (Ada, Blackwell).

Su relevancia actual reside en que demuestra una via practica de optimizacion (drafter acoplado + KV de precision mixta + cuantizacion 4-bit) para modelos multimodales MoE de gran tamano, con una distribucion de checkpoint unico verificable por SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), derivada de Qwen/Qwen3.8-Flash-Next |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como limite oficial; el benchmark de capacidad KV reporta 1.048.608 tokens en 2x R9700 con `expert_tiered` y KV `i6r` |
| Tipos de cuantizacion | 4-bit (IQR-v4 + GPTQ); KV cache en `i6r` |
| Idiomas soportados | no disponible (hay perfiles HATS `prose_en` y `prose_de` para generacion en prosa en ingles y aleman) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | `.omni` v1.0 en archivo unico (`qwen3.8-next-flash-iqr-v4-df2-v3.omni`), 122.410.849.088 B (114,00 GiB) |

Otros datos relevantes: tamano del repositorio 244,1 GB; libreria `radiance`; pipeline `image-text-to-text`; el checkpoint `DFlash2` base usa licencia Apache-2.0.

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer disperso (MoE) de la familia Qwen3.8 con capacidad de vision, e empacado en formato `image-text-to-text`. Sobre ese base, el contribuidor aplica cuantizacion de pesos en 4 bits con el metodo propietario `IQR-v4` y GPTQ, y anade compresion de KV cache con `i6r`. No se detallan los datos de entrenamiento del modelo base en la informacion disponible (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO: no disponible).

La innovacion principal esta en el plano de inferencia. El paquete integra un drafter de decodificacion especulativa DFlash2 de `@incoai` con `tap_mode=hc_mean`, profundidad adaptativa `d=7` y acoplamiento de borrador activado (`draft-coupling=on`). El autor describe una correccion de "tap mode" basada en `pool_rows k=4` sobre el estado completo de hiper-conexiones de 4 flujos (`b_h`), en lugar de los taps ingenuos `a_x.x`, lo que eleva la tasa de aceptacion del drafter entre +42% y +102%. Adicionalmente se incorporan cuatro perfiles HATS seleccionables por peticion (`auto` por defecto, `auto_uncensored`, `prose_en`, `prose_de`).

## Capacidades

- Generacion de texto y razonamiento multimodal: entrada de imagen y texto, salida de texto (`image-text-to-text`).
- Razonamiento matemático y de codigo, segun los resultados declarados en QualityBench (AIME, LCB6, BCB-Hard, IFEval, BFCL).
- Tool calling / function calling: BFCL 91,75% reportado.
- Seguimiento de instrucciones: IFEval 92,61% reportado.
- Decodificacion especulativa integrada (DFlash2) y KV cache automatica `i6r`.
- Perfiles de comportamiento por peticion: `auto`, `auto_uncensored`, `prose_en`, `prose_de`.
- Contexto largo: el producto declara capacidad KV de 1.048.608 tokens en configuracion 2x R9700.
- Idiomas: no disponible como lista cerrada; los perfiles de prosa cubren ingles y aleman.
- Etiquetas think: la model card no las menciona.

## Casos de uso

- Servicio multimodal de atencion al cliente: el modelo acepta imagenes (capturas, documentos, fotos de producto) junto con texto y mantiene conversaciones de muchos turnos gracias a la capacidad de KV de hasta 1.048.608 tokens en configuracion de dos GPU; el prefill a 64K se acelera un 36,95% respecto a MTP de serie, lo que reduce la latencia del primer token en historiales largos.
- Inferencia de documentos extensos con imagenes: analisis conjunto de PDFs escaneados, figuras y texto en una misma ventana mediante la torre de vision y el modo image-text-to-text, con perfil `auto` para el caso general.
- Despliegue en estaciones de trabajo con GPU de consumo de gama alta: el empacado 4-bit reduce el peso a 114 GiB, permitiendo repartir el modelo en dos GPU de 32 GB o una de 96 GB, lo que hace viable el servicio en entornos sin cluster dedicado.
- Agentes de codigo con tool calling: el 91,75% de BFCL respalda la integracion en bucles de agente que llaman a APIs y ejecutan pasos; la decodificacion especulativa con DFlash2 eleva el throughput agregado con concurrencia 4 un 54,83%, adecuado para servidores de agentes multiusuario.
- Generacion de prosa en ingles y aleman: los perfiles `prose_en` y `prose_de` permiten redactar contenido sin ajustar un prompt distinto por idioma, seleccionando el perfil HATS por peticion.
- Evaluacion de razonamiento matematico y logico en pipelines offline: el resultado declarado de 95,00% en AIME permite usar el modelo en generacion de soluciones verificadas en lotes; el throughput sostenido de 260,86 tok/s con concurrencia 1 acelera los batches.
- Prompting largo con prefill acelerado: tareas de resumen o QA sobre bases de codigo o documentacion que superen decenas de miles de tokens, donde el prefill a 64K se ejecuta a 7.232,8 tok/s en 2x R9700 con TP=2.

## Benchmarks y rendimiento

Rendimiento de inferencia declarado en BetterBench 26.12.2.2 sobre 2x R9700, TP=2, `expert_tiered` y KV `i6r`:

| Metrica | Stock MTP | Radiance Omni v3.2.0 | Variacion |
|---|---|---|---|
| Decode c=1 | 219,76 tok/s | 260,86 tok/s | +18,70% |
| Agregado c=4 | 302,96 tok/s | 469,08 tok/s | +54,83% |
| Agregado c=8 | 330,93 tok/s | 467,40 tok/s | +41,24% |
| Prefill pp@64K | 5.281,3 tok/s | 7.232,8 tok/s | +36,95% |
| Capacidad KV | no disponible | 1.048.608 tokens | no disponible |
| Tiempo de arranque | no disponible | 66,86 s (-19,48 s vs Stock) | no disponible |

Calidad declarada en QualityBench (media 76,49%):

| Benchmark | Resultado |
|---|---|
| AIME | 95,00% |
| BFCL | 91,75% |
| IFEval | 92,61% |
| LCB6 | 72,00% |
| BCB-Hard | 31,08% |

No se han publicado resultados de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion disponible; los datos anteriores comparan unicamente contra la configuracion MTP de serie del modelo base.

## Requisitos de hardware

- VRAM estimada: el archivo empacado ocupa 114,00 GiB, de modo que se requiere alrededor de 120-140 GiB de memoria total sumando KV cache y overhead del runtime; la variante se etiqueta como "2x 32 GB / 96 GB".
- GPU recomendadas: 2x AMD RDNA4 (el benchmark se ejecuta en 2x R9700 con TP=2) o una GPU de 96 GB; NVIDIA Ada y Blackwell aparecen como plataformas soportadas.
- ¿Cabe en GPU de consumo? No en una unica tarjeta de 24 GB; se necesitan dos tarjetas de 32 GB o superior, lo que excluye configuraciones de RTX 4090 unica.
- Opciones de despliegue: runtime Radiance Omni v3.2.0 (instalacion via `install.sh --native --version v3.2.0` y ejecucion con `radiance-omni run qwen3.8-flash-next`). No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: 260,86 tok/s en decode c=1, 469,08 tok/s agregados en c=4, 467,40 tok/s agregados en c=8, 7.232,8 tok/s en prefill a 64K y arranque de 66,86 s, todos en 2x R9700 con TP=2.
- Aceleradores mencionados: AMD ROCm (RDNA4) y NVIDIA Ada/Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | referencia Stock MTP: 219,76 tok/s c=1; 302,96 tok/s c=4 | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-DFlash2 (incoai) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen3.8-Flash-Next-Radiance-Omni (este) | no disponible | 1.048.608 tokens KV en 2x R9700 | 260,86 tok/s c=1; 469,08 tok/s c=4; QualityBench 76,49% Avg | qwen-community-1.0 | Hugging Face |

No se dispone de datos de terceros comparables (por ejemplo, otras cuantizaciones 4-bit del mismo base) en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 1 like en el momento de la consulta: el modelo carece de validacion independiente y los numeros de rendimiento y calidad son autoinformados por el autor.
- La cuantizacion 4-bit (IQR-v4 + GPTQ) implica degradacion esperable de precision frente al base en tareas de razonamiento profundo y matematicas; no hay evaluacion del delta de calidad respecto al modelo sin cuantizar en la informacion disponible.
- El benchmark QualityBench reporta 31,08% en BCB-Hard, lo que indica limitaciones relevantes en tareas de codigo de alta dificultad; no es adecuado como unico modelo para generacion de codigo complejo.
- Licencia `qwen-community-1.0`: es una licencia comunitaria con terminos propios que deben revisarse antes de uso comercial; el repo la etiqueta como `other`. El drafter DFlash2 subyacente es Apache-2.0.
- Requisitos de memoria muy elevados (114 GiB de pesos): imposible de ejecutar en una GPU de consumo, con coste de hardware significativo.
- Dependencia de un runtime especifico (Radiance Omni v3.2.0) y de un formato propietario `.omni` v1.0; no hay compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y el soporte de la comunidad.
- La capacidad KV de 1.048.608 tokens corresponde a una configuracion concreta (2x R9700, `expert_tiered`, KV `i6r`) y no a una ventana de contexto oficial del modelo base; no debe interpretarse como ventana de entrenamiento.
- No se declara la lista de idiomas soportados; el rendimiento multilingue fuera de ingles y aleman no esta verificado.
- Riesgo de alucinacion no cuantificado: no hay evaluacion de factualidad ni de tasa de alucinacion en la informacion disponible.
- El modelo declara un perfil `auto_uncensored`; su uso en produccion requiere evaluacion de riesgo de contenido y cumplimiento normativo.
- El cambio en `v3.2.0` sustituye los pesos MTP por el drafter DFlash2, por lo que no hay actualizacion incremental desde `v3.0`/`v3.1` y se exige descargar de nuevo el archivo completo.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Qwen3.8-Flash-Next-Radiance-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Repositorio Radiance Omni: https://github.com/rkcth/radiance-omni
- Release v3.2.0: https://github.com/rkcth/radiance-omni/releases/tag/v3.2.0
- Notas de version v3.2.0: https://github.com/rkcth/radiance-omni/blob/v3.2.0/docs/RELEASE_NOTES_v3.2.0.md
- Upstream StillDeadcode/radiance: https://codeberg.org/StillDeadcode/radiance
- Script de instalacion: https://raw.githubusercontent.com/rkcth/radiance-omni/main/install.sh
- Archivo de pesos: https://huggingface.co/rkcth/Qwen3.8-Flash-Next-Radiance-Omni/resolve/main/qwen3.8-next-flash-iqr-v4-df2-v3.omni
