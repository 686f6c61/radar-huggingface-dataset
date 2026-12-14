# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo meta-llama/Llama-3.2-3B, publicada por Xylolabs, específicamente empaquetada para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos que aplica cuantización en bloque de punto flotante (block floating point, BFP) a las capas de atención y MLP, manteniendo el resto de componentes en bf16. El objetivo es reducir el peso en memoria y acelerar la inferencia en hardware NPU de Tenstorrent mediante el formato de tiles nativo de TT-NN.

El modelo conserva la arquitectura y capacidades del Llama 3.2 3B original de Meta, un transformer decoder-only denso de aproximadamente 3.200 millones de parámetros, con una ventana de contexto de 128.000 tokens según la especificación de la familia Llama 3.2. La contribución de Xylolabs es puramente de infraestructura: ofrece dos variantes empaquetadas (BFP4 y BFP8) en formato de tiles Tensix, junto con las herramientas tensix-runner y tensix-bfp-gptq para cargar y desempaquetar los pesos.

La relevancia actual radica en que permite desplegar un modelo de 3B en hardware NPU de Tenstorrent con un consumo de energía medido de 65,1 W en decodificación sobre un chip Blackhole, con un throughput de 57,7 tok/s en decodificación y 9.499 tok/s en prefill para una prompt de 512 tokens. La versión BFP4 ocupa 2,383 GB empaquetados y presenta una divergencia KL media de 0,0440 respecto a BF16, mientras que BFP8 ocupa 3,792 GB con una KL de 0,0009.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), pesos cuantizados en tiles Tensix |
| Parametros totales | Aproximadamente 3.200 millones (modelo base Llama-3.2-3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (según especificación de Llama 3.2; no verificado en esta ficha) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP), BFP8 (bfloat8_b en atención y MLP), resto en bf16 |
| Idiomas soportados | Inglés (en), coreano (ko) según etiquetas; el modelo base soporta más idiomas |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors empaquetados como tiles Tensix (tensix_pack.json, quant4.json); desempaquetables a bf16 |
| Tamano del repo | 5,4 GB |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (TT-NN, tt-metal) |
| Herramienta de ejecución | tensix-runner (e4361257 o posterior) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, entrenado por Meta con datos multilingües y ajustado con técnicas de alineación (SFT y RLHF/DPO según la familia Llama 3). Xylolabs no entrena el modelo; su trabajo consiste en aplicar cuantización post-entrenamiento en formato block floating point (BFP) mediante su herramienta tensix-bfp-gptq, que convierte las matrices de atención y MLP a bfloat4_b o bfloat8_b y las almacena como tiles Tensix nativos.

La innovación técnica principal es el empaquetado en tiles Tensix que permite cargar los pesos directamente en la NPU sin conversión en tiempo de ejecución, usando tensix-runner. Los pesos empaquetados son idénticos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). La cuantización BFP agrupa valores en bloques con un exponente compartido, lo que reduce el ancho de bits manteniendo un rango dinámico razonable; la variante BFP4 logra una KL media de 0,0440 frente a BF16, mientras que BFP8 baja a 0,0009, lo que indica una pérdida de calidad muy contenida en el caso de 8 bits.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano (idiomas declarados), con capacidad multilingüe heredada del modelo base.
- Razonamiento general, respuesta a preguntas y resumen de texto.
- Generación de código y matemáticas básicas, según las capacidades del Llama 3.2 3B original.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en esta conversión).
- Capacidad de razonamiento multi-paso y uso como agente, limitada por el tamaño de 3B.
- Ejecución eficiente en NPU Tenstorrent con decodificación trazada (traced decode).
- Desempaquetado a bf16 para su uso con Transformers en GPU/CPU.
- No incluye visión ni audio (el modelo base Llama 3.2 3B es solo texto).

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar el modelo en NPUs Wormhole o Blackhole con tensix-runner para obtener inferencia de bajo consumo (65,1 W en decodificación) en entornos de borde o centros de datos con esta aceleración.
- Prototipado de pipelines de inferencia en NPU: validar cargas de trabajo de generación de texto en TT-QuietBox 2 antes de escalar a modelos mayores, gracias al throughput de 9.499 tok/s en prefill.
- Asistentes conversacionales de bajo consumo: usar la variante BFP8 (KL de 0,0009) para chatbots multi-turno donde la fidelidad respecto a BF16 es crítica y el consumo energético importa.
- Generación de código en entornos con NPU: integrar el modelo desempaquetado a bf16 en pipelines de CI/CD para autocompletado o revisión de código, aprovechando el soporte de tool calling del modelo base.
- Investigación en cuantización: comparar el impacto de BFP4 frente a BFP8 (KL 0,0440 vs 0,0009) en tareas downstream, usando las dos carpetas del repo como referencia reproducible.
- Evaluación de hardware Tenstorrent: emplear el modelo como benchmark de referencia para medir latencia de primer token (53,9 ms con prompt de 512 tokens) y decodificación a distintas profundidades (57,7 tok/s a 128 tokens, 52,8 tok/s a 4096 tokens).
- Desempaquetado y uso en Transformers: convertir los tiles a bf16 con tensix_bfp.packed para ejecutar el modelo en GPU convencional cuando no se dispone de NPU Tenstorrent.

