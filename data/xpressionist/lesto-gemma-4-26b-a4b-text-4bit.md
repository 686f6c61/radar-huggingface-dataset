# xpressionist/lesto-gemma-4-26b-a4b-text-4bit

## Resumen

Lesto 26B-A4B 4-bit es una cuantizacion de 4 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it`, preparada por el usuario `xpressionist` para el proyecto Lesto, un experimento personal de inferencia rapida de Gemma 4 en Macs con Apple Silicon. El checkpoint ocupa 14,2 GB en el repositorio y esta pensado para cargarse en motores MLX compatibles con Gemma 4, no es un modelo entrenado desde cero sino una version comprimida del modelo base de Google.

Su principal diferencia frente a la cuantizacion estandar de `mlx-community` es un metodo de redondeo propio (oQe) aplicado a las 115 proyecciones de atencion, que se cuantizan a 4 bits afines con grupo de tamano 64, mientras routers y otros tensores listados a 8 bits en la configuracion se mantienen a 8 bits. Ademas, incluye un archivo auxiliar con los 162.489 tokens de salida en escritura latina (de un total de 262.144), que permite a Lesto puntuar solo ese subconjunto y reducir memoria por token, con una mejora medida de aproximadamente un 5% en velocidad de decodificacion.

La relevancia de este checkpoint es practica: demuestra que una cuantizacion de 4 bits bien calibrada puede acercarse mas al modelo fuente que una cuantizacion estandar del mismo bit-width (KL de 0,171 frente a 0,308 en la medicion del autor) y ofrecer un rendimiento en decodificacion de 93,6 tok/s con prompts de 1k tokens en un M4 Pro, siempre dentro del ecosistema Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 (familia 26B-A4B, presumiblemente MoE por la nomenclatura A4B; no detallada en la informacion disponible) |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afines (grupo 64) en atencion y mayoria de tensores; 8-bit en routers y tensores listados a 8 bits en la configuracion |
| Idiomas soportados | No disponible de forma oficial; el autor probo 28 idiomas en escritura latina con el head activado y desactivado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El checkpoint deriva de `google/gemma-4-26B-A4B-it`, un modelo de la familia Gemma 4 de Google con nomenclatura A4B, que en la convencion habitual de Google indica un modelo MoE con aproximadamente 4B de parametros activos sobre un total de 26B. La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo base, por lo que no se dispone de informacion sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta cuantizacion es doble. Por un lado, las 115 proyecciones de atencion se redondean con el metodo oQe de oMLX (recorte ponderado por importancia y reajuste por minimos cuadrados), calibrado sobre un conjunto de texto multilingue publico de oMLX. Por otro lado, se anade un archivo que lista los 162.489 tokens de salida en escritura latina mas los tokens especiales y de fallback de bytes, de modo que el motor Lesto solo evalua ese subconjunto al generar, reduciendo la memoria leida por token. La tabla completa de salida se conserva y se sigue usando para leer la entrada.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation` del modelo base.
- Razonamiento y codigo heredados del modelo base Gemma 4 26B-A4B-it (no detallados en la model card).
- Capacidades multilingues: el autor verifico respuestas identicas con el head activado y desactivado en 26 idiomas de escritura latina (italiano, frances, espanol, portugues, catalan, rumano, aleman, neerlandes, sueco, danes, noruego, finlandes, polaco, checo, eslovaco, esloveno, croata, estonio, leton, lituano, irlandes, gales, islandes, albanes y turco), y diferencias menores en hungaro y maltes.
- El head de escritura latina esta activado por defecto en Lesto con este checkpoint y se desactiva con `MLX_SERVE_LATIN_HEAD_OFF=1`; otros motores no usan la lista.
- Para alfabetos no latinos (ruso, chino, arabe, griego) es necesario desactivar el head, ya que con el activado las respuestas salen transliteradas a letras latinas y pueden ser incorrectas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el checkpoint cabe en 14,2 GB y se ejecuta con motores MLX como Lesto, mlx-lm o mlx-serve, lo que permite desplegar un asistente de texto privado sin GPU dedicada.
- Generacion de texto en italiano, espanol, frances y otros idiomas latinos: el head de escritura latina mantiene respuestas identicas a las del modelo sin head en 26 idiomas probados, con menor memoria por token y hasta un 5% mas de velocidad de decodificacion.
- Prototipado rapido de aplicaciones de chat con contexto largo: el autor midio 86,5 tok/s de decodificacion con prompts de 8k tokens en un M4 Pro de 20 nucleos GPU, lo que hace viable la iteracion sobre prompts largos en local.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de tecnicas de redondeo (oQe) frente a cuantizacion estandar de 4 bits, con una KL de 0,171 frente a 0,308 del checkpoint estandar de `mlx-community`.
- Inferencia con decodificacion especulativa: el autor reporta 116,3 tok/s con prompts de 1k usando un drafter estandar junto a este checkpoint en Lesto, adecuado para escenarios de baja latencia en un solo usuario.
- Despliegue en entornos con memoria limitada: al ser una cuantizacion de 4 bits de 14,2 GB, permite cargar el modelo en Macs con 32 GB o mas de memoria unificada, donde una version de 8 bits (el doble de tamano) resultaria mas ajustada.
- Traduccion y generacion multilingue en idiomas latinos: util para tareas de redaccion o traduccion entre lenguas de escritura latina, con la precaucion de desactivar el head para idiomas no latinos.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en un M4 Pro con 20 nucleos GPU, 64 GB de RAM y macOS 26.7.2, con un usuario a la vez y 15 peticiones en frio por tamano de prompt para respuestas de 200 tokens:

