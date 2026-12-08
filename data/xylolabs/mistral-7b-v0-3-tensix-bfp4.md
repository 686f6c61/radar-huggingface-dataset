# Xylolabs/Mistral-7B-v0.3-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tensix-BFP4 es una cuantizacion del modelo base mistralai/Mistral-7B-v0.3 realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo aplica block floating point de 4 bits (bfloat4_b) a las capas de atencion y MLP, manteniendo el resto de tensores en bf16. No se trata de un modelo nuevo: es un artefacto de despliegue que traslada los pesos originales de Mistral a un formato nativo del hardware Tensix mediante la herramienta tensix-bfp-gptq.

El modelo conserva los 7.248.023.552 parametros del Mistral-7B-v0.3 original y su licencia Apache 2.0. El repositorio empaqueta los pesos cuantizados en safetensors (28,5 GB en total, incluyendo las variantes BFP4 y BFP8) junto con scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) que permiten validar el round-trip entre los tensores de PyTorch y las representaciones nativas de TTNN.

Su relevancia es acotada pero especifica: permite ejecutar un modelo de 7B en NPUs Tenstorrent con una perdida de calidad medida (KL media de 0,01882 frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano), lo que lo convierte en una pieza util para quienes trabajan con el stack tt-metal/ttnn y necesitan un checkpoint listo para el dispositivo. No esta pensado para inferencia generica en GPU ni para uso conversacional directo, ya que se distribuye como modelo preentrenado sin plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3), cuantizado a block floating point |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para TTNN/Tensix) |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-v0.3 es un transformer decoder-only de 7.248 millones de parametros. Esta version no reentrena ni ajusta el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP) mediante la herramienta tensix-bfp-gptq de Xylolabs. Las matrices de atencion y de las capas MLP se almacenan en bfloat4_b (4 bits con exponente compartido por bloque) o bfloat8_b (8 bits), mientras que el resto de tensores permanece en bf16. Cada formato se distribuye en su propia carpeta (`bfp4/` y `bfp8/`).

El proceso de cuantizacion se evalua con divergencia KL frente a la salida en BF16 sobre 8.184 posiciones de WikiText-2 (ingles) y Wikipedia en coreano, con un limite de KL media de 1,5 veces la referencia Q4_K_M. Los resultados reportados son 0,01882 para BFP4 y 0,00040 para BFP8. El repositorio incluye scripts para empaquetar una matriz en el dispositivo (`pack_tensix.py`) y verificar la rejilla de cuantizacion (`verify_grid.py`), con opcion `--device` para round-trip completo. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que se trata de un artefacto de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva (modelo preentrenado, sin plantilla de chat).
- Continuacion de texto y modelado de lenguaje en el formato original de Mistral-7B-v0.3.
- Inferencia sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- Round-trip verificable entre tensores PyTorch y representaciones bfloat4_b/bfloat8_b en el dispositivo.
- Compatibilidad con el ecosistema transformers para carga y ejecucion en CPU/GPU como referencia bf16.
- Soporte de dos niveles de precision (BFP4 y BFP8) para balancear tamano y fidelidad.
- No incluye tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- Capacidades multilingues: no documentadas de forma explicita; la evaluacion KL incluye ingles y coreano.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el modelo esta empaquetado especificamente para Wormhole y Blackhole, por lo que sirve para validar pipelines de inferencia en hardware Tensix con un checkpoint listo para `ttnn.as_tensor`.
- Investigacion en cuantizacion BFP: permite reproducir y comparar la perdida de calidad (KL) entre bfloat4_b, bfloat8_b y BF16 sobre el mismo modelo base, usando los scripts incluidos.
- Prototipado de generacion de texto en entornos con aceleradores Tensix: util para equipos que ya trabajan con tt-metal/tt-forge y necesitan un modelo de 7B de referencia.
- Benchmarking de hardware: al tener una KL media medida, se puede usar como carga de trabajo estandar para medir throughput y latencia de las NPUs Tensix.
- Educacion y experimentacion: el repositorio incluye ejemplos de carga con `transformers` y de empaquetado con TTNN, lo que facilita el aprendizaje del flujo de cuantizacion block floating point.
- Validacion de fidelidad de cuantizacion: `verify_grid.py` permite comprobar que los valores empaquetados coinciden con los tensores originales, util en pipelines de control de calidad de modelos cuantizados.
- Referencia para despliegues de bajo consumo: la variante BFP4 ocupa 4,463 GB empaquetados, adecuada para entornos con memoria DRAM limitada en el dispositivo.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| KL media vs BF16 (8.184 posiciones, ingles y coreano) | 0,01882 | 0,00040 | limite 1,5x Q4_K_M |
| Tamano empaquetado (GB) | 4,463 | 7,953 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante BFP4 empaquetada ocupa 4,463 GB y la BFP8 7,953 GB; en carga bf16 para transformers se requiere aproximadamente el tamano completo del modelo (unos 14,5 GB en bf16).
- GPU recomendadas: no aplica como objetivo principal; el modelo esta pensado para NPUs Tenstorrent Wormhole y Blackhole. Para ejecucion de referencia en GPU se necesitaria al menos una RTX 4090 (24 GB) o A100/H100.
- Cabe en consumer GPU: si, en RTX 4090 o superior para la version bf16; las variantes BFP4/BFP8 estan disenadas para el dispositivo Tensix, no para GPU.
- Opciones de despliegue: TTNN/tt-metal (objetivo principal), transformers con `device_map="auto"` para referencia, scripts `pack_tensix.py` y `verify_grid.py` del propio repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tensix-BFP4 (este) | 7,25B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 (base) | 7,25B | no disponible | bf16 original | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,25B | no disponible | bf16, GGUF, AWQ | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 cuantizado GGUF (Q4_K_M) | 7,25B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de benchmarks estandar para situarlo frente a otros modelos de 7B.

## Limitaciones y advertencias

- Es un modelo preentrenado, no ajustado para instrucciones ni chat: no tiene plantilla de conversacion y no debe usarse directamente como asistente.
- La cuantizacion BFP4 introduce una perdida de calidad medible (KL media 0,01882), superior a la de BFP8 (0,00040); para tareas sensibles a la fidelidad conviene usar BFP8.
- El modelo esta disenado para hardware Tenstorrent Tensix; en GPU o CPU la ventaja de tamano se pierde y la ejecucion requiere cargar los tensores en bf16.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible; hereda los sesgos del corpus de entrenamiento de Mistral-7B-v0.3.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Idiomas soportados no documentados; la evaluacion KL solo cubre ingles y coreano.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (`NOTICE`) y la atribucion al modelo base.
- El repositorio tiene un tamano de 28,5 GB porque incluye ambas variantes (BFP4 y BFP8); descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
