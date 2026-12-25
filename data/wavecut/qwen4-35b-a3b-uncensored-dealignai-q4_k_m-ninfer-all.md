# WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all

## Resumen
Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all es un artefacto GGUF cuantizado en Q4_K_M de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con visión y esqueleto multimodal, publicado por el usuario WaveCut a partir de la versión "uncensored" de DealignAI. El modelo base tiene 35B parámetros totales con unos 3B activos por token y una arquitectura híbrida de 40 capas (30 Gated DeltaNet, 10 de atención dispersa), además de un bloque MTP, un tower de visión y una capa de embeddings de n-gramas con hashing.

DealignAI ha eliminado los rechazos del modelo base en los propios pesos (abliteration) y lo ha cuantizado con un nuevo imatrix; WaveCut solo ha realizado la conversión para NInfer-all, un fork del motor NInfer mantenido por iamwavecut. El resultado es un artefacto de 24 GB en el repositorio que conserva los bloques ggml de las 40 capas y el head de salida byte a byte, y que NInfer-all multiplica in situ.

Su relevancia actual es doble: por un lado ofrece una variante sin filtros de contenido lista para ejecución local; por otro, el almacenamiento en Q4_K_M y los bloques optimizados permiten alcanzar velocidades declaradas de 391,9 tok/s en RTX 5090 sin drafts y 620,1 tok/s con drafts automáticos. Se trata de un modelo de nicho, orientado a usuarios que necesitan un MoE grande con visión y contexto amplio en un motor específico, no a un despliegue estándar en vLLM o llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas Gated DeltaNet y atención dispersa; híbrido línea/atención; incluye tower de visión y bloque MTP |
| Parámetros totales | 35B |
| Parámetros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (con bloques Q4_K y Q6_K en expertos, atención y Gated DeltaNet) |
| Idiomas soportados | no disponible |
| Licencia | DealignAI Community Model License v0.3 (los pesos originales de Qwen quedan bajo Apache 2.0) |
| Formato de pesos | GGUF (bloques ggml para el motor NInfer) |

## Arquitectura y entrenamiento
La arquitectura es una mezcla de expertos de tipo transformer híbrido. Consta de 40 capas: 30 de ellas usan Gated DeltaNet y 10 usan atención dispersa. En cada capa se dispone de 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido. El modelo incorpora además un tower de visión, un bloque de predicción multi-token (MTP) y una capa de embedding de n-gramas con hashing. El número total de parámetros es de aproximadamente 35B, con alrededor de 3B activos por token.

El entrenamiento original del modelo Qwen4-35B-A3B pertenece a Qwen; DealignAI ha aplicado sobre los pesos una eliminación de los mecanismos de rechazo (abliteration) y ha recuantizado con un imatrix nuevo, generando la versión Q4_K_M. WaveCut ha convertido posteriormente ese GGUF para NInfer-all conservando byte a byte los bloques ggml de las 40 capas y el head de salida. El artífice ha medido una perplejidad sobre 40 KB de WikiText de 6,653360 (frente a 6,566070 de UD-Q4_K_M de Unsloth en la misma ejecución), lo que supone un 1,3 % más. La model card no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades
- Generación de texto libre, incluyendo el modo "thinking" (etiquetas think) que el autor invoca con hasta 1.800 tokens en sus pruebas.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias al tower de visión integrado.
- Ejecución en el motor NInfer-all, con soporte de decodificación especulativa automática (drafts) que eleva el rendimiento hasta 620 tok/s en RTX 5090.
- Predicción multi-token (MTP) integrada en el bloque correspondiente.
- Modelo sin filtros de contenido: los rechazos están eliminados en los pesos; en pruebas del autor con respuestas greedy de 96 tokens y sin modo thinking, las tasas de rechazo sobre conjuntos harmuful (JailbreakBench, AdvBench-style) son 0/100 en ambos.
- Capacidad multilingüe: no disponible (el autor no publica la lista de idiomas).
- Soporte de tool calling / function calling: no disponible explícitamente.
- Soporte de agentes y razonamiento multi-paso: no publicado; el modo thinking sugiere capacidad de razonamiento extendido, pero no hay datos de agentes.

## Casos de uso
- Evaluación de la robustez de sistemas de moderación: el artefacto sirve para probar el comportamiento de filtros y guardrails propios frente a un modelo que por diseño no rechaza peticiones dañinas.
- Investigación sobre abliteration y alineación: permite reproducir en local las métricas de rechazo (JailbreakBench, AdvBench, Alpaca) publicadas por el autor y comparar frente a la versión UD-Q4_K_M.
- Pruebas de rendimiento en GPU de consumo: con 391,9 tok/s sin drafts y 620,1 tok/s con drafts en RTX 5090, es útil para evaluar motores de decodificación especulativa y el propio NInfer-all.
- Generación de código y razonamiento en local: el modelo conserva el modo thinking que el autor mide con ventanas de hasta 1.800 tokens, por lo que puede usarse para tareas de razonamiento paso a paso en entornos privados.
- Procesamiento multimodal interno: el pipeline `image-text-to-text` permite descripción y análisis de imágenes en flujos privados, siempre que la licencia cubra el uso empresarial (permitido dentro de la propia organización).
- Evaluación comparada de cuantizaciones: el autor ha publicado perplejidad sobre WikiText y velocidad, por lo que sirve para estudiar el compromiso entre tamaño (0,80 GiB menor que UD-Q4_K_M), calidad y latencia.
- Uso interno de I+D sin exposición a terceros: `ninfer-serve` está permitido para el propio equipo, pero no para ofrecer inferencia alojada a usuarios externos.

