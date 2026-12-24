# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacio de los pesos del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (fundamentalmente Blackhole). No es un modelo nuevo ni un fine-tuning: el autor empaqueta los pesos en formatos de bloque floating point propietarios de Tensix (`bfloat4_b` y `bfloat8_b`) para reducir la huella de memoria y aprovechar las unidades de calculo de bajo bit del hardware.

El modelo base es un modelo causal multimodal (texto e imagen) de la familia Qwen3.5, con arquitectura hibrida que combina capas de atencion con Gated Delta Networks ymezcla de expertos dispersos, e incorpora un codificador de vision con fusion temprana. La variante cuantizada se publica en dos carpetas: una BFP4 (mayor compresion, mayor error) y otra BFP8 (menor error, mayor tamano), con metricas de divergencia KL frente al BF16 original.

Su relevancia es practica: permite ejecutar en hardware Tenstorrent un modelo de ~9.000 millones de parametros de parametros en 1, 2 o 4 chips Blackhole con latencias de decodificacion de decenas de tokens por segundo, algo que hasta ahora requeria GPUs dedicadas. El proyecto es comunitario e independiente de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con Gated Delta Networks y MoE disperso, mas codificador de vision (modelo base) |
| Parametros totales | No disponible (el identificador indica 9B; la ficha no verifica el recuento) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Bloque floating point Tensix: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); capas residuales en BF16/FP32 |
| Idiomas soportados | No disponibles (el modelo base declara 201 idiomas y dialectos; los KL se miden sobre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; se desempaquetan a BF16 con `tensix_bfp.packed unpack` |
| Tamano del repo | 16,7 GB (BFP4: 9,377 GB empaquetado; BFP8: 12,833 GB empaquetado) |
| Libreria | transformers |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.5-9B-Base: un modelo causal con codificador de vision, describiendo el autor un esquema hibrido de Gated Delta Networks combined con mezcla de expertos dispersos, y una fusion temprana sobre tokens multimodales. Segun la documentacion heredada del modelo base, el entrenamiento combino pre-entrenamiento y post-entrenamiento con RL escalado en entornos multi-agente, y el enfoque multimodal habria alcanzado una eficiencia cercana al 100% respecto al entrenamiento solo de texto. No se especifican en la ficha el numero de tokens, la composicion del dataset ni los algoritmos concretos de alineacion.

La innovacion de esta publicacion es la cuantizacion, no la arquitectura. El autor aplica GPTQ sobre formatos de bloque floating point de Tensix: en `bfp4-packed/`, atencion, MLP y DeltaNet (salvo los parametros `a`/`b`) usan `bfloat4_b` y los `a`/`b` de DeltaNet usan `bfloat8_b`; en `bfp8-packed/`, atencion, DeltaNet y MLP usan `bfloat8_b`. El resto queda en BF16 o FP32. Las metricas de calidad son divergencia KL frente al BF16 sobre 8.188 posiciones de texto plano en ingles y coreano: 0,02453 para BFP4 y 0,00064 para BFP8. En Blackhole `p300c` las capas 0, 16 y 31 alcanzan PCC >= 0,999993 y la decodificacion greedy coincide con Transformers en 32/32 tokens.

## Capacidades

- Generacion de texto y razonamiento en el modelo base; la model card no detalla puntuaciones por tarea.
- Comprension de imagen y texto: pipeline declarado `image-text-to-text`, con ejecucion de imagen + texto mediante la opcion `--image` de `tensix-runner` desde la version 0.2.0.
- Capacidades multilingues heredadas del modelo base, que declara soporte para 201 idiomas y dialectos; la validacion de la cuantizacion solo se documenta en ingles y coreano.
- Compatibilidad con plantillas de chat LoRA-style PEFT: los tokens de control `im_start`/`im_end` estan entrenados para permitir ajuste fino eficiente sin re-entrenar embeddings.
- No se documenta tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local sobre aceleradores Tenstorrent: es el caso principal; servir un modelo de ~9B en 1, 2 o 4 chips Blackhole con `tensix-runner`, util cuando no se quiere depender de GPUs.
- Evaluacion de cuantizacion en hardware especializado: comparar BFP4 y BFP8 midiendo divergencia KL y tokens/s para decidir el compromiso calidad/rendimiento en un despliegue.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extraer y razonar sobre capturas, paginas escaneadas o diagramas junto con texto.
- Preprocesado en lote de corpus: con 2.772 tokens/s de prefill en 1 chip y 5.064 en 4 (BFP4), resulta viable procesar corpus de ingles y coreano para tareas de etiquetado o resumen.
- Base para ajuste fino (LoRA/PEFT): al conservar los tokens de control del chat, se puede adaptar el modelo a dominios concretos con un coste menor de entrenamiento.
- Prototipado de agentes en I+D: el modelo base Qwen3.5 se plantea para investigacion y experimentos de aprendizaje en contexto, no para interaccion directa en produccion.
- Demostraciones en borde o laboratorio con presupuesto de energia acotado: 70,6 W por chip en BFP4 a 1 chip frente a 134,4 W a 2 y 234,9 W a 4, con 1,108 a 1,789 J/token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son de calidad de cuantizacion y rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, `p300c`, 180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 | 0,02453 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 | 0,02453 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 | 0,02453 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 | 0,00064 |
| `bfp8-packed/` | 2 | 3.036,41 | 66,31 | 61,09 | 72,48 | 142,7 | 1,969 | 0,00064 |
| `bfp8-packed/` | 4 | 4.458,74 | 95,14 | 99,72 | 107,84 | 250,8 | 2,326 | 0,00064 |

## Requisitos de hardware

- Hardware principal: aceleradores Tenstorrent Blackhole (`p300c`, 180 W TDP), escalables a 1, 2 o 4 chips en configuracion TT-QuietBox 2.
- No se documenta ejecucion en GPU NVIDIA o AMD ni requisitos de VRAM para el formato empaquetado; el uso previsto es mediante `tensix-runner`, no en transformers estandar.
- Tamanos de pesos empaquetados: 9,377 GB (BFP4) y 12,833 GB (BFP8) en disco; la ejecucion requiere desempaquetado/telecarga con `tensix_bfp.packed unpack` a BF16.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior sobre tt-metal/ttnn; el modelo base original es compatible con Hugging Face Transformers, vLLM y SGLang, pero esta cuantizacion Tensix no.
- Throughput y latencia medidos (ver tabla de benchmarks): 56,03 a 120,18 tokens/s en BFP4 segun numero de chips, 40,95 a 95,14 en BFP8; prefill de 1.602 a 5.065 tokens/s (pp512).
- Eficiencia energetica: 1,108 J/token (BFP4, 1 chip) hasta 2,326 J/token (BFP8, 4 chips).
- Lectura de imagen requerida `tensix-runner` v0.2.0 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 (este) | ~9B (no verificado) | No disponible | 56-120 tok/s en Blackhole BFP4; KL 0,0245 | Apache 2.0 | safetensors, 27 descargas |
| Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP8 | ~9B (no verificado) | No disponible | 41-95 tok/s en Blackhole; KL 0,00064 | Apache 2.0 | safetensors, mismo repositorio |
| Qwen/Qwen3.5-9B-Base (original BF16) | ~9B (no verificado) | No disponible | No documentado en la ficha | Apache 2.0 | Hugging Face, transformers/vLLM/SGLang |

No se dispone de datos publicados de benchmarks para comparar con otros modelos de tamano equivalente.

## Limitaciones y advertencias

- El identificador y el tamaño del repo sugieren ~9B parametros, pero la model card indica explicitamente que el recuento de parametros no esta verificado; no debe inferirse VRAM exacta del numero de parametros.
- La cuantizacion BFP4 introduce una divergencia KL de 0,02453, mas de 38 veces superior a la de BFP8 (0,00064); para tareas sensibles a precision conviene BFP8.
- La validacion de calidad se limita a 8.188 posiciones de texto plano en ingles y coreano; no hay evaluacion en otros idiomas ni en tareas de vision, matematicas o codigo.
- La coincidencia con Transformers se comprueba en 32 tokens greedy y en 3 capas concretas; no hay validacion de rangos largos ni de generacion creativa.
- El formato empaquetado es especifico de Tensix y requiere `tensix-runner`; no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI sin desempaquetar.
- El modelo base es pre-entrenado, no instruct: no esta orientado a interaccion directa en produccion y puede mostrar alucinaciones y sesgos propios de un modelo base.
- Los tokens de control del chat fueron entrenados para PEFT, pero la documentacion no detalla los sesgos de la plantilla.
- Licencia Apache 2.0 del modelo base, con cambios registrados en `NOTICE`; el proyecto es independiente de Tenstorrent Inc. y no cuenta con su respaldo; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan tasas de alucinacion ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
