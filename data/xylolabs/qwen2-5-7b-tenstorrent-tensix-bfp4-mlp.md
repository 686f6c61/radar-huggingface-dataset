# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo base Qwen/Qwen2.5-7B realizada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura y los pesos del transformer denso original de 7.615.616.512 parametros, pero almacena las matrices del bloque MLP en formato block floating point de 4 bits (bfloat4_b) y las de atencion en bfloat8_b, dejando el resto de tensores en bf16. El objetivo es reducir el espacio en memoria y el ancho de banda necesario para servir el modelo en hardware Tensix (tt-metal, ttnn, tt-forge).

El modelo se distribuye en cuatro carpetas: bfp4, bfp4-packed, bfp8 y bfp8-packed. La variante bfp4 ocupa 6,262 GB empaquetada y presenta una divergencia media de KL respecto a BF16 de 0,05152 sobre 8.184 posiciones de texto en ingles y coreano; la variante bfp8 ocupa 9,114 GB con una KL media de 0,00133. Las carpetas "-packed" contienen los mismos valores almacenados como tiles Tensix y requieren tensix-runner 1cd8d64 o posterior.

Es relevante porque demuestra un flujo de cuantizacion especifico para aceleradores Tenstorrent, un ecosistema alternativo a GPU, manteniendo la licencia Apache 2.0 del modelo base. No obstante, es un modelo preentrenado (no instruction-tuned), solo declara ingles y su uso productivo exige hardware Tensix o cargar los pesos en transformers como bf16, lo que anula la mayor parte del ahorro de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto bf16); BFP8 (atencion y MLP en bfloat8_b, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | en (segun la model card); la evaluacion KL incluye texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos de cuantizacion en quant4.json; variantes packed en tiles Tensix |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B original: un transformer decoder-only denso con atencion multi-cabeza con RoPE, normalizacion RMSNorm y un bloque MLP con activacion SwiGLU. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento de tipo block floating point (BFP) orientada a las unidades Tensix. En la variante BFP4, las matrices del MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b, mientras que el resto de tensores permanece en bf16. En BFP8, tanto atencion como MLP pasan a bfloat8_b.

El proceso de cuantizacion se documenta en el repositorio tensix-bfp-gptq de Xylolabs y se complementa con los scripts pack_tensix.py y verify_grid.py, que empaquetan las matrices en tiles Tensix y verifican la equivalencia tensor a tensor con las carpetas sin empaquetar. La calidad de la cuantizacion se mide con divergencia KL frente a BF16 sobre 8.184 posiciones de WikiText-2 (test) y Wikipedia en coreano. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que se trata de un modelo preentrenado.

## Capacidades

- Generacion de texto por continuacion (modelo preentrenado, no instruction-tuned): completa prompts y plantillas, pero no sigue instrucciones de forma fiable sin ajuste.
- Razonamiento y conocimiento general heredados del Qwen2.5-7B base, sujetos a la degradacion introducida por la cuantizacion BFP4 (KL media 0,05152).
- Generacion de codigo y matematicas a nivel de modelo base, sin garantias de formato conversacional.
- El tokenizer conserva la plantilla de chat del modelo base, pero el modelo no ha sido ajustado para dialogo.
- No se declara soporte de tool calling ni function calling en la informacion disponible.
- No se declara soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: la model card solo declara ingles; la evaluacion KL incluye coreano, pero no se certifica calidad multilingue.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Evaluacion de hardware Tenstorrent: servir el modelo en NPU Tensix con tt-metal v0.81.1 y tt-transformers para medir latencia y throughput reales en silicio, comparando BFP4 frente a BFP8.
- Investigacion sobre cuantizacion block floating point: usar las carpetas bfp4 y bfp8, junto con sus metricas KL, como referencia reproducible para estudiar el impacto de BFP4 en un transformer de 7B.
- Continuacion de texto en ingles en entornos con memoria limitada: la variante BFP4 ocupa 6,262 GB, lo que permite cargar el modelo en dispositivos con DRAM reducida frente a los aproximadamente 15 GB en bf16.
- Prototipado de pipelines de inferencia en ttnn: emplear los scripts pack_tensix.py y verify_grid.py para validar el empaquetado de matrices en tiles y comprobar la equivalencia tensor a tensor.
- Base para ajuste fino posterior: partir de los pesos cuantizados o del modelo base para tareas de instruccion, dado que la licencia Apache 2.0 permite uso comercial y modificacion.
- Benchmarking interno de precision numerica: medir la divergencia KL de BFP4 (0,05152) y BFP8 (0,00133) sobre dominios propios antes de decidir el formato de despliegue.
- Educacion y demostraciones: ilustrar el flujo completo de cuantizacion, empaquetado y verificacion en un acelerador no-GPU con un modelo de tamano manejable.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,262 | 9,114 |
| Tamano packed en tiles (GB) | 6,269 | 9,121 |
| KL media frente a BF16 | 0,05152 | 0,00133 |
| Posiciones evaluadas | 8.184 (WikiText-2 test y Wikipedia en coreano) | 8.184 (WikiText-2 test y Wikipedia en coreano) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparacion completa con modelos rivales, pero su contenido no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: la variante BFP4 empaquetada ocupa 6,269 GB y la BFP8 9,121 GB, mas overhead de activaciones y cache KV; en bf16 el modelo completo ronda los 15 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, con tt-metal v0.81.1, ttnn y tt-transformers (este ultimo requiere --use_hf_rope).
- Carga en GPU: es posible cargar las carpetas bfp4 o bfp8 con transformers en dtype bfloat16 y device_map="auto", pero esto deshace el ahorro de memoria y requiere una GPU con al menos 16 GB (por ejemplo, RTX 4090, A100 40 GB o H100).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas al cargar en bf16; en Tensix el limite depende de la DRAM del acelerador.
- Opciones de despliegue: ttnn y tt-transformers sobre Tensix; transformers para carga generica; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP | 7,6 B | no disponible | BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 tokens (segun el modelo base, no confirmado aqui) | bf16 | Apache 2.0 | GPU/CPU generico |
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix (BFP8) | 7,6 B | no disponible | BFP8 | Apache 2.0 | Tenstorrent Tensix |

No se dispone de datos de rendimiento comparativo (benchmarks estandar) entre estas variantes en la informacion proporcionada; la unica comparacion cuantitativa disponible es la KL media frente a BF16 (0,05152 en BFP4 y 0,00133 en BFP8).

## Limitaciones y advertencias

- Modelo preentrenado: no esta ajustado para instrucciones ni dialogo; su uso conversacional requiere ajuste fino adicional.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,05152 frente a BF16, considerablemente mayor que la de BFP8 (0,00133); puede degradar tareas sensibles a la precision numerica.
- Solo se declara idioma ingles; el rendimiento en castellano no esta verificado.
- La longitud de contexto no se especifica en la informacion proporcionada.
- No se declaran capacidades de tool calling, agentes ni vision.
- El uso productivo en Tensix exige versiones concretas de software (tt-metal v0.81.1, tensix-runner 1cd8d64 o posterior) y el flag --use_hf_rope.
- Cargar los pesos en transformers con dtype bfloat16 elimina el ahorro de memoria de la cuantizacion.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-7B; no se documentan evaluaciones de sesgo especificas para esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse el aviso de licencia y el archivo NOTICE con los cambios realizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv 2407.10671): https://arxiv.org/abs/2407.10671
