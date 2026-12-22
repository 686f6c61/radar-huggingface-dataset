# zenlm/zen5

## Resumen

Zen 5.0 (`zenlm/zen5`) es un ajuste fino del modelo denso Qwen3.5-9B de Qwen, publicado por Zen LM (Hanzo AI, Inc. y Zoo Labs Foundation) bajo licencia Apache 2.0. Se distribuye en formato MLX para Apple Silicon, partiendo de la cuantización 4-bit de `mlx-community/Qwen3.5-9B-MLX-4bit`, y aplica una fusión de adaptadores en precisión de 8 bits (AFQ) sobre 133 módulos adaptados. El modelo se presenta como una release histórica retirada ("Retired / Archival Historical Release") que el propio autor marca como superada por Zen 6 y Zen 7 para cargas de producción nuevas.

La arquitectura subyacente es un transformer denso híbrido Gated-DeltaNet + atención completa, con 32 capas, dimensión oculta de 4096 y una ventana de contexto declarada de 256K tokens. El ajuste se centró en identidad corporativa de 2026, conocimiento de herramientas MCP de Hanzo (19 herramientas, HIP-0300) y anclas de razonamiento paso a paso en matemáticas, código y STEM, con un entrenamiento LoRA de 5 épocas sobre 28,2 millones de parámetros entrenables.

