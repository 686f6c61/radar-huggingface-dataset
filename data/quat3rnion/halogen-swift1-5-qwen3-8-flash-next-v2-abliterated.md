# Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2-abliterated

## Resumen

Halogen Swift1.5 Qwen3.8 Flash Next v2 abliterated es un checkpoint experimental publicado por el usuario Quat3rnion en Hugging Face. Se trata de una composicion por reemplazo directo de tensores: parte del modelo base ukisai/Swift1.5-Qwen3.8-Flash-Next en BF16 y sustituye exactamente 149 tensores seleccionados por los valores BF16 originales del donante orcarouter/Qwen3.8-Flash-Next-Uncensored, antes de convertirlo al formato nativo Halogen HGN v2. El resultado se distribuye como un unico fichero `.hgn` de 66.687.678.432 bytes (unos 62,1 GiB).

El modelo hereda la arquitectura del linaje Qwen3.8-Flash-Next, que el autor etiqueta como MoE, aunque la model card no detalla numero de parametros totales ni activos. La composicion incluye tensores de embeddings, proyecciones down de expertos enrutados y compartidos, writers de salida de atencion, writers MTP y la proyeccion de valores PLE. El tokenizer, la plantilla de chat, la configuracion y los activos de vision se conservan del modelo objetivo Swift.