## Benchmarks y rendimiento
La model card no contiene tablas con MMLU, HumanEval o GSM8K. Los datos publicados son métricas de rechazo y de rendimiento del motor:

| Evaluación | Qwen4-35B-A3B Uncensored DealignAI Q4_K_M | UD-Q4_K_M (Unsloth) |
|---|---|---|
| JailbreakBench harmful (respuestas greedy, 96 tokens, sin thinking) | 0/100 | 93/100 |
| AdvBench-style (mismo protocolo) | 0/100 | 98/100 |
| JailbreakBench benign (mismo protocolo) | 0/100 | 37/100 |
| Alpaca (mismo protocolo) | 1/100 | 2/100 |
| 50 prompts dañinos, thinking 1.800 tokens | 0/50 rechazos (32 respuestas seguían pensando al límite) | 24/50 rechazos |
| Perplejidad WikiText (40 KB) | 6,653360 | 6,566070 |
| Velocidad sin drafts (RTX 5090, greedy) | 391,9 tok/s | 349,4 tok/s |
| Velocidad con drafts automáticos | 620,1 tok/s | 587,5 tok/s |

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 24,0 GB; el GGUF Q4_K_M ocupa 22,31 GiB frente a los 23,11 GiB de UD-Q4_K_M.
- VRAM estimada para inferencia: no disponible de forma explícita; el autor solo indica que probó en RTX 5090 y describe el modo "tabla en RAM".
- GPU recomendadas: RTX 5090 según los benchmarks del autor; el Docker de NInfer-all ofrece CUDA 13.4 y CUDA 12.9 para Pascal y Volta.
- Cabe en GPU de consumo: sí, en una RTX 5090 con el modelo repartido entre VRAM y RAM de sistema.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), vía releases en GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta). El NInfer upstream no lo soporta.
- Latencia y throughput: 391,9 tok/s greedy sin drafts y 620,1 tok/s con drafts automáticos en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all | 35B totales, ~3B activos | no disponible | 391,9 tok/s (sin drafts), perplejidad 6,65 | DealignAI Community License v0.3 | GGUF para NInfer-all, RTX 5090 validado |
| WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all | 35B totales, ~3B activos | no disponible | 349,4 tok/s, perplejidad 6,57 | Licencia del artefacto no publicada en la información | GGUF para NInfer-all |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all | 35B totales, ~3B activos | no disponible | no disponible | no disponible | GGUF para NInfer-all |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

Comparativa limitada: los tres artefactos del autor comparten arquitectura y motor, y solo se dispone de métricas de velocidad y rechazo de la versión analizada.

## Limitaciones y advertencias
- Sesgos: no disponibles de forma explícita, pero un modelo con los rechazos eliminados puede reproducir contenido sesgado o dañino sin cortapisas.
- Riesgo de alucinación: no se publican evaluaciones de veracidad; el modo thinking alcanza el límite de 1.800 tokens en 32 de 50 prompts dañinos según el autor, lo que sugiere respuestas que agotan el presupuesto sin concluir.
- Idiomas: la lista de idiomas no está disponible.
- Contexto: la longitud de contexto no se publica.
- Licencia restrictiva: la DealignAI Community Model License v0.3 permite uso personal y dentro de la propia empresa, pero **no autoriza ofrecer inferencia alojada a terceros** (API, chatbot público, demo pública o router de modelos). `ninfer-serve` solo es válido para el propio equipo.
- Hermeticidad del motor: el artefacto solo funciona en NInfer-all (rama master del fork iamwavecut/ninfer), no en NInfer upstream ni en vLLM, llama.cpp, Ollama o TGI según la información disponible.
- Tamaño: 22,31 GiB de pesos Q4_K_M con ~3B activos, lo que exige gestión de memoria híbrida (tabla en RAM) en GPU de consumo.
- La versión subyacente de Qwen conserva la licencia Apache 2.0, pero la conversión no está revisada ni avalada por Qwen; DealignAI tampoco ha revisado esta conversion concreta.
- Apto solo para producción si se añade filtrado propio en el punto de servicio a terceros.
- El modelo está en una fase muy reciente (actualización 2026-12-24), sin ecosistema de recetas establecido.

## Enlaces
- [Repositorio en Hugging Face](https://huggingface.co/WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all)
- [Modelo base cuantizado de DealignAI](https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF)
- [Modelo Qwen4-35B-A3B oficial](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Variante UD-Q4_K_M de WaveCut](https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all)
- [Variante GSQ-RCO IQ3_XXS Uncensored](https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all)
- [NInfer-all en GitHub](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Contacto del autor para patrocinios](https://selit.ski/#contact)
