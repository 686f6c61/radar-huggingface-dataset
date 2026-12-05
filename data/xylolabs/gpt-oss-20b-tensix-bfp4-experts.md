# Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts es una cuantizacion del modelo abierto openai/gpt-oss-20b, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs y no modifica la arquitectura del modelo base: se limita a recodificar los pesos en formatos de coma flotante por bloques (block floating point) BFP4 y BFP8, que son los que el hardware Tensix procesa de forma nativa.

El modelo base gpt-oss-20b es un transformer de tipo mezcla de expertos (MoE) de OpenAI, con 20.914.757.184 parametros totales y licencia Apache 2.0. Esta variante conserva la logica del modelo original (generacion de texto, razonamiento, tool calling y modo de razonamiento explicito) pero reduce el peso del repositorio de 41,83 GB en BF16 a 13,218 GB en BFP4 y 22,773 GB en BFP8, con una degradacion medida en terminos de divergencia KL respecto a BF16 de 0,0636 y 0,0488 respectivamente.

La relevancia es doble: por un lado, demuestra que es viable servir un MoE de ~21.000 millones de parametros en hardware NPU no convencional con perdida de calidad acotada y cuantificada; por otro, publica el utillaje (pack_tensix.py, verify_grid.py) y los metadatos de cuantizacion (quant4.json, indices de safetensors) necesarios para reproducir el empaquetado. El repositorio esta pensado para despliegues en Tensix, no como sustituto general del modelo original en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de openai/gpt-oss-20b; pesos reempaquetados en block floating point (BFP4/BFP8) para Tensix |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (expertos enrutados en bfloat4_b; atencion y LM head en bfloat8_b; resto en bf16) y BFP8 (atencion, expertos enrutados y LM head en bfloat8_b; resto en bf16); el modelo base tambien existe en MXFP4 |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0, con la politica de uso del modelo base (USAGE_POLICY) |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json); carpetas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

El modelo no introduce cambios arquitectonicos respecto a openai/gpt-oss-20b: es un transformer con capas de mezcla de expertos en las que los expertos enrutados concentran el grueso de los parametros. La intervencion de Xylolabs es puramente de cuantizacion post-entrenamiento: los tensores se recodifican en formatos block floating point que Tensix ejecuta en hardware, con una granularidad de bloque que comparte exponente entre varios valores. En la carpeta bfp4/, los expertos enrutados van en bfloat4_b, mientras que la atencion y el LM head se mantienen en bfloat8_b y el resto en bf16; en bfp8/ la atencion, los expertos y el LM head pasan a bfloat8_b.

No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card si aporta una evaluacion de calidad de la cuantizacion: la divergencia KL media frente a BF16 se calcula sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), en texto plano. Los valores son 0,0636 para BFP4 y 0,0488 para BFP8, frente a 0,0678 para la cuantizacion MXFP4 de llama.cpp, lo que sitúa a BFP4 ligeramente por debajo de MXFP4 en divergencia y a BFP8 claramente mejor, a costa de mayor tamano (22,773 GB frente a 12,110 GB).

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base gpt-oss-20b, incluido su modo de razonamiento con etiquetas think.
- Codigo y matematicas: el modelo base esta entrenado para tareas de programacion y razonamiento cuantitativo; esta variante conserva esas capacidades sujetas a la degradacion de la cuantizacion.
- Tool calling / function calling: soportado por el modelo base; el formato de chat se aplica con apply_chat_template del tokenizador original.
- Razonamiento multi-paso y uso como agente: el modelo base esta disenado para flujos de varios pasos con llamadas a herramientas.
- Multilingue: no se documentan los idiomas soportados; la evaluacion de la cuantizacion cubre ingles y coreano.
- Ejecucion en Tensix: capacidad especifica de esta variante, con empaquetado nativo en ttnn (bfloat4_b, bfloat8_b) y verificacion de ida y vuelta mediante verify_grid.py.
- Inferencia en transformers: la carpeta bfp4/ se puede cargar con AutoModelForCausalLM en dtype bfloat16 y device_map auto.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Wormhole o Blackhole: el caso principal; el modelo se empaqueta con pack_tensix.py y se ejecuta en ttnn, aprovechando los formatos BFP4/BFP8 nativos del hardware para reducir el uso de memoria DRAM.
- Servicio de generacion de texto en entornos con NPU dedicada: al ocupar 13,218 GB en BFP4, cabe en configuraciones de memoria moderadas del acelerador y permite atender peticiones de chat multi-turno con el tokenizador y la plantilla del modelo base.
- Asistente de codigo en pipelines internos: el modelo base soporta generacion de codigo y tool calling; la variante BFP8, con menor divergencia KL (0,0488), es la opcion preferible cuando la fidelidad al BF16 importa mas que el ahorro de memoria.
- Prototipado de agentes con razonamiento explicito: el modo de razonamiento del modelo base permite trazas intermedias con etiquetas think, utiles para depurar flujos de varios pasos antes de llevarlos a produccion.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica la divergencia KL frente a BF16 y MXFP4, lo que permite usar estas carpetas como referencia en estudios de cuantizacion sobre hardware no GPU.
- Investigacion en hardware abierto: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar la conversion de tensores entre PyTorch y ttnn, util para equipos que portan modelos a Tensix.
- Procesamiento de texto en ingles y coreano: la evaluacion KL cubre ambos idiomas, de modo que son los mejor caracterizados para este artefacto, aunque no se declaren como unica cobertura.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si aporta metricas de fidelidad de la cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Notas |
|---|---|---|---|
| bfp4/ | 13,218 | 0,0636 | Expertos enrutados bfloat4_b; atencion y LM head bfloat8_b; resto bf16 |
| bfp8/ | 22,773 | 0,0488 | Atencion, expertos enrutados y LM head bfloat8_b; resto bf16 |
| BF16 (openai/gpt-oss-20b) | 41,83 | 0 | Referencia |
| MXFP4 (llama.cpp) | 12,110 | 0,0678 | Referencia externa |

