# SourceHat-Labs/HY4-Flash-EXL3-8.0bpw

## Resumen

HY4 Flash EXL3 8.0 bpw es una cuantizacion downstream del checkpoint de instrucciones Hy4-flash de Tencent, publicada por SourceHat-Labs. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 8.311.561.126 parametros totales declarados en los safetensors del repositorio, aunque la model card describe una estructura de 41 bloques con 512 expertos enrutados por bloque, lo que sugiere un recuento de parametros parcial o agregado que no refleja la totalidad del artefacto empaquetado. El repositorio ocupa 230.237.120.662 bytes (214,43 GiB) repartidos en 2.698 ficheros de pesos.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un empaquetado de cuantizacion con un runtime propio: los expertos enrutados se cuantizan a 8,0 bits por peso con EXL3, mientras que la cabeza de salida, la vision, el modulo de drafting DFly2 y las tablas Engram conservan o adaptan sus precisiones originales. El resultado no es cargable con Transformers ni con ExLlamaV3 estandar, y requiere el codigo de serving incluido en el repositorio.

El modelo conserva la codificacion posicional original con una ventana operativa por defecto de 524.288 tokens y un limite nativo de 1.048.576 tokens. La licencia es la Tencent Hy License, no una licencia open source permisiva, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con 41 bloques, 512 expertos enrutados por bloque, vision y draft DFly2 |
| Parametros totales | 8.311.561.126 (segun safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens operativos por defecto; 1.048.576 tokens limite nativo |
| Tipos de cuantizacion | EXL3 a 8,0 bits por peso en expertos enrutados; cabeza de salida en BF16; Engram en FP8 E4M3 con escalas BF16; vision y draft en precision original |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (license: other, license_name: tencent-hy-license) |
| Formato de pesos | safetensors (2.698 ficheros, 230.237.120.662 bytes / 214,43 GiB) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer MoE con 41 bloques y 512 expertos enrutados por bloque. Esta version no introduce cambios de comportamiento ni fine-tuning adicional: es una cuantizacion estandar del checkpoint de instrucciones. Los expertos enrutados se empaquetan en EXL3 a 8,0 bits por peso, agrupados por capa y experto en `standard-expert-packs/8p0-tp3/`. La cabeza de salida permanece en BF16, y se retienen los pesos nativos de vision y del modulo de drafting DFly2 de cinco bloques.

Una innovacion tecnica destacable es el uso de tablas Engram en cuatro tablas FP8 E4M3 con escalas BF16, mapeadas en memoria del host en lugar de residentes en VRAM. El runtime incluido soporta CUDA P2P directo, RoPE original, Engram respaldado por host y DFly2 nativo. Los cargadores estandar de Transformers y ExLlamaV3 no soportan este layout de expert pack, por lo que el despliegue exige el codigo de serving del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 1.048.576 tokens nativos).
- Razonamiento y decodificacion especulativa mediante el modulo DFly2 nativo de cinco bloques.
- Procesamiento de vision, al conservar los pesos de vision originales.
- Almacenamiento Engram respaldado por host para recuperacion de conocimiento fuera de VRAM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar historiales de hasta 524.288 tokens por defecto, adecuado para revision de contractos, expedientes o bases de codigo completas en una sola pasada.
- Asistentes conversacionales de largo recorrido: la ventana nativa de 1.048.576 tokens permite mantener contexto de sesiones muy prolongadas sin truncamiento agresivo.
- Pipelines multimodales con vision: al conservar los pesos de vision, puede integrarse en flujos que combinen imagenes y texto, aunque la model card advierte que la generacion con vision no se ha verificado en el fixture de pruebas.
- Despliegue en infraestructura multigpu: el empaquetado esta probado en 3 GPUs de 64 GiB interconectadas por peer, lo que encaja en nodos con A100 80GB o H100 80GB configurados en tensor paralelo.
- Investigacion sobre cuantizacion MoE: sirve como referencia para estudiar el impacto de EXL3 a 8 bits en expertos enrutados frente al BF16 original.
- Recuperacion de conocimiento con Engram: las tablas host-backed permiten separar el almacenamiento de conocimiento de la VRAM, util en entornos con memoria de GPU limitada pero RAM de host abundante.
- Serving con decodificacion especulativa: el modulo DFly2 permite comparar latencia con y sin drafting en cargas de trabajo de texto corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta mediciones de un fixture de verificacion: con una asignacion KV Q8 compartida de 1.400.064 tokens, cuatro peticiones de texto corto produjeron los mismos primeros 16 tokens greedy por peticion con DFly2 nativo y sin drafting. La decodificacion tardo 23,88 s sin drafting y 69,99 s con drafting en ese fixture. El propio autor advierte que son resultados de fixture, no cifras de throughput de serving.

