# rohanarun/Super-1-Compact-Spline

## Resumen

Super-1 Compact-Spline es una propuesta de investigación de `rohanarun` que sustituye las matrices densas de las capas MLP de un transformer tipo `modded-nanogpt` por pesos de función: splines lineales por tramos de soporte compacto con dos nudos adyacentes por capa y escalado bilateral de coordenadas (`W_eff = diag(gamma_in) @ (w0 * B[k0] + w1 * B[k1]) @ diag(gamma_out)`). El objetivo es reducir parámetros no-embedding manteniendo la calidad de validación, y el autor reporta una mejora de la perplejidad con un 13,4 % menos de parámetros de tronco frente a su control denso modded-nanogpt de 124M.

El modelo se entrena desde cero sobre `HuggingFaceFW/fineweb` (FineWeb-10B, una sola época sin repetición) con el stack de modded-nanogpt: RMSNorm, QK-Norm, RoPE, activación ReLU², Value Residual `v0`, skip `x0` con `lambdas`, logit softcap 30.0 y optimizador Muon junto a AdamW. La variante publicada es de escala pequeña: `super1_112M_L16_k11` (16 capas, 112,2M parámetros totales, 73,5M de tronco) entrenada con 100M tokens, y una familia de ablaciones alrededor de 18–19M parámetros.

Su relevancia es metodológica más que práctica: documenta la cura del colapso de base global de B-splines (`mean_basis_abs_cos` de 0,924 a 0,026), cuantifica la ganancia con 3 semillas emparejadas y publica un control negativo donde la variante densa gana cuando se añaden short-conv causal y skips U-Net. No es un modelo listo para producción: el repositorio pesa 0,0 GB, no incluye pipeline declarado ni idiomas soportados, y las capacidades se limitan a modelado de lenguaje autorregresivo en inglés.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (stack modded-nanogpt: RMSNorm, QK-Norm, RoPE, ReLU², Value Residual `v0`, skip `x0` con `lambdas`, logit softcap 30.0) con MLP de pesos de función `CompactSplineLinear` (spline lineal de soporte compacto con 2 nudos adyacentes y escalado bilateral por capa) |
| Parámetros totales | 112,2M (checkpoint `super1_112M_L16_k11`, `d=768`, 16 capas) |
| Parámetros activos | No aplica (no es MoE). Parámetros de tronco: 73,5M; 112,2M incluye embeddings y cabezal |
| Longitud de contexto | 1024 tokens en el entrenamiento principal de 124M/100M tokens (prefijo de BPE). Ventana SWA de 256 tokens en la variante Unified Super-1; evaluaciones de contexto largo a 2K y 4K |
| Tipos de cuantización | No disponible (el checkpoint publicado está en BF16) |
| Idiomas soportados | No disponible declarado; el entrenamiento usa FineWeb (predominantemente inglés) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (BF16, `model.safetensors`, 425,48 MB) + `config.json`; código de modelado en `modeling_super1.py` (PyTorch) |

## Arquitectura y entrenamiento

El núcleo técnico es `CompactSplineLinear`. En lugar de una matriz densa `W` por capa MLP, cada capa aprende dos pesos (`w0`, `w1`) que ponderan dos funciones de base B-spline adyacentes de soporte compacto, y aplica escalado de coordenadas bilateral (`gamma_in`, `gamma_out`) antes y después. El peso efectivo se precontrae una vez por capa, por lo que no añade FLOPs extra por token en inferencia. La restricción a dos nudos adyacentes evita el colapso de base global que ocurre cuando todos los nudos comparten soporte: el autor reporta `mean_basis_abs_cos` de 0,924 a 0,026 sin penalización de ortogonalidad. El resto del bloque sigue el recetario modded-nanogpt (RMSNorm, QK-Norm, RoPE, ReLU², Value Residual, skip `x0`, logit softcap 30.0) y se entrena con Muon más AdamW.

El entrenamiento es de una sola época y sin repetición sobre FineWeb-10B: 100M tokens para la comprobación de 112M/124M (`d=768`, secuencia 1024, 3 semillas: 73, 137 y 191, en L4 y A100-80GB) y 1,02M–3,28M tokens para las ablaciones de 18,3M parámetros (`d=256`, secuencia 512 y evaluaciones a 2K/4K). Una variante adicional, Unified Super-1, combina los MLP spline con atención de ventana deslizante (`W=256`) y un estado recurrente jerárquico de tres escalas (`h_fast → h_seg → h_doc`) implementado con EMA causal FFT exacta en FP32, lo que da un estado persistente constante de 2,89 MB. No se reporta RLHF, DPO ni ajuste por instrucciones: son modelos preentrenados de investigación.

## Capacidades

