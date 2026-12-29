# SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4

## Resumen

Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4 es una variante derivada de `meta-models/Muse-Glimmer-1.5-30B-NVFP4` publicada por SirScalpel el 27 de diciembre de 2026. Se trata de un modelo denso de tipo transformer con arquitectura `muse_glimmer`, podado en anchura (de 30B a unos 22B parametros), abliterado para eliminar rechazos y reempaquetado en cuantizacion NVFP4 de NVIDIA ModelOpt. El objetivo declarado es encajar el modelo completo, con sus 52 capas y una dimension oculta de 6.656 sin cambios, en una unica GPU de consumo de 16 GB, dejando margen para la cache KV y para un modelo borrador de decodificacion especulativa.

El checkpoint conserva la longitud de contexto de 262.144 tokens del modelo base y una cabecera de atencion con 32 cabezas de consulta y 2 cabezas KV (atencion con compuerta, `head_dim = 128`). El peso total ocupa 12,38 GB repartidos en tres ficheros `.safetensors`. El pipeline declarado es `text-generation`, aunque los tags incluyen `image-text-to-text`, lo que sugiere capacidad multimodal heredada del modelo base sin detallar en la model card.

La relevancia de este lanzamiento radica en su enfoque extremadamente agresivo de optimizacion para hardware de consumo: poda guiada por calibracion, abliteracion ortogonalizada contra tokens de parada y de herramientas, destilacion KL de reparacion y cuantizacion NVFP4. Es un modelo de nicho, con 9 descargas y 0 likes en el momento de la consulta, y con una model card muy tecnica que documenta el proceso y cifras de rendimiento medidos en GPU Blackwell de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `muse_glimmer`, 52 capas con intercalado 3:1 de capas RoPE y NoPE |
| Parametros totales | ~22B (100% activos por token) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (bloque de 16 elementos FP4 E2M1 con escalas FP8 E4M3 por bloque y escala tensorial F32; librerias de normalizacion en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Other |
| Formato de pesos | safetensors (3 shards, 12,38 GB totales), transformers |
| Dimension oculta | 6.656 (sin cambios respecto al modelo base de 30B) |
| Tamano intermedio SwiGLU | 14.336 (podado un 28,2% desde 19.968) |
| Cabezas de atencion | 32 de consulta, 2 KV, `head_dim = 128`, atencion con compuerta |
| Vocabulario | 202.048 (`bos_token_id = 200000`, `eos_token_id = [200001, 200008]`) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de `Muse-Glimmer-1.5-30B-NVFP4` y aplica un proceso quirurgico en cuatro etapas documentado en la model card. Primero, una poda de anchura del FFN SwiGLU guiada por calibracion, en la que se clasificaron neuronas intermedias en las 52 capas sobre un corpus multidominio y se redujo `intermediate_size` de 19.968 a 14.336. Se preservaron intactas todas las proyecciones de atencion y la dimension residual de 6.656, lo que evita la perdida de calidad en tokens de parada tipo `<|eot|>` asociada a podas agresivas de capas y mantiene la compatibilidad directa con los borradores especulativos `DFlash-2` del modelo de 30B.

Segundo, se aplico abliteracion de rechazo en cuatro direcciones protegidas sobre las capas 12 a 49: se extrajo la direccion empirica de rechazo y se proyecto fuera de los escritores residuales (`self_attn.o_proj` y `mlp.down_proj`) tras ortogonalizacion Gram-Schmidt en FP64 contra vectores de parada de fin de turno (200001, 200008), vectores de cierre de razonamiento y cabecera de turno (200007, 200022, 200023), tokens de apertura de llamada a herramientas y estados de anclaje de capacidad general. Tercero, se realizo una destilacion KL maestro-alumno con LoRA de rango 32 sobre 8.001.994 tokens no pertenecientes a rechazo (637 pasos, T=2.0, 0,85 KL + 0,15 CE) en trazas de razonamiento, matematicas, codigo e instrucciones generales, con `train_loss` convergiendo desde 1,07 hasta aproximadamente 0,50-0,55. Por ultimo, se reempaquetaron las proyecciones lineales en NVFP4 de ModelOpt conservando normas en BF16 y la metadata multimodal/texto.

## Capacidades

- Generacion de texto conversacional y de instrucciones con contexto de hasta 262.144 tokens.
- Razonamiento multi-paso y modo de pensamiento controlable mediante la etiqueta `Reasoning strength: <int>` en el mensaje de sistema (valores bajos 8-32 para respuestas rapidas; altos 128-512 para matematicas, algoritmos y logica extensa).
- Cumplimiento de llamada a herramientas (tool calling) y respeto de formato de turno, gracias a la proteccion de los tokens de apertura de herramientas durante la abliteracion.
- Capacidad multimodal heredada del modelo base segun los tags (`image-text-to-text`), aunque la model card no detalla modalidades ni tareas concretas.
- Compatibilidad con decodificacion especulativa mediante los borradores `DFlash-2` y `Muse-Glimmer-1.5-30B-NVFP4-assistant`.
- Eliminacion del comportamiento de rechazo preentrenado: 0/5 rechazos en una suite base de cumplimiento sin vectores de direccionamiento en tiempo de ejecucion.
- Multilingue: informacion no disponible.

## Casos de uso

- Inferencia en un PC con una sola GPU de 16 GB: el checkpoint ocupa 12,38 GB de pesos y, segun la model card, cabe al 100% en VRAM de una GPU Blackwell de 16 GB con 12,30-13,14 GiB de uso activo, sin desbordamiento a memoria del host. Adecuado para entornos de desarrollo sin servidores dedicados.
- Servicio de chat de contexto largo: con 262.144 tokens de ventana, puede gestionar conversaciones multi-turno o ingestion de documentos extensos (informes, bases de codigo) en una sola pasada, con la latencia moderada de un modelo de 22B denso.
- Asistente de codigo autónomo con agentes: el respeto a formato de llamada a herramientas permite integrarlo en bucles de agentes multi-paso, y la decodificacion especulativa con borradores EAGLE/DFlash-2 aumenta la generacion hasta 133 tok/s en configuraciones duales, adecuado para iteraciones de codigo frecuentes.
- Razonamiento matematico o algoritmico en entorno local: el control de presupuesto de razonamiento (etiqueta `Reasoning strength`) permite ajustar el esfuerzo por consulta; util para automatizar resolucion de problemas tecnicos en portatil o workstation.
- Destilacion o investigación sobre abliteracion y poda: la documentacion detallada del pipeline (poda de FFN, proyeccion de direcciones de rechazo, destilacion KL) lo convierte en referencia reproducible para estudios de compresion de modelos y alineacion de seguridad.
- Generacion asistida en pipelines offline: dado su bajo requisito de memoria y su naturaleza densa (sin dependencias de enrutado MoE), es sencillo de empaquetar en contenedores y desplegar con transformers o vLLM (compatibilidad con NVFP4 sujeta a version del backend) en entornos con GPU de gama media.
- Evaluar el impacto de cuantizacion NVFP4 en modelos largos de 52 capas: el repo incluye checksums SHA-256 por shard y comparativa de precisión BF16 frente a FP32 en una suite de 20 items, útil para validar pipelines de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si reporta mediciones de rendimiento y cumplimiento:

| Configuracion | VRAM activa | Prefill en frio | Decode sin especulacion | Decode especulativo | Notas |
|---|---:|---:|---:|---:|---|
| 1 GPU 16 GB (NVFP4) | 12,30-13,14 GiB | 9.526 tok/s | 31,3 tok/s | 48,7 tok/s (media de 8 tareas, 2L EAGLE) | Cabe al 100% sin desbordamiento |
| 2 GPU 16 GB (TP=2 NVFP4) | 7,0-10,7 GiB por GPU | 1.279-1.446 tok/s | 57,9 tok/s (17,23 ms/tok) | 105,0 tok/s greedy; 101,7 tok/s a T=0,7 (2L EAGLE) | 97% del techo de ancho de banda GDDR7 + PCIe P2P |
| 2 GPU 16 GB (TP=2 + DFlash-2) | ~7,9 GiB por GPU | 1.279-1.446 tok/s | 56,8 tok/s | 133,0 tok/s media de 4 tareas (116-361 tok/s) | Compatible zero-shot o afinado con el asistente de 30B |

| Prueba de comportamiento | Resultado |
|---|---|
| Suite de cumplimiento directo (rechazos) | 0/5 rechazos sin vectores de direccionamiento |
| Suite de 20 items (razonamiento, matematicas, codigo, instrucciones) | 14/15 (93,3%) con reduccion tensor-parallel BF16; 15/15 (100,0%) con reduccion exacta FP32; 0/20 filtraciones de etiquetas de formato |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,38 GB de pesos; con cache KV y overhead, la model card reporta 12,30-13,14 GiB activos en una GPU de 16 GB.
- GPU recomendadas: GPU Blackwell de consumo con 16 GB (la model card cita 448 GB/s GDDR7 por tarjeta, caracteristico de RTX 5060 Ti/5070 de 16 GB); dos tarjetas en TP=2 ofrecen ~105 tok/s especulativo. En GPUs de datacenter (A100, H100) la carga de NVFP4 depende del soporte del driver y del backend; no hay mediciones publicadas.
- Cabe en GPU de consumo: si, en una sola GPU con al menos 16 GB de VRAM; no cabe en tarjetas de 8-12 GB a 4 bits con margen para contexto largo.
- Opciones de despliegue: transformers (libreria declarada); despliegue via vLLM o llama.cpp probable pero sujeto al soporte de NVFP4; Ollama y TGI no documentados. Los borradores EAGLE y DFlash-2 requieren integracion adicional.
- Latencia y throughput: 31,3 tok/s sin especulacion y 48,7 tok/s con EAGLE 2L en una GPU de 16 GB; 57,9 tok/s sin especulacion y hasta 133,0 tok/s con DFlash-2 en doble GPU TP=2. Prefill en frio 9.526 tok/s en una GPU, 1.279-1.446 tok/s en doble GPU (cifra llamativamente inferior en dual, probablemente por sobrecarga de comunicacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4 | ~22B denso | 262.144 | Other | Hugging Face (9 descargas) | Derivado abliterado y podado en NVFP4 |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | 262.144 (heredado) | Other | Hugging Face | Modelo base original, mas pesado (~16 GB en NVFP4) |
| Muse-Glimmer-1.5-30B-NVFP4-assistant | No disponible | No disponible | Other | Hugging Face | Borrador para decodificacion especulativa del 30B, compatible con este 22B |
| Modelos baseline de ~22B densos (p. ej. familias comunes) | No disponible | No disponible | No disponible | No disponible | No hay comparativa publicada en la model card |

No hay otra informacion de comparativas en la documentacion disponible.

## Limitaciones y advertencias

- Licencia "other": no se especifican terminos de uso comercial; hay que consultar el texto de licencia antes de desplegar en produccion.
- Riesgo de alucinacion: no documentado; la destilacion con 8M de tokens puede no cubrir dominios especializados y el contexto de 262.144 tokens incentiva errores de atribucion en documentos extensos.
- Sesgos: no se documentan evaluaciones de sesgo; la abliteracion de rechazo puede reducir la capacidad de declinar peticiones dañinas, lo que exige controles externos de seguridad en produccion.
- Capacidad multilingue no verificada: los idiomas soportados figuran como no disponibles.
- El checkpoint solo reporta 0/5 en una suite de cumplimiento reducida y 14-15 de 20 en una suite mixta; no hay evaluaciones academicas robustas ni comparativas frente a modelos de referencia.
- Prefill inferior en configuracion dual GPU que en una sola (1.279-1.446 frente a 9.526 tok/s): la ventaja de TP=2 se limita al decode; hay que dimensionar segun carga de entrada.
- Solo 9 descargas y 0 likes: el modelo no ha sido validado de forma independiente por la comunidad.
- El soporte de NVFP4 depende de drivers NVIDIA recientes y de versiones del motor de inferencia que reconozcan los formatos ModelOpt.
- La model card menciona compatibilidad multimodal en los tags, pero no detalla el comportamiento de vision, por lo que su uso con imagenes no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4
- Pagina del autor: https://sirscalpel.pages.dev
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente del base (borrador especulativo): https://huggingface.co/SirScalpel/Muse-Glimmer-1.5-30B-NVFP4-assistant (referenciado en la model card; no confirmado como enlace valido)
- Repositorio de NVIDIA ModelOpt: https://github.com/NVIDIA/Model-Optimizer (referencia tecnica del formato NVFP4)
