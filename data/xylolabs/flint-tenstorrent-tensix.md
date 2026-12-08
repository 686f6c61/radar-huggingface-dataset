# Xylolabs/flint-Tenstorrent-Tensix

## Resumen

flint-Tenstorrent-Tensix es una version cuantizada del modelo de lenguaje RecursiveSI/flint, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base RecursiveSI/flint se distribuye bajo licencia Apache 2.0 y esta orientado a generacion de texto, con soporte de plantilla de chat conversacional. Xylolabs aplica una cuantizacion de bloque en punto flotante (block-floating-point, BFP) en formato bfloat4_b sobre las capas de atencion, las capas MLP y los expertos enrutados y compartidos, manteniendo el resto de tensores en bf16.

El resultado es un paquete de pesos de 23,299 GB (empaquetado) dentro de un repositorio de 79,6 GB, con una divergencia media de KL de 0,374 respecto al modelo en BF16 sobre 16.320 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. Esa metrica se situa por debajo del limite de referencia fijado en 1,5 veces el Q4_K_M, lo que indica una degradacion controlada de la distribucion de salida.

La relevancia del modelo es de nicho pero clara: permite ejecutar un LLM cuantizado directamente sobre hardware Tensix mediante tt-metal y ttnn, sin depender de GPU convencionales. Incluye scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py) para validar el round-trip de los pesos en el dispositivo. No se dispone de informacion sobre el tamano en parametros, la longitud de contexto ni la composicion del dataset del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE): el modelo base incluye expertos enrutados y compartidos; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, MLP y expertos enrutados/compartidos; resto en bf16; referencia Q4_K_M en las metricas |
| Idiomas soportados | no disponible en la model card (las metricas de calibracion cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json); empaquetado para ttnn (bfloat4_b, TILE_LAYOUT) |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint emplea una arquitectura transformer con mezcla de expertos, segun se deduce de la presencia de expertos enrutados y compartidos citados en la model card. Xylolabs no modifica la topologia: aplica cuantizacion post-entrenamiento de tipo GPTQ con representacion de bloque en punto flotante (BFP) sobre los tensores de atencion, MLP y expertos, y conserva el resto en bf16. El formato bfloat4_b es nativo de ttnn y se almacena en layout TILE para su uso directo en las NPU Tensix.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La unica innovacion tecnica documentada es el pipeline de cuantizacion BFP4 especifico para Tensix, junto con las herramientas de empaquetado y verificacion que garantizan que los valores empaquetados en el dispositivo coinciden con los tensores originales (comprobacion con torch.equal sobre el round-trip).

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat conversacional (apply_chat_template).
- Razonamiento y respuesta a preguntas en formato multi-turno, segun el ejemplo de la model card.
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Ejecucion alternativa en GPU/CPU con Transformers 5.22.2 o superior usando dtype bfloat16 y device_map auto.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no documentada; las metricas de calibracion usan texto en ingles y coreano, lo que sugiere cierta capacidad en ambos idiomas, pero no se confirma el conjunto completo de idiomas.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo empaquetado en bfp4/ sobre NPU Wormhole o Blackhole usando ttnn, apropiado cuando se quiere evitar GPU convencionales y aprovechar la aceleracion nativa de bfloat4_b en layout TILE.
- Validacion de pipelines de cuantizacion: uso de pack_tensix.py y verify_grid.py para comprobar que el round-trip de pesos empaquetados coincide con los tensores originales antes de pasar a produccion.
- Servicio conversacional de bajo coste energetico: al reducir el peso a 23,299 GB empaquetados frente al repo de 79,6 GB, encaja en entornos con restricciones de memoria y consumo donde se prioriza el throughput sobre la fidelidad absoluta.
- Evaluacion de degradacion por cuantizacion: la metrica de KL (0,374) frente a BF16 permite comparar el impacto de BFP4 con Q4_K_M en tareas de texto en ingles y coreano antes de adoptar el formato.
- Prototipado de asistentes en ingles y coreano: las metricas de calibracion cubren ambos idiomas, por lo que es razonable usarlo en demos de chat en esos idiomas, verificando calidad de forma empirica.
- Investigacion en formatos de bloque: util para estudiar el comportamiento de bfloat4_b en capas de atencion y expertos MoE, comparando con alternativas de cuantizacion entera.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 23,299 |
| KL media a BF16 | 0,374 |
| Posiciones evaluadas | 16.320 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano, texto plano y plantilla de chat |
| Limite de referencia | 1,5 veces el Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a BENCHMARKS.md del repositorio para la comparacion completa, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete empaquetado ocupa 23,299 GB, por lo que en bf16 con Transformers se requiere memoria adicional para activaciones y cache KV.
- GPU recomendadas: no especificadas; la via principal es NPU Tenstorrent Tensix (Wormhole, Blackhole). La ejecucion en GPU/CPU es posible con Transformers 5.22.2 y device_map auto, pero sin requisitos documentados.
- Cabe en consumer GPU: no confirmado; el tamano empaquetado de 23,299 GB sugiere que una GPU de 24 GB podria quedar al limite, pero no hay datos oficiales.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix (ruta principal), tt-forge como stack asociado, y Transformers para la ruta generica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/flint-Tenstorrent-Tensix | no disponible | no disponible | BFP4 (bfloat4_b) + bf16 | Apache 2.0 | Hugging Face, 236 descargas |
| RecursiveSI/flint (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M del base | no disponible | no disponible | Q4_K_M | segun base | usada como umbral de KL |

No se dispone de datos suficientes para comparar rendimiento en tareas con alternativas de la misma categoria. La unica comparacion documentada es la divergencia KL frente a BF16 y frente al umbral Q4_K_M.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,374 respecto a BF16; aunque queda por debajo del umbral de 1,5 veces Q4_K_M, no es una perdida nula y puede afectar a tareas sensibles a la precision.
- El modelo esta optimizado para NPU Tensix; fuera de ese hardware se pierde la ventaja de bfloat4_b y se ejecuta en bf16, con el coste de memoria asociado.
- Requiere Transformers 5.22.2 o superior para el quickstart; versiones anteriores pueden no cargar correctamente los metadatos de cuantizacion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en los datos proporcionados.
- Cobertura idiomatica no documentada; las metricas solo cubren ingles y coreano, por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.
- El repositorio pesa 79,6 GB, aunque el paquete util es de 23,299 GB; conviene descargar solo la carpeta bfp4/ con --include para evitar transferencias innecesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/LICENSE
