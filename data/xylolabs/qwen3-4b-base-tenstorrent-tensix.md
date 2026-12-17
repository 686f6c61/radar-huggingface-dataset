# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-4B-Base de Qwen, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (familia Blackhole y Wormhole). El modelo original es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin contar embeddings), 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens.

La contribucion de Xylolabs es el formato de cuantizacion en bloque (block floating point) especifico de Tensix: los tensores de atencion y MLP se almacenan como mosaicos `bfloat4_b` o `bfloat8_b`, mientras que el resto permanece en BF16. Se distribuyen dos variantes empaquetadas (`bfp4-packed` y `bfp8-packed`) con degradacion medida frente a BF16 (KL media de 0,04765 y 0,00126 respectivamente sobre 8.184 posiciones de texto en ingles y coreano).

Es relevante porque permite ejecutar un modelo de 4B en hardware de inferencia no-GPU con metricas publicadas de rendimiento y consumo: en un chip Blackhole p300c se alcanzan 113,83 tok/s en decodificacion con `bfp4-packed` a 77,1 W, con coincidencia exacta de decodificacion greedy frente a Transformers en 32 de 32 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA y qk layernorm |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point de Tensix) en atencion y MLP; resto en BF16 |
| Idiomas soportados | No disponible en la ficha; el modelo base Qwen3 se entrena sobre 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como mosaicos Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base es un transformer causal denso de 36 capas con 32 cabezas de consulta y 8 de clave/valor (GQA), qk layernorm en todas las capas y un contexto nativo de 32.768 tokens. Qwen indica que el preentrenamiento se realizo sobre 36 billones de tokens en 119 idiomas, con un corpus que incluye codigo, STEM, razonamiento, libros y datos sinteticos, en tres fases: modelado general, refuerzo de razonamiento (STEM, codigo, logica) y extension de contexto hasta 32k. No se especifica en la informacion disponible si hubo RLHF o DPO en esta variante Base.

La adaptacion de Xylolabs aplica cuantizacion en bloque al estilo GPTQ sobre los tensores de atencion y MLP, convirtiendolos a mosaicos `bfloat4_b` (4 bits en bloque) o `bfloat8_b` (8 bits en bloque) propios del formato Tensix. El resto de tensores se mantiene en BF16. Los pesos se almacenan empaquetados y se cargan mediante `tensix-runner` o se desempaquetan a BF16 con `tensix_bfp.packed unpack`. Las capas 0, 18 y 35 alcanzan un PCC de al menos 0,999988 (`bfp4-packed`) y 0,999979 (`bfp8-packed`) frente a la referencia.

## Capacidades

- Generacion de texto autoregresiva en modo decodificacion greedy y muestreo.
- Modelado de lenguaje general, conocimiento, codigo, STEM y razonamiento, heredados del modelo base Qwen3-4B-Base.
- Ventana de contexto de 32.768 tokens para tareas de contexto largo.
- Capacidad multilingue amplia segun el modelo base (119 idiomas en preentrenamiento), aunque la evaluacion de la cuantizacion solo cubre ingles y coreano.
- No es un modelo instruct ni de chat: no incluye plantilla de conversacion, tool calling ni modo de razonamiento explicito, ya que deriva de la variante Base.
- Ejecucion nativa en aceleradores Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: despliegue de un modelo de 4B en un chip Blackhole p300c con 77,1 W de consumo y 0,616 J/token en `bfp4-packed`, adecuado para entornos con restricciones energeticas.
- Servicio de generacion de texto en edge o appliances: el modelo cabe en 3,607 GB empaquetado en `bfp4-packed`, lo que permite integrarlo en dispositivos con memoria limitada.
- Prototipado de pipelines de inferencia no-GPU: validacion de cargas de trabajo de lenguaje sobre `ttnn` y `tt-metal` antes de escalar a modelos mayores.
- Investigacion en cuantizacion en bloque: comparacion de la degradacion KL entre `bfloat4_b` (0,04765) y `bfloat8_b` (0,00126) frente a BF16 sobre un conjunto de 8.184 posiciones.
- Preentrenamiento y fine-tuning continuado como modelo base: al ser la variante Base, sirve como punto de partida para ajuste supervisado en dominios especificos, siempre que se desempaquete a BF16.
- Evaluacion de paridad numerica: verificacion de coincidencia greedy (32/32 tokens) frente a Transformers para validar kernels de cuantizacion en produccion.
- Generacion de codigo y contenido tecnico en modo no interactivo, aprovechando el corpus STEM y de programacion del modelo base.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.298,56 | 113,83 | 92,00 | 125,10 | 77,1 | 0,616 |
| `bfp8-packed/` | 1 | 4.116,11 | 84,53 | 64,85 | 88,64 | 80,9 | 0,913 |

Calidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto BF16 | 3,607 | 0,04765 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 5,424 | 0,00126 |

La KL se calcula sobre 8.184 posiciones de texto plano en ingles y coreano. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria: no aplica VRAM de GPU; el modelo se ejecuta en memoria de acelerador Tenstorrent. Tamano empaquetado de 3,607 GB (`bfp4-packed`) y 5,424 GB (`bfp8-packed`); el repo completo ocupa 7,5 GB.
- Hardware objetivo: chips Tenstorrent Blackhole (probado en p300c, TT-QuietBox 2) y, por la etiqueta `tensix`, la familia Tensix en general (Wormhole mencionado como marca registrada).
- No cabe en GPU consumer en su formato nativo de mosaicos Tensix; para GPU habria que desempaquetar a BF16 y usar el modelo base.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) y utilidades de `tensix-bfp-gptq`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 113,83 tok/s (d=0) y 92,00 tok/s (d=4096) en `bfp4-packed`; 84,53 y 64,85 tok/s en `bfp8-packed`, con decodificacion sostenida de 125,10 y 88,64 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Base-Tenstorrent-Tensix (`bfp4-packed`) | 4,0B | 32.768 | Mosaicos Tensix `bfloat4_b` | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base-Tenstorrent-Tensix (`bfp8-packed`) | 4,0B | 32.768 | Mosaicos Tensix `bfloat8_b` | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base (original) | 4,0B | 32.768 | BF16 safetensors, GPU/CPU | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4,0B | 32.768 | BF16 safetensors, GPU/CPU | Apache 2.0 | Hugging Face |

La diferencia clave frente al original es el hardware objetivo y la huella de memoria (3,607 GB frente a pesos BF16), con una degradacion KL de 0,04765 en 4 bits. No se dispone de comparativas con otras cuantizaciones (GPTQ, AWQ, GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo Base, no instruct: no responde bien a instrucciones ni a formatos de chat sin ajuste adicional.
- La cuantizacion introduce degradacion numerica; en `bfp4-packed` la KL media es de 0,04765, notablemente mayor que en `bfp8-packed` (0,00126), lo que puede afectar a tareas sensibles a la precision.
- La evaluacion de calidad solo cubre 8.184 posiciones en ingles y coreano; no hay datos para otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 4B sin alineamiento instructivo.
- Los pesos estan en formato propietario de mosaicos Tensix; no son directamente cargables en Transformers sin desempaquetar a BF16.
- Requiere `transformers` 4.51.0 o superior para el modelo base; con versiones anteriores se produce un `KeyError: 'qwen3'`.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El rendimiento publicado corresponde a un unico chip Blackhole p300c con configuracion concreta (batch 1, MTP desactivado); no hay datos de escalado multi-chip.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe tecnico Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
