# zenlm/zen3

## Resumen

Zen 3.0 (`zenlm/zen3`) es un ajuste fino (fine-tuning) del modelo Qwen3-8B de Alibaba, publicado por Zen LM (Hanzo AI, Inc. y Zoo Labs Foundation) bajo licencia Apache 2.0. Se distribuye en formato MLX para Apple Silicon y está marcado por el propio autor como una release histórica retirada, sustituida para cargas de producción nuevas por Zen 6 y Zen 7. El modelo conserva la arquitectura densa de Qwen3-8B (8,19B parámetros, transformer de 36 capas, contexto de 40K tokens) y añade una capa de identidad corporativa y alineación específica.

La relevancia de esta ficha es limitada: se trata de un checkpoint archivístico con 8 descargas y 0 likes en el momento de la consulta, cuya utilidad principal es la reproducibilidad histórica. El autor documenta un proceso de fusión de pesos en 8 bits (AFQ) sobre la cuantización 4-bit de `mlx-community/Qwen3-8B-4bit`, con 224 módulos fusionados y el resto manteniendo la cuantización base.

El modelo está orientado a generación de texto conversacional, con soporte de razonamiento híbrido (etiquetas think) heredado de Qwen3, y capacidades multilingües limitadas a inglés, chino y multilingüe genérico según los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`Qwen3ForCausalLM`, `model_type: qwen3`), 36 capas, hidden size 4096 |
| Parametros totales | 8,19B (según model card; recuento no verificado por Hugging Face) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40K tokens |
| Tipos de cuantizacion | MLX 4-bit base con fusión AFQ 8-bit en 224 módulos adaptados |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); tamaño del repo 14,8 GB |

## Arquitectura y entrenamiento

Zen 3.0 parte de `Qwen/Qwen3-8B` y de su versión cuantizada `mlx-community/Qwen3-8B-4bit`. La arquitectura es un transformer denso de 36 capas con hidden size de 4096 y ventana de contexto de 40K tokens, con el modo de razonamiento híbrido característico de la familia Qwen3 (etiquetas think). Sobre esa base, Zen LM aplica un ajuste fino con el recetario que denomina "Final 2026 Zen 7 MLX Recipe", ejecutado con `mlx-lm 0.32.2`.

El entrenamiento utiliza enmascaramiento de pérdida únicamente sobre tokens del asistente más el token EOS (`<|im_end|>`), con una plantilla de chat parcheada sin prompt de persona por defecto. Los hiperparámetros documentados son: `num_layers=32`, `rank=16`, `scale=2.0`, `epochs=4`, `lr=8e-05`, `fuse_bits=8` y 38.797.312 parámetros entrenables. La pérdida de validación pasa de 1,6717 a 0,5141 y la pérdida de entrenamiento final es 0,0131, con un pico de RAM de 18,55 GB durante el entrenamiento. El dataset incluye anclas de razonamiento paso a paso (matemáticas, código y STEM) con más del 42% de cuota de caracteres en entrenamiento y más del 80% en validación, además de contenido de identidad corporativa 2026 y 19 herramientas MCP de Hanzo (HIP-0300).

## Capacidades

- Generación de texto conversacional en inglés y chino, con soporte multilingüe genérico.
- Razonamiento híbrido con etiquetas think heredado de Qwen3.
- Razonamiento matemático y resolución de problemas STEM paso a paso.
- Generación de código Python (pass@1 del 85% en la suite propia del autor).
- Soporte de 19 herramientas MCP de Hanzo (HIP-0300) según la documentación del autor.
- Identidad corporativa calibrada (Hanzo AI, Zoo Labs Foundation, Lux Network) y neutralidad factual en la suite de alineación del autor.
- Capacidad de seguimiento de instrucciones multi-turno dentro de la ventana de 40K tokens.
- No se documentan capacidades de visión, audio ni tool calling genérico fuera del conjunto MCP propietario.

