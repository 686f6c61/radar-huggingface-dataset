# verycoololiver/Tot-360M-Family

## Resumen

Tot-360M Family es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por Oliver en OB Studio, entrenado íntegramente desde inicialización aleatoria (from scratch) sobre instancias de Kaggle Cloud TPU v5e-8 y GPUs duales NVIDIA Tesla T4. Cuenta con 345.359.296 parámetros totales (314.639.296 sin embeddings) y utiliza su propio tokenizador BPE byte-level de 32.000 tokens, lo que lo diferencia de derivados fine-tuned de Qwen o Llama. La ventana de contexto es de 4.096 tokens, ampliada desde 1.024 en la cuarta ronda de entrenamiento.

El modelo se distribuye en formato GGUF con un layout de tensores compatible con Qwen3, de modo que funciona sin parches personalizados en llama.cpp, LM Studio, PocketPal AI (iOS y Android) y ChatterUI. Sus cuantizaciones Q4_K_M (241 MiB) y Q8_0 (351 MiB) permiten ejecutarlo en Raspberry Pi 4/5, móviles con menos de 420 MB de RAM y portátiles sin GPU dedicada. Es relevante ahora porque demuestra que un modelo entrenado desde cero, con financiación comunitaria y en hardware de bajo coste, puede alcanzar un despliegue totalmente offline en dispositivos de consumo.