- Modelado de lenguaje autorregresivo: predicción del siguiente token y generación de texto a partir de prefijos, en el rango de escala de 18M a 112M parámetros.
- Comprensión de contexto corto: hasta 1024 tokens en el checkpoint principal; evaluaciones de hasta 4K tokens en la configuración Unified Super-1 con SWA-256.
- Estado recurrente persistente en la variante Unified (jerarquía de tres escalas con estado de 2,89 MB constante, independiente de la longitud de la secuencia).
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes, razonamiento multi-paso, modo de pensamiento ni uso de etiquetas think.
- No se reporta capacitación multilingüe, visión, audio ni capacidades multimodales.
- No se reporta ajuste de instrucciones ni alineación: el uso esperado es evaluación de perplejidad y continuation de texto, no chat.

## Casos de uso

- Investigación sobre parametrizaciones alternativas de pesos: reproducir la comparación frente a modded-nanogpt y medir perplejidad con el mismo pipeline de FineWeb-10B, útil para estudiar reducción de parámetros no-embedding.
- Pruebas de hipótesis sobre colapso de base en B-splines: usar la métrica de coseno medio de bases (`0,924` frente a `0,026`) como instrumento de diagnóstico en experimentos propios de crédito de parámetros.
- Estudio de atención con ventana deslizante y estado jerárquico: la variante Unified permite medir el coste cognitivo (nats de validación) de sustituir atención completa por SWA-256 más estado recurrente, bajo memoria persistente constante.
- Análisis de eficiencia en inferencia de larga longitud: con 2,89 MB de estado persistente fijo, sirve como banco de pruebas para medir la ventaja de memoria frente a un KV cache clásico a 4K, 32K y 100K tokens.
- Docencia y prototipado de optimizadores: el repo expone configuraciones pequeñas (18,3M parámetros, `d=256`, secuencia 512) entrenables en una L4 en 1–3 millones de tokens para validar Muon más AdamW con ablaciones controladas.
- Evaluación de robustez de diseños con control negativo: reproducir el resultado donde la variante densa con short-conv causal (`k=4`) y skips U-Net supera al modelo spline (`5,8865` frente a `5,8989` Test CE), lo que ayuda a calibrar cuándo la parametrización compacta deja de compensar.
- Generación de texto continuativo de baja latencia en hardware modesto: un modelo de 112M en BF16 (425 MB de pesos) cabe en tarjetas de 8–16 GB para experimentos locales de continuación de prefijos de hasta 1024 tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor (FineWeb-10B, 1 época sin repetición, CE = entropía cruzada; menor es mejor):

