# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer decoder-only del original con 7.615.616.512 parametros, pero redistribuye la precision de sus pesos mediante block floating point (BFP): las capas MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b, mientras el resto permanece en bf16. El resultado ocupa 6,26 GB empaquetado, frente a los aproximadamente 15 GB de una version bf16 completa.

La relevancia de esta publicacion radica en que demuestra que es posible ejecutar un modelo instructivo de 7B en hardware no convencional (aceleradores Tensix de Tenstorrent) con una degradacion de calidad controlada y medida: la divergencia KL media respecto a BF16 es de 0,0470 sobre 16.104 posiciones de texto en ingles y coreano. El repositorio incluye tanto los pesos en formato safetensors convencional como versiones empaquetadas en tiles Tensix, ademas de scripts de empaquetado y verificacion.

Esta ficha se centra en la variante BFP4 (la mas agresiva en compresion). El modelo base Qwen2.5-7B-Instruct es un modelo instructivo ampliamente conocido, con soporte para tool calling, generacion de codigo y conversacion multi-turno, sobre el que esta cuantizacion hereda las capacidades del original con las precisiones indicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados con block floating point |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); variante BFP8 disponible en el mismo repo |
| Idiomas soportados | Ingles (tag declarado); el modelo base soporta mas idiomas, no verificados en esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp4-packed/`); empaquetado en tiles Tensix en la variante packed |
| Tamano del repo | 40,4 GB (incluye ambas variantes BFP4 y BFP8, empaquetadas y sin empaquetar) |
| Tamano de pesos BFP4 | 6,262 GB (sin empaquetar) / 6,269 GB (empaquetado) |
| Divergencia KL media a BF16 | 0,0470 (BFP4); 0,00158 (BFP8) |
| Hardware objetivo | NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen2.5-7B-Instruct original. No se ha reentrenado: los pesos se han redistribuido en precision mediante block floating point, una tecnica que agrupa valores en bloques con un exponente compartido y mantiene la mantisa en 4 u 8 bits segun la capa. La asignacion es selectiva: las proyecciones MLP usan bfloat4_b (mayor compresion, menor sensibilidad) y las proyecciones de atencion usan bfloat8_b (mayor precision, mayor sensibilidad), mientras el resto de tensores permanece en bf16. Esta estrategia de precision mixta es la que permite reducir el tamano a 6,26 GB con una divergencia KL de 0,0470.

El proceso de cuantizacion esta implementado en el repositorio `tensix-bfp-gptq` de Xylolabs, que aplica GPTQ para calibrar los pesos antes de la conversion a BFP. La evaluacion de calidad se realizo sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), comparando la distribucion de logits contra el modelo BF16 de referencia. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar los pesos en tiles Tensix y verificar la integridad tensor a tensor; segun la model card, los valores empaquetados son identicos a los de la carpeta sin empaquetar salvo por el signo del cero (-0,0 se carga como +0,0).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instructivo.
- Razonamiento y respuesta a instrucciones en ingles (idioma declarado en la model card).
- Generacion de codigo y matematicas: capacidades del Qwen2.5-7B-Instruct original, no revalidadas especificamente en esta cuantizacion.
- Soporte de tool calling y function calling: heredado del modelo base, aunque no se documenta verificacion en la variante cuantizada.
- Ejecucion en NPU Tensix mediante ttnn, tt-metal y tt-forge, con soporte de `torch.compile` con backend `tt`.
- Carga en transformers convencional con `dtype="bfloat16"` y `device_map="auto"` para inferencia en GPU/CPU.
- Dos niveles de precision seleccionables: BFP4 (mayor compresion) y BFP8 (mayor fidelidad), en el mismo repositorio.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta disenado para ejecutarse en NPU Tensix mediante tt-metal v0.81.1 y `--use_hf_rope`; es adecuado para entornos que ya disponen de hardware Tenstorrent y buscan un modelo instructivo de 7B con huella de memoria reducida (6,26 GB).
- Inferencia en memoria limitada: con 6,26 GB de pesos BFP4, el modelo cabe en GPUs de consumo con 8 GB de VRAM (por ejemplo, RTX 3060 Ti o RTX 4060) usando transformers con bf16 para activaciones, aunque el rendimiento real dependera del backend.
- Servicio de chat en ingles: al heredar el comportamiento instructivo de Qwen2.5-7B-Instruct, puede gestionar conversaciones multi-turno con plantilla de chat (`apply_chat_template`) en aplicaciones de atencion al cliente o asistentes internos.
- Prototipado e investigacion en cuantizacion: la disponibilidad de BFP4 y BFP8 en el mismo repo, con metricas KL publicadas, lo convierte en un caso de estudio para evaluar el impacto de la precision mixta en modelos de 7B.
- Evaluacion comparativa de backends: permite comparar la salida del mismo modelo en transformers (bf16) frente a ttnn (BFP4/BFP8) para validar la fidelidad numerica de la implementacion Tensix.
- Pipelines de generacion de codigo asistida: con las capacidades del modelo base, puede integrarse en herramientas de autocompletado o revision de codigo, siempre que el entorno de ejecucion sea compatible con el formato de pesos.
- Experimentacion con empaquetado en tiles: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el flujo de empaquetado y verificar la integridad de los pesos, util para equipos que desarrollan sobre Tensix.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de divergencia KL respecto a BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| BFP4 (`bfp4/`) | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,262 | 0,0470 |
| BFP4 packed (`bfp4-packed/`) | Igual, en tiles Tensix | 6,269 | 0,0470 |
| BFP8 (`bfp8/`) | Atencion y MLP bfloat8_b; resto bf16 | 9,114 | 0,00158 |
| BFP8 packed (`bfp8-packed/`) | Igual, en tiles Tensix | 9,121 | 0,00158 |

La KL se calculo sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,3 GB solo para pesos BFP4; con activaciones y cache KV en bf16, el consumo real sera mayor y dependera de la longitud de contexto.
- GPU recomendadas: el modelo puede cargarse en cualquier GPU compatible con transformers y safetensors; para el objetivo Tensix se requiere hardware Tenstorrent (NPU Tensix) con tt-metal v0.81.1.
- GPU de consumo: con 6,26 GB de pesos, cabe en GPUs de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070) si el backend soporta la carga en bf16 de los tensores no cuantizados; no se documenta soporte nativo de BFP4 en CUDA.
- Opciones de despliegue: transformers (carga directa con `dtype="bfloat16"`), ttnn/tt-metal para Tensix, tt-forge con `torch.compile` backend `tt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de software: pjrt-plugin-tt 1.4.0, tt-forge-install, tt-metal v0.81.1 y `--use_hf_rope` para la ruta Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 | 7,6 B | No disponible | BFP4/BFP8 + bf16, safetensors y tiles Tensix | Apache 2.0 | Hugging Face (194 descargas) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | No disponible en esta ficha | bf16, safetensors | Apache 2.0 | Hugging Face (oficial) |
| Xylolabs Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP8 | 7,6 B | No disponible | BFP8 + bf16, 9,11 GB | Apache 2.0 | Mismo repositorio |

La comparativa con alternativas de cuantizacion estandar (GPTQ, AWQ, GGUF de la comunidad) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el tamano (6,26 GB frente a aproximadamente 15 GB en bf16) y la orientacion a hardware Tensix, con una penalizacion de calidad medida como KL de 0,0470.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de 0,0470 en KL media respecto a BF16; para tareas sensibles a la precision (matematicas exactas, generacion de codigo critico) conviene evaluar la variante BFP8 (KL 0,00158).
- El tag de idioma declarado es unicamente ingles; aunque el modelo base es multilingue, no se ha verificado el comportamiento de esta cuantizacion en otros idiomas.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante; el rendimiento en tareas concretas no esta documentado.
- El hardware objetivo es Tensix de Tenstorrent; el rendimiento en GPU convencional no esta validado ni documentado, y el soporte nativo de BFP4 fuera de ttnn no esta confirmado.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct, no mitigado por la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y del codigo `tensix-bfp-gptq` por separado.
- El repositorio incluye ambas variantes (BFP4 y BFP8) y ocupa 40,4 GB; la descarga selectiva por carpeta (`--include "bfp4/*"`) es necesaria para evitar descargar todo.
- Los pesos empaquetados requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargarlos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia citado (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
