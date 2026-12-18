# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene una cuantización en block-floating-point de tipo `bfloat4_b` del modelo Qwen3.6-35B-A3B en su variante sin censura HauhauCS Aggressive, preparada específicamente para aceleradores Tenstorrent Tensix (NPUs Blackhole y Wormhole) mediante la pila `tt-metal` y `ttnn`. El modelo base es un MoE derivado de Qwen/Qwen3.6-35B-A3B con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un rendimiento de modelo grande con un coste de inferencia cercano al de un modelo de 3B.

La ficha está publicada por Xylolabs, aunque la model card atribuye la cuantización a `hletrd`. El checkpoint es solo de texto: se ha eliminado la torre de visión y la capa MTP del modelo original, y se ha dequantizado desde el checkpoint `Q8_K_P` de referencia para producir pesos de 20,991 GB. La relevancia de esta variante radica en que demuestra que un MoE de 35B puede ejecutarse en hardware Tensix con cuantización de 4 bits por bloque manteniendo una fidelidad alta frente a la referencia (KL media de 0,04970 y coincidencia top-1 del 89,90 % sobre 8.188 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con atención, Gated DeltaNet y expertos enrutados/compartidos |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` (atención, Gated DeltaNet, expertos enrutados y compartidos); `bf16` para puertas de expertos compartidos, `lm_head`, embeddings y norms |
| Idiomas soportados | No disponible en la metadata; la evaluación de precisión cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con atención estándar combinada con capas Gated DeltaNet, una variante de atención lineal con estado recurrente que reduce el coste de contexto largo. Los expertos enrutados y los expertos compartidos se cuantizan a `bfloat4_b`, mientras que los componentes sensibles a la precisión (puertas de expertos compartidos, `lm_head`, embeddings y normas) permanecen en `bf16`; el mapa por proyección está documentado en `quant4.json`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovación técnica principal de esta ficha es la cuantización block-floating-point para Tensix: cada bloque de pesos comparte un exponente y almacena mantisas de 4 bits, lo que reduce el tamaño a 20,991 GB manteniendo una divergencia KL media de 0,04970 y una coincidencia top-1 del 89,90 % frente a la referencia `Q8_K_P` sobre 8.188 tokens de inglés y coreano. Esta variante elimina la torre de visión y la capa MTP del modelo original, por lo que es estrictamente de texto.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento y matemáticas heredados del modelo base Qwen3.6-35B-A3B (no verificados en esta ficha).
- Generación de código y soporte de tool calling: no confirmado en la información disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Multilingüe: la evaluación cubre inglés y coreano; no hay lista oficial de idiomas soportados.
- Modo de pensamiento (etiquetas think): no confirmado en esta variante.
- Sin capacidades de visión ni audio (torre de visión eliminada).
- Variante "uncensored": el ajuste HauhauCS Aggressive reduce los rechazos del modelo base, con las implicaciones de seguridad que ello conlleva.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo en NPUs Blackhole o Wormhole mediante `tt-metal` y `ttnn`, aprovechando la cuantización `bfloat4_b` para reducir el espacio de pesos a 20,991 GB y ajustarse a la memoria del dispositivo.
- Evaluación de cuantizaciones: uso del checkpoint como referencia para medir el impacto de BFP4 frente a `Q8_K_P` en tareas de generación de texto en inglés y coreano, con métricas reproducibles de KL y top-1.
- Asistentes conversacionales de texto: el modelo mantiene la plantilla de chat y puede gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada en esta ficha.
- Generación de contenido sin restricciones de rechazo: escenarios de investigación o generación creativa donde el ajuste "uncensored" evita negativas del modelo alineado, siempre con revisión humana por los riesgos asociados.
- Prototipado de MoE de gran tamaño en hardware especializado: el checkpoint permite validar pipelines de inferencia MoE con 35B totales y 3B activos en plataformas Tensix antes de pasar a producción.
- Benchmarking de hardware: comparación de throughput y latencia de Tensix frente a GPU en un modelo MoE de referencia con cuantización de 4 bits por bloque.
- Investigación sobre cuantización block-floating-point: el mapa `quant4.json` y las métricas de precisión publicadas sirven para estudiar el compromiso entre tamaño y fidelidad en cuantizaciones de 4 bits.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90 % |

La evaluación se realizó sobre 8.188 tokens de texto en inglés y coreano frente al checkpoint `Q8_K_P` dequantizado como referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 20,991 GB en `bfloat4_b`; en GPU con `dtype="bfloat16"` el modelo se cargaría en `bf16` y requeriría del orden de 70 GB, por lo que el uso previsto es en NPUs Tensix con la cuantización nativa.
- GPU recomendadas: no aplica como destino principal; el modelo está diseñado para Tenstorrent Tensix (Blackhole, Wormhole). En GPU, un MoE de 35B en `bf16` requiere A100 80 GB, H100 80 GB o varias RTX 4090/5090 en paralelo.
- Cabe en GPU de consumo: no en una sola unidad con la cuantización nativa; en `bf16` no cabe en RTX 4090 (24 GB).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16", device_map="auto")`; para Tensix, la pila `tt-metal`/`ttnn`. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4 | 35B totales / 3B activos | No disponible | KL 0,04970; top-1 89,90 % vs Q8_K_P | Apache 2.0 | Hugging Face, 1.136 descargas |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / 3B activos | No disponible | No disponible en esta ficha | Apache 2.0 (según modelo base) | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo es "uncensored" (ajuste HauhauCS Aggressive): puede producir contenido que el modelo alineado rechazaría; se recomienda filtrado y revisión humana en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en esta ficha.
- Solo texto: la torre de visión y la capa MTP se han eliminado, por lo que no admite entradas de imagen ni decodificación especulativa con MTP.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin verificación.
- Idiomas soportados no documentados oficialmente; la evaluación de precisión solo cubre inglés y coreano.
- La cuantización `bfloat4_b` está orientada a Tensix; en GPU el checkpoint se carga en `bf16` y pierde la ventaja de tamaño, además de que no hay confirmación de que la dequantización funcione correctamente fuera de `ttnn`.
- La model card cita el repositorio `hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix` en el ejemplo de código, distinto del ID de esta ficha (Xylolabs/...); conviene verificar la correspondencia antes de usarlo en producción.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Licencia Apache 2.0: permite uso comercial, pero el ajuste "uncensored" puede implicar obligaciones adicionales según la jurisdicción y el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base (HauhauCS): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio citado en la model card: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Benchmark completo (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