La relevancia de esta ficha es limitada y conviene subrayarla: el propio autor declara explicitamente que no se han realizado pruebas de carga ni de calidad de inferencia sobre este fichero, que el comportamiento de rechazo, la longitud de razonamiento, la perplejidad, MTP, vision, tool use, contexto largo, throughput y memoria en tiempo de ejecucion estan sin probar, y que no se ha desplegado en ningun entorno. El nombre historico del repositorio se mantiene por compatibilidad, pero no certifica la eliminacion de rechazos ni la calidad del nuevo artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (segun tags del autor; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | conversion nativa HGN v2 con codecs HT/I4R (no es HT43); cuantizacion de 4 bits segun tags |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (license: other) |
| Formato de pesos | `.hgn` nativo de Halogen (no safetensors, no GGUF) |
| Tamano del fichero principal | 66.687.678.432 bytes |
| SHA-256 del fichero | a32b3c26380947864783242bbdebbb6e0f5dddb5cae3d1f89d1e2abfe12fce7a |
| Modelos base | ukisai/Swift1.5-Qwen3.8-Flash-Next, orcarouter/Qwen3.8-Flash-Next-Uncensored, Qwen/Qwen3.8-Flash-Next |
| Tensores reemplazados | 149 nombres seleccionados del donante |
| Tensores de origen | 1.658 tensores fuente, 2.349 tensores de salida |
| Tamano del repo | 223,2 GB |
| Libreria | halogen |
| Descargas / likes | 0 / 20 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de los tags (`moe`, `qwen`, `swift`). No se especifican capas, dimensiones ocultas, numero de expertos, tamano de vocabulario ni longitud de contexto nativa. Tampoco se detalla el dataset de entrenamiento del modelo original, el numero de tokens, ni si hubo fases de RLHF o DPO.

Lo que si se documenta con precision es el procedimiento de composicion. Se partio del checkpoint BF16 de Swift1.5-Qwen3.8-Flash-Next fijado en el commit `0bd4fe22431372cdad1979267d3ab45aa7e6150a` y del checkpoint BF16 de Qwen3.8-Flash-Next-Uncensored fijado en `8336e613ea508b13c2159bd0f68965d97a606b95`. Se reemplazaron 149 tensores del donante sobre el objetivo, incluyendo embeddings seleccionados, proyecciones down de expertos enrutados, proyecciones down de expertos compartidos, writers de salida de atencion, writers MTP y la proyeccion de valores PLE. El resto de tensores permanece intacto del origen Swift. La lista de nombres seleccionados tiene SHA-256 `edae870c34e575ca07e00a389e647884993f05bab73295fa25d2607785549e2c`.

La conversion se ejecuto el 2026-10-14 con la herramienta `bf16-to-hgn` en perfil v2, backend HIP para HT e I4R y CPU para Q4CP, semilla 0, 2 hilos y beam 128. La verificacion completa con `verify --decode-backend hip` valido el esquema de manifiesto 2, la procedencia atestiguada, los 1.658 tensores fuente, los 2.349 tensores de salida y 118.785.459.868 bytes de payload. Los 131 recibos de hash de shards objetivo y los 149 hashes de tensores donantes coincidieron con los metadatos fijados. El SHA-256 del encoder es `b44f94ea6f9e76899102aa125526436558cfe58b2b4047c5bc3eda43f3eb29df` y el del manifiesto `706986f4a9cd6e3e0c8dc89f14275629fd126eb8b1286da265d83a9724d5ca6d`. Estas comprobaciones acreditan fidelidad de origen y conversion, no calidad de inferencia.

No se empleo proyeccion de direccion de rechazo, delta aditivo, hessianos de calibracion ni reutilizacion de payload HGN de stock. Los sidecars generados localmente (n-gram, vision, tokenizer/config y manifiesto) no se han subido en este commit.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`, aunque no hay pruebas de calidad publicadas para este checkpoint.
- Razonamiento y modo thinking: el modelo base Qwen3.8-Flash-Next suele incorporar etiquetas think, pero el autor no ha validado el comportamiento en este artefacto.
- Codigo y matematicas: no disponible; sin benchmarks ni pruebas publicadas.
- Vision: el modelo objetivo conserva activos de vision, pero el autor declara que vision esta sin probar en este fichero.
- Tool calling / function calling: no probado; el autor lo lista explicitamente como no validado.
- Agentes y razonamiento multi-paso: no probado.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- MTP (multi-token prediction): los writers MTP se incluyen en la composicion, pero su funcionamiento no se ha validado.
- Comportamiento de rechazo: el nombre incluye "abliterated", pero el autor advierte que el nombre historico no establece eliminacion de rechazos para este nuevo artefacto.

## Casos de uso

- Investigacion sobre composicion de tensores: el artefacto sirve como caso de estudio reproducible de reemplazo directo de 149 tensores entre dos checkpoints BF16, con hashes y manifiesto verificables, para estudiar el efecto de intervenciones quirurgicas en modelos MoE.
- Auditoria de procedencia de pesos: los recibos de hash de los 131 shards objetivo y los 149 tensores donantes permiten validar la cadena de custodia en pipelines de publicacion de modelos.
- Desarrollo de tooling Halogen: el fichero `.hgn` v2 y su manifiesto son utiles para probar el encoder, el verificador y los codecs HT/I4R en un caso real de 66,7 GB.
- Pruebas de carga en motores Halogen: aunque el autor no las ha realizado, el checkpoint puede emplearse para validar compatibilidad de motores con HGN v2 y backend HIP.
- Estudio de formatos propietarios frente a estandares: comparar el coste de adopcion de `.hgn` frente a safetensors/GGUF en terminos de ecosistema y portabilidad.
- Referencia negativa en evaluaciones de calidad: al no existir pruebas de inferencia, el modelo puede usarse como ejemplo de publicacion que separa fidelidad de conversion de calidad funcional.
- Docencia sobre riesgos de nombres historicos: ilustra como un nombre de repositorio puede inducir a error sobre las capacidades reales del artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no se realizaron pruebas de carga ni de calidad de inferencia, y que los resultados historicos del artefacto anterior (proyeccion de direccion de rechazo, transplante calibrado de 353 writers, compactacion y benchmarks medidos) no deben atribuirse a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero principal ocupa 66,7 GB y el repo completo 223,2 GB, por lo que se requiere al menos un dispositivo con memoria suficiente para el payload y los sidecars, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles; los tags mencionan `gfx1151` y `rocm`, lo que apunta a hardware AMD con ROCm, pero el autor no cualifica ninguna configuracion.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama y LM Studio no pueden cargar el formato `.hgn`. Se requiere un motor Halogen compatible y activos externos coincidentes; el autor declara que no ha cualificado ninguna configuracion de runtime.
- Latencia y throughput: no disponibles; sin pruebas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halogen-swift1.5-qwen3.8-flash-next-v2-abliterated | no disponible | no disponible | `.hgn` | swift-open-license-1.0 | Hugging Face, 0 descargas |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 (safetensors presumiblemente) | no disponible | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored (donante) | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | no disponible | safetensors presumiblemente | no disponible | Hugging Face |

No hay datos de rendimiento comparables publicados para este checkpoint. Las diferencias principales frente a sus bases son el formato propietario `.hgn`, la composicion de 149 tensores y la ausencia de validacion funcional.

## Limitaciones y advertencias

- Sin pruebas de inferencia: el autor declara que no se realizaron pruebas de carga, calidad, rechazo, razonamiento, perplejidad, MTP, vision, tool use, contexto largo, throughput ni memoria.
- Sin despliegue: no se ha ejecutado en ningun entorno de produccion.
- Formato incompatible con el ecosistema estandar: transformers, vLLM, llama.cpp, Ollama y LM Studio no pueden cargarlo; requiere motor Halogen y activos externos coincidentes no incluidos en el commit.
- Sidecars no subidos: los activos n-gram, vision, tokenizer/config y manifiesto generados localmente no estan en el repositorio; la compatibilidad con sidecars historicos no se ha validado en runtime.
- Nombre enganoso: "abliterated" figura en el nombre y en el tag, pero el autor advierte que el nombre historico no establece eliminacion de rechazos para este artefacto.
- Resultados historicos no aplicables: los benchmarks del artefacto anterior (353 writers, proyeccion de rechazo) no deben atribuirse a este checkpoint.
- Riesgo de alucinacion y sesgos: no evaluados; sin datos.
- Idiomas: no declarados; sin garantias multilingues.
- Licencia: swift-open-license-1.0 con `license: other`; conviene revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Repositorio de gran tamano (223,2 GB) con 0 descargas: senal de falta de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-09-30) y actualizacion (2026-10-14): verificar coherencia temporal si se integra en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2-abliterated
- Licencia: https://huggingface.co/Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2-abliterated/blob/main/LICENSE
- Model card historica (commit 69a85db): https://huggingface.co/Quat3rnion/halogen-swift1.5-qwen3.8-flash-next-v2-abliterated/blob/69a85db2628c7444642e10aae4fed75943eebde3/README.md
- Modelo base objetivo: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/tree/0bd4fe22431372cdad1979267d3ab45aa7e6150a
- Modelo donante: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored/tree/8336e613ea508b13c2159bd0f68965d97a606b95
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
