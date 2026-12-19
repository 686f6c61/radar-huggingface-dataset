# OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX del modelo Qwen2.5-Coder-7B-Java-FIM-BF16, desarrollado por OpenInline. Se trata de un modelo derivado de la familia Qwen2.5-Coder de 7.000 millones de parametros, especializado en generacion de codigo Java mediante la tarea de fill-in-the-middle (FIM), es decir, completar codigo en el punto del cursor dados un prefijo y un sufijo.

El modelo esta pensado para su uso en Apple silicon (macOS con chips M1/M2/M3/M4), donde MLX aprovecha la memoria unificada y reduce el consumo de VRAM. La cuantizacion affine en grupos de 64 pesos reduce el peso de los ficheros a 4,28 GB, lo que facilita la ejecucion local en equipos de consumo sin necesidad de GPU dedicada.

Su relevancia radica en que permite completado de codigo Java de forma local y privada, sin depender de servicios en la nube, integrandose con la extension de VS Code del mismo autor a traves de un servidor local compatible con la API `/v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, derivado de Qwen2.5-Coder) |
| Parametros totales | 7B (modelo base Qwen2.5-Coder-7B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (cuantizacion affine en grupos de 64 pesos) |
| Idiomas soportados | No disponible (especializado en Java; el modelo base soporta multiples lenguajes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico fichero `model.safetensors` de 4,28 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 4 bits del checkpoint OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16, que a su vez parte de Qwen2.5-Coder-7B y ha sido ajustado con LoRA (el adaptador esta fusionado en los pesos) sobre el dataset OpenInline/OpenInline-FIM. La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, con 7.000 millones de parametros.

La cuantizacion MLX emplea cuantizacion affine en grupos de 64 pesos, lo que reduce el peso total a 4,28 GB. El modelo esta disenado para la tarea de fill-in-the-middle usando los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`, sin plantillas de chat. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo Java mediante fill-in-the-middle: completa inserciones en el punto del cursor dados prefijo y sufijo.
- Decision de detencion: puede devolver una insercion vacia cuando no conviene ofrecer completado.
- Completado inline para editores: disenado para integracion en VS Code a traves de la extension OpenInline.
- Generacion de texto conversacional (pipeline text-generation), aunque el uso principal es FIM sin plantilla de chat.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo esta especializado en Java.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Autocompletado de codigo Java en VS Code: el modelo recibe el prefijo y el sufijo del fichero Java en el cursor y devuelve la insercion, integrándose en la extension OpenInline con un servidor local en Apple silicon.
- Asistencia de codigo offline y privada: al ejecutarse localmente con MLX, el codigo del usuario no sale de la maquina, lo que es adecuado para entornos con requisitos de confidencialidad.
- Generacion de expresiones y cuerpos de metodo: el ejemplo de la model card muestra la completacion de `return a +` con `b` en un metodo de suma de dos argumentos.
- Integracion en pipelines de desarrollo con verificacion: el modelo puede usarse para proponer inserciones y validarlas con el compilador Java y tests, dado que la model card recomienda ejecutar build y tests sobre las sugerencias.
- Relleno de huecos en refactorizaciones: dados fragmentos de codigo antes y despues de un cambio, el modelo puede proponer el codigo intermedio necesario.
- Prototipado docente o de formacion: permite experimentar con completado de codigo local en equipos Apple sin coste de API.

## Benchmarks y rendimiento

La model card incluye una comparativa interna de decisiones correctas en 1.099 casos historicos de Java (generacion greedy en serie con limite de 128 tokens), comparando v0.1.0 y v0.2.0 de este checkpoint:

| Check | v0.1.0 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Decisiones correctas | 685 / 1.099 | 726 / 1.099 | +41 |
| Huecos naturales | 89 / 210 | 89 / 210 | 0 |
| Hechos soportados | 67 / 144 | 93 / 144 | +26 |
| Paradas intactas | 66 / 68 | 68 / 68 | +2 |
| Paradas por informacion faltante | 3 / 72 | 3 / 72 | 0 |
| Chequeos de tipos | 36 / 36 | 36 / 36 | 0 |

La model card tambien menciona una comparativa de desarrollo con 7B MLX 8-bit sobre 2.256 casos Java puntuados con OpenInline Quality Score (OQS) y OQS-250 (decision correcta en menos de 250 ms), pero la tabla aparece cortada en la informacion disponible y no se muestran los valores completos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 4,28 GB; en Apple silicon la memoria unificada necesaria sera algo superior por el contexto y el runtime de MLX.
- GPU recomendadas: chips Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no esta disenado para GPU NVIDIA.
- Cabe en consumer hardware: si, en equipos Apple silicon con al menos 8 GB de memoria unificada, aunque 16 GB o mas es recomendable para contexto amplio.
- Opciones de despliegue: MLX (`mlx-lm`) y servidor oMLX para la extension OpenInline; existe tambien una variante GGUF del mismo modelo para otros runtimes.
- Latencia y throughput: la model card define OQS-250 como metrica de decision correcta en menos de 250 ms, pero no se publican cifras de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit | 7B | No disponible | MLX 4-bit | Apache 2.0 | Especializado en FIM Java, para Apple silicon |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16 | 7B | No disponible | BF16 | Apache 2.0 | Version sin cuantizar del mismo modelo |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit | 7B | No disponible | MLX 8-bit | Apache 2.0 | Mayor precision, mayor peso |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF | 7B | No disponible | GGUF | Apache 2.0 | Para runtimes tipo llama.cpp |
| Qwen2.5-Coder-7B (base) | 7B | No disponible | safetensors | Apache 2.0 | Modelo generalista de codigo, no especializado en FIM Java |

## Limitaciones y advertencias

- El modelo tiende a inventar cuando falta informacion: en la comparativa de desarrollo ofrecio texto en 422 de 432 prompts de ese tipo. Conviene revisar suposiciones, literales, argumentos repetidos y cambios sobre codigo ya completo.
- En 432 grupos relacionados, ambas variantes soportadas fueron exactas en 225 grupos, y solo dos de ellos se detuvieron al eliminar el hecho decisivo.
- Requiere usar los tokens FIM en bruto y omitir plantillas de chat; un uso incorrecto del prompt degrada la calidad.
- Algunos decodificadores en streaming eliminan el espacio inicial de la insercion; se recomienda decodificar los IDs generados en conjunto.
- Es un modelo especializado en Java; no se garantiza un buen rendimiento en otros lenguajes.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Los resultados de evaluacion son especificos de estos pesos y de la configuracion de generacion greedy con limite de 128 tokens; no deben extrapolarse a otros entornos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF
- Documentacion: https://docs.openinline.dev/
- GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit/blob/main/SHA256SUMS
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
