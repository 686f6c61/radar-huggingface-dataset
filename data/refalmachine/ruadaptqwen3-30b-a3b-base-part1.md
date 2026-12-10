# RefalMachine/RuadaptQwen3-30B-A3B-Base-part1

## Resumen

RuadaptQwen3-30B-A3B-Base-part1 es un checkpoint intermedio publicado por el usuario RefalMachine que aplica la metodologia Ruadapt sobre el modelo base Qwen3-30B-A3B-Base de Alibaba Qwen. El objetivo es adaptar el modelo al ruso mediante la extension del vocabulario del tokenizador con tokens rusos y el entrenamiento exclusivo de las embeddings de entrada y salida asociadas a esos tokens nuevos, manteniendo congeladas las capas internas del transformer.

El modelo conserva la arquitectura MoE de Qwen3-30B-A3B, con 30.508.873.728 parametros totales almacenados en safetensors (63,4 GB en el repositorio). El entrenamiento se realizo en dos fases: 2.600 pasos con learning rate 3e-4 sobre una mezcla de datos seleccionada por frecuencias de tokens del tokenizador, seguidos de 16.000 pasos con learning rate 5e-4, sumando 18.600 pasos en total. Durante todo el proceso los gradientes de las filas del vocabulario original se anularon.

La relevancia de este checkpoint es acotada: se trata de la primera etapa de un pipeline de adaptacion linguistica, no de un modelo final. Los resultados publicados en LLMTF muestran una ligera regresion respecto al modelo original (media de 0,640 frente a 0,658 en 16 tareas; MMLU RU 0,764 frente a 0,779), mientras MMLU EN se mantiene identico en 0,828. Es util como referencia para quienes investigan adaptacion de vocabulario en modelos MoE y como base para las siguientes fases del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30.508.873.728 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ru, en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Base, un transformer con mezcla de expertos (MoE) cuya etiqueta de arquitectura en Hugging Face es qwen3_moe. El checkpoint no modifica la estructura interna: las capas del transformer permanecen congeladas y el unico entrenamiento se aplica a las embeddings de entrada y a la matriz de salida correspondientes a los tokens rusos anadidos al vocabulario del tokenizador.

El procedimiento Ruadapt se ejecuto en 18.600 pasos. Los primeros 2.600 usaron un learning rate de 3e-4 sobre una mezcla de datos construida a partir de las frecuencias de tokens del tokenizador; los 16.000 restantes emplearon un learning rate de 5e-4. En todos los pasos se anularon los gradientes de las filas del vocabulario original para evitar que el ajuste de los tokens nuevos degradase las representaciones preexistentes. No se documentan en la informacion disponible el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion en ruso e ingles, heredadas del modelo base Qwen3-30B-A3B-Base.
- Razonamiento y conocimiento general medibles mediante MMLU en ambos idiomas (0,828 en ingles, 0,764 en ruso, few-shot).
- Evaluacion en 16 tareas del benchmark LLMTF para ruso, con una media de 0,640.
- Vocabulario extendido con tokens rusos, lo que reduce la fragmentacion de texto en ruso respecto al tokenizador original.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre adaptacion de vocabulario: sirve como checkpoint de referencia para reproducir la metodologia Ruadapt y medir el efecto de entrenar solo embeddings sobre un modelo MoE de 30B.
- Punto de partida para fases posteriores: el sufijo "part1" indica que el autor preve continuar el pipeline; este checkpoint se usaria como inicializacion de la siguiente etapa de adaptacion al ruso.
- Experimentos controlados de olvido catastrofico: al mantener congeladas las capas internas, permite aislar cuanto del rendimiento en ruso depende del tokenizador y cuanto de los pesos del transformer.
- Evaluacion comparativa de tokenizadores: util para medir la reduccion de tokens por palabra en ruso frente al Qwen3 original en tareas de generacion.
- Fine-tuning posterior en dominios rusos: al disponer de embeddings rusas ya entrenadas, un ajuste supervisado sobre datos rusos especializados partiria de una base con mejor cobertura lexica.
- Docencia y formacion: ejemplo didactico de entrenamiento parcial de un modelo grande, con hiperparametros y regimen de congelacion documentados.

## Benchmarks y rendimiento

Resultados LLMTF publicados en la model card, comparando el modelo original con este checkpoint:

| Metrica | Modelo original | Este checkpoint |
|---|---:|---:|
| Media de 16 tareas LLMTF | 0,658 | 0,640 |
| MMLU EN, few-shot | 0,828 | 0,828 |
| MMLU RU, few-shot | 0,779 | 0,764 |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MT-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 61 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o una GPU con 80 GB o mas.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (por ejemplo, 2 x A100 40 GB) para FP16.
- Cuantizacion: no se documentan cuantizaciones publicadas para este checkpoint; el repositorio solo contiene safetensors.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en precision completa; seria necesario cuantizar (por ejemplo, a 4 bits) para acercarse a ese rango, aunque no hay artefactos GGUF disponibles.
- Opciones de despliegue: vLLM o TGI para servicio en FP16; llama.cpp u Ollama requeririan conversion previa a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| RuadaptQwen3-30B-A3B-Base-part1 | 30.508.873.728 | no disponible | no disponible | Checkpoint intermedio de adaptacion al ruso |
| Qwen/Qwen3-30B-A3B-Base | 30B (MoE) | no disponible en la informacion | no disponible en la informacion | Modelo original; mejor media LLMTF (0,658 frente a 0,640) |
| Alternativas de adaptacion al ruso de otros autores | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (part1) de un pipeline de adaptacion: no debe tratarse como modelo final listo para produccion.
- Regresion medida frente al modelo original: la media LLMTF baja de 0,658 a 0,640 y MMLU RU de 0,779 a 0,764.
- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- Solo se entrenaron las embeddings de los tokens nuevos; las capas internas no se han adaptado al ruso, lo que limita la mejora real en comprension y generacion.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada; se heredan los del modelo base Qwen3.
- Idiomas cubiertos: unicamente ruso e ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Longitud de contexto y soporte de tool calling no confirmados para este checkpoint.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RefalMachine/RuadaptQwen3-30B-A3B-Base-part1
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
