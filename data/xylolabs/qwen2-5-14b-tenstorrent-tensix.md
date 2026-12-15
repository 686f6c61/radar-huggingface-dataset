# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix es una conversión de pesos del modelo base Qwen/Qwen2.5-14B de Alibaba, empaquetada en el formato de tiles propietario de Tenstorrent para ejecutarse sobre aceleradores NPU Wormhole y Blackhole mediante el runtime tensix-runner. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., con licencia Apache 2.0 heredada del modelo original.

El objetivo no es mejorar la calidad del modelo, sino hacer viable su despliegue eficiente en hardware Tenstorrent: los pesos se reorganizan en tiles Tensix y se cuantizan con block floating point (bfloat8_b y bfloat4_b), reduciendo el peso en disco de los ~28 GB del BF16 original a 17,16 GB en la variante BFP8 y 13,76 GB en la BFP4. El modelo conserva la arquitectura transformer densa de 14.000 millones de parámetros y la ventana de contexto de 32.768 tokens del Qwen2.5-14B original, pero es un modelo preentrenado, no ajustado a instrucciones.

Es relevante para equipos que evalúan alternativas de inferencia fuera de NVIDIA: la ficha publica métricas reales sobre un chip Blackhole (TT-QuietBox 2), incluyendo throughput de prefill y decode, latencia del primer token, consumo y divergencia KL frente al BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-14B), pesos empaquetados en tiles Tensix |
| Parametros totales | 14.000 millones (heredados de Qwen2.5-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-14B) |
| Tipos de cuantizacion | Block floating point: bfloat8_b y bfloat4_b, con capas residuales en bf16 |
| Idiomas soportados | Inglés (etiqueta `en` en la model card); el benchmark KL incluye texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (no safetensors estándar); conversión a rejilla BF16 safetensors mediante `tensix_bfp.packed unpack` |

Variantes publicadas:

| Carpeta | Formatos | Tamano (GB) | KL medio vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate y up en bfloat4_b; atención y MLP down en bfloat8_b; resto bf16 | 13,764 | 0,08835 |
| `bfp8-packed/` | Atención y MLP en bfloat8_b; resto bf16 | 17,161 | 0,00178 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B: un transformer decoder-only denso de 14.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto de 32.768 tokens, entrenado por el equipo Qwen de Alibaba y publicado en septiembre de 2024. No hay datos en la información proporcionada sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación de esta ficha está en la capa de empaquetado y cuantización, no en el entrenamiento. Xylolabs aplica block floating point sobre los tensores de atención y MLP, dejando el resto de capas en bf16, y reorganiza los pesos en tiles Tensix para que el runtime tensix-runner los consuma directamente en Wormhole y Blackhole. El pipeline de cuantización y desempaquetado vive en el repositorio tensix-bfp-gptq. La cuantización BFP8 introduce una divergencia KL media de 0,00178 frente al BF16 (sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano), mientras que BFP4 sube a 0,08835, un degradado notable que conviene tener en cuenta.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo preentrenado (continuación de texto), no ajustado a instrucciones.
- Razonamiento, código y matemáticas heredados del Qwen2.5-14B base, aunque sin el ajuste instruct que suele ser necesario para tareas de chat o agentes.
- Soporte de tool calling y function calling: no disponible en esta ficha; el modelo base Qwen2.5-14B no está ajustado a instrucciones, por lo que estas capacidades no están garantizadas.
- Capacidades multilingües: la model card etiqueta solo inglés; el benchmark KL menciona coreano, pero no hay declaración de soporte multilingüe amplio.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión y audio: no disponibles; es un modelo solo de texto.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner; también es convertible a BF16 safetensors para Transformers.
- Verificación numérica: en dispositivo, 32 tokens greedy coinciden con Transformers sobre los mismos pesos, y las capas 0, 24 y 47 alcanzan PCC >= 0,99995.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un LLM de 14B en NPU Blackhole o Wormhole usando tensix-runner, aprovechando el empaquetado en tiles para evitar conversiones en tiempo de ejecución. Es el caso de uso principal y el único validado con métricas publicadas.
- Evaluación de alternativas a GPU NVIDIA: comparar throughput, latencia y consumo de un 14B en Blackhole frente a una RTX 4090 o A100 en el mismo escenario, con datos de prefill y decode ya publicados.
- Generación de texto y continuación en inglés: tareas de completado, resumen o redacción donde no se requiera seguir instrucciones estrictas, aprovechando la ventana de 32.768 tokens.
- Prototipado de pipelines de cuantización: usar las variantes BFP8 y BFP4 para medir el impacto de la cuantización block floating point en la calidad (KL 0,00178 vs 0,08835) antes de decidir qué precisión desplegar.
- Base para ajuste fino posterior: desempacar a BF16 safetensors con `tensix_bfp.packed unpack` y aplicar SFT o LoRA en Transformers para convertir el modelo preentrenado en un asistente ajustado a instrucciones.
- Investigación en eficiencia energética: el consumo de decode en Blackhole (62,9 W) permite estudiar el coste energético por token de un 14B en NPU de bajo consumo frente a soluciones GPU.
- Servicio de generación en lote con contexto largo: el prefill de 2.693 tok/s a 512 tokens y el decode de 18 tok/s a batch 1 lo hacen adecuado para cargas donde el prompt es largo y la generación es corta.

