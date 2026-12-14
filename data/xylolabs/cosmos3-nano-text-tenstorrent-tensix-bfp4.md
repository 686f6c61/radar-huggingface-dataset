# Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 es una cuantización del modelo de texto nvidia/Cosmos3-Nano, adaptada específicamente para su ejecución en aceleradores Tenstorrent Blackhole mediante la pila TT-Metal/TT-NN. El trabajo lo firma Xylolabs Inc. y no se trata de un modelo nuevo, sino de una redistribución de pesos cuantizados en formato de coma flotante por bloques (block floating point) con dos variantes: bfloat4_b (BFP4) y bfloat8_b (BFP8). Se eliminan del paquete la torre de generación multimodal, el codificador visual, el VAE de vídeo y el tokenizador de audio, por lo que el artefacto es estrictamente de generación de texto.

La relevancia de esta ficha es doble. Por un lado, demuestra un flujo de cuantización post-entrenamiento (GPTQ sobre BFP) orientado a hardware no-GPU, algo poco común en el ecosistema. Por otro, publica métricas de divergencia (KL medio frente a BF16 de 0,03028 para BFP4 y 0,00078 para BFP8 sobre 16.272 posiciones en inglés y coreano) y rendimiento medido en un chip Blackhole de una placa p300c, con 4.734 tok/s de prefill y 30,9 tok/s de decodificación en BFP4.

El modelo base, Cosmos3-Nano, procede de NVIDIA y, según su propia model card, se inicializa a partir de Qwen3-VL-8B, lo que arrastra una licencia Apache 2.0 heredada que convive con los términos OpenMDW-1.1 de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-VL-8B según la model card del base; detalles de capas no disponibles) |
| Parametros totales | no disponible (el recuento del repo no está verificado y no debe inferirse) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16) y BFP8 (bfloat8_b en atención y MLP, resto bf16); empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | openmdw-1.1, con Apache 2.0 heredada de Qwen3-VL-8B |
| Formato de pesos | Tensix tile bytes (tensix_pack.json, quant4.json); desempaquetable a safetensors/bf16 |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: parte de los pesos de nvidia/Cosmos3-Nano y aplica una cuantización por bloques con GPTQ (repo tensix-bfp-gptq) sobre las capas de atención y MLP, dejando el resto en bf16. Los pesos resultantes se almacenan como tiles Tensix (block floating point con exponente compartido por bloque), un formato nativo de los NPU de Tenstorrent que no es directamente cargable por Transformers. El paquete incluye únicamente la parte de texto; se excluyen explícitamente la torre de generación, el codificador visual, el VAE de vídeo y el tokenizador de audio.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que se trata de una cuantización y no de un entrenamiento. La innovación técnica relevante es el pipeline de empaquetado/desempaquetado (tensix_bfp.packed permite reconstruir un checkpoint bf16 para Transformers) y la verificación numérica: 32 tokens greedy en dispositivo coinciden con Transformers sobre los mismos pesos, y las capas 0, 18 y 35 alcanzan un PCC de al menos 0,99998 frente a la referencia.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano (los dos idiomas cubiertos por la evaluación KL).
- Razonamiento y respuesta conversacional con plantilla de chat (la evaluación KL incluye texto plano y formato chat).
- Ejecución en NPU Tenstorrent Blackhole mediante tensix-runner, con decodificación trazada y sin MTP (multi-token prediction).
- Desempaquetado a bf16 para su uso en Transformers, lo que permite reutilizar el ecosistema estándar de inferencia.
- No incluye visión, vídeo ni audio: esas torres se han eliminado del paquete.
- Soporte de tool calling, function calling o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos con TT-QuietBox 2 o placas p300c pueden servir generación de texto sin GPU, con 4.734 tok/s de prefill y 30,9 tok/s de decodificación en BFP4 a 61,7 W por chip, lo que encaja en entornos con restricciones energéticas.
- Sustitución de GPU en inference de texto a gran escala: la variante BFP8 ofrece una divergencia mínima (KL 0,00078) y 28,0 tok/s de decodificación, adecuada cuando la fidelidad frente a BF16 es prioritaria sobre el rendimiento.
- Evaluación de pipelines de cuantización BFP: investigadores pueden comparar BFP4 frente a BFP8 con las métricas KL publicadas y el código de tensix-bfp-gptq para estudiar el impacto del block floating point en modelos transformer.
- Prototipado en Transformers: desempaquetando a bf16 con `tensix_bfp.packed unpack`, el modelo se integra en flujos existentes de Hugging Face para pruebas de calidad antes de migrar a la NPU.
- Servicio de chat multilingüe inglés-coreano: la evaluación KL sobre WikiText-2 y Wikipedia coreana respalda su uso en asistentes conversacionales en esos dos idiomas.
- Investigación en hardware no-GPU: sirve como referencia reproducible para medir latencia, throughput y consumo en Blackhole con condiciones documentadas (batch 1, relojes de fábrica, media de 3 ejecuciones).

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,409 | 9,881 |
| KL medio a BF16 (16.272 posiciones, EN/KO) | 0,03028 | 0,00078 |
| Prefill pp512 (tok/s) | 4.734 | 4.542 |
| Primer token con prompt de 512 (ms) | 108,2 | 112,7 |
| Decodificacion tg128 (tok/s) | 30,9 | 28,0 |
| Decodificacion a profundidad 4096 (tok/s) | 29,0 | 26,4 |
| Consumo en decodificacion (W) | 61,7 | 68,2 |

