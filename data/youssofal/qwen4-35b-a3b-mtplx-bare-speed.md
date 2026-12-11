# Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed

## Resumen

Qwen4-35B-A3B-MTPLX-Bare-Speed es un empaquetado cuantizado del modelo Qwen4-35B-A3B, un Mixture-of-Experts híbrido desarrollado por Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token. Lo publica Youssofal bajo licencia Apache 2.0 como parte de la familia MTPLX, un conjunto de packs optimizados para ejecutar el modelo localmente en Macs con Apple Silicon mediante la aplicación y CLI MTPLX 3.0, que incluye un motor de inferencia nativo en Metal.

El pack resuelve el problema de ejecutar un MoE de 35B en memoria unificada de Macs de gama alta sin degradar en exceso la calidad. Frente a los 113,65 GB del modelo BF16 original, este pack ocupa 22,92 GB de pesos (35,72 GB de descarga total, incluyendo una tabla n-gram de 12,80 GB), lo que lo hace viable en Macs de 36 GB o más. Mantiene la torre de visión intacta en BF16 completo y aplica una receta de cuantización mixta con rotación Hadamard y destilación consciente de cuantización.

El modelo base incorpora una ventana de contexto de 1M tokens, una tabla de memoria n-gram de 20B, una cabeza de borrador especulativa integrada y atención híbrida con Gated DeltaNet y Qwen Sparse Attention. Está orientado a programación, razonamiento y tareas multimodales de imagen-texto, con soporte declarado para arneses de agentes como Claude Code, Codex, OpenCode y Pi.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida (Gated DeltaNet + Qwen Sparse Attention) con torre de visión |
| Parámetros totales | 35B (según model card); 6.536.929.683 según safetensors del repo |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | 4-bit con rotación Hadamard y LUT no uniforme (grupo 32); capas sensibles en 8-bit; visión en BF16; variantes FP16 en packs hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35B parámetros totales y 3B activos por token. Combina capas de atención Gated DeltaNet con Qwen Sparse Attention, e incorpora una tabla de memoria n-gram de 20B, una cabeza de predicción multi-token (MTP) para decodificación especulativa y una torre de visión para entrada imagen-texto. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

El pack Bare Speed aplica una receta de cuantización específica para MoE: rotación Hadamard por bloques de 32 antes de una cuantización 4-bit con tabla de búsqueda no uniforme (tamaño de grupo 32), refinada con optimización de codebook por mínimos cuadrados alternados y destilación consciente de cuantización. Las tres capas de down-projection enrutadas más propensas a valores atípicos (capas 8, 11 y 28) se promueven a 8-bit, al igual que los expertos compartidos, las capas de atención, los routers y la cabeza de salida. Los embeddings de tokens y toda la torre de visión permanecen en BF16. La decodificación especulativa se apoya en DFlash2 (modo Lossless por defecto) y en un modo S-Mode opcional.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Programación y asistencia de código, con evaluación específica en sesiones de agente reales (Claude Code, Codex, OpenCode, Pi).
- Comprensión de imágenes: capturas de pantalla, mockups de UI y diagramas de arquitectura, con la torre de visión en BF16 completo.
- Predicción multi-token y decodificación especulativa integrada (DFlash2, modo Lossless y S-Mode).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: orientado a arneses de agentes de código según los tags y la model card.
- Capacidades multilingües: no disponible.
- Caché de prefijo cálida para acelerar el time-to-first-token en contextos largos.

## Casos de uso

- Asistencia de código en local sobre Mac: el pack está pensado para integrarse con Claude Code, Codex, OpenCode o Pi, ejecutando sesiones de agente multi-turno de hasta 32K-64K tokens con una tasa de acuerdo Top-1 del 96,6% frente a BF16 en 40 chats de coding reales.
- Desarrollo en Xcode con RAM compartida: con 22,92 GB de pesos cabe en Macs de 36 GB dejando memoria libre para Xcode, Docker y navegadores, lo que permite tener el modelo cargado mientras se compila.
- Análisis de capturas y diagramas: la torre de visión en BF16 permite procesar screenshots, mockups y diagramas de arquitectura directamente en la ruta rápida nativa, útil para revisión de UI o documentación técnica.
- Procesamiento de repositorios largos: la ventana de 1M tokens y la caché de prefijo (26K tokens de TTFT reducidos de 5,34 s a 0,35 s) permiten consultar bases de código extensas de forma iterativa.
- Prototipado de agentes autónomos en estación de trabajo: la decodificación de 203-296 tok/s en M5 Max/Ultra hace viable ejecutar bucles de agente con múltiples pasos sin depender de la nube.
- Inferencia privada y offline: al ejecutarse íntegramente en local sobre Apple Silicon, es adecuado para entornos con requisitos de confidencialidad donde no se puede enviar código a APIs externas.
- Investigación sobre cuantización de MoE: el pack publica métricas de KL divergence y Top-1 frente a BF16, sirviendo como referencia reproducible para estudiar el impacto de la cuantización mixta.

