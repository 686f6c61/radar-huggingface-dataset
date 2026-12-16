# Xylolabs/Nanbeige4.3-33B-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tensix-BFP4 es una cuantización del modelo base Nanbeige4.3-33B (33.000 millones de parámetros, familia Llama) publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El paquete redistribuye los pesos en formato de bloque de coma flotante de 4 bits (`bfloat4_b`) para las capas de atención y MLP, manteniendo el resto en BF16, empaquetados como tiles Tensix nativos en el directorio `bfp4-packed/`.

El problema que resuelve es la falta de formatos de pesos optimizados para las NPU de Tenstorrent dentro del ecosistema Hugging Face: en lugar de un GGUF o safetensors convencional, el repositorio entrega pesos ya dispuestos en la geometría de tiles que consumen las pilas `tt-metal`, `ttnn` y `tt-forge`. Con 22,1 GB empaquetados y una divergencia media de KL de 0,0702 frente a BF16 sobre 16.220 posiciones, permite desplegar un modelo de 33B en una única NPU Blackhole (TT-QuietBox 2) con 711,76 tok/s de prefill y 22,62 tok/s de decodificación a batch 1.

La relevancia actual es doble: por un lado, amplía el catálogo de modelos de 33B ejecutables en hardware no-GPU; por otro, sirve como referencia reproducible de cuantización BFP4 con métricas de calidad y de energía por token (3,976 J/tok con un límite de placa de 180 W).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia del modelo base Nanbeige4.3-33B); no se detalla en la información disponible si es denso o MoE |
| Parametros totales | 33B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`, block floating point de 4 bits) en atención y MLP; BF16 en el resto de capas |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 (coincide con el modelo base; modificaciones anotadas en `NOTICE`) |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (safetensors); conversión a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer de la familia Llama según las etiquetas del repositorio. Esta publicación no entrena un modelo nuevo: es una cuantización post-entrenamiento (GPTQ con bloques de coma flotante, según el nombre de la herramienta `tensix-bfp-gptq`) que aplica `bfloat4_b` a las proyecciones de atención y MLP y deja el resto en BF16. Los pesos resultantes se reorganizan en tiles compatibles con las NPU Tensix de Tenstorrent (Wormhole y Blackhole) y se empaquetan en el directorio `bfp4-packed/`.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicaron etapas de RLHF o DPO. La innovación técnica destacable de esta ficha es el propio formato BFP4 empaquetado: reduce el tamaño a 22,092 GB y mantiene una divergencia KL media de 0,0702 frente a BF16 medida sobre 16.220 posiciones de WikiText-2 test y Wikipedia en coreano. La inferencia se ejecuta con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0; con decodificación trazada simple (MTP desactivado) y greedy-32 se obtiene una coincidencia de 30+2/32 con transformers y un PCC por capa >= 0,999993.

## Capacidades

- Generación de texto autoregresiva en inglés y chino.
- Razonamiento y respuesta a preguntas de propósito general, heredados del modelo base de 33B.
- Ejecución en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tt-metal`, `ttnn` y `tt-forge`.
- Desempaquetado a BF16 para inspección o reutilización con `tensix-bfp-gptq`.
- Decodificación greedy verificada contra la implementación de referencia en transformers (coincidencia 30+2/32 en 32 tokens).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue de un modelo de 33B en una única Blackhole p300c (TT-QuietBox 2) con 22,62 tok/s de decodificación a batch 1, útil en entornos donde no hay GPU NVIDIA disponible.
- Servicio de generación de texto en inglés y chino: el soporte declarado de ambos idiomas permite atender consultas y resúmenes en los dos idiomas con un solo checkpoint.
- Evaluación de cuantización BFP4: el repositorio incluye métricas de KL y de coincidencia con transformers, por lo que sirve como banco de pruebas para medir el impacto de `bfloat4_b` en atención y MLP.
- Prototipado en `tt-forge` y `ttnn`: los tiles empaquetados permiten integrar el modelo en pipelines de compilación de Tenstorrent sin reconvertir pesos.
- Investigación de eficiencia energética: con 91,1 W medidos y 3,976 J/tok, es un punto de referencia para estudios de coste energético por token en aceleradores no-GPU.
- Validación de kernels: la coincidencia greedy-32 frente a transformers y el PCC por capa >= 0,999993 lo convierten en una referencia para comprobar la corrección de nuevos kernels Tensix.
- Desempaquetado y reutilización: la conversión a BF16 con `tensix-bfp-gptq` permite reutilizar los pesos en otras pilas o analizar el efecto de la cuantización capa a capa.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada simple con MTP desactivado, `tensix-runner` ce67aea, `tensix-kernels` 02d7470, TT-NN 0.83.0):

