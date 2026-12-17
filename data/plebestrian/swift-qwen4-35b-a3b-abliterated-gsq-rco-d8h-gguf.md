# Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF es una cuantización GGUF derivada de Swift-Qwen4-35B-A3B, un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B de arquitectura MoE (mixture of experts) que "piensa" con menos tokens. Sobre esa base, el autor SC117 aplicó una edición de tipo "abliterated" (eliminación del comportamiento de rechazo) sobre 78 tensores, y Plebestrian reconstruye y redistribuye una variante híbrida: mantiene el IQ3_S de SC117 para los expertos enrutados y sustituye las capas densas, la cabeza de salida, una proyección de expertos y la capa MTP por Q8_0.

El objetivo declarado es el rendimiento en hardware antiguo sin `dp4a` ni tensor cores, concretamente una Tesla P100 de 16 GB, donde las capas densas en Q8_0 son mucho más rápidas que en bits bajos. El autor reporta unos 95 tokens/s en una única P100 con 256k de contexto usando el runtime Strata, y una fidelidad aproximadamente un 6% mayor respecto al Q8_0 abliterated de referencia que el IQ3_S original.

Se trata de un proyecto de aficionado, con mediciones en una sola máquina, scripts mayoritariamente generados con asistencia de IA y sin revisión línea por línea. El modelo elimina en gran medida el comportamiento de rechazo, por lo que requiere moderación y control de acceso propios antes de exponerlo a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos y capa MTP para decodificacion especulativa); detalles completos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos) |
| Longitud de contexto | 256k (reportado por el autor en sus pruebas con Strata) |
| Tipos de cuantizacion | IQ3_S (expertos enrutados), IQ2_S sustituido por Q8_0 en una capa, Q8_0 (capas densas, cabeza de salida, capa MTP), BF16 (tabla PLE), Q6_K y Q4_K sustituidos por Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-per-file (con enlace a LICENSES/README.md); el autor cita Apache 2.0 secciones 7 y 8 para la exencion de garantia |
| Formato de pesos | GGUF (dos variantes: D8H en dos shards de 17,8 GB y 41 GB; Q8_0 en dos shards, primer shard de 38,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un modelo de mezcla de expertos con capa MTP (multi-token prediction) empleada para decodificación especulativa. El modelo base Swift-Qwen4-35B-A3B, de UkisAI, es un ajuste fino que reduce el número de tokens de razonamiento. Sobre él, ISTA-DASLab aplicó una asignación de tipos GSQ-RCO (quantization type allocation) y SC117 editó 78 tensores en las capas 8 a 33: 26 proyecciones `ssm_out`/`attn_output`, 26 proyecciones down de expertos compartidos y 26 de expertos enrutados. La presencia de proyecciones `ssm_out` sugiere componentes de tipo state space en la arquitectura, aunque la model card no detalla la composición exacta.

La innovación técnica de esta ficha es la reconstrucción del Q8_0 abliterated: el autor convirtió el BF16 de Swift (revisión `b4be5d49`) a Q8_0 con llama.cpp y estimó la edición de rango 2 aplicada por SC117 (W′ = W − α₁u₁u₁ᵀW − α₂u₂u₂ᵀW), obteniendo coeficientes α ≈ 1,75 y 1,50 coherentes con la receta documentada. Las dos direcciones capturan entre el 98 y el 99% de la diferencia en expertos compartidos, entre el 56 y el 99% en `ssm_out`/`attn_output`, y entre el 36 y el 41% en expertos enrutados IQ3_S (el resto es ruido de recodificación). Los expertos enrutados de este archivo son los de SC117 sin cambios; solo las capas densas, la cabeza de salida, `blk.2.ffn_down_exps` y `blk.40` (MTP) provienen del Q8_0 reconstruido. No se dispone de datos sobre volumen o composición del dataset de entrenamiento, ni sobre uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento con modo de pensamiento reducido en tokens, heredado del ajuste Swift.
- Capacidad de mezcla de expertos con enrutamiento por tokens.
- Decodificación especulativa mediante la capa MTP (`blk.40`), cuantizada a Q8_0.
- Compatibilidad con perfiles de experto y vocabulario de borrador del Qwen4 D8H del mismo autor, gracias a que routers, embeddings y expertos no editados son idénticos byte a byte a los de ISTA.
- Comportamiento de rechazo mayoritariamente eliminado (abliterated), lo que cambia el perfil de respuestas.
- Soporte de tool calling, agentes, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en GPU Pascal antigua (Tesla P100 de 16 GB): el diseño Q8_0 en capas densas evita las penalizaciones de los tipos de bits bajos sin `dp4a`, con unos 95 tokens/s reportados a 256k de contexto con Strata. Es el escenario principal para el que se construyó el modelo.
- Servicio de chat de largo contexto en un único acelerador: la ventana de 256k permite mantener conversaciones multi-turno o documentos extensos en memoria sin sharding adicional, siempre que se acepte el coste de memoria del shard PLE en BF16 (41 GB).
- Investigación sobre edición de pesos y cuantización: el repositorio incluye el Q8_0 abliterated reconstruido y las comprobaciones por tensor, lo que lo hace útil como material de estudio de técnicas de abliteration y de asignación de tipos GSQ-RCO.
- Evaluación comparativa de runtimes: al ser byte-idéntico a ISTA en routers y embeddings y compartir expertos con SC117, sirve para medir diferencias de rendimiento entre Strata, llama.cpp y otros backends sobre el mismo grafo de expertos.
- Generación de texto sin filtros de rechazo en entornos controlados: útil para investigación de seguridad, red-teaming o estudios de sesgo, con moderación propia obligatoria.
- Prototipado de decodificación especulativa: la capa MTP en Q8_0 y el vocabulario de borrador reutilizable permiten experimentar con draft models sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado es de inferencia: aproximadamente 95 tokens/s en una Tesla P100 de 16 GB con Strata a 256k de contexto, medido en una sola máquina. El autor indica además que el modelo queda alrededor de un 6% más cerca de un Q8_0 abliterated que el IQ3_S del que parte.

## Requisitos de hardware

- VRAM estimada: el shard principal D8H ocupa 17,8 GB y el segundo shard (tabla PLE en BF16) 41 GB; el autor reporta ejecución en una P100 de 16 GB, lo que implica que parte de los pesos se gestiona fuera de la VRAM o mediante el esquema de memoria de Strata. La variante Q8_0 completa ocupa 38,2 GB solo en su primer shard.
- GPU recomendadas: Tesla P100 de 16 GB es el objetivo declarado. En GPU más modernas con `dp4a` o tensor cores, el autor recomienda usar directamente los cuants GSQ-RCO de SC117 o cuantizaciones de más bits.
- GPU de consumo: no disponible; el tamaño de los shards sugiere que no cabe en GPUs de consumo de 24 GB sin offload.
- Opciones de despliegue: Strata (runtime del autor, con parche incluido en el repositorio), llama.cpp (usado para la conversión a Q8_0), y cualquier backend compatible con GGUF; vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: ~95 tokens/s en P100 con Strata a 256k de contexto; sin datos de latencia por token ni de otros backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF | 56,4B totales (metadatos) | 256k reportado | ~95 t/s en P100; ~6% más cerca de Q8_0 que IQ3_S | other / mixed-per-file | GGUF en Hugging Face |
| SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | mismos pesos base | no disponible | referencia de la que deriva | no disponible | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | mismos pesos base | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | mismos pesos base (BF16) | no disponible | no disponible | no disponible | Hugging Face |

Los tres primeros comparten exactamente los mismos routers, embeddings y expertos no editados; las diferencias están en la asignación de tipos y en la edición abliterated. No hay datos de benchmarks que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- El modelo está abliterated: el comportamiento de rechazo está mayoritariamente eliminado, por lo que puede generar contenido dañino, peligroso o ilegal. El autor exige moderación y control de acceso propios antes de exponerlo a terceros.
- Proyecto de aficionado: las mediciones se hicieron en una sola máquina y los scripts y el parche de Strata están mayoritariamente generados con asistencia de IA y sin revisión línea por línea.
- La edición abliterated en los expertos enrutados IQ3_S de SC117 es parcial (16,5% de los bytes modificados por experto), por lo que su comportamiento difiere del Q8_0 reconstruido en esa parte.
- La licencia es `other` con esquema `mixed-per-file`; es necesario revisar LICENSES/README.md antes de cualquier uso comercial, ya que las condiciones pueden variar por archivo.
- El segundo shard de 41 GB en BF16 (tabla PLE) condiciona los requisitos de memoria y puede limitar el despliegue en equipos pequeños.
- En GPU modernas con `dp4a` o tensor cores, esta variante puede ser más lenta o menos precisa que cuantizaciones de más bits; el propio autor lo advierte.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF
- Licencias del repositorio: https://huggingface.co/Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF/blob/main/LICENSES/README.md
- Modelo base (abliterated GSQ-RCO de SC117): https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base (Swift-Qwen4-35B-A3B de UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización GSQ-RCO de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante Qwen4 D8H del mismo autor: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF
- Runtime Strata: https://github.com/Niko1221/Strata
