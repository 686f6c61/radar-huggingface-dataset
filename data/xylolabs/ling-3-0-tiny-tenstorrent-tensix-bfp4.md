# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base inclusionAI/Ling-3.0-tiny realizada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original emplea una arquitectura hibrida denominada bailing_hybrid, que combina mecanismos de atencion lineal (KDA), atencion multi-cabeza latente (MLA) y capas de mezcla de expertos (MoE) densas. Esta version reempaqueta los pesos en formato block floating point de 4 bits (bfloat4_b) para aprovechar las unidades de computo matricial de las NPU de Tenstorrent, reduciendo el peso de 15,79 GB en BF16 a 4,79 GB empaquetados.

El modelo resuelve el problema de desplegar un LLM de aproximadamente 7.900 millones de parametros en hardware no-GPU con un coste de memoria muy contenido y una degradacion de calidad controlada. La cuantizacion se valida con una divergencia KL media de 0,0903 frente a BF16 sobre 16.276 posiciones de texto en ingles y coreano, frente a 0,0670 del Q4_K_M de llama.cpp, lo que la situa dentro del limite de 1,5 veces la referencia Q4_K_M que fija el propio autor.

Es relevante ahora porque amplia el ecosistema de inferencia de Ling-3.0-tiny mas alla de CUDA y llama.cpp, ofreciendo una ruta nativa para aceleradores Tensix mediante tt-metal y ttnn. La licencia MIT del modelo base se mantiene, aunque el codigo de modelado original conserva su cabecera Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido bailing_hybrid (KDA + MLA + MoE) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en KDA, MLA, MLP denso, expertos y LM head; resto en bf16/float32 |
| Idiomas soportados | no disponible (la validacion KL cubre ingles y coreano) |
| Licencia | MIT (modelo base); codigo de modelado Apache-2.0 |
| Formato de pesos | safetensors (carpeta bfp4/), con metadatos quant4.json e index.json |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura hibrida etiquetada como bailing_hybrid, que integra atencion lineal del tipo KDA (kernelized dot-product attention) y atencion multi-cabeza latente (MLA) junto con capas de mezcla de expertos. Esta version cuantizada conserva la topologia original y sustituye unicamente el almacenamiento de los pesos: KDA, MLA, MLP denso, expertos y LM head se guardan en bfloat4_b, mientras que el resto de tensores permanece en bf16 o float32. El empaquetado block floating point agrupa valores en bloques con un exponente compartido, lo que encaja con las unidades matriciales de las NPU Tensix.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion se ha validado midiendo la divergencia KL frente a BF16 sobre 16.276 posiciones de WikiText-2 (test) y Wikipedia en coreano, tanto en texto plano como con la plantilla de chat. El autor documenta una excepcion de empaquetado en q_b_proj y kv_a_proj_with_mqa de las capas 3, 7, 11, 15, 19 y 23, donde se conservan las primeras 128 y 512 filas respectivamente y se reordena el sufijo rotatorio en filas pares e impares.

## Capacidades

- Generacion de texto autoregresiva en el pipeline text-generation.
- Razonamiento y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Soporte de los mecanismos de atencion del modelo base (KDA y MLA), preservados en la version cuantizada.
- Capacidad multilingue parcial: la validacion de calidad cubre ingles y coreano; el resto de idiomas no esta documentado.
- Inferencia nativa en NPU Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Inferencia alternativa en GPU/CPU a traves de Transformers con trust_remote_code y flash-linear-attention.
- No se documenta soporte explicito de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado para ejecutarse directamente sobre NPU Wormhole o Blackhole usando ttnn, lo que permite servir generacion de texto sin GPU dedicada y con 4,79 GB de pesos.
- Inferencia en entornos con memoria limitada: la cuantizacion BFP4 reduce el peso a menos de un tercio del BF16, adecuada para nodos con DRAM ajustada en tarjetas Tensix.
- Prototipado de pipelines de texto en Transformers: la ruta con trust_remote_code permite cargar el modelo en bf16 y validar comportamiento antes de portarlo a la NPU.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de BFP4 frente a Q4_K_M o BF16 usando la divergencia KL publicada como referencia.
- Generacion de texto en ingles y coreano: los idiomas cubiertos por la validacion KL son los mejor caracterizados para producción.
- Investigacion en arquitecturas hibridas: sirve como banco de pruebas para estudiar el comportamiento de KDA y MLA cuantizados a 4 bits en tareas de generacion.
- Integracion en flujos de transformers con plantilla de chat: el ejemplo de la model card demuestra conversacion de un turno con apply_chat_template, replicable en servicios de asistente textual.

## Benchmarks y rendimiento

| Metrica | BFP4 (bfp4/) | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Tamano empaquetado (GB) | 4,794 | 15,79 | 4,824 |
| KL media vs BF16 | 0,0903 | 0 | 0,0670 |

La KL se calcula sobre 16.276 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 4,79 GB para los pesos BFP4 empaquetados; el resto de tensores en bf16/float32 anade overhead no cuantificado.
- GPU: la ruta Transformers requiere CUDA y las dependencias de flash-linear-attention 0.4.2; no se especifican modelos de GPU concretos.
- NPU: soporte nativo para Tenstorrent Wormhole y Blackhole mediante tt-metal y ttnn.
- Consumer GPU: no confirmado; el peso cuantizado cabe en GPUs de 8 GB o mas, pero la ruta CUDA depende del codigo personalizado del modelo base.
- Despliegue: ttnn/tt-metal para Tensix; Transformers 4.57.1 con trust_remote_code para la ruta de referencia; no se documenta soporte de vLLM, llama.cpp u Ollama para esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 | 7,89 B | no disponible | BFP4 | MIT | NPU Tensix |
| inclusionAI/Ling-3.0-tiny (BF16) | 7,89 B | no disponible | BF16 | MIT | GPU/CPU |
| Ling-3.0-tiny Q4_K_M (llama.cpp) | 7,89 B | no disponible | Q4_K_M | MIT | CPU/GPU |

No se dispone de datos de rendimiento en tareas que permitan comparar con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,0903 frente a BF16, superior a la del Q4_K_M (0,0670); puede degradar la calidad en tareas sensibles.
- La validacion de calidad solo cubre ingles y coreano; el comportamiento en castellano u otros idiomas no esta medido.
- El empaquetado exige un reordenamiento especifico de q_b_proj y kv_a_proj_with_mqa en capas concretas; una implementacion incorrecta del orden rotatorio produce resultados erroneos.
- La ruta Transformers depende de codigo personalizado (trust_remote_code) y de versiones fijas de Transformers y flash-linear-attention, lo que complica la reproducibilidad.
- No se documentan sesgos, riesgo de alucinacion ni comportamiento en tool calling o agentes; deben evaluarse antes de producción.
- Licencia MIT para los pesos, pero el codigo de modelado original mantiene cabecera Apache-2.0; revisar LICENSE y LICENSE-CODE antes de uso comercial.
- El modelo base no publica datos de entrenamiento ni benchmarks de tareas, lo que limita la evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision del modelo base citada: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
