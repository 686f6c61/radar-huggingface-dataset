# Xylolabs/Arete-27B-Tenstorrent-Tensix

## Resumen

Arete-27B-Tenstorrent-Tensix es una cuantización del modelo NousResearch/Arete-27B (un ajuste supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix. El paquete redistribuye los pesos en dos formatos de block floating point propios del hardware Tensix (bfloat4_b y bfloat8_b), empaquetados en carpetas independientes, junto con scripts de empaquetado y verificación. No se trata por tanto de un modelo nuevo, sino de una adaptación de despliegue orientada a NPUs de Tenstorrent.

El modelo base conserva la arquitectura de Qwen3.8-27B con 27 mil millones de parámetros, e incorpora capas DeltaNet junto con atención y MLP estándar, según se deduce de la descripción de las carpetas cuantizadas. La cuantización afecta a atención, DeltaNet y MLP, mientras que la cabeza LM se mantiene en bfloat8_b y el resto de tensores en bf16. El repositorio ocupa 106 GB, aunque los pesos empaquetados por formato son mucho menores: 17,596 GB para BFP4 y 30,963 GB para BFP8.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware no convencional (NPUs Tensix) con pérdidas de calidad medidas y publicadas (KL media frente a BF16 de 0,02909 para BFP4 y 0,00071 para BFP8), algo poco habitual en cuantizaciones para aceleradores específicos. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, si bien la información sobre idiomas soportados no está disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet, atención y MLP (derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención, DeltaNet y MLP; LM head bfloat8_b; resto bf16) y BFP8 (bfloat8_b en atención, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas bfp4/ y bfp8/), con scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un ajuste supervisado (SFT) de Qwen/Qwen3.8-27B, según declara la model card. La arquitectura combina atención, capas DeltaNet y MLP, tal como se refleja en la tabla de carpetas cuantizadas, que trata estos tres bloques como objetivos de cuantización. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta release es el pipeline de cuantización de Xylolabs (tensix-bfp-gptq), que convierte los pesos a los formatos block floating point nativos de Tensix (bfloat4_b y bfloat8_b) y los empaqueta con metadatos por capa (quant4.json) para su carga directa en ttnn. La verificación de calidad se hace mediante divergencia KL frente a BF16 sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat. Adicionalmente se incluyen scripts de empaquetado y verificación round-trip en dispositivo.

## Capacidades

- Generación de texto autoregresiva en el pipeline text-generation.
- Razonamiento y conversación multi-turno mediante plantilla de chat (apply_chat_template en el ejemplo de la model card).
- Capacidades heredadas del modelo base Qwen3.8-27B, si bien la model card no detalla explícitamente tareas como código o matemáticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la evaluación KL incluye inglés y coreano, pero no se declara la lista de idiomas soportados.
- Capacidad especial: despliegue en NPUs Tenstorrent Tensix mediante ttnn y tt-metal, con formatos BFP4 y BFP8.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el paquete está pensado para ejecutarse en NPUs Tensix con tt-metal v0.81.1 y el demo qwen38_27b_qb2, lo que permite servir generación de texto en hardware no GPU con los pesos ya empaquetados.
- Inferencia de bajo coste en memoria: el formato BFP4 ocupa 17,596 GB empaquetados, lo que facilita alojar un modelo de 27B en aceleradores con DRAM limitada, a cambio de una KL media de 0,02909 frente a BF16.
- Evaluación de calidad de cuantización: los scripts verify_grid.py y pack_tensix.py permiten reproducir la verificación round-trip y comparar BFP4 frente a BFP8 antes de adoptar un formato en producción.
- Investigación en formatos block floating point: útil para estudiar el impacto de bfloat4_b y bfloat8_b en atención, DeltaNet y MLP sobre un modelo de 27B con métricas KL publicadas.
- Generación de texto conversacional: el ejemplo de la model card usa plantilla de chat, por lo que es adecuado para asistentes conversacionales desplegados sobre Tensix.
- Prototipado en entornos con licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales internos sin restricciones de licencia del modelo base, siempre que se respete el NOTICE.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| Xylolabs BFP4 | 17,596 | 0,02909 |
| Xylolabs BFP8 | 30,963 | 0,00071 |

La KL se calcula sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,596 GB para BFP4 y 30,963 GB para BFP8 (tamaños empaquetados); el repositorio completo ocupa 106 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, con tt-metal v0.81.1 y ttnn; el demo de referencia es models/demos/qwen38_27b_qb2/README.md.
- GPU consumer: no se indica compatibilidad; el ejemplo en transformers usa dtype bfloat16 y device_map="auto", pero no se especifican requisitos de VRAM para esa ruta.
- Opciones de despliegue: ttnn/tt-metal en Tensix; transformers con AutoModelForCausalLM para la ruta de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tenstorrent-Tensix (BFP4/BFP8) | 27B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 214 descargas |
| NousResearch/Arete-27B (base) | 27B | no disponible | safetensors BF16 | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.8-27B (base del base) | 27B | no disponible | safetensors | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con alternativas; la única métrica publicada es la KL frente a BF16 de los formatos cuantizados.

## Limitaciones y advertencias

- La model card no declara la lista de idiomas soportados; la evaluación KL solo cubre inglés y coreano, por lo que el comportamiento en castellano no está documentado.
- No se publican resultados de benchmarks de tareas (razonamiento, código, matemáticas), lo que impide estimar la degradación funcional de BFP4 frente a BFP8 más allá de la KL.
- BFP4 presenta una KL media de 0,02909, dos órdenes de magnitud superior a BFP8 (0,00071); para producción sensible a fidelidad conviene evaluar BFP8 o BF16.
- El despliegue en Tensix requiere un checkout de tt-metal v0.81.1 y el demo qwen38_27b_qb2; no es un paquete portable a GPU sin conversión adicional.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; deben evaluarse sobre el modelo base NousResearch/Arete-27B.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones del NOTICE y citar NousResearch/Arete-27B.
- El repositorio incluye 106 GB totales; descargar solo la carpeta del formato deseado (bfp4/ o bfp8/) para evitar transferencias innecesarias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo base del base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: BENCHMARKS.md en el repositorio de Hugging Face (https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
- Licencia: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/LICENSE
