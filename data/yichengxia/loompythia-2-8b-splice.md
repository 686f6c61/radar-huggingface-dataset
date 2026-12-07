# YichengXia/LoomPythia-2.8B-Splice

## Resumen

LoomPythia-2.8B-Splice es un modelo de lenguaje de 2.800 millones de parámetros publicado por YichengXia como primera entrega de la serie Splice, una línea de investigación centrada en componer mecanismos de compresión de caché KV sobre arquitecturas existentes. El modelo parte de Caiyun-AI/LoomPythia-2.8B y sustituye la caché KV global cuadrática por un esquema de compresión basado en Tensor Product Attention (TPA) con bloques recurrentes de tamaño 128, logrando una compresión de 16,65x respecto a una caché MHA completa.

La relevancia del modelo reside en que demuestra que es posible recortar drásticamente el coste de memoria de la caché KV en inferencia de contexto largo sin sacrificar de forma significativa la calidad: recupera el 98,8% de la pérdida media en cuatro dominios respecto al modelo base completo a T=2048. La adaptación se realizó mediante cirugía arquitectónica y preentrenamiento continuado de solo 30 millones de tokens, un presupuesto muy reducido en comparación con los reentrenamientos habituales.

El modelo está pensado para investigación en eficiencia de atención y despliegue de contextos largos con memoria limitada, no como un asistente de propósito general. Su licencia Apache 2.0 y sus kernels Triton fusionados facilitan la experimentación, aunque su ventana de contexto efectiva y su entrenamiento exclusivamente en inglés limitan su uso en producción multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con trunk recurrente (28 capas) + coda (4 capas), atención local SWA-128 y atención global TPA con compresión KV de rango 16 |
| Parametros totales | 2.800.107.908 (2.775,3M base + 24,92M del LoomTPAGlobalKVWriter) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado a T=2048; evaluación realizada a T=1024 y T=2048; sin contexto máximo declarado |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo mantiene la estructura de LoomPythia: 32 capas con dimensión D=2560, 32 cabezas (n=32), dimensión por cabeza d=80, r_dim=20 y d_k=64. La atención local es una sliding window attention estrictamente causal de 128 tokens (W=128) con MHA de 32 cabezas y caché deslizante O(1) de 127 tokens. La atención global (para posiciones s <= t-128) usa GQA con ratio 4:1 (H_kv=8) y softmax conjunto, con una permutación de cabezas por capa basada en clustering de similitud 2-opt.

La innovación principal es el LoomTPAGlobalKVWriter, un módulo de rango 16 (R_K = R_V = 16) añadido tras la capa 28 del trunk, que lee factores KV globales compactos directamente de la memoria matricial M_trunk sin rotación adicional. Esto se apoya en que las 1.024 cabezas del modelo leen de una matriz por token M_t [64, 80], donde el 96,5% de la varianza de valores entre capas se concentra en M_trunk. El resultado son 11.072 floats por token en las 32 capas frente a 184.320 de una MHA completa. El pipeline de entrenamiento consta de cuatro fases: warmup de destilación KV (200 pasos), warmup recurrente con backbone congelado (164K tokens), alineación de atención con LoRA (655K tokens) y preentrenamiento continuado puro NTP (20M tokens) más cooldown WSD (10M tokens) a T=2048 sobre ClimbMix, FineMath-3+, CodeParrot-clean y Cosmopedia-v2, con LR diferencial de 1,5e-4 para atención/Loom/TPA y 3,0e-5 para FFN/embed/LM. El entrenamiento completo requirió 86,9 minutos en una H100 80GB spot.

## Capacidades

- Generación de texto autoregresiva en inglés con next-token prediction puro.
- Razonamiento y modelado de lenguaje de dominio general (ClimbMix, Cosmopedia-v2).
- Matemáticas (evaluado sobre FineMath-3+).
- Generación de código (evaluado sobre CodeParrot-clean).
- Recuperación en contexto largo: passkey retrieval con 100% de acierto a T=1024 y 93,8% a T=2048.
- Tres modos de caché de decodificación (factors, partial, expanded) con logits equivalentes.
- Kernel Triton fusionado de decodificación (Split-K Tensor-Core SRAM) para GPU.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Investigación en compresión de caché KV: el modelo sirve como banco de pruebas para medir el impacto de reducir la caché global 16,65x sobre la calidad, comparando los modos factors, partial y expanded con logits idénticos.
- Despliegue de contexto largo con memoria limitada: con 22,1 KB/token en modo factors frente a 92,2 KB/token en modo expanded, permite servir lotes mayores o secuencias más largas en la misma GPU.
- Recuperación de información en documentos largos: el 93,8% de acierto en passkey a T=2048 lo hace adecuado para tareas de localización de claves en contextos de hasta 2.048 tokens.
- Generación de código en pipelines de evaluación: su pérdida de 0,9344 en CodeParrot-clean (PPL 2,55) permite usarlo como modelo de referencia en tareas de completado de código en inglés.
- Razonamiento matemático de referencia: con pérdida 1,7898 en FineMath-3+ (PPL 5,99) sirve para experimentos de destilación o comparación de esquemas de atención en dominios matemáticos.
- Benchmarking de kernels: el kernel Triton fusionado, que iguala a MHA a partir de B*T=4096 y es 1,56x-1,76x más rápido en B=1, T=8192, permite validar implementaciones de decodificación eficiente en GPUs L4 o superiores.
- Estudio de cirugía arquitectónica: la receta de cuatro fases con solo 30M tokens de preentrenamiento continuado es replicable para adaptar otros modelos con memoria matricial a esquemas de compresión KV.