La KL se mide sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 13,218 GB para la carpeta bfp4/ y 22,773 GB para bfp8/, en ambos casos empaquetados. La carga en transformers se hace en bfloat16, por lo que el consumo en GPU durante la inferencia sera mayor que el tamano empaquetado.
- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole, mediante tt-metal y ttnn.
- GPU consumer: la carga en transformers con dtype bfloat16 y device_map auto puede requerir mas memoria que el tamano empaquetado; no se documenta el consumo exacto ni que quepa en GPUs de consumo concretas.
- Despliegue: ttnn (open_device, as_tensor con bfloat4_b/bfloat8_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG), transformers con AutoModelForCausalLM, y scripts propios pack_tensix.py y verify_grid.py. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts | 20.914.757.184 | no disponible | BFP4/BFP8 para Tensix | 13,218 GB (BFP4) / 22,773 GB (BFP8) | Apache 2.0 | Hugging Face, 226 descargas |
| openai/gpt-oss-20b (BF16) | 20.914.757.184 | no disponible | BF16 | 41,83 GB | Apache 2.0 | Hugging Face (modelo base) |
| gpt-oss-20b en MXFP4 (llama.cpp) | 20.914.757.184 | no disponible | MXFP4 | 12,110 GB | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos; no se dispone de datos de benchmarks de tareas para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: KL de 0,0636 en BFP4 y 0,0488 en BFP8 frente a BF16; no es un reemplazo exacto del modelo original.
- El artefacto esta pensado para Tensix; su uso en GPU o CPU requiere cargar la carpeta en transformers, con un consumo de memoria no documentado y potencialmente superior al tamano empaquetado.
- No se documentan los idiomas soportados; la evaluacion de calidad solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta medido en esta variante.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en dominios sensibles.
- Sesgos: no se documentan sesgos especificos de esta variante; se heredan los del modelo base, no detallados en la informacion disponible.
- Licencia Apache 2.0 con la politica de uso del modelo base (USAGE_POLICY); conviene revisarla antes de uso comercial.
- El repositorio se reorganizo el 2026-11-27: BFP4 y BFP8 pasaron a un unico repo, anteriormente gpt-oss-20b-Tenstorrent-Tensix-BFP4 y gpt-oss-20b-Tenstorrent-Tensix-BFP8; los enlaces antiguos pueden quedar obsoletos.
- No se publican benchmarks de tareas, latencias ni throughput, lo que limita la evaluacion previa a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper del modelo base (gpt-oss-120b & gpt-oss-20b): https://arxiv.org/abs/2508.10925
- Licencia: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix/blob/main/LICENSE
