# PeetPedro/omnispherepop-grpo-lab

## Resumen

`PeetPedro/omnispherepop-grpo-lab` es un repositorio experimental de cuantización de precisión mixta y muy baja (sub-3 bits) publicado por el usuario PeetPedro en Hugging Face, que acompaña a los trabajos sobre Any-Rate, RLVR y TTT-Consolidate. No es un modelo entrenado desde cero, sino un laboratorio de resultados y artefactos de cuantización aplicados sobre dos modelos base de Qwen: `Qwen/Qwen3-1.7B` y `Qwen/Qwen2.5-1.5B-Instruct`, ambos con licencia Apache 2.0.

El objetivo declarado es estudiar cómo cuantizar por debajo de 4 bits sin entrenamiento de recuperación (zero-shot) sin que la precisión de razonamiento colapse a 0.0%, y comparar la compresibilidad de los deltas de pesos generados por RLVR frente a los generados por SFT/TTT-Consolidate. La relevancia actual reside en que propone una asignación no uniforme de bits por capa (2 planos ternarios en las capas sensibles y 1 plano en el resto), con rotación Walsh-Hadamard y escalado SmoothQuant, para alcanzar paridad con FP16 en torno a 2.97 bpw.

El repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB en el momento de la consulta, lo que sugiere que los pesos no están publicados o el repositorio contiene únicamente documentación, notebooks y figuras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B y Qwen2.5-1.5B-Instruct) |
| Parámetros totales | 1.7B (Qwen3-1.7B) y 1.5B (Qwen2.5-1.5B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Ternaria progresiva Any-Rate de 1 plano (1.6 bpw) y 2 planos (3.2 bpw), con SmoothQuant(α=0.5) y rotación Walsh-Hadamard ortonormal (Had1) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (según tags del repositorio) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: hereda la de los modelos base Qwen3-1.7B (28 capas, 196 proyecciones lineales) y Qwen2.5-1.5B-Instruct. El trabajo técnico se centra en la cuantización post-entrenamiento (PTQ) y en la compresión de deltas de pesos. La técnica Any-Rate emplea planos de bits codificados con cuantización ternaria progresiva de 1 o 2 planos, combinada con SmoothQuant con α=0.5 para el escalado de activaciones y una prerrotación Walsh-Hadamard ortonormal. La asignación de bits no es uniforme: se mide la sensibilidad KL de cada capa a 1.6 bpw y se asignan 2 planos a las capas más sensibles (hubs tempranos y medios como L12, L9, L0 y L18) y 1 plano al resto.

En cuanto al entrenamiento, el repositorio documenta dos procedimientos. Por un lado, TTT-Consolidate sobre Qwen3-1.7B sin etiquetas externas: se muestrean K=6 rollouts por problema, se conservan solo las trazas verificadas con evaluador AST exacto (23/48, pass@6 = 47.9%) y se consolidan mediante 24 pasos de LoRA SFT (10.4 segundos en una T4). Por otro, un parche NAPO RLVR sobre el mismo modelo. La evaluación se realiza de forma greedy sobre 48 tareas aritméticas deterministas de Countdown, verificadas con un evaluador AST basado en `fractions.Fraction`.

## Capacidades

- Generación de texto y razonamiento aritmético de varios pasos (tareas Countdown de 3 y 4 números).
- Razonamiento zero-shot bajo cuantización sub-3 bits, con paridad aproximada frente a FP16 a 2.97 bpw en el modelo Qwen3-1.7B.
- Compresión de deltas de pesos procedentes de RLVR (NAPO) y de SFT/TTT-Consolidate mediante codificaciones ternarias progresivas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: el repositorio menciona Rust, MCP y etiquetas think en los tags, pero no se detallan capacidades concretas de modo pensamiento, visión ni audio.

## Casos de uso

- Investigación en cuantización extrema: reproducir los experimentos de asignación no uniforme de bits por capa sobre Qwen3-1.7B para estudiar la transición de fase entre 2.80 bpw y 2.97 bpw en tareas de razonamiento aritmético.
- Despliegue de modelos de 1.5B-1.7B en hardware con VRAM muy limitada: usar la codificación de 1.6 bpw o 2.97 bpw para servir un modelo de razonamiento en GPUs de gama de consumo o incluso en entornos con menos de 2 GB de pesos.
- Compresión de adaptadores y deltas de fine-tuning: aplicar la codificación ternaria progresiva con rotación Hadamard a deltas LoRA o a parches RLVR antes de distribuirlos, reduciendo el tamaño del artefacto sin perder la ganancia de precisión.
- Evaluación de pipelines RLVR: comparar el efecto de comprimir deltas NAPO a 1.6 bpw frente a mantenerlos en FP16, dado que el repositorio reporta que la compresión a 1 plano mejora la precisión (35.4% frente a 31.2%).
- Consolidación rápida de conocimiento en el borde: ejecutar TTT-Consolidate (24 pasos LoRA, ~10 segundos en T4) para adaptar el modelo a una tarea concreta a partir de rollouts verificados automáticamente.
- Benchmarking reproducible de cuantización: utilizar el dataset público `eightb/omnispherepop-benchmarks` y el notebook de Colab para validar implementaciones propias de cuantización ternaria frente a los resultados publicados.
- Integración en herramientas de desarrollo con Rust y MCP: el repositorio referencia la implementación `ospop` en Rust y el protocolo MCP, lo que permite incorporar la lógica de cuantización en flujos de herramientas locales.

## Benchmarks y rendimiento

Resultados de cuantización zero-shot sobre Qwen3-1.7B (28/28 capas, 48 tareas Countdown, evaluación greedy):

| Asignación | Capas 2-planos | bpw medio | KL_28 | Countdown | 3-Num | 4-Num | Formato |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP16 Base | — | 16.00 | 0.000 | 25.0% | 45.8% | 4.2% | 27.1% |
| Any-Rate 2-Plane + Had1 (sin SmoothQuant) | 28/28 | 3.20 | 13.650 | 0.0% | 0.0% | 0.0% | 0.0% |
| rco_top_14 | 14/28 | 2.40 | 9.585 | 0.0% | 0.0% | 0.0% | 12.5% |
| rco_top_18 | 18/28 | 2.63 | 8.173 | 0.0% | 0.0% | 0.0% | 14.6% |
| rco_top_21 (transición de fase) | 21/28 | 2.80 | 6.283 | 14.6% | 25.0% | 4.2% | 33.3% |
| control_reverse_bottom_21 (control causal) | 21/28 inverso | 2.80 | 13.321 | 0.0% | 0.0% | 0.0% | 0.0% |
| rco_top_24 (paridad sub-3-bit) | 24/28 | 2.97 | 11.494 | 20.8% | 33.3% | 8.3% | 27.1% |
| all_28_two_plane | 28/28 | 3.20 | 8.512 | 20.8% | 37.5% | 4.2% | 22.9% |

Resultados de compresión del delta TTT-Consolidate (Qwen3-1.7B):

| Codificación de ΔW_ttt | bpw | Energía retenida | Countdown | 3-Num | 4-Num | Formato |
|---|---:|---:|---:|---:|---:|---:|
| FP16 Base (sin parche) | — | — | 25.0% | 45.8% | 4.2% | 27.1% |
| 1-Plane Plain | 1.6 | 82.1% | 25.0% | 45.8% | 4.2% | 25.0% |
| 1-Plane + Had1 | 1.6 | 81.1% | 31.2% | 58.3% | 4.2% | 31.2% |
| Any-Rate 2-Plane Plain | 3.2 | 96.2% | 31.2% | 50.0% | 12.5% | 31.2% |

La model card menciona además que la compresión RLVR/NAPO a 1.6 bpw alcanza 35.4% frente al 31.2% del modelo denso FP16, y que TTT-Consolidate con Any-Rate 2-planos/3-planos + Hadamard llega a 35.4% (3.2 bpw) y 37.5% (4.8 bpw, paridad exacta FP16 en tareas de 3 números). La tabla de resultados de NAPO no aparece completa en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3.4 GB de pesos para Qwen3-1.7B y 3.0 GB para Qwen2.5-1.5B; a 1.6 bpw, en torno a 0.34 GB de pesos; a 2.97 bpw, en torno a 0.63 GB de pesos (estimación a partir del número de parámetros y bpw, no publicada en el repositorio).
- GPU recomendadas: los experimentos se ejecutaron en una Tesla T4 gratuita de Google Colab (0.00 CU). No se especifican otras GPU.
- Cabe en GPU de consumo: por el tamaño de los modelos base (1.5B-1.7B) y las tasas de bits indicadas, sí cabe en GPUs de consumo con 4-8 GB de VRAM, aunque el repositorio no lo confirma explícitamente.
- Opciones de despliegue: no se detallan en la información proporcionada. El repositorio referencia una implementación en Rust (`ospop`, publicada en crates.io) y el protocolo MCP, pero no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTT-Consolidate se completa en 10.4 segundos en una T4 (24 pasos LoRA). No se publican cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeetPedro/omnispherepop-grpo-lab (sobre Qwen3-1.7B) | 1.7B | No disponible | Ternaria 1.6-3.2 bpw con Any-Rate + Hadamard | Apache 2.0 | Repositorio HF con 0 descargas, 0.0 GB |
| Qwen/Qwen3-1.7B | 1.7B | No disponible | FP16/BF16 base | Apache 2.0 | Público en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible | FP16/BF16 base | Apache 2.0 | Público en HF |

No se dispone de datos de benchmarks de terceros ni de otros modelos cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados se limitan a 48 tareas Countdown deterministas y a un único modelo base (Qwen3-1.7B); no hay evidencia de generalización a otras tareas o modelos.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB: los pesos cuantizados podrían no estar publicados, por lo que la reproducibilidad depende de ejecutar el notebook o la implementación Rust.
- Sin SmoothQuant(α=0.5), incluso la configuración de 3.20 bpw colapsa a 0.0% de precisión; la técnica es sensible a la combinación exacta de transformaciones.
- La asignación de bits requiere medir la sensibilidad KL por capa, lo que añade un paso de calibración no trivial.
- Los resultados de compresión de deltas RLVR frente a SFT/TTT son opuestos y dependen del tipo de delta; aplicar la misma codificación a deltas de distinta naturaleza puede degradar la precisión.
- No se han publicado datos de sesgos, alucinación, cobertura de idiomas ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- Las referencias a arXiv (2611.34402, 2605.00649, 2611.02747, 2611.02104) y a fechas de 2026 no han podido verificarse en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PeetPedro/omnispherepop-grpo-lab
- Paper Any-Rate: https://huggingface.co/papers/2611.34402
- Implementación oficial Any-Rate: https://github.com/hoonki2002/Any-Rate
- Deep-dive OmniLLL Part 3: https://pocoo.vaked.dev/posts/2026-11-28-omnilll-part-3-sub-3-bit-rco-rlvr-vs-ttt-loopkit.html
- Dataset de benchmarks: https://huggingface.co/datasets/eightb/omnispherepop-benchmarks
- Notebook de Colab: https://huggingface.co/PeetPedro/omnispherepop-grpo-lab/blob/main/omnispherepop_grpo_colab.ipynb
- Implementación Omnispherepop v1.5.0: https://github.com/8b-is/omnispherepop
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
