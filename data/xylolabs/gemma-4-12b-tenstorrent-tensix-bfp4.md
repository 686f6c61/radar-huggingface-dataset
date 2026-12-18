# Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4` es un paquete de pesos cuantizados de `google/gemma-4-12B` preparado específicamente para aceleradores Tenstorrent Tensix (familia Blackhole). No es un modelo nuevo ni un fine-tune: es una conversión de los pesos originales a los formatos de bloque en coma flotante que entiende el hardware Tensix, en concreto `bfloat4_b` y `bfloat8_b` (block floating point), manteniendo el resto de capas en BF16.

El paquete se publica en dos variantes: `bfp4-packed/` (atención y MLP en `bfloat4_b`, 10,297 GB empaquetados, KL media de 0,07334) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, 15,746 GB empaquetados, KL media de 0,00201). Ambas miden la divergencia frente al modelo base sobre 8.184 posiciones de texto plano en inglés y coreano.

Su relevancia es de nicho pero clara: permite ejecutar un modelo de 12B en chips Tenstorrent Blackhole con un consumo medido de 81,9 W por chip y 1,687 J/token en la variante `bfp4` con un solo chip, lo que interesa a quien evalúa alternativas de inferencia de bajo consumo fuera del ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-12B`; no se detalla en la model card) |
| Parametros totales | 12B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` y `bfloat8_b` (atención y MLP); resto de capas en BF16 |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo: cuantiza `google/gemma-4-12B` mediante una técnica de block floating point implementada en el proyecto `tensix-bfp-gptq`. Las capas de atención y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, formatos nativos de los núcleos Tensix, mientras que el resto de parámetros permanece en BF16. El pipeline declarado es `any-to-any`, coherente con el modelo base, que admite entrada de imagen y texto.

La validación reportada incluye dos métricas: la divergencia KL frente al modelo original sobre 8.184 posiciones de texto en inglés y coreano (0,07334 para `bfp4`, 0,00201 para `bfp8`) y la concordancia de decodificación greedy, que coincide con Transformers en 32 de 32 tokens. Las capas 0, 24 y 47 alcanzan un PCC de al menos 0,999984. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que corresponden al modelo base y no se reproducen aquí.

## Capacidades