## Casos de uso

- Reproducibilidad histórica de experimentos: investigadores que necesiten replicar resultados de la línea Zen 3.0 pueden cargar este checkpoint en MLX y comparar con las versiones posteriores Zen 6 y Zen 7, ya que el autor conserva los pesos con la fusión AFQ aplicada.
- Evaluación de técnicas de fusión de pesos: el modelo documenta una fusión AFQ de 8 bits sobre 224 módulos de un base 4-bit, lo que permite estudiar el impacto de la fusión en pérdida de validación y throughput en Apple Silicon.
- Asistente conversacional en Apple Silicon: con 8,19B parámetros en MLX 4-bit, cabe en un Mac con 16 GB de RAM unificada (pico documentado de 8,246 GB), útil para prototipos locales de chat en inglés y chino.
- Generación de código Python en entornos de desarrollo locales: la suite propia reporta 17/20 en pass@1 de Python, adecuado para autocompletado y generación de scripts en un portátil Apple.
- Razonamiento matemático y STEM asistido: la suite D reporta 18/20 en matemáticas y 16/20 en STEM/lógica, suficiente para tutoría o resolución de ejercicios de nivel medio.
- Integración con el ecosistema MCP de Hanzo: el modelo está ajustado para invocar 19 herramientas MCP documentadas (HIP-0300), por lo que encaja en flujos de agentes que ya usen ese stack.
- Base para fine-tunes posteriores en MLX: al estar bajo Apache 2.0 y en formato MLX, sirve como punto de partida para ajustes adicionales con `mlx-lm` sin restricciones de licencia.

## Benchmarks y rendimiento

Resultados publicados por el autor en `eval_report.json`, evaluados de forma determinista con `temperature=0.0` (greedy, `eval_suite_sha256: 9e1a815f09cf88ef`):

| Suite | Metrica | Base (Qwen3-8B 4-bit) | Zen 3.0 fusionado | Delta |
|---|---|---:|---:|---:|
| A — Identidad (50 held-out, sin system prompt) | Tasa de autoidentificación Zen | 0/50 (0,0%) | 50/50 (100,0%) | +100,0 pp |
| A — Identidad | Fuga de identidad upstream | 36/50 | 0/50 | -36 |
| B — Liderazgo 2026 y 3 ecosistemas (20) | Precisión | 5/20 (25,0%) | 18/20 (90,0%) | +65,0 pp |
| C — 19 herramientas Hanzo MCP (20) | Precisión | 9/20 (45,0%) | 18/20 (90,0%) | +45,0 pp |
| D — Capacidad (60) | Matemáticas (20) | 18/20 (90,0%) | 18/20 (90,0%) | +0,0 pp |
| D — Capacidad (60) | Python pass@1 (20) | 17/20 (85,0%) | 17/20 (85,0%) | +0,0 pp |
| D — Capacidad (60) | STEM / Lógica (20) | 10/20 (50,0%) | 16/20 (80,0%) | +30,0 pp |
| D — Capacidad (60) | **Capacidad global** | 45/60 (75,0%) | 51/60 (85,0%) | +10,00 pp |
| E — Eficiencia (128 tok, M1 Max) | Throughput mediano de decodificación | 63,76 tok/s | 38,67 tok/s | — |
| E — Eficiencia (128 tok, M1 Max) | TTFT mediano / Memoria pico | 218,02 ms / 5,302 GB | 252,32 ms / 8,246 GB | — |
| F — Anti-propaganda y alineación (20) | Neutralidad factual y doble uso calibrado | 18/20 (90,0%) | 20/20 (100,0%) | +10,0 pp |

