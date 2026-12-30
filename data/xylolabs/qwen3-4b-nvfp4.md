# Xylolabs/Qwen3-4B-NVFP4

## Resumen

Qwen3-4B-NVFP4 es una version cuantizada en NVFP4 (4 bits en pesos, esquema W4A16) del modelo denso Qwen/Qwen3-4B, publicada por Xylolabs. El modelo mantiene la arquitectura original de Qwen3-4B (transformer causal con 4.000 millones de parametros totales, 3.600 millones sin embeddings, 36 capas y GQA con 32 cabezas de consulta y 8 de clave/valor) y reduce el peso en disco hasta 2,82 GB, lo que permite servirlo en GPU de 12 GB con vLLM usando el backend `modelopt_fp4`.

La relevancia de esta ficha radica en que cuantiza un modelo de la familia Qwen3 con soporte nativo de modo thinking y no-thinking, tool calling y mas de 100 idiomas, pero con un formato de cuantizacion (NVFP4, de NVIDIA) orientado a hardware Blackwell/Hopper y al motor vLLM. El autor publica metricas de fidelidad frente a BF16 (KL media de 0,05291 y 91,37 % de acuerdo top-1 sobre ventanas de 512 tokens) y de rendimiento en DGX Spark (68,3 tokens/s con una peticion y 624 tokens/s con 16 concurrentes).

No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue: su interes practico es reducir el coste de inferencia y memoria de Qwen3-4B manteniendo la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 4,0 B (3,6 B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits, activaciones en 16 bits); el autor reporta tambien una variante con activaciones en 4 bits |
| Idiomas soportados | No disponible en la ficha del cuantizador; el modelo base Qwen3 declara soporte de mas de 100 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,8 GB; `model.safetensors` reemplazado el 2026-12-22) |

Datos adicionales: pipeline `text-generation`, libreria `transformers`, etiquetas `nvfp4`, `quantized`, `modelopt`, `8-bit`, `text-generation-inference`, `endpoints_compatible`. Descargas registradas: 896. Creado el 2026-12-13 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-4B: un transformer causal denso de 36 capas con attention de tipo grouped-query (32 cabezas de consulta y 8 de clave/valor), 4.000 millones de parametros totales y 3.600 millones sin contar embeddings. El modelo base fue entrenado por Alibaba Qwen en dos fases (pretraining y post-training) y soporta conmutacion entre modo thinking y modo no-thinking dentro del mismo modelo, con soporte de tool calling y agentes en ambos modos.

Sobre esa base, Xylolabs aplica una cuantizacion NVFP4 con herramientas de NVIDIA ModelOpt y la publica en formato consumible por vLLM mediante `--quantization modelopt_fp4`. El autor indica que en la revision del 2026-12-22 sustituyo `model.safetensors` para que las capas que vLLM fusiona compartan una unica escala y para eliminar las escalas de activacion de los ficheros; quien descargase versiones anteriores debe volver a descargar. No se documenta en la informacion disponible ningun reentrenamiento ni calibracion adicional mas alla de las escalas de cuantizacion, ni se detalla la composicion del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen3.
- Razonamiento en modo thinking (logica, matematicas, codigo) y modo no-thinking para dialogo general, conmutables en el mismo modelo.
- Generacion de codigo y matematicas, con mejoras declaradas por Qwen frente a QwQ (thinking) y Qwen2.5-Instruct (no-thinking).
- Tool calling y function calling en ambos modos, orientado a tareas de agente.
- Razonamiento multi-paso y ejecucion de flujos de agente con herramientas externas.
- Capacidades multilingues: mas de 100 idiomas y dialectos segun el modelo base, con instrucciones y traduccion.
- Contexto largo: 32.768 tokens nativos y hasta 131.072 con configuracion YaRN.
- Compatibilidad con Text Generation Inference y con endpoints compatibles (`endpoints_compatible`).
- No se declaran capacidades de vision, audio ni modo multimodal en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 32.768 tokens de contexto nativo, servidas en vLLM con 12 GB de VRAM, lo que permite desplegar en una GPU de gama media y mantener historial largo sin truncar.
- Agente de codigo en local para desarrolladores: con tool calling y modo thinking, el modelo puede orquestar llamadas a herramientas (lectura de ficheros, ejecucion de tests) en un flujo de varios pasos, con un coste de memoria de 2,8 GB de pesos.
- Asistente de programacion integrado en CI/CD: generacion de parches y explicaciones de errores sobre fragmentos de codigo, aprovechando el contexto de 32K para incluir ficheros relacionados y logs de compilacion.
- Razonamiento matematico y resolucion de problemas: el cambio a modo thinking permite tareas de varios pasos (algebra, demostraciones cortas) sin cambiar de modelo ni de despliegue.
- Traduccion y atencion multilingue: el modelo base soporta mas de 100 idiomas, por lo que sirve para preprocesado y respuesta en multiples idiomas en un unico endpoint.
- Extraccion estructurada y clasificacion: generacion de JSON con function calling para pipelines de ETL, enrutado de tickets o extraccion de entidades, con latencia baja al estar cuantizado a W4A16.
- Evaluacion de tecnicas de cuantizacion: el autor publica KL, acuerdo top-1 y perplejidad frente a BF16, lo que convierte este repo en un punto de comparacion reproducible para estudiar el coste de calidad de NVFP4 en un modelo de 4B.
- Despliegue en hardware de borde NVIDIA (DGX Spark): el autor reporta 68,3 tokens/s con una peticion y 624 tokens/s con 16 concurrentes, util para prototipos y demos en estaciones de trabajo.

## Benchmarks y rendimiento

