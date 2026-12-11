# peijix/pygmalion-350m-int4

## Resumen

pygmalion-350m-int4 es una version cuantizada a 4 bits del modelo conversacional pygmalion-350m, un fine-tune de PygmalionAI sobre la arquitectura OPT-350M de Meta AI. El modelo esta orientado a generacion de texto conversacional y roleplay en ingles, y su interes principal no reside en la calidad del modelo base (un transformer de 350M parametros de 2022) sino en el motor de inferencia que lo acompana, escrito por el autor del repositorio (peijix) con kernels en Triton y CUDA graphs.

El paquete incluye los pesos cuantizados (`int4.safetensors`) y el codigo necesario para ejecutarlos (`turbo.py`, `tkernels.py`, `quant4.py`), ya que no es un checkpoint compatible con transformers, AutoGPTQ ni llama.cpp. El autor reporta velocidades de decodificacion de hasta 776 tokens/s en una GTX 1660 Ti de 6 GB, frente a los 106 tokens/s de transformers en fp16, con una divergencia KL de 0.024 respecto al modelo fp32.

Es relevante como ejemplo practico de optimizacion de inferencia en hardware consumer antiguo (Turing), mostrando que gran parte de la ganancia proviene del motor (CUDA graphs, KV cache int8, fusion de LayerNorm) y no solo de la cuantizacion. No obstante, el modelo en si es pequeno y de calidad limitada, y el codigo solo ha sido probado en una GPU concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer OPT (decoder-only), capas cuantizadas a 4 bits |
| Parametros totales | 350M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base OPT-350M soporta 2048 tokens; el autor prueba prompts de ~1900 tokens) |
| Tipos de cuantizacion | int4 (por defecto), balanced (int4 con fc1 en int8), int8 |
| Idiomas soportados | en (ingles) |
| Licencia | other (OPT-175B license) |
| Formato de pesos | safetensors (`int4.safetensors`), solo compatible con el motor propio del repo |
| Tamano del repo | 0.2 GB |
| VRAM en carga | ~3 GB |
| VRAM en conversacion | ~1.7 GB |

## Arquitectura y entrenamiento

El modelo base es OPT-350M de Meta AI, un transformer decoder-only. Sobre el se aplico un fine-tune conversacional por parte de PygmalionAI, orientado a roleplay y dialogo, que incluyo datos NSFW segun advierte el autor. No se dispone de detalles sobre el numero de tokens de entrenamiento ni la composicion del dataset del fine-tune.

La cuantizacion a 4 bits se realizo con un pipeline propio: escalado de canales estilo AWQ, seguido de GPTQ con act-order y group size 64, y posterior ajuste fino de escalas, offsets y biases de cada capa contra el modelo fp, manteniendo fijos los codigos de 4 bits. Los datos de calibracion fueron 192 chats generados por el propio modelo. La parte V de la proyeccion de atencion se mantiene en int8 porque concentraba cerca de la mitad del error int4; embeddings, LM head y project_in/out tambien van en int8.

La innovacion principal esta en el motor de inferencia: cada token se ejecuta como un unico CUDA graph (~125 kernels) con muestreo, penalizacion por repeticion y contador de posiciones en GPU; LayerNorm se pliega en la matriz multiplicada siguiente; la KV cache es int8 con una escala por cabeza y posicion; el kernel int4 usa PTX inline para insertar dos valores de 4 bits directamente en numeros fp16 y hacer dos multiply-add por instruccion; el prefill usa cuBLAS en fp32 porque en esa tarjeta las matmuls fp16 resultan ~6x mas lentas.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat y nombre de personaje (`char_name`).
- Roleplay y mantenimiento de persona mediante mensajes de sistema (por ejemplo, un personaje con una descripcion concreta).
- Conversacion multi-turno con reutilizacion de la KV cache de turnos anteriores (solo se hace prefill del mensaje nuevo).
- Muestreo configurable: temperatura, top_p y penalizacion por repeticion.
- Modos de cuantizacion seleccionables en tiempo de ejecucion (`--quant int4`, `--quant int8`, `--quant balanced`).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Multilingue: no, solo ingles.

## Casos de uso

- Prototipado de chatbots de roleplay en hardware modesto: con ~1.7 GB de VRAM en conversacion, el modelo cabe en GPUs de 6 GB y permite iterar sobre personas y plantillas de chat sin infraestructura dedicada.
- Demostraciones interactivas de baja latencia: el tiempo hasta el primer token es de unos 30 ms y el prefill de un prompt de 50 tokens ronda los 20 ms, adecuado para demos en vivo donde la fluidez de streaming importa mas que la calidad.
- Investigacion sobre cuantizacion e inferencia: el repositorio incluye el script de cuantizacion (`gptq.py`) y los kernels, lo que permite estudiar el impacto de AWQ + GPTQ con group size 64 y del ajuste fino de parametros por capa sobre la divergencia KL.
- Benchmarking de tecnicas de optimizacion en GPUs Turing: sirve como referencia reproducible de CUDA graphs, KV cache int8 y fusion de LayerNorm en una GTX 1660 Ti.
- Generacion de dialogos sinteticos para pruebas: util para poblar pipelines de evaluacion de sistemas conversacionales con texto de estilo roleplay, siempre que no se requiera alta calidad factual.
- Educacion sobre licencias y modelos de lenguaje: el caso ilustra las obligaciones de la licencia OPT-175B aplicada a un fine-tune de terceros y a una cuantizacion posterior.