| Motor y checkpoint | Decodificacion tok/s, 1k / 8k | Primer texto s, 1k / 8k | Respuesta de 200 tokens s, 1k / 8k |
|---|---:|---:|---:|
| Lesto, este checkpoint + drafter estandar | 116,3 / 99,0 | 1,22 / 7,96 | 2,93 / 9,94 |
| Lesto, este checkpoint | 93,6 / 86,5 | 1,22 / 7,93 | 3,35 / 10,23 |
| Lesto, `mlx-community` 4-bit | 88,5 / 81,8 | 1,22 / 8,01 | 3,47 / 10,44 |
| mlx-serve 26.12.3, `mlx-community` 4-bit | 78,5 / 68,4 | 1,30 / 8,48 | 3,84 / 11,34 |
| oMLX 0.8.5, `mlx-community` 4-bit | 70,0 / 51,6 | 1,51 / 9,51 | 4,36 / 13,37 |
| vllm-mlx 0.6.0, `mlx-community` 4-bit | 68,4 / 51,3 | 1,35 / 9,36 | 4,26 / 13,25 |
| mlx-vlm 0.8.4, `mlx-community` 4-bit | 68,2 / 51,0 | 1,35 / 9,36 | 4,27 / 13,26 |
| mlx-lm 0.32.2, `mlx-community` 4-bit | 65,8 / 58,0 | 1,38 / 9,70 | 4,40 / 13,15 |

Calidad medida como divergencia KL de la distribucion del siguiente token (top 10) frente al modelo fuente en 200 prompts, a traves de un motor (menor es mas cercano):

| Checkpoint | KL frente al modelo fuente |
|---|---:|
| `mlx-community` 4-bit | 0,308 |
| Este checkpoint | 0,171 |
| `mlx-community` 8-bit | 0,023 |

Lectura ciega por pares frente al checkpoint de 8 bits de `mlx-community`:

| Lectura | Pares | Preferido este | Preferido 8-bit | Empate | Conflictos factuales | Defectos este / 8-bit |
|---|---:|---:|---:|---:|---:|---:|
| Italiano, prompts de 8k | 20 | 2 | 1 | 17 | 0 | 1 / 4 |
| Ingles, prompts de 8k | 20 | 2 | 1 | 17 | 0 | 3 / 3 |
| Ingles, prompts de 1k y 16k | 40 | 4 | 2 | 34 | 0 | 3 / 4 |

Un hablante nativo de italiano, tambien en ciego, marco los 20 pares italianos como empates sin el texto fuente. Las respuestas de este checkpoint fueron algo mas cortas: mediana de 117 tokens frente a 131,5. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 14,2 GB, por lo que la carga de pesos requiere al menos ese espacio mas overhead de contexto y KV cache; no se dispone de cifra oficial de VRAM.
- GPU recomendadas: el checkpoint es de formato MLX y esta orientado a Apple Silicon; no hay datos de ejecucion en GPU NVIDIA.
- Cabe en consumer: si, en Macs con Apple Silicon y memoria unificada suficiente; el autor lo ejecuto en un M4 Pro con 20 nucleos GPU y 64 GB.
- Opciones de despliegue: Lesto (con y sin drafter), mlx-lm, mlx-serve, oMLX, vllm-mlx y mlx-vlm, siempre que soporten Gemma 4 en formato MLX. No es compatible con llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: en M4 Pro con 64 GB, 93,6 tok/s de decodificacion con 1k de prompt y 86,5 tok/s con 8k sin drafter; con drafter estandar, 116,3 tok/s a 1k y 99,0 tok/s a 8k. Primer token en 1,22 s a 1k y 7,93-7,96 s a 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Lesto 26B-A4B 4-bit) | No disponible (base 26B-A4B) | No disponible | KL 0,171; 93,6 tok/s en Lesto a 1k | Apache 2.0 | Hugging Face, formato MLX |
| `mlx-community` 4-bit de Gemma 4 26B-A4B | No disponible | No disponible | KL 0,308; 88,5 tok/s en Lesto a 1k | No disponible | Hugging Face, formato MLX |
| `mlx-community` 8-bit de Gemma 4 26B-A4B | No disponible | No disponible | KL 0,023; el doble de tamano | No disponible | Hugging Face, formato MLX |
| `google/gemma-4-26B-A4B-it` (modelo fuente) | No disponible | No disponible | Referencia de calidad | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es una cuantizacion con perdida de 4 bits: las respuestas no son palabra por palabra las del modelo fuente, aunque el autor reporta menor KL que la cuantizacion estandar de 4 bits.
- El head de escritura latina degrada idiomas no latinos: con el activado, respuestas en ruso, chino, arabe o griego salen transliteradas a letras latinas y pueden ser incorrectas; es necesario desactivarlo con `MLX_SERVE_LATIN_HEAD_OFF=1`.
- Incluso en hungaro y maltes el head elimino un token suelto de la respuesta, y en vietnamita el autor recomienda desactivarlo.
- Las mediciones de calidad son limitadas: lectura ciega por un modelo de IA sin el texto fuente, lo que puede ocultar errores compartidos por ambas respuestas; los prompts en italiano solo existen a 8k.
- No se ha leido este checkpoint frente a la cuantizacion estandar de 4 bits, solo frente a la de 8 bits.
- El proyecto Lesto es un experimento personal no afiliado ni respaldado por Google; Gemma es una marca de Google LLC.
- Es un checkpoint especifico de MLX para Apple Silicon; no hay soporte documentado en otros formatos o aceleradores.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni restricciones adicionales de la licencia Apache 2.0 mas alla de las del modelo base.
- El head de escritura latina solo lo usa Lesto; otros motores no aplican la lista de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/xpressionist/lesto-gemma-4-26b-a4b-text-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Lesto: https://github.com/fedeandri/lesto