## Benchmarks y rendimiento

Rendimiento medido en un chip Blackhole de una placa p300c, batch 1, decodificación simple (sin MTP), decodificación trazada, relojes de fábrica, media de 3 ejecuciones con tensix-runner f46e7e1 sobre TT-NN 0.83.0:

| Metrica | BFP8 (bfp8-packed) |
|---|---|
| Prefill pp512 (tok/s) | 9.499 |
| Primer token, prompt de 512 tokens (ms) | 53,9 |
| Decodificacion tg128 (tok/s) | 57,7 |
| Decodificacion a profundidad 4096 (tok/s) | 52,8 |
| Consumo en decodificacion (W) | 65,1 |

Calidad de cuantización (divergencia KL media frente a BF16):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| bfp4-packed | Atención y MLP bfloat4_b, resto bf16 | 2,383 | 0,0440 |
| bfp8-packed | Atención y MLP bfloat8_b, resto bf16 | 3,792 | 0,0009 |

En dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos (donde uno difiere, los dos logits superiores de transformers están dentro de un paso de bfloat16), y las capas 0, 14 y 27 coinciden con PCC de al menos 0,99995. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en NPU; para uso en GPU tras desempaquetar a bf16, se estiman aproximadamente 6,4 GB en bf16 (3.200 millones de parámetros × 2 bytes).
- GPU recomendadas (tras desempaquetar): RTX 4090, A100, H100 para bf16; GPUs consumer con 8 GB o más para bf16.
- Hardware nativo: NPU Tenstorrent Wormhole y Blackhole (placa p300c, TT-QuietBox 2).
- Cabe en GPU consumer: sí, tras desempaquetar a bf16 en GPUs con 8 GB o más.
- Opciones de despliegue: tensix-runner (nativo en NPU), Transformers tras desempaquetado con tensix_bfp.packed; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: primer token 53,9 ms con prompt de 512 tokens; decodificación 57,7 tok/s a 128 tokens y 52,8 tok/s a 4096 tokens; prefill 9.499 tok/s; consumo 65,1 W en decodificación (Blackhole).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Tenstorrent-Tensix-BFP4 (este) | ~3.200 M | 128.000 (modelo base) | Tiles Tensix BFP4/BFP8, NPU Tenstorrent | Llama 3.2 Community | Hugging Face, 129 descargas |
| meta-llama/Llama-3.2-3B | ~3.200 M | 128.000 | safetensors bf16, GPU/CPU | Llama 3.2 Community | Hugging Face, ampliamente usado |
| Llama-3.2-3B cuantizado GGUF (comunidad) | ~3.200 M | 128.000 | GGUF Q4/Q8, llama.cpp | Llama 3.2 Community | Hugging Face, múltiples repos |

La comparativa con alternativas cuantizadas para GPU (GGUF, AWQ, GPTQ) no está disponible en la información proporcionada; los datos de rendimiento solo cubren la ejecución en Blackhole.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0440 frente a BF16, lo que puede degradar tareas sensibles a la precisión; BFP8 (KL 0,0009) es más seguro para producción.
- El modelo está empaquetado para hardware Tenstorrent; no se ejecuta directamente en GPU sin desempaquetar a bf16.
- Requiere tensix-runner e4361257 o posterior y TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0) para el rendimiento medido.
- Idiomas declarados limitados a inglés y coreano en las etiquetas; el rendimiento en otros idiomas no está verificado.
- Riesgo de alucinación inherente al modelo base de 3B, especialmente en razonamiento complejo y matemáticas.
- Licencia Llama 3.2 Community License con Acceptable Use Policy; el uso comercial está sujeto a los términos de Meta y a la política de uso aceptable.
- Solo se conservan las carpetas empaquetadas (bfp4-packed, bfp8-packed) desde el 2026-12-12; las rejillas desempaquetadas fueron eliminadas.
- El recuento de parámetros no está verificado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Commit de tensix-runner usado en benchmarks: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
