# Xylolabs/Nemotron-3-Nano-4B-MLX-8bit

## Resumen

Nemotron-3-Nano-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollada por Xylolabs. El modelo original pertenece a la familia Nemotron 3 de NVIDIA, orientada a generacion de texto y conversacion, y esta disenado para ejecutarse en hardware de Apple Silicon mediante el framework MLX. Esta version concreta no entrena ningun modelo nuevo: aplica una tecnica de cuantizacion post-entrenamiento (Full-Hessian Block-OBS combinada con GPTQ intra-bloque, incluyendo refit de `lm_head`) para reducir el peso de los pesos a la mitad aproximadamente sin degradar de forma apreciable la calidad de salida.

El modelo cuenta con 3.973.556.832 parametros (casi 4.000 millones) y ocupa 4,22 GB en el repositorio, frente a los aproximadamente 8 GB que ocuparia la version BF16. La relevancia de esta ficha radica en que permite ejecutar un modelo de ~4B en equipos con memoria unificada limitada (MacBook, Mac mini) manteniendo una fidelidad muy alta respecto al modelo original, segun las metricas de divergencia KL publicadas por el autor de la cuantizacion.

La licencia es la NVIDIA Nemotron Open Model License, que impone condiciones especificas para uso comercial. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la informacion proporcionada, por lo que estos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `nemotron_h`; transformer segun familia Nemotron, no confirmado) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes 4-bit y 6-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (`other`) |
| Formato de pesos | safetensors (MLX, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la informacion proporcionada. La etiqueta `nemotron_h` sugiere una variante de la familia Nemotron de NVIDIA, pero no se confirma si se trata de un transformer denso, un modelo hibrido o una arquitectura con componentes SSM. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Toda esta informacion deberia consultarse en la model card del modelo base (nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16), que no forma parte de los datos disponibles.

La innovacion tecnica de esta version concreta reside en el metodo de cuantizacion: Full-Hessian Block-OBS (Optimal Brain Surgeon por bloques con Hessiana completa) combinado con GPTQ intra-bloque, aplicado tambien al `lm_head` mediante refit. El autor publica metricas de fidelidad frente a la referencia BF16 en GPU, con una divergencia KL de 0,000684 en WikiText-2 y un 98,51% de acuerdo top-1, lo que indica una degradacion muy baja respecto al modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Nemotron 3 Nano.
- Ejecucion en Apple Silicon mediante MLX, con carga directa de pesos cuantizados a 8 bits.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede desplegarse en un MacBook o Mac mini con memoria unificada y gestionar conversaciones multi-turno sin conexion a la nube, gracias a su tamano de ~4B y su cuantizacion a 8 bits.
- Prototipado rapido en Apple Silicon: investigadores que desarrollan con MLX pueden validar pipelines de generacion de texto con un modelo de calidad cercana a BF16 sin necesidad de GPU dedicada.
- Generacion de texto en aplicaciones de escritorio: integracion en apps nativas de macOS mediante MLX para tareas de redaccion, resumen o reescritura.
- Evaluacion comparativa de cuantizaciones: util para estudiar el impacto de 8 bits frente a 4 y 6 bits en un mismo modelo, ya que el autor publica las tres variantes con metricas KL.
- Filtrado y clasificacion de texto offline: uso en entornos con requisitos de privacidad donde no se permite enviar datos a servicios externos.
- Educacion e investigacion: modelo accesible para experimentar con tecnicas de cuantizacion post-entrenamiento y medir fidelidad frente a la referencia BF16.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no son benchmarks de capacidad del modelo, sino de degradacion por cuantizacion):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51% | 0,000598 | 99,02% | 0,000621 | 98,77% | 7/7 |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63% | 0,001770 | 98,28% | 0,001746 | 97,82% | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65% | 0,020367 | 93,30% | 0,018886 | 92,78% | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~4,2 GB solo para los pesos en 8 bits; con overhead de runtime MLX, se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente. No esta pensado para GPU NVIDIA/AMD convencionales, ya que el formato es MLX.
- Cabe en consumer hardware: si, en Mac con 8 GB o mas de memoria unificada; en 16 GB funciona con holgura.
- Opciones de despliegue: runtime MLX (libreria `mlx`), con soporte de `custom_code`; no aplica vLLM, llama.cpp, Ollama ni TGI para este formato concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-MLX-8bit | ~4B | no disponible | MLX 8-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs Nemotron-3-Nano-4B-MLX-6bit | ~4B | no disponible | MLX 6-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs Nemotron-3-Nano-4B-MLX-4bit | ~4B | no disponible | MLX 4-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | ~4B | no disponible | safetensors BF16 | NVIDIA Nemotron Open Model License | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y su base, ya que no se dispone de datos de rendimiento de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una degradacion minima pero no nula: la divergencia KL frente a BF16 es de 0,000684 en WikiText-2, con un 98,51% de acuerdo top-1.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- La licencia NVIDIA Nemotron Open Model License impone condiciones especificas para uso comercial; es imprescindible revisar el texto completo antes de desplegar en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA sin reconversion.
- El modelo depende de `custom_code`, por lo que requiere una version de runtime MLX compatible con el modelo base; versiones desactualizadas pueden fallar al cargar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de las metricas publicadas.
- No se han publicado resultados de benchmarks de capacidad, por lo que no es posible evaluar su rendimiento en tareas como codigo, matematicas o razonamiento sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