## Benchmarks y rendimiento

| Benchmark (t >= 128) | LoomPythia-2.8B completo (1x KV) | SWA-128 (0 global KV) | LoomPythia-2.8B-Splice (16,65x KV) | Brecha recuperada |
|---|---:|---:|---:|---:|
| ClimbMix (T=2048, n=40) | 2,0929 | 2,3594 | 2,1226 (PPL 8,35) | 88,9% |
| FineMath-3+ (T=2048, n=40) | 1,7449 | 2,1345 | 1,7898 (PPL 5,99) | 88,5% |
| CodeParrot-clean (T=2048, n=40) | 0,8746 | 1,1797 | 0,9344 (PPL 2,55) | 80,4% |
| Cosmopedia-v2 (T=2048, n=40) | 1,4464 | 1,7444 | 1,3267 (PPL 3,77) | 140,2% |
| Media 4 dominios (T=2048) | 1,5397 | 1,8545 | 1,5434 (PPL 4,68) | 98,8% |
| ClimbMix (T=1024, n=64) | 2,2665 | 2,4476 | 2,3195 (PPL 10,17) | 70,5% |
| Passkey retrieval (T=1024, n=32) | 100,0% (NLL 0,123) | 0,0% (NLL 8,791) | 100,0% (NLL 0,101) | no aplica |
| Passkey retrieval (T=2048, n=32) | 100,0% (NLL 0,135) | 0,0% (NLL 9,171) | 93,8% (NLL 0,267) | no aplica |

En decodificación sobre NVIDIA L4 (bf16), el kernel Triton fusionado iguala a la MHA base a partir de B*T=4096 y es 1,56x-1,76x más rápido en B=1, T=8192 y en B=8, T=1024-4096, con 10x-17x menos VRAM de caché KV.

## Requisitos de hardware

- VRAM para pesos en BF16: aproximadamente 5,6 GB (2.800M parámetros a 2 bytes), más overhead de activaciones y caché.
- VRAM de caché KV global: 22,1 KB/token en modo factors, 41,1/60,1/79,1 KB/token en modo partial con k=8/16/24, y 92,2 KB/token en modo expanded.
- GPU recomendadas: H100 80GB para entrenamiento (el modelo se entrenó en 86,9 minutos en una H100 spot); L4 para decodificación con kernel Triton; A100 y RTX 4090 no están documentadas en la información disponible.
- Cabe en GPU de consumo: con 5,6 GB de pesos en BF16 y caché factors de 22,1 KB/token, es viable en GPUs consumer con 8-12 GB de VRAM para contextos moderados; el modo expanded a T=2048 requiere unos 0,19 GB adicionales de caché.
- Opciones de despliegue: transformers con trust_remote_code=True (soporte oficial); vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no se publican cifras absolutas de latencia; solo los ratios relativos frente a MHA base en L4 (1,56x-1,76x de aceleración en los escenarios indicados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Compresión KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomPythia-2.8B-Splice | 2.800M | T=2048 (entrenamiento) | 16,65x | Apache 2.0 | Hugging Face |
| Caiyun-AI/LoomPythia-2.8B (base) | 2.775M | T=2048 | 1x (MHA completa) | no disponible en la información | Hugging Face |
| SWA-128 (variante sin KV global) | 2.800M | T=2048 | 0x (sin global) | no disponible en la información | Referencia interna del paper |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (por ejemplo, Pythia o variantes con atención lineal) en la información proporcionada, por lo que la comparación se limita a las tres configuraciones evaluadas en la model card.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza calidad en otros idiomas.
- Contexto de entrenamiento limitado a T=2048; el comportamiento más allá de esa longitud no está validado y el passkey retrieval cae del 100% al 93,8% entre T=1024 y T=2048.
- Riesgo de alucinación inherente a un modelo base de 2.800M sin ajuste por preferencias (no se menciona RLHF ni DPO).
- Es un modelo de investigación: no se reportan evaluaciones de sesgo, toxicidad ni seguridad.
- El uso de trust_remote_code=True implica ejecutar código personalizado del repositorio; revisar antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Caiyun-AI/LoomPythia-2.8B debe verificarse por separado.
- El modo expanded consume 4,17x más RAM de caché que factors; elegir el modo según el presupuesto de memoria.
- No soporta tool calling, agentes, visión ni audio, lo que limita su uso en pipelines de agentes.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/YichengXia/LoomPythia-2.8B-Splice
- Modelo base: https://huggingface.co/Caiyun-AI/LoomPythia-2.8B
- Repositorio de código, cirugía y kernels: https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice
- Informe técnico: TECHNICAL_REPORT.md (referenciado en el repositorio)
- Papers citados en los tags: arxiv:2611.30634, arxiv:2501.06425, arxiv:2604.21215, arxiv:2405.05254, arxiv:2602.03560, arxiv:2609.26368 (no se dispone de los títulos en la información proporcionada)