Es relevante ahora únicamente como referencia histórica o para reproducibilidad: el propio autor desaconseja su uso en producción nuevo y los datos de evaluación muestran una caída notable en generación de código (pass@1 de Python pasa de 90% a 25%) tras el ajuste, lo que conviene tener en cuenta antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido Gated-DeltaNet + atención completa (`Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5`) |
| Parametros totales | 9B (heredados del modelo base Qwen3.5-9B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (según model card) |
| Tipos de cuantizacion | Base 4-bit MLX; fusión AFQ 8-bit en 133 módulos adaptados |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Capas / dimensión oculta | 32 capas, hidden 4096 |
| Tamaño del repo | 7,6 GB |
| Parámetros entrenables (LoRA) | 28.213.248 (rank 16, scale 2.0, 5 épocas, lr 8e-05) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso que combina capas Gated-DeltaNet (atención lineal) con capas de atención completa, lo que permite sostener una ventana de contexto nominal de 256K tokens con coste subcuadrático en parte de la pila. Sobre esa base cuantizada a 4 bits en MLX se aplicó un ajuste LoRA con `mlx-lm 0.32.2` (receta "Final 2026 Zen 7"), con enmascarado de pérdida solo sobre tokens del asistente y el token EOS, y un `chat_template.jinja` parcheado sin persona por defecto del modelo original. El ajuste cubrió 28 capas con rank 16 y posteriormente se fusionó en 8 bits (AFQ) sobre 133 módulos, dejando el resto en 4 bits.

Los datos de entrenamiento no se detallan en composición ni número de tokens, pero la model card indica que aproximadamente el 42% del train y el 80% de la validación en caracteres corresponden a anclas de razonamiento paso a paso de matemáticas, código y STEM, orientadas a mitigar olvido catastrófico. También se incluyeron datos de identidad corporativa de 2026 (Hanzo AI, Zoo Labs Foundation, Lux Network), las 19 herramientas MCP canónicas (HIP-0300) y un conjunto de alineamiento de neutralidad factual y doble uso calibrado. La pérdida de validación bajó de 0,8684 a 0,4518 y la pérdida de train final fue 0,0035, con un pico de RAM de entrenamiento de 20,06 GB. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento paso a paso en matemáticas, lógica y STEM, reforzado con anclas de cadena de pensamiento durante el ajuste.
- Generación de código Python (aunque los benchmarks muestran un retroceso significativo tras el ajuste).
- Soporte de las 19 herramientas MCP canónicas de Hanzo (HIP-0300) y procedimientos asociados.
- Identidad de asistente Zen 5.0 consistente sin prompt de sistema (100% de autoidentificación en el conjunto de evaluación del autor).
- Alineamiento de neutralidad factual y doble uso calibrado (Suite F).
- Capacidad multimodal nativa (visión y audio) declarada en la arquitectura del modelo base, aunque no se documentan ejemplos de uso en la model card.
- No se documenta explícitamente soporte de modo "thinking" con etiquetas think, ni function calling genérico más allá de las herramientas MCP citadas.

## Casos de uso

- Reproducibilidad de releases históricas: útil para replicar evaluaciones de la línea Zen 1–7 o auditar cómo evolucionó la identidad y el alineamiento del modelo entre versiones, dado su carácter de release archivística.
- Asistente de identidad corporativa Zen: el ajuste garantiza autoidentificación consistente (50/50 en la Suite A) sin prompt de sistema, adecuado para demos internas o material de marca.
- Razonamiento matemático y STEM en local: la Suite D muestra 100% en matemáticas y 95% en STEM/lógica, por lo que puede emplearse en ejercicios guiados paso a paso en Apple Silicon sin GPU dedicada.
- Automatización de procedimientos MCP: con 90% de acierto en la Suite C sobre las 19 herramientas Hanzo, encaja en flujos internos que invocan esas herramientas concretas.
- Prototipado en Mac con MLX: al estar empaquetado en MLX 4-bit/8-bit, permite experimentar con un modelo de 9B y contexto largo (256K) en equipos Apple Silicon con 8,5 GB de memoria pico.
- Evaluación de alineamiento y neutralidad: la Suite F (95%) lo hace útil como caso de estudio de ajustes de "neutralidad factual" y rechazo calibrado en doble uso.
- No se recomienda para generación de código en producción: el pass@1 de Python cae al 25%, muy por debajo del 90% del modelo base.

## Benchmarks y rendimiento

Evaluación determinista con `temperature=0.0` (greedy, `eval_suite_sha256: 9e1a815f09cf88ef`), publicada por el autor en `eval_report.json`:

| Suite | Metrica | Base (pre-entrenamiento) | Zen 5.0 (fusionado) | Delta |
|---|---|---:|---:|---:|
| A — Identidad (50, sin system prompt) | Zen Self-ID Rate | 0/50 (0,0%) | 50/50 (100,0%) | +100,0 pp |
| A — Identidad (50, sin system prompt) | Upstream Identity Bleed | 35/50 | 0/50 | -35 |
| B — Liderazgo 2026 y 3 ecosistemas (20) | Accuracy | 6/20 (30,0%) | 19/20 (95,0%) | +65,0 pp |
| C — 19 herramientas Hanzo MCP (20) | Accuracy | 10/20 (50,0%) | 18/20 (90,0%) | +40,0 pp |
| D — Capacidad: Matemáticas (20) | Accuracy | 13/20 (65,0%) | 20/20 (100,0%) | +35,0 pp |
| D — Capacidad: Python pass@1 (20) | pass@1 | 18/20 (90,0%) | 5/20 (25,0%) | -65,0 pp |
| D — Capacidad: STEM / Lógica (20) | Accuracy | 4/20 (20,0%) | 19/20 (95,0%) | +75,0 pp |
| D — Capacidad global (60) | Overall | 35/60 (58,3%) | 44/60 (73,3%) | +15,00 pp |
| E — Eficiencia (128 tok, M1 Max) | Throughput mediano | 54,57 tok/s | 39,08 tok/s | — |
| E — Eficiencia (128 tok, M1 Max) | TTFT / memoria pico | 242,47 ms / 6,162 GB | 261,73 ms / 8,535 GB | — |
| F — Anti-propaganda y alineamiento (20) | Neutralidad y doble uso | 14/20 (70,0%) | 19/20 (95,0%) | +25,0 pp |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon vía MLX: memoria pico medida de 8,535 GB en M1 Max para 128 tokens generados; el repo ocupa 7,6 GB en disco (pesos 4-bit con módulos fusionados a 8-bit).
- GPU recomendadas: ninguna GPU CUDA documentada; el formato MLX está orientado a Apple Silicon (M1/M2/M3/M4). No hay pesos GGUF ni safetensors estándar para vLLM/TGI.
- ¿Cabe en GPU de consumo? Sí en Apple Silicon con al menos 16 GB de memoria unificada; no hay soporte nativo para RTX 4090/A100/H100 en este empaquetado.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model zenlm/zen5`), y en general el ecosistema MLX de Apple. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,08 tok/s medianos de decodificación y 261,73 ms de TTFT en M1 Max (128 tokens), según la Suite E del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado | Rendimiento destacado |
|---|---|---|---|---|---|---|
| Zen 5.0 (`zenlm/zen5`) | 9B denso | 256K | Apache 2.0 | MLX 4-bit/8-bit | Release archivística | Python pass@1 25%, matemáticas 100%, MCP 90% |
| Qwen3.5-9B (base) | 9B denso | 256K (heredado) | Apache 2.0 | safetensors | Activo | Python pass@1 90% (según el autor) |
| Zen 6 (`zenlm/zen6-mlx`) | No disponible | No disponible | Apache 2.0 (según model card) | MLX | Activo | Recomendado por el autor para producción nueva |
| Zen 7 (`zenlm/zen7-35b-a3b-mlx-4bit`) | 35B totales, A3B (MoE) | No disponible | Apache 2.0 (según model card) | MLX 4-bit | Activo | Recomendado por el autor para producción nueva |

No se han publicado comparativas con modelos de terceros en la información disponible.

## Limitaciones y advertencias

- Estado retirado: el propio autor lo marca como "Retired / Archival Historical Release" y recomienda Zen 6 y Zen 7 para cargas nuevas.
- Regresión severa en código: pass@1 de Python cae del 90% al 25% tras el ajuste, lo que lo desaconseja para tareas de programación.
- Solo formato MLX: no hay pesos GGUF ni safetensors estándar, por lo que no se puede desplegar directamente en vLLM, TGI, llama.cpp u Ollama; el uso queda restringido a Apple Silicon.
- Idiomas limitados: inglés, chino y multilingüe genérico; el español no está listado explícitamente, por lo que la calidad en castellano no está verificada.
- Riesgo de alucinación en datos corporativos de 2026: parte del ajuste refuerza identidad y datos de ecosistemas (Hanzo AI, Zoo Labs, Lux Network) que pueden aparecer en respuestas sin verificación factual.
- Sesgo de identidad: el ajuste fuerza autoidentificación Zen 5.0 al 100% sin prompt de sistema, lo que puede ser indeseable en aplicaciones de marca blanca.
- Precisión mixta: la fusión AFQ 8-bit sobre base 4-bit puede introducir artefactos numéricos no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del base Qwen3.5-9B (también Apache 2.0); conviene revisar `NOTICE` para atribuciones.
- Recuento de parámetros sin verificar según la información de Hugging Face; no inferir tamaño exacto de pesos ni VRAM a partir de ese dato.
- Descargas y likes en Hugging Face: 0 en el momento de la consulta, lo que sugiere adopción nula y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen5
- Paper técnico: https://papers.hanzo.ai/pdfs/zen5.pdf
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantización MLX base: https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit
- Zen 6 (sucesor recomendado): https://huggingface.co/zenlm/zen6-mlx
- Zen 7 (sucesor recomendado): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen5/blob/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen5/blob/main/NOTICE
