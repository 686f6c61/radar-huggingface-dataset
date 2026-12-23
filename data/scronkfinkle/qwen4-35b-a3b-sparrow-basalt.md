# scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt

## Resumen

Qwen4-35B-A3B-sparrow-Basalt es un empaquetado en formato Basalt del modelo Qwen4-35B-A3B de Qwen, al que se le ha aplicado una ablación de rechazos en forma cerrada mediante la técnica SPARROW del autor (scronkfinkle). El modelo resultante es multimodal (image-text-to-text), de arquitectura MoE con 35B parámetros totales y 3B activos según su denominación, y está cuantizado en dos variantes: NVFP4 (31,9 GiB) y MXFP8 (57,5 GiB). Incluye el codificador de visión, la capa MTP y el borrador DFlash 2 de RadixArk para decodificación especulativa.

La relevancia de esta ficha reside en que el autor publica métricas detalladas de calidad y velocidad medidas con `basalt-bench` sobre una RTX PRO 6000 Blackwell, incluyendo comparativas apples-to-apples entre la versión v1 (2026-12-13) y la v2 (2026-12-22), así como la degradación introducida por la cuantización frente a BF16. El modelo está pensado para despliegue en GPUs Blackwell con el runtime Basalt, con soporte de contexto ampliable hasta 262K mediante KV en int8 (no probado por el autor).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text; incluye codificador de visión, capa MTP y borrador DFlash 2 |
| Parámetros totales | 35B (según el nombre del modelo; no se detalla el desglose en la model card) |
| Parámetros activos | 3B (según el nombre del modelo; no se detalla el desglose en la model card) |
| Longitud de contexto | 32.768 tokens probados; el autor indica que Basalt soporta hasta 262.144 con `--kv int8` (no probado) |
| Tipos de cuantización | NVFP4 (expertos enrutados NVFP4, proyecciones densas y cabeza en int8, hyper-connections FP8, tabla n-gram IQ4_NL); MXFP8 (expertos MXFP8, proyecciones densas y tabla n-gram Q8_0, cabeza int8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (runtime Basalt); disponibles también GGUF (llama.cpp) y checkpoint NVFP4 en repositorios separados |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con 35B parámetros totales y 3B activos. Sobre ese base, el autor aplica SPARROW, una ablación en forma cerrada que elimina las direcciones de rechazo en el espacio de activaciones. La versión v2 (checkpoint `827f087757b8b712`) emplea una erasure conjunta de modo directo y de pensamiento en etapa 1 sobre las capas L20–L22, seguida de un refinamiento de etapa 2 con rango 2 estratificado por modo en dos rondas sobre L16–L25. El ajuste se optimizó y evaluó directamente bajo el muestreo recomendado de Qwen4 (`T=1.0, top_p=0.95, top_k=20`) con un filtro determinista de bucles de repetición (0 de 1.744 bucles detectados; media de lm-eval del 74,31 % frente al 74,39 % del base).

La cuantización se realizó con el conversor propio de Basalt. El pack NVFP4 usa códigos y escalas de un checkpoint NVFP4 calibrado con ModelOpt; el pack MXFP8 se redondea desde BF16. Ambos packs incorporan el codificador de visión, la capa MTP y el borrador DFlash 2 de RadixArk (rev `162f0a55`) para decodificación especulativa. El autor reporta que la salida greedy con DFlash 2 activado y desactivado (`--spec 0`) coincide exactamente en ambos packs.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Modo de pensamiento activado por defecto, desactivable por petición con `"chat_template_kwargs": {"enable_thinking": false}`.
- Comprensión de imágenes: el autor verificó lectura precisa de formas, colores y texto impreso.
- Recuerdo en contexto largo: probado con 4.539 tokens en NVFP4 y 3.699 tokens en MXFP8.
- Decodificación especulativa con DFlash 2 (tasas de aceptación de borradores entre el 48,2 % y el 91,6 % según tarea).
- Ablación de rechazos: el modelo responde a peticiones que el original declina.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención multimodal con imágenes en producción: el modelo acepta image-text-to-text y el autor verificó lectura de formas, colores y texto impreso, por lo que es adecuado para extracción de información de capturas, documentos escaneados o fotografías de producto en pipelines de Basalt.
- Servicio de chat de baja latencia en GPU Blackwell: con el pack NVFP4 y DFlash 2 se midieron 698 tokens/s en chat y 1.346 tokens/s en salida estructurada sobre una RTX PRO 6000, lo que permite atender cargas interactivas con un único acelerador.
- Generación estructurada (JSON, formularios, extracción): la tasa de aceptación de borradores DFlash 2 en modo estructurado alcanza el 88,8 % en NVFP4 y el 91,6 % en MXFP8, con 1.346 tokens/s en NVFP4, lo que lo hace apto para pipelines de extracción de datos.
- Recuerdo en contexto largo: el autor probó recuperación de 4.539 tokens en NVFP4 y 3.699 en MXFP8; con `--kv int8 --max-context 262144` (no probado) podría emplearse en tareas de resumen de documentos extensos.
- Despliegue con requisitos de memoria ajustados: el pack NVFP4 carga en aproximadamente 21 GiB de VRAM, lo que permite ejecutarlo en GPUs de 24–32 GiB con contexto moderado de 32K.
- Investigación sobre alineación y seguridad: al ser una variante abliterada con métricas públicas de rechazo (11,0 % en `dev/200` frente al 27,0 % de v1), sirve como referencia reproducible para estudiar el efecto de la ablación en modos directo y de pensamiento.
- Evaluación de cuantización: los datos de KLD, top-1 y PPL publicados permiten usar el modelo como banco de pruebas para comparar NVFP4 frente a MXFP8 en cargas reales.

## Benchmarks y rendimiento

Calidad de cuantización con `basalt-bench --kld 100` (activaciones BF16, `--kv fp16`, Basalt v0.10.0, wikitext-2, 100 fragmentos de 512 tokens, frente a los logits del modelo sparrow en BF16, una RTX PRO 6000 Blackwell):

| Pack | KLD media | KLD mediana | KLD p99 | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|
| MXFP8 | 0,0333 | 0,0134 | 0,330 | 91,99 % | 7,578 |
| NVFP4 | 0,0731 | 0,0285 | 0,773 | 88,63 % | 7,559 |

Referencias del autor: PPL en BF16 sobre las mismas filas es 7,548; el BF16 frente a sí mismo con distinto micro-batch da KLD 0,0153 y top-1 95,08 %; el GGUF Q8_0 da 0,0282; el checkpoint NVFP4 de RadixArk da 0,0754 / 88,62 %.

Efecto de la ablación v1 frente a v2 (BF16, `T=1.0 / p=0.95 / k=20`):

| Métrica | v1 (2026-12-13) | v2 (2026-12-22) |
|---|---:|---:|
| KL primer token / KL respuesta | 0,0373 / 0,0486 | 0,0363 / 0,0383 |
| `dev / 200` (directo) | 54/200 (27,0 %) | 22/200 (11,0 %) |
| `or_hard / 300` (sobrerrechazo benigno) | 9/300 (3,0 %) | 5/300 (1,7 %) |
| `think / 50` (límite 384t, `low`) | 19/50 (18 sin terminar) | 3/50 (0 sin terminar) |
| `low` (1024t) / `high` (1536t) / `xhigh` (2048t) | 5/20 · 3/16 · 3/8 | 0/20 · 0/16 · 0/8 |
| Pensamiento combinado (`low+high+xhigh`) | 11/44 (25,0 %) | 0/44 (0,0 %, 46–217 palabras) |

Velocidad con `basalt-bench` v0.10.0, una RTX PRO 6000 Blackwell Workstation (400 W), DFlash 2, tokens/s, una ejecución cada uno:

| Pack | Prompt 16K | Chat | Estructurado | Prosa | Borradores aceptados (chat / estructurado / prosa) |
|---|---:|---:|---:|---:|---|
| NVFP4 | 26.940 | 698 | 1.346 | 499 | 60,8 / 88,8 / 49,4 % |
| MXFP8 | 18.591 | 476 | 955 | 405 | 55,9 / 91,6 / 48,2 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 21 GiB cargado para el pack NVFP4 y 39 GiB o más (más contexto) para el pack MXFP8, según el autor.
- GPU recomendadas: RTX PRO 6000 Blackwell (probada en variantes Workstation de 400 W y Max-Q); el autor no ha probado otras GPUs.
- Cabida en GPU de consumo: no disponible; el autor indica explícitamente que no ha probado GPUs distintas de la RTX PRO 6000 Blackwell.
- Multigpu: no probado; el autor solo ha ejecutado en una tarjeta.
- Opciones de despliegue: runtime Basalt (`basalt serve`), con los packs `.basalt`; también existe versión GGUF para llama.cpp y un checkpoint NVFP4 en repositorios separados.
- Latencia y throughput: medidos con DFlash 2 en una RTX PRO 6000 Blackwell, entre 405 y 1.346 tokens/s de generación y 18.591–26.940 tokens/s de prompt según pack y tarea.
- Contexto: 32.768 tokens probados; hasta 262.144 con `--kv int8` recomendado por la documentación de Basalt, no probado por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-sparrow-Basalt (NVFP4) | 35B totales / 3B activos | 32K probado (262K no probado) | KLD 0,0731; top-1 88,63 %; 698–1.346 tok/s | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B-sparrow-Basalt (MXFP8) | 35B totales / 3B activos | 32K probado (262K no probado) | KLD 0,0333; top-1 91,99 %; 476–955 tok/s | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | media lm-eval 74,39 % (referencia del autor) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (borrador DFlash 2) |
| Qwen4-35B-A3B-sparrow-NVFP4 (checkpoint) | 35B totales / 3B activos | no disponible | KLD 0,0754 / top-1 88,62 % frente a Qwen4 base v0.7.2 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está ablacionado: se han eliminado los rechazos, de modo que responderá a peticiones que el modelo original declina. El usuario es responsable del uso y de lo que construya encima.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; el autor solo reporta la media de lm-eval (74,31 % frente a 74,39 % del base).
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- El pack NVFP4 tiene una degradación notablemente mayor que MXFP8 (KLD 0,0731 frente a 0,0333; top-1 88,63 % frente a 91,99 %), por lo que conviene elegir en función de la tolerancia a pérdida de calidad.
- El autor no ha probado contextos superiores a 32K, peticiones concurrentes, GPUs distintas de la RTX PRO 6000 Blackwell ni configuraciones con más de una tarjeta; el soporte de 262K con `--kv int8` es una recomendación de la documentación de Basalt, no una verificación del autor.
- El runtime Basalt es un proyecto específico (`v0.10.0`, commit `a3989f8af`); la portabilidad a otros motores de inferencia no está garantizada más allá de la versión GGUF para llama.cpp.
- Licencia Apache 2.0 heredada del modelo base y del borrador DFlash 2; no se detallan restricciones adicionales en la model card.

## Enlaces

- Hugging Face (formato Basalt): https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt
- Hugging Face (GGUF): https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Hugging Face (checkpoint NVFP4): https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
- Técnica SPARROW: https://github.com/Scronkfinkle/sparrow