## Benchmarks y rendimiento

El autor no publica benchmarks de calidad estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son de velocidad y de divergencia respecto al modelo fp32.

Velocidad de decodificacion en GTX 1660 Ti, batch 1, muestreo activo, 256 tokens nuevos (solo decode, sin prefill):

| Configuracion | 50 tokens de prompt | ~1000 tokens | ~1900 tokens |
|---|---|---|---|
| transformers fp16 | 106 tok/s | no disponible | no disponible |
| transformers + static cache + torch.compile | 137 tok/s | no disponible | no disponible |
| motor propio, `--quant int8` | 588 tok/s | 524 tok/s | 485 tok/s |
| motor propio, `--quant balanced` | 677 tok/s | no disponible | no disponible |
| motor propio, `--quant int4` (por defecto) | 776 tok/s | 664 tok/s | 602 tok/s |

Calidad frente al modelo fp32 (6 chats reservados):

| Modo | KL media por token | Top-1 coincidente |
|---|---|---|
| int8 | 0.0019 | 97.7% |
| balanced (int4, fc1 en int8) | 0.016 | 94.5% |
| int4 | 0.024 | 92.8% |

Segun el autor, un KL de 0.024 equivale a un aumento de perplejidad de aproximadamente 2-3%.

## Requisitos de hardware

- VRAM: ~3 GB durante la carga y ~1.7 GB durante la conversacion.
- GPU: probado unicamente en NVIDIA GTX 1660 Ti (Turing, 6 GB). Otras tarjetas NVIDIA deberian funcionar, pero los tamanos de tile de los kernels estan ajustados a esa GPU, por lo que el rendimiento no sera optimo.
- Sin soporte para CPU, AMD ni Mac.
- Cabe en GPUs consumer de 6 GB o mas; no se han probado modelos concretos adicionales.
- Software: Linux, NVIDIA GPU, torch 2.14.1 y triton 3.8.0 (unica combinacion probada). La primera ejecucion compila los kernels Triton (~1 minuto, luego queda en cache).
- Despliegue: no compatible con vLLM, llama.cpp, Ollama, TGI ni AutoGPTQ; solo funciona con el motor propio del repositorio (`turbo.py` + `tkernels.py`).
- Latencia: ~30 ms hasta el primer token en chat; prefill de ~20 ms para 50 tokens.
- Throughput: hasta 776 tok/s en decodificacion con int4 en la GTX 1660 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| pygmalion-350m-int4 | 350M | no disponible (base OPT: 2048) | int4 con KL 0.024 frente a fp32 | OPT-175B | Motor propio con Triton, solo NVIDIA |
| pygmalion-350m (fp16) | 350M | 2048 (base OPT) | referencia fp16 | OPT-175B | transformers |
| OPT-350M (Meta AI) | 350M | 2048 | modelo base, no conversacional | OPT-175B | transformers, llama.cpp (GGUF) |
| Modelos conversacionales de 1-3B (por ejemplo, variantes de Llama o Qwen) | 1-3B | 4096-32768 tipicamente | superior en razonamiento y codigo | variables | vLLM, llama.cpp, Ollama, TGI |

No se dispone de datos de benchmarks que permitan comparar la calidad de este modelo con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, licencia y opciones de despliegue.

## Limitaciones y advertencias

- Modelo de solo 350M parametros de 2022: capacidad limitada de razonamiento, conocimiento factual y coherencia en conversaciones largas.
- Riesgo alto de alucinacion y de deriva de personaje en dialogos extensos, inherente al tamano del modelo.
- Entrenado solo en ingles; no soporta castellano de forma fiable.
- El fine-tune original incluyo datos NSFW; el autor advierte que no es apto para menores y la etiqueta `not-for-all-audiences` esta presente.
- Licencia OPT-175B: es necesario revisar `LICENSE.md` antes de cualquier uso comercial; se trata de una licencia con condiciones, no permisiva.
- El checkpoint no es portable: `int4.safetensors` solo funciona con el codigo del repositorio, lo que limita su integracion en stacks estandar.
- Solo probado en una GTX 1660 Ti con versiones concretas de torch y triton; el rendimiento en otras GPUs puede ser notablemente inferior.
- Sin soporte de CPU, AMD ni Mac.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validacion por terceros.
- El autor documenta intentos que no funcionaron (mas datos de calibracion, distillation KL extremo a extremo, LM head int4, decodificacion especulativa por n-gramas), lo que sugiere que el margen de mejora del enfoque es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peijix/pygmalion-350m-int4
- Modelo base del fine-tune: https://huggingface.co/peijix/pygmalion-350m
- OPT-350M de Meta AI: https://huggingface.co/facebook/opt-350m
- PygmalionAI en Hugging Face: https://huggingface.co/PygmalionAI
- Licencia: `LICENSE.md` en el repositorio del modelo
