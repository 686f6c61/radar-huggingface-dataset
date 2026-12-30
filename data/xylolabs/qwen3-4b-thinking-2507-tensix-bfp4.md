# Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tensix-BFP4 es una cuantización de Qwen3-4B-Thinking-2507, un modelo de lenguaje causal de 4.000 millones de parámetros desarrollado por Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitecturas Blackhole y Wormhole). La adaptación convierte los pesos del modelo original a formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) almacenados como mosaicos nativos de Tensix, de modo que el modelo pueda ejecutarse en hardware de Tenstorrent mediante el stack `tt-metal`/`ttnn` y el ejecutor `tensix-runner`.

El modelo base está especializado en razonamiento: la variante Thinking de Qwen3-4B emplea únicamente modo de pensamiento (sin modo instructivo directo), con una longitud de contexto nativa de 262.144 tokens (256K) y 36 capas con atención de consulta agrupada (32 cabezas Q, 8 KV). El repositorio ofrece dos carpetas empaquetadas: `bfp4-packed/` (3,612 GB) y `bfp8-packed/` (5,428 GB), ambas con licencia Apache 2.0 heredada del modelo base.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones públicas orientadas a hardware no GPU (Tenstorrent), con métricas de divergencia publicadas respecto a BF16 (KL media de 0,04599 para BFP4 y 0,00087 para BFP8 sobre 16.256 posiciones) y mediciones de rendimiento reales en Blackhole p300c. Para desarrolladores que evalúan despliegues en aceleradores Tenstorrent, es un punto de partida reproducible; para quienes trabajan en GPU convencionales, conviene acudir al modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), Qwen3, con GQA (32 Q / 8 KV), 36 capas |
| Parametros totales | 4,0 B (3,6 B sin embeddings), dato del modelo base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos (256K), dato del modelo base |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en mosaicos Tensix; resto de tensores en BF16 |
| Idiomas soportados | No disponible en la información proporcionada; el modelo base Qwen3 es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en mosaicos Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); el repositorio ocupa 7,5 GB |

Datos adicionales del repositorio: pipeline `text-generation`, librería `transformers`, 15 descargas y 0 likes en el momento de la consulta; creado el 13-11-2026 y actualizado el 29-12-2026.

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con 4,0 B de parámetros (3,6 B sin contar embeddings) y atención de consulta agrupada con 32 cabezas de consulta y 8 de clave-valor. La variante Thinking-2507 se entrenó en dos fases (preentrenamiento y postentrenamiento) con el objetivo declarado de aumentar la profundidad y calidad del razonamiento; la model card del modelo base recomienda su uso en tareas de razonamiento complejas y advierte de que la longitud de pensamiento es mayor que en versiones anteriores. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los métodos concretos de alineación (RLHF/DPO).

La aportación de Xylolabs es la cuantización para Tensix: los tensores de atención y MLP se convierten a `bfloat4_b` o `bfloat8_b` (formato de bloque en coma flotante propio de Tenstorrent) y se almacenan como mosaicos Tensix, mientras el resto de tensores permanece en BF16. El proyecto se apoya en `tensix-bfp-gptq` para el empaquetado y desempaquetado (`python -m tensix_bfp.packed unpack` recupera BF16) y en `tensix-runner` (v0.4.0 o posterior) para la ejecución. La model card reporta que las capas 0, 18 y 35 alcanzan una correlación PCC ≥ 0,999941 y que la decodificación greedy de 32 tokens coincide con Transformers en la mayoría de configuraciones (32/32 en BFP4 2c/4c y BFP8 2c; 31+1/32 en BFP8 1c/4c).

## Capacidades

