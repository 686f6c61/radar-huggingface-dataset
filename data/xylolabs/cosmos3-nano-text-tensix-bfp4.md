# Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantizacion del modelo de texto de nvidia/Cosmos3-Nano, publicada por Xylolabs y optimizada para su ejecucion sobre aceleradores Tenstorrent Tensix. Se trata de un checkpoint derivado que conserva unicamente la torre de texto del modelo original: el generador, el codificador de vision, el VAE de video y el tokenizador de audio han sido descartados. El resultado es un modelo de generacion de texto de 8.190.735.360 parametros (8,19 mil millones) que ocupa 6,397 GB en su variante bfp4 y 9,870 GB en bfp8.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion en formato de coma flotante por bloques (block floating point) aplicado a hardware NPU no convencional. Xylolabs publica dos formatos, bfloat4_b y bfloat8_b, junto con una comparativa de divergencia KL frente al modelo en BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa: 0,03028 de KL medio para bfp4 y 0,00078 para bfp8 sobre 16.272 posiciones de texto en ingles y coreano.

El modelo esta pensado para desarrolladores que despliegan inferencia en hardware Tenstorrent mediante tt-metal, tt-transformers o tt-forge, no para uso general en GPU convencionales. La licencia OpenMDW-1.1 se hereda del modelo base, mientras que los scripts de empaquetado y verificacion aportados por Xylolabs se distribuyen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (torre de texto de Cosmos3-Nano; el modelo base se identifica como Qwen3-VL-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (bfp4) en atencion y MLP; bfloat8_b (bfp8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | OpenMDW-1.1 (pesos); Apache-2.0 (scripts pack_tensix.py y verify_grid.py) |
| Formato de pesos | safetensors con metadatos de cuantizacion por bloques (quant4.json, model.safetensors.index.json) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base nvidia/Cosmos3-Nano, que segun la model card NVIDIA identifica como Qwen3-VL-8B. Se conserva la pila de atencion y las capas MLP del decoder, mientras que se eliminan las torres multimodales (vision, video y audio). La cuantizacion emplea block floating point: las matrices de atencion y MLP se almacenan en bfloat4_b o bfloat8_b, y el resto de tensores permanece en bf16. El repositorio incluye scripts para empaquetar cada matriz en el formato Tensix y verificar la ida y vuelta de valores empaquetados frente al tensor original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO, ya que la model card del checkpoint cuantizado no los detalla. La innovacion tecnica destacable es la propia metodologia de cuantizacion por bloques orientada a NPU: la tabla de carpetas reporta la divergencia KL media frente a BF16 sobre 16.272 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como con la plantilla de chat, lo que permite cuantificar la degradacion de cada formato.

## Capacidades

- Generacion de texto autoregresiva en ingles y, segun la evaluacion de KL, tambien en coreano.
- Razonamiento y respuesta conversacional mediante plantilla de chat (apply_chat_template).
- Inferencia en precision mixta: atencion y MLP en bfp4 o bfp8, resto en bf16.
- Ejecucion sobre hardware Tenstorrent Tensix a traves de ttnn, tt-transformers y tt-forge.
- Compatibilidad con el ecosistema transformers para carga y generacion en CPU/GPU convencionales.
- No incluye vision, video ni audio: esas torres fueron eliminadas del checkpoint.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia de texto en aceleradores Tenstorrent: el formato bfp4 reduce el peso a 6,397 GB y permite ejecutar el modelo en NPUs Tensix mediante tt-metal v0.81.1, con la configuracion de precision documentada en la model card.
- Evaluacion de cuantizacion en produccion: la tabla de KL frente a BF16 (0,03028 para bfp4 y 0,00078 para bfp8) sirve para decidir que formato usar segun el presupuesto de calidad y memoria en cada aplicacion.
- Generacion de texto en ingles y coreano: la validacion sobre WikiText-2 y Wikipedia coreana respalda su uso en asistentes y resumenes en ambos idiomas.
- Chat multi-turno con plantilla de chat: el ejemplo de la model card muestra el flujo completo con apply_chat_template y generate para preguntas y respuestas.
- Prototipado en transformers antes de portar a Tensix: el mismo checkpoint se carga con AutoModelForCausalLM en bfloat16 y device_map auto, lo que facilita validar prompts en GPU antes del despliegue en NPU.
- Verificacion de integridad de pesos cuantizados: los scripts pack_tensix.py y verify_grid.py permiten comprobar que el empaquetado bfp4/bfp8 reproduce los valores originales, util en pipelines de CI para artefactos de modelos.
- Investigacion sobre block floating point: el repositorio tensix-bfp-gptq y los metadatos quant4.json aportan un caso reproducible de cuantizacion GPTQ con formatos bfloat4_b y bfloat8_b.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta divergencia KL media frente a BF16 sobre 16.272 posiciones de texto:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| text-bfp4 | 6,397 | 0,03028 |
| text-bfp8 | 9,870 | 0,00078 |
| BF16 (base) | 16,38 | 0 |
| Q4_K_M (llama.cpp) | 5,028 | 0,03370 |

## Requisitos de hardware

- VRAM estimada: el checkpoint bfp4 ocupa 6,397 GB y el bfp8 9,870 GB; el BF16 de referencia 16,38 GB. La carga en transformers con dtype bfloat16 requiere espacio equivalente al formato en disco mas overhead de activaciones.
- GPU recomendadas: no disponibles para el formato Tensix; para la ruta transformers se necesita una GPU con al menos 10-16 GB de memoria segun formato (por ejemplo, RTX 4090 para bfp8 en bf16, o GPUs de datacenter A100/H100 para mayor margen).
- Cabe en GPU de consumo: si, el formato bfp4 (6,397 GB) es apto para GPUs de consumo con 8 GB o mas al cargarse en bf16; el bfp8 requiere 12 GB o mas.
- Opciones de despliegue: tt-metal v0.81.1 con tt-transformers y la flag --use_hf_rope; tt-forge con pjrt-plugin-tt 1.4.0; transformers con AutoModelForCausalLM; llama.cpp solo como referencia comparativa Q4_K_M, no como formato de este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 (este) | 8,19 B | no disponible | bfp4/bfp8 safetensors | OpenMDW-1.1 | Hugging Face, 205 descargas |
| nvidia/Cosmos3-Nano (BF16) | 8,19 B (torre de texto) | no disponible | safetensors bf16 | OpenMDW-1.1 | Hugging Face |
| Q4_K_M de llama.cpp (referencia en la card) | 8,19 B | no disponible | GGUF | OpenMDW-1.1 | no disponible como repo propio |

## Limitaciones y advertencias

- Es un checkpoint unicamente de texto: no conserva vision, video ni audio del modelo base, por lo que no puede usarse para tareas multimodales.
- La cuantizacion bfp4 introduce una divergencia KL media de 0,03028 frente a BF16, superior a la del formato bfp8 (0,00078); en aplicaciones sensibles a la precision conviene validar con bfp8 o BF16.
- La evaluacion de calidad se limita a 16.272 posiciones de ingles y coreano; el rendimiento en otros idiomas no esta documentado.
- La licencia OpenMDW-1.1 se hereda del modelo base y debe revisarse antes de uso comercial; los scripts de Xylolabs son Apache-2.0 y tienen condiciones distintas.
- El despliegue en Tensix exige versiones concretas (tt-metal v0.81.1, pjrt-plugin-tt 1.4.0) y configuraciones de precision especificas; fuera de ese stack el rendimiento no esta garantizado.
- No se han publicado datos de sesgos, tasa de alucinacion ni longitud de contexto, lo que limita la evaluacion para produccion.
- El modelo base se identifica como Qwen3-VL-8B segun NVIDIA; conviene contrastar esa correspondencia en la documentacion oficial antes de asumir capacidades heredadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- tt-metal v0.81.1: https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