| Estudio | Modelo | Parámetros totales / tronco | Val CE | Test CE | Notas |
|---|---|---|---:|---:|---|
| 124M, 100M tokens (`d=768`, seq 1024, 3 semillas) | `sota_124M_L12` (12L denso) | 123,6M / 84,9M | 3,9040 | 3,8775 | 151K–157K tok/s en A100 |
| 124M, 100M tokens (control denso igual profundidad, 3 semillas) | `sota_112M_L16_pmatch` (16L denso) | 112,2M / 73,5M | 3,9053 | 3,8795 | La profundidad por sí sola no aporta |
| 124M, 100M tokens (Super-1, 3 semillas) | `super1_112M_L16_k11` (16L, K=11) | 112,2M / 73,5M (−13,4 % tronco) | 3,8810 | 3,8559 | 3/3 victorias emparejadas (−0,023 / −0,022); `|cos|`=0,026 |
| ~19M, 1,02M tokens (`d=256`, seq 512, 3 semillas) | `super1_compact_L11_k7` vs. denso 8L/11L | 18,3M / 5,43M (−13,7 % vs. 8L) | 6,4969 | 6,3238 | 3/3 victorias frente a ambos baselines |
| ~19M, 3,07M tokens (`d=256`, seq 512, seed 73) | `super1_compact_L11_k7` vs. denso 8L/11L | 18,3M / 5,43M | 6,0060 | 5,8641 | Margen −0,077 nats vs. 8L |
| Contexto largo 2K / 4K (`d=256`, 3,28M tokens, L4) | `super1_L11_k7` vs. denso 8L/11L | 18,3M / 5,43M | 6,2288 / 6,3106 | 6,0951 / 6,1701 | Gana a ambos y es más rápido que el 11L denso |
| Unified Super-1 a 4K, 3 semillas (A100-80GB, `d=256`, 3,28M tokens) | Unified vs. control denso SWA-256 8L | 5,51M tronco (−12,4 % vs. 8L) | 6,0319 | 5,9005 | −0,0588 Val / −0,0570 Test frente al control (control: 6,0907 / 5,9575) |
| Ablación sin jerarquía (SWA-256 spline) | Unified sin jerarquía | 5,51M tronco | 6,0451 | 5,9155 | La jerarquía aporta −0,0132 / −0,0150 |
| Control negativo con short-conv causal `k=4` + skips U-Net (3 semillas) | Denso 11L vs. `super1_L11_k7` | No disponible | No disponible | 5,8865 (denso) / 5,8989 (spline) | El denso gana ~0,012 nats en este setting |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint `super1_112M_L16_k11` en BF16 pesa 425,48 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 4–8 GB de VRAM considerando activaciones y KV cache; la variante Unified con estado persistente de 2,89 MB es aún menos exigente en memoria a secuencias largas.
- GPU recomendadas: el autor emplea A100-80GB y L4 para los entrenamientos; para inferencia son suficientes RTX 3060/4060 (8 GB) o superiores. En A100 el baseline de 123,6M reporta 151K–157K tokens/s.
- Caben en GPU de consumo: sí, todas las variantes publicadas (18,3M–112,2M parámetros). La configuración Unified (`d=256`, 11 capas) es de escala de tarjeta doméstica.
- Opciones de despliegue: el modelo se publica como código PyTorch (`modeling_super1.py` con `Super1Config` y `Super1LM`), no como paquete de inferencia estándar; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no hay ruta directa a llama.cpp/Ollama sin conversión propia.
- Latencia y throughput: 151K–157K tokens/s en A100 para el modelo denso de 123,6M; para el checkpoint Super-1 no se publica una cifra directa, aunque el autor indica que el spline precontraído no añade FLOPs por token y que en 2K/4K es más rápido que un denso de 11 capas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros totales / tronco | Contexto | Val CE / Test CE (FineWeb-10B, 100M tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `super1_112M_L16_k11` | Transformer + splines de soporte compacto | 112,2M / 73,5M | 1024 (entrenamiento) | 3,8810 / 3,8559 | MIT | Checkpoint BF16 en HF + código en GitHub |
| `sota_112M_L16_pmatch` (control denso) | Transformer denso 16L | 112,2M / 73,5M | 1024 | 3,9053 / 3,8795 | No disponible | Referencia del autor, no publicada como modelo independiente |
| `sota_124M_L12` (control denso) | Transformer denso 12L | 123,6M / 84,9M | 1024 | 3,9040 / 3,8775 | No disponible | Referencia del autor |
| Unified Super-1 (3 escalas + SWA-256) | Transformer + splines + estado recurrente jerárquico | 5,51M de tronco (escala ~18M) | Evaluado a 4K | 6,0319 / 5,9005 (a 4K, 3,28M tokens) | MIT | Código en el repo del autor, sin checkpoint publicado |

Alternativas externas de la misma categoría, como Pythia-160M, GPT-Neo-125M o SmolLM2-135M, no aparecen en la información proporcionada y no se pueden comparar con datos verificados aquí: comparativa con modelos de terceros no disponible.

## Limitaciones y advertencias

- Escala muy limitada: el checkpoint publicado se entrena con 100M tokens; el propio autor indica que escalar a 500M–1B+ tokens y a entrenamiento multi-GPU de escala 1B es trabajo futuro. No es utilizable como modelo generalista.
- Sin ajuste de instrucciones ni alineación: no incorpora RLHF, DPO ni datos de conversación, por lo que no sirve como chatbot ni como asistente.
- Riesgo de alucinación y baja calidad factual: con 100M tokens de FineWeb y sin preentrenamiento posterior, la cobertura de conocimiento es mínima y las continuaciones pueden ser incoherentes más allá de contextos cortos.
- Sesgos: no hay documentación de evaluación de sesgos, toxicidad o evaluación de seguridad; FineWeb es un corpus web filtrado pero sujeto a los sesgos de su origen.
- Idioma: no se declaran idiomas soportados; el entrenamiento con FineWeb es mayoritariamente en inglés, por lo que el rendimiento en castellano no está evaluado y se espera deficiente.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero no se publica ninguna garantía ni evaluación de seguridad; el usuario asume el riesgo de uso en producción.
- Control negativo documentado: cuando se añaden short-conv causal (`k=4`) y skips U-Net, el denso de 11 capas supera al modelo spline en ~0,012 nats, así que la ventaja de la parametrización no es universal.
- Ficha incompleta en el repositorio: el tamaño del repo es de 0,0 GB y no hay pipeline declarado, cuantizaciones publicadas ni idiomas; el checkpoint y el código de modelado deben obtenerse de los enlaces del autor.
- Sin pruebas de contexto largo más allá de 4K tokens en los experimentos reportados; no hay validación de comportamiento a 8K, 16K o más.
- No hay garantía de reproducibilidad completa: solo se publica un checkpoint (`seed=137`), no las 3 semillas reportadas en las tablas.

## Enlaces

- Hugging Face: https://huggingface.co/rohanarun/Super-1-Compact-Spline
- Código y evidencias completas (GitHub): https://github.com/rohanarun/Super-1
- Paper (PDF referenciado en la model card): `super1_compact_spline.pdf` en el repositorio Hugging Face del modelo
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