## Benchmarks y rendimiento

Calidad (KL divergence, menor es mejor; Top-1, mayor es mejor) medida contra el BF16 original:

| Pack | Pesos / descarga | 12K KL Lossless (Top-1) | 12K KL S-Mode | 40 chats coding KL (Lossless / S-Mode) | Visión |
|---|---:|---:|---:|---:|---|
| Upstream BF16 | 113,65 GB | 0,0000 (100,0%) | 0,0000 | 0,0000 | BF16 completo |
| Bare Speed (este pack) | 22,92 / 35,72 GB | 0,0379 (93,4%) | 0,0388 (93,1%) | 0,0182 / 0,0189 | BF16 completo |

Velocidad en MTPLX 3.0.0 (sampler oficial de Qwen 4, prompts fríos, sin límite de max_tokens):

| Pack | Modo | M5 Max decode | M5 Max prefill 4K (TTFT) | M5 Ultra decode | M5 Ultra código 4K | M5 Ultra prefill 4K (TTFT) |
|---|---|---:|---:|---:|---:|---:|
| Bare Speed | Default (Lossless DFlash2) | 203,4 tok/s | 5.599 tok/s (0,73 s) | 217,8 tok/s | 235,6 tok/s | 3.361 tok/s (1,38 s) |
| Bare Speed | S-Mode (opt-in) | 215,1 tok/s | 5.436 tok/s (0,75 s) | 296,5 tok/s | 237,2 tok/s | 9.256 tok/s (0,53 s) |

Datos adicionales en M5 Max: consumo de 0,207 J/tok en modo Lossless (0,184 J/tok en S-Mode), 138,8 tok/s en prompts de captura de pantalla del primer turno (187,8 tok/s en S-Mode) sin fallbacks de visión, y 156,9 tok/s sostenidos en una prueba térmica de 38,7K tokens.

## Requisitos de hardware

- VRAM/memoria unificada: 22,92 GB de pesos; 35,72 GB de descarga total incluyendo la tabla n-gram de 12,80 GB.
- Macs recomendados: 36 GB o más para este pack; M3, M4 y M5 en adelante. Para M1/M2 existe el pack hermano Bare Speed FP16.
- Alternativas de mayor precisión: Optimized Speed para Macs de 48 GB o más y Optimized Quality para 64 GB o más.
- GPU: exclusivamente Apple Silicon (motor Metal nativo de MTPLX 3.0); no se documenta soporte para GPU NVIDIA o AMD.
- Despliegue: aplicación MTPLX 3.0 y CLI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 203,4-215,1 tok/s en M5 Max y 217,8-296,5 tok/s en M5 Ultra según modo; prefill de 4K entre 3.361 y 9.256 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Bare-Speed | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face, app MTPLX | Cuantización 4-bit mixta para Apple Silicon |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | BF16, 113,65 GB, referencia de calidad |
| Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16 | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | Variante FP16 para M1/M2 |
| Qwen4-35B-A3B-MTPLX-Optimized-Speed | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | Mayor precisión para Macs de 48 GB+ |

## Limitaciones y advertencias

- Es un pack cuantizado: la KL divergence de 0,0379 y el Top-1 del 93,4% implican una degradación medible frente al BF16, mayor en S-Mode.
- El recuento de parámetros de safetensors (6.536.929.683) no coincide con los 35B declarados en la model card; conviene verificar el empaquetado antes de asumir capacidades.
- Dependencia total del ecosistema MTPLX y de Apple Silicon: no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- La model card no detalla idiomas soportados, composición del dataset ni proceso de alineación (RLHF/DPO) del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de sesgo.
- El soporte de tool calling y function calling no se confirma explícitamente en la información disponible.
- Las métricas de velocidad se midieron en M5 Max y M5 Ultra; el rendimiento en M3 o M4 será inferior y no se publica.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y del software MTPLX para uso comercial en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Pack Optimized Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Pack Optimized Quality: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Sitio de MTPLX: https://mtplx.com
