# Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4

## Resumen

AREX-2-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo BAAI/AREX-2, un fine-tune orientado a agentes desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) a partir de Qwen/Qwen3.8-27B. La version que nos ocupa la publica Xylolabs y esta especificamente empaquetada para las NPU Tensix de Tenstorrent, empleando formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b mediante un pipeline propio de cuantizacion (tensix-bfp-gptq). El modelo base resuelve tareas de agente de horizonte largo con razonamiento reflexivo, y esta variante traslada esas capacidades al hardware de Tenstorrent.

El modelo conserva la arquitectura del base: un transformer hibrido de 27.356.728.560 parametros (aproximadamente 27,36 mil millones) con atencion estandar combinada con capas DeltaNet, tal como indican las carpetas de cuantizacion que separan Attention, DeltaNet y MLP. La modalidad declarada en el pipeline es image-text-to-text, e incluye una torre de vision, aunque en el dispositivo Tensix solo se ejecuta por ahora la parte de texto.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion agresiva a 4 bits por bloque (BFP4) con una divergencia KL media de 0,03640 frente a BF16 sobre 16.240 posiciones, y por otro ofrece metricas reales de inferencia en un chip Blackhole (TT-QuietBox 2) con 1.165 tok/s de prefill y 8,7 tok/s de decodificacion. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion estandar y capas DeltaNet (derivado de Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en Attention, DeltaNet y MLP; bfloat8_b en LM head; resto bf16) y BFP8 (bfloat8_b en Attention, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con empaquetado especifico para TT-NN (ttnn.bfloat4_b / ttnn.bfloat8_b) |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un fine-tune de Qwen/Qwen3.8-27B orientado a agentes que se auto-mejoran mediante tareas reflexivas de horizonte largo, segun el titulo del paper citado ("AREX-2: Advancing Self-Improving Agents through Long-Horizon Reflective Tasks"). La arquitectura combina capas de atencion estandar con capas DeltaNet, una variante de atencion lineal recurrente, lo que se refleja en la estructura de cuantizacion del repositorio, que trata por separado Attention, DeltaNet y MLP. El modelo incluye ademas una torre de vision, coherente con su pipeline image-text-to-text.

Sobre el entrenamiento del base no se proporcionan en la informacion disponible detalles sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion tensix-bfp-gptq, que empaqueta los pesos en formatos block floating point nativos de Tensix (bfloat4_b, bfloat8_b) y verifica la fidelidad mediante comparacion de tensores empaquetados y desempaquetados, ademas de scripts de validacion (pack_tensix.py, verify_grid.py). La cuantizacion BFP4 reduce el peso empaquetado a 17,596 GB y la BFP8 a 30,963 GB, frente a los 106 GB del repositorio completo.

## Capacidades

- Generacion de texto y razonamiento conversacional, con plantilla de chat (chat template) soportada.
- Razonamiento de agente de horizonte largo y tareas reflexivas, heredado del fine-tune de agentes de BAAI.
- Procesamiento de imagen y texto (image-text-to-text) en el modelo base, aunque la torre de vision no se ejecuta aun en el dispositivo Tensix.
- Capacidades multilingues parcialmente evidenciadas: la evaluacion KL cubre ingles y coreano.
- Cuantizacion nativa para NPU Tensix con formatos bfloat4_b y bfloat8_b.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Despliegue en NPU Tenstorrent: el modelo esta empaquetado para ejecutarse en chips Blackhole (TT-QuietBox 2) con TT-NN, lo que permite servir inferencia de un modelo de 27B en hardware no GPU con un consumo medido de 67 W en decodificacion.
- Inferencia de texto en produccion con requisitos de memoria ajustados: la variante BFP4 ocupa 17,596 GB empaquetados, lo que facilita alojar el modelo en DRAM del dispositivo con margen para el resto del pipeline.
- Tareas de agente de horizonte largo: el fine-tune base esta disenado para tareas reflexivas multi-paso, adecuado para flujos de automatizacion que requieren planificacion sostenida.
- Evaluacion y benchmarking de cuantizacion: la tabla de divergencia KL (0,03640 en BFP4 y 0,00082 en BFP8) permite comparar el impacto de la precision reducida antes de desplegar, usando el script verify_grid.py.
- Prototipado en hardware Tensix: el ejemplo de empaquetado de una matriz (down_proj de la capa 0) y los demos de text_demo.py permiten validar rapidamente la integracion con tt-metal.
- Analisis multimodal en GPU/CPU con transformers: al cargar la carpeta bfp4 con AutoModelForCausalLM y dtype bfloat16, se puede usar el modelo en pipelines estandar de transformers para generacion de texto, aunque la parte de vision requiere el modelo base completo.
- Investigacion en eficiencia energetica: las metricas de potencia (67 W en decodificacion) y throughput (8,7 tok/s) sirven para estudios de coste por token en aceleradores dedicados.

## Benchmarks y rendimiento

Divergencia KL frente a BF16 (16.240 posiciones de ingles y coreano, WikiText-2 test y Wikipedia coreana, texto plano y con plantilla de chat):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (bfp4/) | Attention, DeltaNet y MLP bfloat4_b; LM head bfloat8_b; resto bf16 | 17,596 | 0,03640 |
| Xylolabs BFP8 (bfp8/) | Attention, DeltaNet y MLP bfloat8_b; resto bf16 | 30,963 | 0,00082 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---|---|---|---|---|
| Xylolabs BFP8 (bfp8/) | 1.165 | 439,5 | 8,7 | 8,6 | 67,0 |

Condiciones: un chip Blackhole de una placa p300c, batch 1, decode simple sin MTP, decode trazado (traced), relojes de fabrica, media de 3 ejecuciones con tensix-runner (commit 70287df) sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0). En dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 32 y 63 coinciden con PCC de al menos 0,99999. Solo se probaron prompts de texto; la torre de vision no se ejecuta aun en el dispositivo.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: la carpeta BFP4 empaquetada ocupa 17,596 GB y la BFP8 30,963 GB; el repositorio completo pesa 106,0 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, en concreto un chip Blackhole de una placa p300c (TT-QuietBox 2).
- GPU consumer: no se documenta soporte en GPU consumer en la informacion disponible; el modelo esta pensado para Tensix.
- Despliegue en Tensix: TT-NN 0.83.0, tt-metal v0.81.1 y el demo models/demos/qwen38_27b_qb2/demo/text_demo.py, con QWEN_PRECISION_CONFIG=baseline.
- Despliegue estandar: transformers con AutoModelForCausalLM y dtype bfloat16 (el ejemplo de la model card usa device_map="auto").
- Latencia y throughput medidos (BFP8 en Blackhole): prefill 1.165 tok/s, primer token 439,5 ms con prompt de 512 tokens, decode 8,7 tok/s (8,6 tok/s a profundidad 4096), con 67 W de potencia en decode.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix-BFP4 (esta ficha) | ~27,36 mil millones | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 202 descargas |
| BAAI/AREX-2 (base) | ~27,36 mil millones | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (origen) | ~27 mil millones (nominal) | no disponible | bf16 y otras | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar directamente con alternativas; solo se documenta la divergencia KL frente a BF16 y las metricas de inferencia en Blackhole.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, considerablemente mayor que la de BFP8 (0,00082); conviene validar la calidad en la tarea concreta antes de usar BFP4 en produccion.
- La torre de vision no funciona aun en el dispositivo Tensix: solo se soportan prompts de texto en esa ruta.
- El modelo base esta orientado a agentes y puede generar contenido plausible pero incorrecto en tareas de razonamiento largo; no se documentan tasas de alucinacion.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento del base en la informacion disponible.
- La longitud de contexto no esta especificada, lo que limita la planificacion de cargas con prompts largos.
- Los idiomas soportados no estan declarados oficialmente; la evaluacion KL solo cubre ingles y coreano.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al base se documentan en NOTICE y conviene revisarlo.
- El rendimiento medido corresponde a un unico chip Blackhole con relojes de fabrica y batch 1; no se extrapola a configuraciones multi-chip.
- El repositorio completo pesa 106 GB, lo que exige planificar el almacenamiento antes de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo de origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de evaluacion: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper citado (arXiv): arXiv:2609.38288
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
