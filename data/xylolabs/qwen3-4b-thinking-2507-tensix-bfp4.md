# Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada especificamente para su ejecucion sobre aceleradores NPU Tensix de Tenstorrent. El modelo original es un transformer denso de 4.411 millones de parametros orientado a razonamiento con modo thinking, y esta version aplica cuantizacion de punto flotante por bloques (block floating point, BFP) sobre las capas de atencion y MLP, manteniendo el resto en bf16.

El resultado son pesos en formatos bfloat4_b (BFP4) y bfloat8_b (BFP8) que se cargan directamente en hardware Tensix mediante la libreria ttnn y el stack tt-metal. La motivacion es clara: reducir el peso del modelo de aproximadamente 8 GB en bf16 a 2,8 GB en BFP4 y 4,6 GB en BFP8, permitiendo desplegar un modelo de razonamiento de 4B en NPUs de bajo consumo y en entornos de inferencia en el borde.

La relevancia actual radica en que la mayoria de cuantizaciones del ecosistema estan pensadas para GPUs (GGUF, AWQ, GPTQ). Esta es una de las pocas alternativas publicas orientadas a hardware Tensix, con metricas de divergencia KL frente a bf16 y con scripts de empaquetado y verificacion incluidos en el repositorio. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con modo thinking (Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; BFP8 (bfloat8_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; variantes empaquetadas como tiles Tensix (bfp4-packed, bfp8-packed) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de 4B parametros de la familia Qwen3, entrenado por Alibaba Qwen con un enfasis explicito en la capacidad de razonamiento (modo thinking). La model card upstream menciona que durante los tres meses previos se escalo la capacidad de pensamiento del Qwen3-4B, mejorando calidad y profundidad del razonamiento, aunque los detalles completos de composicion del dataset, numero de tokens y fases de RLHF/DPO no estan incluidos en la informacion disponible de esta ficha.

La contribucion de Xylolabs no es de entrenamiento sino de cuantizacion post-entrenamiento: aplica block floating point sobre las matrices de atencion y MLP, manteniendo el resto de tensores en bf16. El repositorio incluye dos variantes de almacenamiento por formato: la version "grid" (bfp4/, bfp8/) y la version "packed" (bfp4-packed/, bfp8-packed/), que guarda los mismos valores como bytes de tiles Tensix y se carga con tensix-runner. Segun la model card, los valores empaquetados son identicos a los de la carpeta grid salvo por el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision de la version grid aplican igualmente. Se incluyen los scripts pack_tensix.py y verify_grid.py del proyecto tensix-bfp-gptq v0.1.0.

## Capacidades

- Generacion de texto con razonamiento multi-paso en modo thinking, heredado de Qwen3-4B-Thinking-2507.
- Razonamiento matematico y resolucion de problemas con cadenas de pensamiento extendidas (etiquetas think).
- Generacion y comprension de codigo, segun las capacidades del modelo base Qwen3-4B.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer de Qwen.
- Capacidades multilingues del modelo base (la model card de esta cuantizacion no detalla la lista de idiomas).
- Inferencia sobre hardware Tensix mediante ttnn y tt-metal, con tipos nativos bfloat4_b y bfloat8_b.
- Compatibilidad con transformers para ejecucion en GPU/CPU usando los pesos cuantizados como referencia.

## Casos de uso

- Inferencia en el borde sobre NPU Tensix: desplegar un modelo de razonamiento de 4B en aceleradores Tenstorrent con solo 2,8 GB de pesos en BFP4, adecuado para dispositivos con memoria limitada.
- Asistentes de razonamiento en local: usar el modo thinking para tareas de analisis y planificacion donde no se puede enviar datos a la nube, aprovechando que el modelo cabe en una NPU de gama media.
- Generacion de codigo en pipelines internos: integrar el modelo en herramientas de CI/CD para revision y autocompletado de codigo, con la ventaja de que la cuantizacion BFP4 reduce el coste de memoria frente a bf16.
- Prototipado de cuantizacion para Tensix: emplear los scripts pack_tensix.py y verify_grid.py como referencia para empaquetar y verificar otros modelos en formatos bfloat4_b y bfloat8_b.
- Evaluacion comparativa de precision: usar las metricas KL publicadas (0,04599 en BFP4 y 0,00087 en BFP8 frente a bf16) para decidir que formato usar en produccion segun la tolerancia a la perdida de calidad.
- Educacion e investigacion: estudiar el impacto del block floating point en un modelo de razonamiento de 4B con un caso reproducible y pesos publicos.
- Chat multi-turno con plantilla de Qwen: usar el tokenizer del modelo base para conversaciones con formato de chat, aunque la longitud de contexto efectiva no esta documentada en esta ficha.

## Benchmarks y rendimiento

La model card proporciona la divergencia KL media frente a bf16 sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat:

| Formato | Tamano empaquetado (GB) | KL media frente a bf16 |
|---|---|---|
| BFP4 (bfp4/) | 2,822 | 0,04599 |
| BFP4 empaquetado (bfp4-packed/) | 3,612 | 0,04599 |
| BFP8 (bfp8/) | 4,639 | 0,00087 |
| BFP8 empaquetado (bfp8-packed/) | 5,428 | 0,00087 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion. La model card remite a BENCHMARKS.md para la comparacion completa con otras alternativas, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: 2,8 GB para BFP4 y 4,6 GB para BFP8 (pesos empaquetados), mas memoria para activaciones y cache KV.
- Hardware objetivo: NPUs Tensix de Tenstorrent, con soporte de tipos bfloat4_b y bfloat8_b mediante ttnn y tt-metal.
- Inferencia en GPU/CPU: los pesos pueden cargarse con transformers usando dtype bfloat16 y device_map auto, aunque el beneficio de la cuantizacion se materializa en Tensix.
- Cabe en GPUs de consumo: si, con los pesos BFP4 (2,8 GB) o BFP8 (4,6 GB) mas overhead, en tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (referencia), ttnn para Tensix, tensix-runner para los formatos empaquetados. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4 | 4,41B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tensix (Tenstorrent) |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,41B | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Cuantizaciones GGUF/AWQ/GPTQ de Qwen3-4B | 4,41B | no disponible | 4-8 bits | Apache 2.0 | GPU/CPU |

La comparativa se limita al modelo base y a cuantizaciones genericas para GPU porque la informacion proporcionada no incluye datos de rendimiento de modelos alternativos. La diferencia clave de esta version es el hardware objetivo (Tensix) y el formato BFP, no la arquitectura ni el tamano.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04599 frente a bf16, sensiblemente mayor que la de BFP8 (0,00087); conviene validar la calidad en la tarea concreta antes de usar BFP4 en produccion.
- Las metricas KL se calcularon solo sobre texto en ingles y coreano; el comportamiento en castellano u otros idiomas no esta documentado en esta ficha.
- La longitud de contexto efectiva del modelo base no se detalla en la informacion proporcionada, lo que limita la planificacion de casos con contextos largos.
- El modelo hereda los sesgos y el riesgo de alucinacion del Qwen3-4B-Thinking-2507 original; el modo thinking puede producir cadenas de razonamiento largas y costosas en tokens.
- El uso principal esta ligado a hardware Tensix; fuera de esa plataforma la cuantizacion no aporta ventajas y requiere cargar los pesos en bf16.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base y las del proyecto tensix-bfp-gptq v0.1.0 para los scripts incluidos.
- La model card advierte que el contenido citado son datos de referencia del autor; conviene verificar los detalles tecnicos en el repositorio upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Model card upstream (commit fijado): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