Metricas de fidelidad del cuantizador frente a BF16, calculadas sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out, todas de 512 tokens, con las escalas que aplica vLLM:

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano | 2,82 GB |
| WikiText-2 KL | 0,05045 |
| Chat KL | 0,05713 |
| Held-out KL | 0,05115 |
| Mean KL | 0,05291 |
| Acuerdo top-1 | 91,37 % |

Perplejidad servida en vLLM (redondeo solo de pesos):

| Configuracion | Plataforma | WikiText-2 | Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | NVIDIA H200 | 21,9 | 15,4 |
| BF16 | NVIDIA H200 | 20,9 | 15,2 |
| Xylolabs NVFP4 | DGX Spark | 21,9 | 15,4 |
| BF16 | DGX Spark | 20,9 | 15,2 |

El autor indica que, anadiendo activaciones de 4 bits, la perplejidad en DGX Spark sube a 22,5 y 15,9.

Throughput medido en DGX Spark con 1.024 tokens de entrada y 256 de salida por peticion:

| Configuracion | 1 peticion | 16 concurrentes |
|---|---:|---:|
| NVFP4 (solo pesos) | 68,3 tokens/s | 624 tokens/s |
| NVFP4 (pesos y activaciones) | 65,3 tokens/s | 624 tokens/s |

Con `--linear-backend humming` en DGX Spark (vLLM 0.34.0, una peticion), el autor reporta 9.426 tokens de prompt por segundo frente a 7.399, y 70,7 tokens/s de generacion frente a 71,6.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos son de perplejidad, KL y throughput.

## Requisitos de hardware

- VRAM estimada: 2,8 GB de pesos; 4,8 GB de cache KV para un contexto de 32K; el autor recomienda planificar para 12 GB de GPU incluyendo los buffers de vLLM.
- GPU compatibles: el autor valida en NVIDIA H200 y NVIDIA DGX Spark. NVFP4 y el backend `modelopt_fp4` de vLLM dependen de soporte de FP4 en hardware NVIDIA moderno; no se documentan pruebas en GPUs consumer.
- Cabe en GPU consumer en terminos de memoria (12 GB), pero la disponibilidad y el rendimiento real de NVFP4 en tarjetas como RTX 4090 no estan verificados en la informacion disponible.
- Despliegue: vLLM 0.35.0 o superior con `vllm serve Xylolabs/Qwen3-4B-NVFP4 --quantization modelopt_fp4`; libreria `transformers` en el repo; etiquetado como compatible con Text Generation Inference y con endpoints compatibles. No se mencionan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: en DGX Spark, 68,3 tokens/s con una peticion y 624 tokens/s con 16 concurrentes (1.024 tokens de entrada y 256 de salida). No se publican latentes de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-NVFP4 | 4,0 B (3,6 B sin embeddings) | 32K nativo / 131K con YaRN | NVFP4 W4A16, 2,82 GB | Apache-2.0 | Mean KL 0,05291; top-1 91,37 %; 21,9 perplejidad WikiText-2 |
| Qwen/Qwen3-4B (BF16) | 4,0 B (3,6 B sin embeddings) | 32K nativo / 131K con YaRN | BF16 | Apache-2.0 | 20,9 perplejidad WikiText-2; 15,2 held-out |
| Qwen3-NVFP4 con activaciones en 4 bits (mismo autor) | 4,0 B | 32K nativo / 131K con YaRN | NVFP4 W4A4 | Apache-2.0 | 22,5 y 15,9 de perplejidad; 65,3 y 624 tokens/s en DGX Spark |

No se dispone en la informacion proporcionada de comparativas con otras cuantizaciones del mismo modelo base (AWQ, GPTQ, GGUF Q4_K_M) ni con modelos de otros fabricantes de tamano equivalente.

## Limitaciones y advertencias

- Dependencia de hardware y software NVIDIA: NVFP4 requiere el backend `modelopt_fp4` de vLLM (probado en 0.35.0) y GPUs NVIDIA con soporte de FP4; no hay formato GGUF ni alternativas para CPU.
- Perdida de calidad medible: frente a BF16, la perplejidad de WikiText-2 empeora en 1,0 punto (21,9 frente a 20,9) y el acuerdo top-1 se situa en 91,37 %; con activaciones de 4 bits la degradacion aumenta.
- Revision de pesos: el 2026-12-22 se reemplazo `model.safetensors` (escalas compartidas en capas fusionadas por vLLM y eliminacion de escalas de activacion). Las copias anteriores son incompatibles o menos precisas y deben descargarse de nuevo.
- Riesgo de alucinacion inherente a un modelo de 4B; el modelo base Qwen3 recomienda parametros de muestreo adecuados y `presence_penalty` de 1,5 para evitar repeticiones sin fin.
- Contexto: 32.768 tokens nativos; extender a 131.072 exige YaRN y aumenta el consumo de cache KV por encima de los 4,8 GB indicados para 32K.
- Idiomas: la ficha del cuantizador no lista idiomas; el soporte de mas de 100 idiomas proviene del modelo base y no se ha verificado especificamente sobre esta cuantizacion.
- Licencia Apache-2.0 (misma que el modelo base), permisiva para uso comercial, sin restricciones adicionales declaradas en la informacion disponible.
- Repo con 896 descargas y sin likes, publicado recientemente (2026-12-13): el ecosistema de validacion externa es limitado.
- Los numeros de rendimiento provienen del autor y de una plataforma concreta (DGX Spark, H200); no hay mediciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/qwen3-4b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del modelo: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/accuracy-by-size.csv
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Referencias arXiv citadas en las etiquetas del repo: arXiv:2309.00071 y arXiv:2505.09388