La familia incluye múltiples checkpoints de preentrenamiento y un checkpoint post-entrenado (SFT v2, EN + código) con pérdida enmascarada, además de la variante Run 7 (b7) con soporte de inglés, coreano y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (layout GGUF compatible con Qwen3) |
| Parametros totales | 345.359.296 (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (ampliada desde 1.024 en Run 4) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | Inglés y coreano (EN + KO en Run 7; SFT v2 en EN + código) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only con 32 capas, dimensión oculta (`d_model`) de 960, MLP SwiGLU con dimensión intermedia de 2.560, 15 cabezas de consulta y 5 de clave/valor (GQA 3:1, `head_dim = 64`) con QK-Norm, codificación posicional RoPE (`theta = 10.000,0`) y normalización RMSNorm (`eps = 1e-6`). El vocabulario es de 32.000 tokens mediante BPE byte-level propio. Los embeddings de entrada y salida están atados.

El entrenamiento se realizó por etapas en público, desde inicialización aleatoria, con un total acumulado de aproximadamente 2.839 millones de tokens en la ronda Run 7. Las primeras rondas (Run 1 a Run 3 Part 2) usaron contexto de 1.024 tokens y pérdidas que descendieron de 4,74 a 2,00. La Run 4 amplió el contexto a 4.096 tokens con pérdida de 1,39 a 1,24, y la Run 5 (base 4K) alcanzó pérdida de 1,14 tras 1.800 millones de tokens. El post-entrenamiento SFT v2 (109.958 a 113.958 pasos) aplicó pérdida enmascarada sobre inglés y código. No se menciona uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano.
- Generación de código (el checkpoint SFT v2 incluye entrenamiento específico en código).
- Conversación multi-turno mediante plantilla de chat compatible con llama.cpp.
- Inferencia 100 % offline en dispositivos de consumo (móvil, Raspberry Pi, portátil).
- Ejecución con cuantizaciones Q4_K_M, Q8_0 y F16 sin parches de C++.
- Compatibilidad con LM Studio, PocketPal AI, ChatterUI y llama.cpp estándar.
- No se menciona soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente de código en portátil sin GPU: con el checkpoint SFT v2 en Q4_K_M (241 MiB) se puede integrar en llama.cpp o LM Studio para autocompletar y explicar funciones en Python, C o JavaScript sin conexión a red.
- Chatbot offline en móvil: PocketPal AI y ChatterUI ejecutan el modelo con menos de 420 MB de RAM en Android e iOS, adecuado para asistentes personales sin conexión.
- Demostración en Raspberry Pi 4 (4 GB): el autor mantiene una demo en navegador corriendo sobre una Pi 4, lo que sirve como escaparate de inferencia local en entornos educativos o de prototipado.
- Generación de texto en coreano: el checkpoint Run 7 (b7) está entrenado en EN + KO + código, útil para aplicaciones bilingües inglés-coreano en dispositivos sin red.
- Procesamiento de documentos cortos con contexto de 4.096 tokens: resúmenes, extracción de campos y clasificación de textos que caben en la ventana ampliada de Run 4/Run 5.
- Evaluación de arquitecturas desde cero: los checkpoints intermedios (Run 1 a Run 5) permiten estudiar curvas de pérdida y efectos de la ampliación de contexto en investigación educativa.
- Prototipado de aplicaciones de escritorio: la aplicación Tot Desktop AI Companion para Windows del mismo autor muestra un caso de integración local sin dependencias de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de pérdida y perplejidad por ronda de entrenamiento:

| Checkpoint | Pasos | Tokens acumulados | Contexto | Pérdida / PPL |
|---|---|---|---|---|
| Run 1 | 439 → 24.785 | 405.680.880 | 1.024 | 4,74 → 2,73 |
| Run 2 | 24.785 → 56.058 | 917.557.344 | 1.024 | 3,18 → 2,81 |
| Run 3 | 56.058 → 87.395 | 1.430.481.360 | 1.024 | 2,61 → 2,03 |
| Run 3 Part 2 (Irish-360M) | 87.395 → 95.816 | 1.568.316.288 | 1.024 | 2,20 → 2,00 |
| Run 4 (expansión 4K) | 95.816 → 101.591 | 1.662.910.788 | 4.096 | 1,39 → 1,24 |
| Run 5 (4K base) | 101.591 → 109.958 | 1.799.962.248 | 4.096 | 1,38 → 1,14 |
| SFT v2 (EN + código) | 109.958 → 113.958 | 1.865.482.248 | 4.096 | 2,64 → 1,14 (enmascarada) |
| Run 7 (b7, EN + KO + código) | no disponible | 2.839.000.000 | 4.096 | 18,50 PPL combinada |

## Requisitos de hardware

- VRAM/RAM para inferencia: 241 MiB en Q4_K_M, 351 MiB en Q8_0; el checkpoint F16 requiere aproximadamente el doble que Q8_0 (no se indica cifra exacta).
- En móvil: menos de 420 MB de RAM en PocketPal AI o ChatterUI (Android e iOS).
- Raspberry Pi 4 (4 GB) y Pi 5 (4 GB u 8 GB): ejecución verificada por el autor con demo en navegador sobre Pi 4.
- Portátiles Windows, macOS y Linux sin GPU dedicada: ejecución en CPU documentada por el autor.
- GPU recomendadas: no se especifican; el entrenamiento usó TPU v5e-8 y Tesla T4, pero no hay datos de inferencia en GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), LM Studio, PocketPal AI, ChatterUI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Por tamaño (345 M de parámetros) y enfoque (entrenamiento desde cero con GGUF para dispositivos de consumo), podría compararse con modelos pequeños de la familia Qwen o SmolLM, pero no hay cifras publicadas en la ficha que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de 345 M de parámetros: capacidad de razonamiento y conocimiento factual muy limitada en comparación con modelos de miles de millones de parámetros.
- Ventana de contexto de 4.096 tokens: insuficiente para documentos largos o conversaciones extensas.
- Idiomas limitados a inglés y coreano; no se menciona soporte de español ni de otros idiomas.
- Riesgo de alucinación elevado por tamaño y volumen de entrenamiento (aproximadamente 2.839 millones de tokens en Run 7).
- El checkpoint SFT v2 está orientado a inglés y código; el soporte de coreano aparece en Run 7, que es un checkpoint de preentrenamiento, no post-entrenado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- El recuento de parámetros figura como no verificado en la información de Hugging Face.
- La evaluación se limita a pérdida y perplejidad; no hay benchmarks estándar que validen calidad en tareas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/verycoololiver/Tot-360M-Family
- Sitio del proyecto (OB Studio): https://obstudio.org/
- Especificación técnica y curva de pérdida: https://obstudio.org/tot-360m/
- Demo en navegador sobre Raspberry Pi 4: https://obstudio.org/tot-360m/demo/
- Tot Desktop AI Companion para Windows: https://obstudio.org/tools/tot/
- Drift Privacy-First AI Browser: https://obstudio.org/tools/drift/
- Checkpoints Run 3 Part 2: https://huggingface.co/verycoololiver/Tot-360M-Family/tree/main/run3_part2_1568m
- Checkpoints Run 4 (instruct 4K): https://huggingface.co/verycoololiver/Tot-360M-Family/tree/main/run4_instruct_4k
- Checkpoints Run 7 (b7, 2.839M): https://huggingface.co/verycoololiver/Tot-360M-Family/tree/main/run7_2839m
- Informe de evaluación Run 7: https://huggingface.co/verycoololiver/Tot-360M-Family/blob/main/run7_2839m/eval_report.md
- Discusión sobre nombres de ficheros GGUF: https://huggingface.co/verycoololiver/Tot-360M-Family/discussions/1