- Generación de texto y decodificación autoregresiva, con coincidencia exacta de decodificación greedy frente a Transformers en la prueba de 32 tokens.
- Procesamiento multimodal de imagen y texto: la model card indica que el modo `--image` funciona en Blackhole con `tensix-runner` a partir del commit `75a66da`.
- Ejecución en hardware Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`.
- Soporte de decodificación especulativa mediante MTP (multi-token prediction), aunque las mediciones publicadas se han tomado con MTP desactivado.
- Capacidades multilingües: la evaluación KL cubre inglés y coreano, pero no se publica la lista completa de idiomas soportados.
- No se documentan en la información disponible soporte de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Inferencia de bajo consumo en Blackhole: desplegar el modelo en un TT-QuietBox 2 con un solo chip `p300c` a 81,9 W y 1,687 J/token en la variante `bfp4`, útil en entornos con restricciones térmicas o de potencia.
- Servicio de chat multiusuario en clúster Tensix: con cuatro chips y `bfp4-packed/` se alcanzan 4.836 tokens/s de prefill (pp512) y 79,56 tokens/s en régimen estable, adecuado para servir peticiones concurrentes con baja latencia percibida.
- Evaluación de cuantización block floating point: usar las dos variantes (`bfp4` y `bfp8`) para medir el compromiso entre tamaño (10,297 GB frente a 15,746 GB) y fidelidad (KL 0,07334 frente a 0,00201) en un caso real de 12B.
- Flujos de visión y texto: el modo `--image` permite integrar el modelo en tareas de descripción de imágenes o preguntas sobre documentos escaneados, siempre que se use `tensix-runner` en la versión indicada.
- Prototipado de pipelines any-to-any en entornos de investigación con hardware Tenstorrent, aprovechando la compatibilidad con `ttnn 0.83.0` y `tt-forge`.
- Validación de portabilidad de modelos: comparar la salida greedy del paquete Tensix con la de Transformers para verificar que la cuantización no altera la generación en tareas de texto.
- Benchmarking de eficiencia energética: usar las cifras de J/token publicadas (1,687 en 1 chip, 1,917 en 2 chips, 2,957 en 4 chips) como referencia para estudios comparativos de coste por token.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.475,90 | 46,30 | 42,04 | 48,56 | 81,9 | 1,687 |
| `bfp4-packed/` | 2 | 3.402,06 | 69,77 | 65,35 | 75,61 | 145,0 | 1,917 |
| `bfp4-packed/` | 4 | 4.836,00 | 72,02 | 58,81 | 79,56 | 235,2 | 2,957 |
| `bfp8-packed/` | 1 | 1.764,55 | 31,26 | 30,39 | 32,80 | 82,1 | 2,504 |

Fidelidad frente al modelo base:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto BF16 | 10,297 | 0,07334 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 15,746 | 0,00201 |

La KL media se calcula sobre 8.184 posiciones de texto plano en inglés y coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el despliegue es sobre chips Tenstorrent Tensix, no sobre GPU. El tamaño empaquetado es de 10,297 GB (`bfp4`) y 15,746 GB (`bfp8`), y el repositorio completo ocupa 21,9 GB.
- GPU recomendadas: no disponible. El paquete está orientado a Tenstorrent Blackhole `p300c`; no se documenta ejecución en NVIDIA, AMD ni Apple Silicon.
- Consumer GPU: no disponible. No hay indicios de que los formatos `bfloat4_b`/`bfloat8_b` empaquetados sean consumibles por GPUs de consumo.
- Despliegue: `tensix-runner` (versión `>= ce67aea`, con `tensix-runner ce67aea` para 1 chip y `f80b900` para 2 y 4 chips, y `--kernels` en `02d7470`). El desempaquetado a BF16 se realiza con `tensix_bfp.packed unpack` del proyecto `tensix-bfp-gptq`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. En un chip con `bfp4`, 46,30 tokens/s en tg128 d0 y 48,56 tokens/s en régimen estable; con cuatro chips, 79,56 tokens/s estables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4` | 12B (no verificado) | No disponible | `bfloat4_b` / `bfloat8_b` empaquetado, Tensix Blackhole | Apache 2.0 | Hugging Face, 88 descargas |
| `google/gemma-4-12B` | 12B | No disponible | BF16, GPU/TPU genéricas | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones de `gemma-4-12B` (GPTQ, AWQ, GGUF) | 12B | No disponible | Formatos estándar para GPU/CPU | Apache 2.0 (heredada) | No verificado en la información disponible |

La diferencia clave frente al modelo base y frente a cuantizaciones estándar es el formato: `bfloat4_b` y `bfloat8_b` son formatos de bloque nativos de Tensix, no compatibles con kernels CUDA habituales. La ventaja medida es energética (1,687 J/token en un chip) y de huella (10,297 GB en `bfp4`); la contrapartida es la dependencia de `tensix-runner` y del hardware Blackhole.

## Limitaciones y advertencias

- Dependencia fuerte de hardware: solo se ha validado en Tenstorrent Blackhole `p300c`; no hay evidencia de funcionamiento en Wormhole ni en GPUs.
- La variante `bfp4` introduce una divergencia KL media de 0,07334, sustancialmente mayor que la de `bfp8` (0,00201); para tareas sensibles a la fidelidad conviene `bfp8`.
- La validación de fidelidad se limita a 8.184 posiciones en inglés y coreano y a 32 tokens de decodificación greedy; no cubre tareas de razonamiento, código ni matemáticas.
- El rendimiento en cuatro chips muestra una caída en d4096 (58,81) frente a dos chips (65,35), lo que sugiere escalado no lineal en contextos largos.
- El recuento de parámetros de 12B proviene del nombre del modelo base y no está verificado; el tamaño del repositorio (21,9 GB) incluye ambas variantes empaquetadas.
- Licencia Apache 2.0 declarada por el modelo base; el proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible; deben asumirse los del modelo base `google/gemma-4-12B`.
- La lista de idiomas soportados no está publicada; no se debe asumir cobertura multilingüe más allá de lo evaluado.
- Las mediciones se tomaron con MTP desactivado; el rendimiento con decodificación especulativa activada no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: `BENCHMARKS.md` dentro del repositorio
