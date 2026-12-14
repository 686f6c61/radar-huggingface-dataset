# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8

## Resumen

Granite-4.2-8b-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo ibm-granite/granite-4.2-8b, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent (arquitectura Blackhole). El trabajo lo firma Xylolabs, que aplica un esquema de cuantización de bloque en coma flotante (block floating point, BFP) sobre las capas de atención y MLP, manteniendo el resto de los pesos en bf16. El resultado se empaqueta en el formato de tiles nativo de TT-NN y se ejecuta mediante la herramienta tensix-runner.

El modelo hereda del base de IBM un tamaño nominal de 8 mil millones de parámetros y una ventana de contexto amplia, además de soporte multilingüe en doce idiomas (entre ellos castellano, inglés, alemán, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino). Esta variante no modifica la arquitectura ni el entrenamiento: solo cambia la representación numérica de los pesos para que encajen en el hardware de Tenstorrent.

La relevancia de esta ficha radica en que es un ejemplo de despliegue de un LLM open source sobre aceleradores no convencionales (no NVIDIA), con métricas de rendimiento publicadas sobre un chip Blackhole de una placa p300c. La cuantización BFP8 reduce el tamaño empaquetado a 10,119 GB y mantiene una divergencia KL media de 0,00487 frente a bf16, lo que la convierte en la opción de mayor fidelidad del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base ibm-granite/granite-4.2-8b); pesos cuantizados en block floating point (bfloat8_b) sobre tiles Tensix |
| Parámetros totales | 8 mil millones (según el nombre del modelo base; el recuento exacto no está verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | BFP8 (bfloat8_b en atención y MLP, resto bf16); el repositorio incluye también una carpeta BFP4 (bfloat4_b) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); no safetensors estándar pese al tag del repo; descomprimible a bf16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base de IBM Granite 4.2 de 8B, un transformer denso (no se ha documentado en la información disponible si incorpora innovaciones como atención lineal o decodificación especulativa). El autor de esta variante no ha realizado entrenamiento adicional: se trata de una cuantización post-entrenamiento (PTQ) con un esquema de block floating point implementado en el repositorio tensix-bfp-gptq.

La cuantización se aplica exclusivamente a las capas de atención y MLP, que se almacenan como bfloat8_b (BFP8) o bfloat4_b (BFP4) en formato de tiles Tensix; el resto de los pesos permanece en bf16. Los pesos cuantizados se empaquetan como bytes de tile TT-NN y requieren tensix-runner (commit e4361257 o posterior) para cargarse, o bien la herramienta `tensix_bfp.packed` para descomprimirlos a un checkpoint bf16 utilizable con Transformers. Los ficheros empaquetados conservan los valores idénticos a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0). No se dispone de información sobre el dataset de entrenamiento ni sobre fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto en doce idiomas, incluyendo castellano, inglés, alemán, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Razonamiento y respuesta conversacional: el modelo se ha validado en modo chat (la divergencia KL se midió tanto en texto plano como con la plantilla de chat).
- Generación de código y matemáticas: capacidades heredadas del modelo base Granite 4.2, aunque no se detallan métricas específicas en la información disponible.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia de texto sobre NPU Tenstorrent: el modelo está empaquetado para ejecutarse con tensix-runner sobre chips Blackhole, lo que permite servir generación de texto en hardware no NVIDIA con un consumo medido de 70,1 W en decodificación.
- Atención al cliente multilingüe: al soportar doce idiomas, puede gestionar conversaciones multi-turno en castellano, inglés, francés o alemán sin cambiar de modelo; la ventana de contexto concreta debe confirmarse contra el modelo base.
- Generación de contenido en entornos con restricciones de energía: con 70,1 W de consumo en decodificación y 25,8 tok/s, encaja en despliegues donde el presupuesto térmico o eléctrico es limitado.
- Prototipado e investigación en cuantización: la carpeta BFP8 con KL de 0,00487 frente a bf16 sirve como referencia para estudiar el impacto de la cuantización de bloque en la calidad de un LLM de 8B.
- Evaluación comparativa de hardware: las métricas publicadas (prefill pp512 de 4.080 tok/s, primer token en 125,5 ms con prompt de 512 tokens) permiten comparar Blackhole frente a otras plataformas de inferencia.
- Integración en pipelines de Transformers: descomprimiendo la carpeta a bf16 con `tensix_bfp.packed`, el modelo puede cargarse en el ecosistema estándar para tareas de generación de texto, clasificación o extracción de información.
- Traducción y procesamiento documental multilingüe: la cobertura de idiomas europeos y asiáticos permite tareas de resumen o traducción asistida en entornos de oficina.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones con tensix-runner f46e7e1 sobre TT-NN 0.83.0:

