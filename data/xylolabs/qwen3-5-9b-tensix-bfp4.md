# Xylolabs/Qwen3.5-9B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Tensix-BFP4 es una cuantizacion del modelo Qwen3.5-9B de Qwen Team, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo aplica cuantizacion de bloque en coma flotante (block floating point, BFP) sobre las capas de atencion, DeltaNet y MLP, manteniendo el resto de tensores en bf16 o float32 para preservar la precision. El resultado es un checkpoint que ocupa entre 7,9 y 12,8 GB segun el formato, frente a los 46,4 GB del repositorio completo, y que puede ejecutarse tanto en hardware Tenstorrent mediante tt-metal/ttnn como en GPUs convencionales a traves de transformers.

El modelo base Qwen3.5-9B es un transformer multimodal (pipeline image-text-to-text) con aproximadamente 9.653 millones de parametros, disenado para tareas de agente nativo y razonamiento multimodal. Esta cuantizacion concreta no modifica la arquitectura ni el entrenamiento original: solo transforma los pesos a formatos bfloat4_b y bfloat8_b compatibles con las tiles de Tensix, con una perdida de calidad medida en divergencia KL respecto a BF16 (0,03473 para BFP4 y 0,00074 para BFP8).

Su relevancia actual radica en que permite desplegar un modelo de ~9,6B en aceleradores de inferencia de bajo consumo energetico (Tenstorrent) con una degradacion de calidad acotada y verificable, algo poco comun en el ecosistema de cuantizacion, donde la mayoria de los formatos estan pensados para GPU (GGUF, AWQ, GPTQ). El repositorio incluye ademas scripts de empaquetado y verificacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas DeltaNet (base Qwen3.5), cuantizado en formato block floating point para Tensix |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (los datos de calibracion KL incluyen ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp4-packed, bfp8, bfp8-packed) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura transformer con capas DeltaNet, un mecanismo de atencion lineal recurrente que reduce el coste computacional en secuencias largas frente a la atencion cuadratica clasica. Es un modelo multimodal (image-text-to-text) orientado a agentes nativos, segun la cita oficial del Qwen Team. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO aplicadas al modelo base.

La innovacion de esta publicacion es el proceso de cuantizacion: se aplica block floating point (bfloat4_b y bfloat8_b) a las matrices de atencion, DeltaNet y MLP, manteniendo el resto de tensores en bf16 o float32. La calidad se mide mediante divergencia KL sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. Los valores obtenidos son 0,03473 (BFP4) y 0,00074 (BFP8) frente a BF16. Las carpetas `packed` almacenan los mismos pesos como bytes de tiles de Tensix y se cargan con tensix-runner 1cd8d64 o posterior; los valores son identicos salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.5-9B, incluyendo razonamiento multi-paso.
- Procesamiento multimodal image-text-to-text: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Codigo y matematicas: capacidades propias del modelo base (no se detallan metricas en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada; el modelo base esta orientado a agentes, pero no se detalla el soporte concreto.
- Capacidades de agente: el modelo base se presenta como "native multimodal agents", aunque no se especifican modos de thinking ni etiquetas think en esta ficha.
- Multilingue: no disponible; la evaluacion KL cubre ingles y coreano, pero no se declara la lista de idiomas soportados.
- Ejecucion en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn, ademas de inferencia estandar en transformers.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar el modelo en NPU Wormhole o Blackhole usando las carpetas `packed` y tensix-runner, aprovechando el formato nativo de tiles para evitar conversion en tiempo de ejecucion.
- Servicio de chat multimodal en produccion: usar la carpeta `bfp8` (KL de 0,00074, casi identica a BF16) para atencion al cliente con entradas de imagen y texto, manteniendo la fidelidad del modelo base.
- Prototipado en GPU convencional: cargar la carpeta `bfp4` con transformers y `dtype="bfloat16"` para experimentar con el modelo sin disponer de hardware Tenstorrent, a costa de una mayor degradacion (KL 0,03473).
- Evaluacion de cuantizacion: emplear los scripts `pack_tensix.py` y `verify_grid.py` para comparar tensor a tensor los pesos empaquetados y validar pipelines de cuantizacion propios.
- Investigacion en eficiencia energetica: medir throughput y consumo en Tensix frente a GPU para modelos de ~9,6B, usando las dos precisiones (BFP4 y BFP8) como puntos de comparacion.
- Despliegue con restricciones de memoria: la carpeta `bfp4` (7,962 GB empaquetada) permite alojar el modelo en entornos con menos de 10 GB de almacenamiento dedicado a pesos.
- Integracion en pipelines de agentes multimodales: el pipeline image-text-to-text permite construir asistentes que combinen captura de imagen y razonamiento textual, siempre que se valide el soporte de tool calling en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 7,962 | 0,03473 |
| BFP4 empaquetado (`bfp4-packed/`) | 9,374 | 0,03473 |
| BFP8 (`bfp8/`) | 11,422 | 0,00074 |
| BFP8 empaquetado (`bfp8-packed/`) | 12,833 | 0,00074 |

La evaluacion KL cubre 16.312 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de 1,5 veces la referencia Q4_K_M. El repositorio remite a BENCHMARKS.md para la comparacion completa con rivales, no incluida en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano de pesos va de 7,962 GB (BFP4) a 12,833 GB (BFP8 empaquetado), a lo que hay que sumar activaciones y cache KV.
- GPU recomendadas: no especificadas; al cargarse con transformers en bf16, cabe en GPUs consumer con 16 GB o mas (por ejemplo RTX 4090) y en A100/H100 para mayor throughput.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal v0.81.1 y ttnn; el demo oficial se ejecuta con `models/demos/blackhole/qwen36/demo/text_demo.py`.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 16 GB o mas para BFP4 y BFP8 descomprimidos; no confirmado en la informacion disponible.
- Opciones de despliegue: transformers (carga directa), tt-metal/ttnn (Tensix), tensix-runner 1cd8d64 o posterior para las carpetas `packed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tensix-BFP4 | 9,65B | no disponible | BFP4/BFP8 safetensors | Apache 2.0 | Objetivo Tensix; KL 0,03473 (BFP4) |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | BF16 safetensors | Apache 2.0 | Referencia de calidad sin cuantizar |
| Referencia Q4_K_M | no disponible | no disponible | GGUF | no disponible | Usada como umbral de KL (1,5x) en la model card |

No se dispone de datos de rendimiento de tareas que permitan comparar con alternativas de la misma categoria; la comparacion disponible se limita a la fidelidad KL y al tamano de pesos.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible (KL 0,03473 frente a BF16); para tareas sensibles a la precision conviene usar BFP8 (KL 0,00074).
- El formato esta disenado para hardware Tensix; fuera de el, la inferencia via transformers funciona pero pierde la ventaja del formato nativo de tiles.
- No se declaran los idiomas soportados; la calibracion KL solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0, igual que el modelo base, con los cambios listados en NOTICE; permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- El repositorio es grande (46,4 GB) porque incluye todas las variantes; descargar solo la carpeta necesaria con `--include`.
- Las carpetas `packed` requieren tensix-runner 1cd8d64 o posterior y tt-metal v0.81.1; versiones anteriores pueden no cargarlas.
- Con solo 196 descargas y 0 likes, el soporte comunitario es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md (en el propio repositorio de Hugging Face)