| Metrica | Valor |
|---|---|
| Chips | 1 |
| Prefill pp512 (tok/s) | 711,76 |
| Decode tg128 (tok/s) | 22,62 |
| Decode d4096 (tok/s) | 21,18 |
| Decode sostenido tg (tok/s) | 22,92 |
| Potencia (W) | 91,1 |
| Energía (J/tok) | 3,976 |
| KL media frente a BF16 | 0,0702 (16.220 posiciones, WikiText-2 test y Wikipedia en coreano) |
| Coincidencia greedy-32 con transformers | 30+2/32 |
| PCC por capa | >= 0,999993 |
| Tamano empaquetado | 22,092 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. Las cifras publicadas corresponden a una única Blackhole p300c en TT-QuietBox 2.
- VRAM: no aplica en el sentido de GPU; el paquete empaquetado ocupa 22,092 GB y debe residir en la memoria de la NPU. No se especifica el requisito exacto de memoria del dispositivo.
- GPU: no se documenta soporte para GPU NVIDIA o AMD en esta publicación; el formato de pesos es específico de Tensix.
- Consumo: 91,1 W medidos con un límite de placa de 180 W.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download` incluyendo `bfp4-packed/*`; conversión a BF16 con `python -m tensix_bfp.packed unpack`.
- Throughput: 711,76 tok/s en prefill pp512 y 22,62 tok/s en decode tg128 a batch 1; 21,18 tok/s con d4096.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tensix-BFP4 | 33B (no verificado) | no disponible | Tiles Tensix BFP4/BF16, NPU Tenstorrent | Apache 2.0 | Hugging Face, 143 descargas |
| Nanbeige4.3-33B (base) | 33B | no disponible | Pesos originales del autor | Apache 2.0 | Hugging Face (modelo base referenciado) |
| Alternativas de 33B en formato GGUF o safetensors para GPU | no disponible | no disponible | GGUF / safetensors, GPU | variable | no disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoría; la única comparación publicada es frente a su propia versión BF16 (KL media 0,0702).

## Limitaciones y advertencias

- Solo se declaran inglés y chino; no hay soporte documentado para castellano ni para otros idiomas.
- La cuantización BFP4 introduce una divergencia medible frente a BF16 (KL media 0,0702), concentrada en atención y MLP; puede degradar tareas sensibles a precisión numérica.
- El paquete está atado a la NPU Tensix y a versiones concretas de software (TT-NN 0.83.0, commits específicos de `tensix-runner` y `tensix-kernels`); cambios de versión pueden romper la compatibilidad.
- No se documentan capacidades de tool calling, agentes, visión ni contexto largo; no debe asumirse su disponibilidad.
- El recuento de parámetros de 33B proviene del nombre del modelo base y no está verificado en la información disponible.
- El rendimiento publicado es a batch 1 y con decodificación trazada simple (MTP desactivado); no hay datos de throughput a batch mayor.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o de benchmarks de razonamiento para esta cuantización.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` con las modificaciones anotadas.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La model card incluye una ruta de descarga con el nombre `Nanbeige4.3-33B-Tenstorrent-Tensix`, distinta del ID del repositorio; conviene verificar el identificador antes de automatizar descargas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Herramienta de cuantización y empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
