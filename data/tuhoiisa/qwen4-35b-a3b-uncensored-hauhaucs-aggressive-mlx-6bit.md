# tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit

## Resumen

`tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit` es una conversion cuantizada a 6 bits en formato MLX del modelo multimodal `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16`, a su vez derivado de la familia Qwen4-35B-A3B de Qwen con un proceso de "uncensoring" realizado por HauhauCS. El modelo conserva la naturaleza MoE (mixture of experts) del original, con 35.000 millones de parametros totales y 3.000 millones activos nominales segun la nomenclatura del identificador, y anade capacidad de vision e imagen-a-texto (pipeline `image-text-to-text`).

La relevancia practica de esta variante es que ofrece un checkpoint ejecutable en Apple Silicon con cuantizacion afino de 6 bits por grupos de 64, manteniendo el encoder de vision en BF16 completo dentro del propio checkpoint, sin necesidad de un fichero `mmproj` separado. El objetivo del autor de la conversion es reducir el coste de memoria para equipos con memoria unificada de 64 GB o superior, manteniendo una calidad de cuantizacion superior a las variantes de 4 bits.

La fecha de publicacion del repo es el 23 de diciembre de 2026, con 137 descargas registradas y un tamano total de 46,1 GB. Todos los datos de arquitectura del modelo subyacente que no aparecen en la model card se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capacidad multimodal (encoder de vision y proyector incluidos); tipo exacto de atencion no disponible |
| Parametros totales | 35.000 millones (segun nomenclatura 35B-A3B del identificador) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B; dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit afin con `group_size=64` para el modelo de lenguaje; encoder de vision y proyector en BF16. Variantes disponibles: 4-bit (~30,0 GiB) y 8-bit (~55,8 GiB) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 9 shards, ~42,9 GiB |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura. Sobre ese checkpoint, HauhauCS aplico un proceso de "uncensoring" denominado `Aggressive`, resultando en el modelo BF16 referenciado como `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16`. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales tras el proceso de uncensoring.

La capa de cuantizacion realizada por `tuhoiisa` utilizza `mlx-vlm` para aplicar cuantizacion afin de 6 bits con `group_size=64` unicamente al modelo de lenguaje. El encoder de vision y el proyector se conservan en BF16 sin cuantizar y se empaquetan en el propio checkpoint, por lo que no hace falta descargar un fichero `mmproj` aparte. El resultado ocupa unos 42,9 GiB distribuidos en 9 shards de safetensors. El autor recomienda parametros de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repeat_penalty=1.0`.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas multilingues.
- Razonamiento y cadenas de pensamiento, con soporte de modo de razonamiento segun las etiquetas del repo (`reasoning`).
- Generacion de codigo y tareas agenticas (`coding`, `agentic`).
- Capacidad multimodal: vision, video e imagen-a-texto (pipeline `image-text-to-text`).
- Conversacion multiturno.
- Weights "uncensored" con alineamiento de seguridad reducido por el derivado HauhauCS.
- Soporte de tool calling / function calling: no confirmado en la model card, aunque el tag `agentic` lo sugiere de forma indirecta.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: clasificacion y descripcion de imagenes o fotogramas de video, usando el encoder de vision BF16 incluido en el checkpoint sin fichero `mmproj` adicional.
- Desarrollo asistido por IA en entornos sin nube: generacion y revision de codigo aprovechando el MoE con 3B activos, que mantiene latencia moderada en equipos con memoria unificada amplia.
- Agentes de automatizacion con entrada visual: pipelines que reciben capturas de pantalla o documentos escaneados y producen acciones o texto estructurado, apoyados en las etiquetas `agentic` y `image-text-to-text`.
- Investigacion sobre seguridad y alineamiento: analisis comparativo del comportamiento de un checkpoint "uncensored" frente al original, gracias a la licencia Apache 2.0 y a la existencia de variantes 4-bit y 8-bit.
- Generacion de contenido creativo sin filtros de rechazo: redaccion, guiones e ideas en entornos controlados, para evaluar la tasa de negativa frente al modelo base.
- Procesamiento de video con modelos en local: resumen o etiquetado de secuencias mediante el soporte de video declarado en los tags, en equipos con 96 GB o mas de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: 64 GB o mas de memoria unificada en Apple Silicon; 96 GB o mas para contextos largos.
- Tamano del checkpoint 6-bit: ~42,9 GiB en 9 shards de safetensors.
- Alternativas de cuantizacion: 4-bit (~30,0 GiB) para equipos con menos memoria; 8-bit (~55,8 GiB) para mayor fidelidad.
- Hardware: exclusivamente Apple Silicon (formato MLX); no es ejecutable en GPU NVIDIA/AMD ni en CPU sin conversion previa.
- Despliegue: `mlx-vlm` (instalable con `pip install -U mlx-vlm`, o desde `git+https://github.com/Neywa-Labs/mlx-vlm@main` si la version de PyPI aun no incluye Qwen4), LM Studio (variante MLX) y oMLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit` | 35B totales / 3B activos | No disponible | MLX safetensors 6-bit | Apache 2.0 | Variante uncensored multimodal para Apple Silicon |
| `tuhoiisa/...-MLX-4bit` | 35B / 3B | No disponible | MLX 4-bit (~30,0 GiB) | Apache 2.0 | Menor huella de memoria, mayor perdida de precision |
| `tuhoiisa/...-MLX-8bit` | 35B / 3B | No disponible | MLX 8-bit (~55,8 GiB) | Apache 2.0 | Mayor fidelidad, requiere 96 GB+ recomendados |
| `HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16` | 35B / 3B | No disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar; requiere hardware de mayor capacidad |

## Limitaciones y advertencias

- El proceso "uncensored" reduce las salvaguardas de seguridad; no es adecuado para aplicaciones de cara al publico sin capas adicionales de moderacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta las condiciones del proceso de uncensoring aplicado al modelo base.
- El checkpoint solo funciona en Apple Silicon via MLX; no esta soportado en vLLM, llama.cpp, TGI ni GPUs CUDA.
- No se han publicado benchmarks; el rendimiento real frente al modelo base BF16 o a otras cuantizaciones no esta cuantificado.
- La longitud de contexto no esta documentada en la model card.
- La cuantizacion de 6 bits introduce degradacion de calidad frente al BF16 original, especialmente en tareas de razonamiento prolongado; el autor recomienda 96 GB+ para contextos largos.
- El tag `multilingual` no especifica la lista completa de idiomas; en la practica solo estan confirmados ingles y chino, aunque la model card declara multilingue.
- El soporte de tool calling y agentes se infiere de las etiquetas del repo, no de una descripcion tecnica detallada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-6bit
- Variante 4-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-4bit
- Variante 8-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-MLX-8bit
- Modelo base BF16 de HauhauCS: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm (fork de Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