## Benchmarks y rendimiento

Rendimiento en un chip Blackhole (placa TT-QuietBox 2, batch 1, decode trazado sin MTP, relojes de fábrica, media de 3 ejecuciones con tensix-runner `5fd3503` sobre TT-NN 0.83.0):

| Metrica | BFP8 packed |
|---|---:|
| Prefill pp512 (tok/s) | 2.693 |
| Primer token, prompt de 512 tokens (ms) | 190,1 |
| Decode tg128 (tok/s) | 18,0 |
| Decode a profundidad 4096 (tok/s) | 16,7 |
| Consumo en decode (W) | 62,9 |

Divergencia frente a BF16 (KL medio sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano):

| Variante | KL medio vs BF16 |
|---|---:|
| BFP8 packed | 0,00178 |
| BFP4 packed | 0,08835 |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio incluye un archivo BENCHMARKS.md con condiciones detalladas y comparativas adicionales no recogidas en la model card.

## Requisitos de hardware

- VRAM/NPU: los pesos ocupan 17,161 GB en BFP8 y 13,764 GB en BFP4; hay que sumar la memoria de activaciones y KV cache para contexto de hasta 32.768 tokens.
- GPU recomendadas: no aplica; el formato de tiles Tensix está pensado para NPU Tenstorrent Wormhole y Blackhole. Para GPU NVIDIA sería necesario desempacar a BF16 safetensors y usar el Qwen2.5-14B original.
- Cabe en consumer GPU: no en el formato Tensix; en BF16 el modelo original de 14B requiere aproximadamente 28 GB, por encima de una RTX 4090 de 24 GB, y necesitaría cuantización estándar (GGUF, AWQ, GPTQ) para caber.
- Opciones de despliegue: tensix-runner (runtime nativo para Tenstorrent, versión `e4361257` o posterior), TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0; conversión a Transformers mediante `tensix_bfp.packed unpack` desde tensix-bfp-gptq.
- Latencia y throughput estimados: en Blackhole, primer token en 190,1 ms con prompt de 512 tokens, decode de 18,0 tok/s a batch 1 y 16,7 tok/s a profundidad 4096, con 62,9 W de consumo en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Tenstorrent-Tensix (BFP8) | 14B | 32.768 | Tiles Tensix, NPU Wormhole/Blackhole | Apache 2.0 | Hugging Face, 118 descargas |
| Qwen/Qwen2.5-14B (original) | 14B | 32.768 | Safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente disponible |
| Qwen2.5-14B-Instruct | 14B | 32.768 | Safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face, ajustado a instrucciones |
| Qwen2.5-14B cuantizado en GGUF (comunidad) | 14B | 32.768 | GGUF Q4/Q8, llama.cpp | Apache 2.0 | Múltiples repos comunitarios |

La diferencia clave frente al original y al Instruct es el formato y el hardware objetivo: esta ficha no aporta mejoras de calidad, sino un empaquetado específico para NPU Tenstorrent. Frente a las cuantizaciones GGUF comunitarias, la ventaja es la integración nativa con tensix-runner y métricas KL publicadas; la desventaja es que solo funciona en hardware Tenstorrent y no está ajustado a instrucciones.

## Limitaciones y advertencias

- Modelo preentrenado, no ajustado a instrucciones: no sigue instrucciones de forma fiable; para chat o agentes hay que usar el Qwen2.5-14B-Instruct o aplicar ajuste fino.
- La variante BFP4 tiene una divergencia KL de 0,08835 frente al BF16, unas 50 veces mayor que BFP8 (0,00178); puede degradar la calidad de forma perceptible en tareas sensibles.
- Etiqueta de idioma solo inglés: no hay declaración de soporte multilingüe amplio, aunque el benchmark KL incluya coreano.
- Riesgo de alucinación inherente a un modelo de 14B preentrenado sin alineación; no hay datos de evaluaciones de seguridad o sesgos en la información disponible.
- Restricción de hardware: los pesos en tiles Tensix solo se ejecutan en NPU Tenstorrent Wormhole y Blackhole con tensix-runner `e4361257` o posterior; en GPU o CPU hay que desempacar a BF16 safetensors.
- Licencia Apache 2.0 con cambios documentados en NOTICE; el uso comercial está permitido, pero hay que conservar avisos de licencia y atribución.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio tiene 118 descargas y 0 likes, lo que indica una validación comunitaria muy limitada; conviene verificar el comportamiento en producción antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantización/empaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