## Requisitos de hardware

- VRAM: el repositorio ocupa 214,43 GiB en disco; el autor advierte que el valor de 8,0 bpw se aplica solo a expertos enrutados y no es la precision media ni la VRAM residente del artefacto completo. Hay que reservar memoria para draft, cache KV y buffers del runtime.
- GPU probadas: 3 GPUs de 64 GiB interconectadas por peer (por ejemplo, A100 80GB o H100 80GB en configuracion tensor paralelo de 3).
- GPU de consumo: no disponible; el tamano del artefacto y el requisito de P2P sugieren que no cabe en GPUs consumer de 24 GB.
- Cache KV: la verificacion uso una asignacion compartida Q8 de 1.400.064 tokens, que es capacidad agregada del pool, no limite por peticion.
- Despliegue: requiere el codigo de serving incluido en `runtime/hy4-exl3-serving-source.tar.gz`, el perfil de referencia `runtime/REFERENCE-PROFILE.json` y la guia `runtime/SERVING.md`. Transformers y ExLlamaV3 estandar no son compatibles.
- Latencia: 23,88 s sin drafting y 69,99 s con drafting para cuatro peticiones cortas en el fixture; no hay cifras de throughput sostenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| HY4-Flash-EXL3-8.0bpw | 8.311.561.126 (safetensors) | 524.288 / 1.048.576 | safetensors EXL3 + runtime propio | Tencent Hy License | Cuantizacion downstream, requiere serving propio |
| tencent/Hy4-flash (base) | no disponible | 524.288 / 1.048.576 | BF16 original | Tencent Hy License | Modelo fuente sin cuantizar |
| Otras cuantizaciones EXL3 de Hy4-flash | no disponible | no disponible | EXL3 | Tencent Hy License | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre alternativas de otros autores con las que comparar parametros, rendimiento o disponibilidad.

## Limitaciones y advertencias

- La licencia Tencent Hy License no es open source permisiva; el uso comercial esta sujeto a los terminos del fichero LICENSE del repositorio.
- El modelo no es cargable con Transformers ni con ExLlamaV3 estandar; exige el runtime propio incluido, lo que limita la portabilidad.
- El valor de 8,0 bpw corresponde solo a expertos enrutados y no debe interpretarse como precision media ni como VRAM residente del artefacto completo.
- La verificacion publicada cubre solo cuatro peticiones de texto corto; no se ha validado el uso completo del pool de 1M tokens con historiales reales, la latencia de serving a 1M tokens ni la generacion con vision.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- El rendimiento con drafting resulto peor que sin drafting en el fixture (69,99 s frente a 23,88 s), por lo que la decodificacion especulativa no debe asumirse como mejora universal.
- El repositorio ocupa 214,43 GiB en disco, lo que exige almacenamiento y ancho de banda de carga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/HY4-Flash-EXL3-8.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Revision del modelo base: https://huggingface.co/tencent/Hy4-flash/tree/d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959
- Licencia: LICENSE (incluida en el repositorio)
- Runtime de serving: runtime/hy4-exl3-serving-source.tar.gz (incluido en el repositorio)
- Perfil de referencia: runtime/REFERENCE-PROFILE.json (incluido en el repositorio)
- Guia de serving: runtime/SERVING.md (incluida en el repositorio)
- Verificacion de release: release-verification.json (incluido en el repositorio)
