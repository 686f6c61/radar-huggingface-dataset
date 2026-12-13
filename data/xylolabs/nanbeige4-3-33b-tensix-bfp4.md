# Xylolabs/Nanbeige4.3-33B-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tensix-BFP4 es una cuantización del modelo de lenguaje Nanbeige4.3-33B, desarrollada por Xylolabs y publicada en Hugging Face. El modelo base, obra del equipo Nanbeige, es un transformer decoder-only de 33.118.977.024 parametros orientado a generacion de texto en ingles y chino. Esta version concreta reempaqueta los pesos en formato block floating point de 4 bits (bfloat4_b) para su ejecucion eficiente sobre aceleradores Tenstorrent Tensix, mediante las pilas tt-metal y ttnn.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: una cuantizacion GPTQ-like que reduce el peso empaquetado a 22,07 GB (frente a los 66,3 GB del repositorio completo) manteniendo las capas de atencion y MLP en BFP4 y el resto en bf16, con una divergencia media de KL de 0,0702 respecto al modelo en BF16 medida sobre 16.220 posiciones de texto en ingles y coreano. Es, por tanto, una pieza pensada para quien quiera servir un modelo de 33B en hardware Tenstorrent con un coste de memoria notablemente inferior al de la version completa.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque el rendimiento real en el hardware objetivo aun no cuenta con resultados de referencia publicados en la model card para la plataforma Blackhole (TT-QuietBox 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo llama, segun tags) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado BFP4 para Tensix) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer decoder-only de 33B parametros, etiquetado en el repositorio como "llama", lo que sugiere una estructura convencional de atencion multi-cabeza con capas MLP intercaladas (proyecciones up/gate/down). La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la ficha del modelo base, no incluida en la informacion proporcionada.

La innovacion tecnica de esta version es el pipeline de cuantizacion block floating point implementado en el repositorio tensix-bfp-gptq (v0.1.0). Los pesos de atencion y MLP se almacenan en bfloat4_b, un formato de bloque con exponente compartido que se mapea directamente al tipo ttnn.bfloat4_b del runtime tt-metal. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar las matrices y verificar el round-trip en dispositivo, y un fichero quant4.json que describe el formato por capa. La fidelidad de la cuantizacion se mide con divergencia KL frente a BF16.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y respuesta conversacional mediante plantilla de chat (apply_chat_template).
- Capacidad de codigo y matematicas: no documentada explicitamente en la informacion disponible; heredada del modelo base, sin confirmar.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion nativa en aceleradores Tenstorrent Tensix mediante ttnn, ademas de inferencia estandar con Transformers.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Un equipo con TT-QuietBox 2 o tarjetas Tensix puede cargar los pesos empaquetados en BFP4 y ejecutar inferencia con un consumo de memoria de aproximadamente 22 GB, muy por debajo de los 66 GB del modelo completo.
- Servicio de chat bilingue ingles-chino: el modelo cubre conversaciones multi-turno en ambos idiomas mediante plantilla de chat, adecuado para asistentes internos o atencion al cliente en entornos con esos dos idiomas.
- Investigacion en cuantizacion de bajo bit: el repositorio sirve como referencia reproducible para estudiar el impacto de BFP4 en un modelo de 33B, con metricas de KL y scripts de verificacion incluidos.
- Prototipado en hardware no convencional: util para equipos que evaluan la madurez del ecosistema tt-metal/ttnn frente a GPU, comparando la calidad de salida con la version BF16.
- Generacion de texto por lotes en ingles o chino: tareas de resumen, redaccion o extraccion de informacion donde el contexto no requiera ventanas extremadamente largas.
- Base para ajuste fino o destilacion sobre Tensix: al estar en safetensors y con licencia Apache 2.0, puede servir de punto de partida para experimentos de adaptacion, aunque la cuantizacion BFP4 limita el entrenamiento directo.

## Benchmarks y rendimiento

La model card solo publica la metrica de fidelidad de cuantizacion, no resultados de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 22,070 GB |
| Divergencia KL media vs BF16 | 0,0702 |
| Cobertura de la medicion KL | 16.220 posiciones (WikiText-2 test, Wikipedia en coreano) |
| Resultados en Blackhole (TT-QuietBox 2) | no disponibles aun |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: aproximadamente 22 GB para los pesos BFP4 empaquetados, mas overhead de activaciones y cache KV (no cuantificado en la informacion).
- Hardware objetivo: aceleradores Tenstorrent Tensix (tt-metal, ttnn, tt-forge). La model card menciona Blackhole y TT-QuietBox 2, sin resultados publicados aun.
- GPU consumer: no es el objetivo del artefacto; los pesos estan empaquetados para Tensix. La carga con Transformers usa dtype bfloat16 y device_map="auto", por lo que en GPU requeriria capacidad equivalente a un modelo de 33B en bf16.
- Despliegue: Transformers 5.22.2 o superior para el quickstart; scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion en dispositivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tensix-BFP4 | 33,1B | no disponible | BFP4 + bf16 | Apache 2.0 | Tenstorrent Tensix |
| Nanbeige4.3-33B (base) | 33,1B | no disponible | bf16 | Apache 2.0 | GPU/CPU generico |
| Otras cuantizaciones del base (GGUF, AWQ, etc.) | 33,1B | no disponible | 4-8 bits | Apache 2.0 | GPU/CPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0702) respecto a BF16; en tareas sensibles a precision puede degradar la calidad.
- Solo se soportan ingles y chino; el castellano no esta entre los idiomas declarados.
- No hay resultados de benchmarks de tareas ni de rendimiento en Blackhole, por lo que la idoneidad en produccion sobre Tensix no esta validada publicamente.
- El artefacto esta empaquetado para Tensix; usarlo fuera de ese hardware requiere cargarlo como bf16 con Transformers, perdiendo la ventaja de memoria.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los cambios introducidos por Xylolabs.
- El repositorio tiene muy poca traccion (188 descargas, 0 likes) y fue creado en noviembre de 2026, lo que implica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