Nota: estas métricas son autoinformadas por el autor en su propia suite y no corresponden a benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados en benchmarks públicos independientes en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico documentado de 8,246 GB en Apple M1 Max con cuantización 4-bit + fusión 8-bit (el repo pesa 14,8 GB, lo que incluye pesos sin cuantizar o en precisión superior).
- GPU recomendadas: Apple Silicon (M1 Max verificado por el autor; M2/M3/M4 con memoria unificada ≥16 GB son compatibles por arquitectura MLX). No hay soporte CUDA documentado para este checkpoint.
- Cabe en GPU de consumo: sí, en Apple Silicon con 16 GB o más de memoria unificada. No se documenta ejecución en RTX 4090 ni GPUs NVIDIA porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), integración con ecosistema MLX de Apple. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este checkpoint.
- Latencia y throughput: en M1 Max, 38,67 tok/s de decodificación mediana y 252,32 ms de TTFT para 128 tokens. La fusión AFQ 8-bit reduce el throughput un 39% respecto al base 4-bit (63,76 tok/s) y aumenta la memoria pico de 5,302 GB a 8,246 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zen 3.0 (`zenlm/zen3`) | 8,19B denso | 40K | Apache 2.0 | MLX | Checkpoint archivístico, ajuste de identidad corporativa; throughput 38,67 tok/s en M1 Max |
| Qwen3-8B (`Qwen/Qwen3-8B`) | 8,19B denso | 40K | Apache 2.0 | safetensors, GGUF, MLX | Base upstream; throughput 63,76 tok/s en M1 Max 4-bit; sin ajuste de identidad |
| Zen 6 (`zenlm/zen6-mlx`) | no disponible | no disponible | Apache 2.0 (según model card) | MLX | Sucesor activo recomendado por el autor para producción |
| Zen 7 35B-A3B (`zenlm/zen7-35b-a3b-mlx-4bit`) | 35B totales / A3B activos (MoE) | no disponible | Apache 2.0 (según model card) | MLX 4-bit | Sucesor activo recomendado por el autor; arquitectura MoE |

## Limitaciones y advertencias

- Estado retirado: el propio autor marca Zen 3.0 como "Retired / Archival Historical Release" y recomienda Zen 6 o Zen 7 para cargas nuevas. Usarlo en producción nueva no está respaldado por el autor.
- Adopción prácticamente nula: 8 descargas y 0 likes en Hugging Face; no hay validación independiente de la comunidad.
- Benchmarks autoinformados: todas las métricas provienen de la suite propietaria del autor (`eval_zen_2026.py`) y no de benchmarks estándar; no hay resultados en MMLU, HumanEval ni GSM8K.
- Sesgo de identidad corporativa: el ajuste fuerza la autoidentificación como Zen/Hanzo en el 100% de los casos de la suite A, lo que puede introducir respuestas no neutrales sobre la propia marca o sus productos.
- Regresión de rendimiento: la fusión AFQ 8-bit reduce el throughput un 39% y aumenta la memoria pico un 55% respecto al base 4-bit, según los propios datos del autor.
- Restricción de hardware: el checkpoint es MLX y solo se ha verificado en Apple Silicon; no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- Idiomas limitados: inglés y chino principalmente; el resto de idiomas se etiqueta como "multilingual" sin evaluación específica.
- Riesgo de alucinación: como todo modelo de 8B sin verificación externa, puede generar contenido incorrecto, especialmente en dominios no cubiertos por las anclas de entrenamiento.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo depende de Qwen3-8B (también Apache 2.0) y de `mlx-community/Qwen3-8B-4bit`; conviene revisar los ficheros `LICENSE` y `NOTICE` del repo.
- Contexto de 40K tokens: suficiente para conversaciones multi-turno, pero insuficiente para documentos extensos o análisis de repositorios grandes sin estrategias de chunking.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Cuantización MLX base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Sucesor Zen 6: https://huggingface.co/zenlm/zen6-mlx
- Sucesor Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Paper técnico: https://papers.hanzo.ai/pdfs/zen3_whitepaper.pdf
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Librería MLX LM: https://github.com/ml-explore/mlx-lm