Condiciones: un chip Blackhole de placa p300c, batch 1, decodificación plana sin MTP, decodificación trazada, relojes de fábrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0). No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de calidad estándar en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (probado en un chip de placa p300c y en TT-QuietBox 2). No está pensado para GPU convencional en su formato empaquetado.
- VRAM: no aplica; el modelo se ejecuta en memoria del NPU. El tamaño de los pesos empaquetados es de 6,409 GB (BFP4) y 9,881 GB (BFP8).
- GPU: no disponible para el formato Tensix; para GPU habría que desempaquetar a bf16, lo que requiere un checkpoint mayor no cuantificado en este repo.
- Opciones de despliegue: tensix-runner (versión e4361257 o posterior) para NPU; desempaquetado a bf16 con tensix_bfp.packed para Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 108,2 ms (BFP4) y 112,7 ms (BFP8) con prompt de 512 tokens; decodificación de 30,9 y 28,0 tok/s respectivamente, con caída moderada a profundidad 4096 (29,0 y 26,4 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs Cosmos3-Nano-Text-Tenstix BFP4/BFP8 | no disponible | no disponible | BFP4 / BFP8 | OpenMDW-1.1 + Apache 2.0 | Tenstorrent Blackhole |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | bf16 | OpenMDW-1.1 | GPU |
| Qwen/Qwen3-VL-8B-Instruct (origen de inicializacion) | 8B (por nombre) | no disponible en esta ficha | bf16 | Apache 2.0 | GPU |

La comparación con alternativas de cuantización para NPU no está disponible en la información proporcionada; no se han localizado otros artefactos BFP4/BFP8 para Tensix en la búsqueda.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del base nvidia/Cosmos3-Nano y, por inicialización, de Qwen3-VL-8B.
- Riesgo de alucinación no evaluado en la información disponible; la métrica KL mide divergencia frente a BF16, no veracidad.
- Idiomas: solo se documenta evaluación en inglés y coreano; el resto de idiomas no está verificado.
- Solo texto: se han eliminado visión, vídeo y audio, por lo que no puede usarse para tareas multimodales.
- El formato empaquetado no es cargable por Transformers sin desempaquetar; requiere tensix-runner e4361257 o posterior.
- Licencia dual: OpenMDW-1.1 de NVIDIA más la Apache 2.0 heredada de Qwen3-VL; conviene revisar ambas antes de uso comercial.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño ni VRAM.
- El rendimiento medido corresponde a batch 1 y un solo chip; no hay datos de escalado multi-chip ni de concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia Qwen heredada: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Paper Cosmos 3: https://arxiv.org/html/2606.02800v2
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
