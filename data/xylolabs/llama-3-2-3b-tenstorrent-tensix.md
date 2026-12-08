# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix es una distribucion cuantizada del modelo meta-llama/Llama-3.2-3B de Meta, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de pesos reempaquetados en formatos de coma flotante por bloques (block-floating-point, BFP) que el hardware Tensix procesa de forma nativa. El objetivo es permitir que un transformer de 3.200 millones de parametros se ejecute de manera eficiente en aceleradores de inferencia de Tenstorrent en lugar de en GPU convencionales.

El modelo conserva la arquitectura y el conocimiento del Llama 3.2 3B original, pero ofrece dos variantes de cuantizacion: BFP4 (atención y MLP en bfloat4_b, el resto en bf16) y BFP8 (atención y MLP en bfloat8_b, el resto en bf16). La variante BFP4 ocupa 2,374 GB empaquetada con una divergencia media de 0,0440 en KL respecto a BF16, mientras que BFP8 ocupa 3,783 GB con una KL media de 0,0009, lo que la hace practicamente indistinguible del modelo de referencia en distribucion de salida.

La relevancia de esta ficha reside en que documenta un caso concreto de portabilidad de un LLM open weights a un backend no convencional (NPU Tensix), con herramientas de empaquetado y verificacion incluidas en el repositorio. Es un modelo base de continuacion de texto, sin plantilla de chat, orientado a desarrolladores que trabajan con el stack tt-metal/ttnn de Tenstorrent. La licencia es la Llama 3.2 Community License, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B original), pesos reempaquetados en BFP para Tensix |
| Parametros totales | 3.200 millones (heredados de Llama-3.2-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-3B) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | en, ko |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados para Tensix (carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

El modelo no ha sido reentrenado: hereda integramente la arquitectura decoder-only de Llama 3.2 3B de Meta, incluyendo su tokenizador, su configuracion de atencion y su ventana de contexto original. Lo que cambia es el formato numerico de los pesos. Xylolabs aplica un esquema de cuantizacion block-floating-point sobre las capas de atencion y MLP, dejando el resto de tensores en bf16. El formato bfloat4_b y bfloat8_b agrupa valores en bloques que comparten un exponente comun, lo que encaja con la unidad de computo matricial de las NPU Tensix.

Las herramientas de empaquetado y verificacion (`pack_tensix.py` y `verify_grid.py`) provienen del repositorio tensix-bfp-gptq v0.1.0, publicado bajo Apache 2.0, e incluyen una opcion `--device` para hacer round-trip de los valores empaquetados contra el hardware. No se documenta en la informacion disponible el proceso de calibracion, el dataset usado para la cuantizacion ni si hubo ajuste fino posterior. Tampoco se detalla el numero de tokens de entrenamiento, ya que el modelo base no se ha reentrenado en esta publicacion.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados de Llama 3.2 3B.
- Generacion de codigo y matematicas basicas, limitadas por el tamano de 3B del modelo original.
- Soporte multilingue limitado a los idiomas declarados: ingles y coreano.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No dispone de modo thinking, vision ni audio.
- Ejecucion nativa en NPU Tensix (Wormhole, Blackhole) mediante el stack tt-metal/ttnn.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un LLM de 3B en aceleradores Wormhole o Blackhole usando la variante BFP8 cuando se requiera maxima fidelidad respecto a BF16 (KL media de 0,0009) y la BFP4 cuando prime el ahorro de memoria (2,374 GB frente a 3,783 GB).
- Prototipado de pipelines de generacion de texto en entornos con NPU dedicada: usar el modelo como base para validar el stack tt-metal/ttnn antes de portar modelos mayores.
- Continuacion de texto y autocompletado tecnico en ingles: el modelo base sin plantilla de chat es adecuado para tareas de completion sobre documentacion o codigo.
- Investigacion en cuantizacion BFP: comparar el impacto de bfloat4_b frente a bfloat8_b midiendo la divergencia KL respecto a BF16 en tareas controladas.
- Educacion y experimentacion con hardware no-GPU: permite estudiar el comportamiento de un transformer de 3B en una NPU sin depender de CUDA.
- Generacion de texto en coreano e ingles en aplicaciones de nicho donde el hardware objetivo sea Tensix y el volumen de peticiones no justifique una GPU.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media respecto a BF16 y el tamano empaquetado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Atencion y MLP en bfloat4_b, resto bf16 | 2,374 | 0,0440 |
| Xylolabs BFP8 | Atencion y MLP en bfloat8_b, resto bf16 | 3,783 | 0,0009 |

## Requisitos de hardware

- VRAM/RAM estimada: 2,374 GB para BFP4 y 3,783 GB para BFP8 en pesos empaquetados; el repo completo ocupa 12,1 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole).
- Tambien puede cargarse en GPU convencional mediante transformers con `dtype="bfloat16"` y `device_map="auto"`, segun el ejemplo de la model card.
- Cabe en GPU de consumo con al menos 4-6 GB de memoria efectiva para BFP8 y algo menos para BFP4, aunque el rendimiento optimo se obtiene en Tensix.
- Opciones de despliegue: transformers (carga directa), scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion en Tensix. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Tenstorrent-Tensix (este) | 3.200 M | no disponible | BFP4 / BFP8 para Tensix | Llama 3.2 Community | Hugging Face (Xylolabs) |
| meta-llama/Llama-3.2-3B | 3.200 M | no disponible | bf16 original | Llama 3.2 Community | Hugging Face (Meta) |
| Llama-3.2-3B-Instruct | 3.200 M | no disponible | bf16 original | Llama 3.2 Community | Hugging Face (Meta) |

La comparativa se limita al modelo base original y su variante Instruct, ya que no se dispone de datos de benchmarks de esta distribucion cuantizada frente a otras alternativas de 3B.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no debe usarse directamente como asistente conversacional sin ajuste o prompt engineering.
- La variante BFP4 introduce una divergencia KL media de 0,0440 respecto a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 es practicamente indistinguible (0,0009).
- Riesgo de alucinacion inherente al modelo base Llama 3.2 3B, agravado por el tamano reducido.
- Idiomas soportados limitados a ingles y coreano; el castellano no esta declarado.
- La licencia Llama 3.2 Community impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy de Meta.
- El modelo esta optimizado para Tensix; su rendimiento en GPU convencional no esta documentado y puede no ser competitivo.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- La fecha de creacion del repositorio (2026-11-17) y la actualizacion (2026-12-06) son posteriores a la informacion de referencia habitual; verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix/blob/main/LICENSE