| Métrica | BFP8 (bfp8-packed) | BFP4 (bfp4-packed) |
|---|---:|---:|
| Prefill pp512 (tok/s) | 4.080 | 4.176 |
| Primer token, prompt de 512 tokens (ms) | 125,5 | 122,6 |
| Decodificación tg128 (tok/s) | 25,8 | 31,8 |
| Decodificación a profundidad 4096 (tok/s) | 26,1 | 29,2 |
| Consumo en decodificación (W) | 70,1 | 67,1 |
| Tamaño empaquetado (GB) | 10,119 | 6,135 |
| KL media frente a bf16 | 0,00487 | 0,13995 |

La divergencia KL se midió sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. En el dispositivo, 32 tokens greedy coinciden con Transformers sobre los mismos pesos, y las capas 0, 20 y 39 presentan un PCC de al menos 0,99986. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el modelo se ejecuta sobre NPU Tensix; el tamaño empaquetado BFP8 es de 10,119 GB y el BFP4 de 6,135 GB.
- Hardware objetivo: un chip Blackhole de una placa Tenstorrent p300c (TT-QuietBox 2), con TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- GPU consumer: no es el hardware objetivo; la ejecución requiere NPU Tensix, no GPU NVIDIA o AMD.
- Opciones de despliegue: tensix-runner (commit e4361257 o posterior) para ejecución nativa; descompresión a bf16 con `tensix_bfp.packed` para usar con Transformers.
- Latencia y throughput: primer token en 125,5 ms con prompt de 512 tokens; 25,8 tok/s en decodificación tg128 y 26,1 tok/s a profundidad 4096 (BFP8).
- Consumo: 70,1 W en decodificación (BFP8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-4.2-8b-Tenstorrent-Tensix BFP8 | 8B (nominal) | no disponible | Apache 2.0 | NPU Tenstorrent Blackhole | Cuantización BFP8, KL 0,00487 |
| Xylolabs granite-4.2-8b-Tenstorrent-Tensix BFP4 | 8B (nominal) | no disponible | Apache 2.0 | NPU Tenstorrent Blackhole | Cuantización BFP4, KL 0,13995, 31,8 tok/s |
| ibm-granite/granite-4.2-8b | 8B | no disponible | Apache 2.0 | GPU/CPU convencional | Modelo base sin cuantizar, referencia de calidad |
| Otros LLM de 8B (p. ej. Llama 3.1 8B, Qwen 2.5 7B) | 7-8B | no disponible | licencias variables | GPU/CPU convencional | No comparables directamente en hardware Tensix |

## Limitaciones y advertencias

- La cuantización BFP8 introduce una divergencia KL media de 0,00487 frente a bf16; aunque pequeña, puede degradar tareas sensibles a la precisión numérica.
- Los pesos no están en formato safetensors estándar pese al tag del repositorio: son tiles Tensix empaquetados que requieren tensix-runner o descompresión previa.
- El modelo solo se ha validado sobre hardware Tenstorrent Blackhole con versiones concretas de TT-NN, KMD y firmware; no hay garantía de funcionamiento en otras versiones o plataformas.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de fidelidad factual en esta variante.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base de IBM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y las modificaciones recogidas en NOTICE.
- El recuento de parámetros no está verificado y no debe inferirse de los tamaños de pesos ni de la VRAM.
- La información disponible no detalla la longitud de contexto, el dataset de entrenamiento ni métricas de calidad (MMLU, HumanEval, GSM8K).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
- Commit de tensix-runner usado en las pruebas: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