- Generación de texto con modo de pensamiento obligatorio: el modelo solo soporta razonamiento extendido y la plantilla de chat por defecto inyecta la etiqueta think, por lo que las salidas pueden mostrar solo la etiqueta de cierre.
- Razonamiento lógico, matemáticas, ciencia y código, con mejoras declaradas frente a la versión anterior de Qwen3-4B Thinking.
- Comprensión de contexto largo de hasta 256K tokens de forma nativa.
- Seguimiento de instrucciones y uso de herramientas (tool calling) según las mejoras declaradas en la model card del modelo base.
- Alineación con preferencias humanas y generación de texto general mejorada.
- Soporte multilingüe: no detallado para esta cuantización; el modelo base Qwen3 es multilingüe.
- Ejecución específica en hardware Tenstorrent Tensix (Blackhole y Wormhole) mediante `tt-metal`/`ttnn` y `tensix-runner`, con seguimiento de trazas (`--trace`) y soporte de kernels (`--kernels`).
- No se declaran capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: ejecutar el modelo en un TT-QuietBox 2 (Blackhole p300c) con `tensix-runner` para obtener decodificación sostenida de 83–167 tok/s según formato y número de chips, evitando la dependencia de GPU.
- Razonamiento matemático y científico de contexto largo: analizar problemas complejos con cadenas de razonamiento extendidas aprovechando la ventana de 262.144 tokens para incluir documentación o enunciados extensos.
- Asistencia a la programación en entornos con restricciones de GPU: generar y revisar código en pipelines internos ejecutados sobre hardware Tenstorrent, con la ventaja de que el modelo es de 4 B y cabe en una configuración de 1 o 2 chips en BFP8.
- Investigación en cuantización de bajo bit: usar las dos variantes publicadas (BFP4 y BFP8) como referencia para estudiar el compromiso entre tamaño (3,612 GB frente a 5,428 GB) y divergencia (KL 0,04599 frente a 0,00087) en comparación con BF16.
- Análisis de documentos extensos: resumir o responder preguntas sobre contratos, informes técnicos o bases de código de hasta 256K tokens, aprovechando que el modelo es denso y sencillo de desplegar.
- Evaluación de latencia y eficiencia energética: medir pp512, tg128 y consumo (W) sobre Blackhole para decidir entre BFP4 y BFP8 según el presupuesto térmico y de energía por token (0,766 J/tok en BFP4 2 chips frente a 0,853 J/tok en BFP8 1 chip).
- Prototipado de agentes con razonamiento multi-paso: integrar el modelo en flujos que requieran cadenas de pensamiento largas y tool calling, siempre que el hardware objetivo sea Tenstorrent.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) para esta cuantización. Sí incluye métricas de fidelidad respecto a BF16 y rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación con trazas, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` de diciembre de 2026):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP en `bfloat4_b`, resto BF16 | 3,612 | 0,04599 |
| `bfp8-packed/` | Atención y MLP en `bfloat8_b`, resto BF16 | 5,428 | 0,00087 |

La KL se calcula sobre 16.256 posiciones en inglés y coreano, con y sin plantilla de chat.

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | 7.898,62 | 154,25 | 128,55 | 167,22 | 128,0 | 0,766 |
| `bfp4-packed/` | 4 | 6.617,06 | 137,90 | 120,48 | 158,04 | 200,8 | 1,271 |
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |
| `bfp8-packed/` | 2 | 6.576,27 | 123,18 | 106,53 | 134,43 | 134,1 | 0,998 |
| `bfp8-packed/` | 4 | 7.873,68 | 132,62 | 114,67 | 143,86 | 218,2 | 1,517 |

## Requisitos de hardware

- VRAM estimada: no aplica directamente, pues el objetivo es hardware Tenstorrent Tensix; el repositorio ocupa 7,5 GB y las carpetas empaquetadas pesan 3,612 GB (BFP4) y 5,428 GB (BFP8).
- GPU recomendadas: no aplica; la cuantización está orientada a Tenstorrent Blackhole (TT-QuietBox 2 con p300c) y, según las etiquetas, también a Wormhole. No se indica compatibilidad directa con GPU NVIDIA o AMD.
- Cabe en hardware de consumo: no disponible; no se ofrecen datos para GPUs de consumo. El modelo base Qwen3-4B en BF16 requeriría del orden de 8 GB de memoria, pero esa cifra no está publicada en la información proporcionada y no debe inferirse de esta cuantización.
- Opciones de despliegue: `tensix-runner` (v0.4.0 o posterior), `tensix-kernels` (rama v0.4.0), `oTensix` (`otensix run qwen3-thinking:4b`), y el flujo de desempaquetado a BF16 con `tensix_bfp.packed unpack` desde `tensix-bfp-gptq`. No se indican instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: hasta 167,22 tok/s de decodificación sostenida en BFP4 con 2 chips; 83,33 tok/s en BFP8 con 1 chip; prefill de 7.898,62 tok/s (pp512) en BFP4 con 2 chips. La primera ejecución compila los kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tensix-BFP4 (este) | 4,0 B (3,6 B sin embeddings) | 262.144 | Tensix `bfloat4_b`/`bfloat8_b`, Tenstorrent Blackhole/Wormhole | Apache 2.0 | Hugging Face, 15 descargas |
| Qwen3-4B-Thinking-2507-Tensix-BFP8 | 4,0 B (3,6 B sin embeddings) | 262.144 | Tensix `bfloat8_b` (5,428 GB empaquetados) | Apache 2.0 | Hugging Face (misma familia de repositorio) |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,0 B (3,6 B sin embeddings) | 262.144 | BF16, GPU convencional | Apache 2.0 | Hugging Face, público |
| Otras cuantizaciones de Qwen3-4B Thinking-2507 (GGUF, AWQ, GPTQ) | 4,0 B | 262.144 | GGUF / cuantización de 4 bits para GPU/CPU | Apache 2.0 | No verificado en la información disponible |

Los datos de contexto y parámetros de las alternativas provienen del modelo base; esta ficha no dispone de métricas comparativas de benchmarks entre ellas.

## Limitaciones y advertencias

- Solo soporta modo de pensamiento: no hay modo instructivo directo y la plantilla de chat invierte la etiqueta think por defecto. Esto implica cadenas de razonamiento largas y mayor coste de decodificación en tareas simples.
- La cuantización introduce divergencia numérica: KL media de 0,04599 en BFP4 y 0,00087 en BFP8 respecto a BF16. En BFP8 con 1 chip se reporta una igualdad greedy de 31+1/32 tokens en lugar de 32/32.
- Riesgo de alucinación: no se documentan tasas de alucinación específicas; como modelo de razonamiento, puede producir cadenas de pensamiento plausibles pero incorrectas.
- Idiomas: no se detalla la cobertura lingüística de esta cuantización; la evaluación de KL usó inglés y coreano, no castellano.
- Licencia Apache 2.0: permite uso comercial, pero es obligatorio conservar el aviso de licencia y el archivo NOTICE con los cambios realizados, y no usar las marcas de Tenstorrent de forma que sugiera afiliación.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Compatibilidad restringida a hardware Tensix: no se documenta ejecución en GPU NVIDIA, AMD ni CPU; para esos entornos debe usarse el modelo base u otra cuantización.
- La primera ejecución compila kernels y tiene una latencia inicial considerable.
- El recuento de descargas (15) y la ausencia de likes sugieren una adopción incipiente; conviene validar el comportamiento en el caso de uso concreto antes de llevarlo a producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Model zoo y guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tenstorrent-tensix/
- Ejecutor tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Cuantización y empaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper citado en etiquetas: https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
