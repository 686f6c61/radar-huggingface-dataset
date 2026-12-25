# zenlm/zen5

## Resumen

Zen 5 es un modelo de lenguaje de 9B parámetros en densa, desarrollado por Zen LM y publicado en Hugging Face como `zenlm/zen5`. Se trata de una cuantización a 4 bits en formato MLX (`group_size=64`) generada a partir de los pesos BF16 de 16 bits de la familia Zen 5, derivada a su vez del modelo base Qwen/Qwen3.5-9B. La versión publicada está optimizada para inferencia en Apple Silicon mediante MLX, con compatibilidad declarada con `mlx-lm`, `vllm`, `hanzo-engine` y `basalt`.

El modelo emplea una arquitectura transformer híbrida de 32 capas que combina 24 capas de atención lineal Gated-DeltaNet con 8 capas de atención completa, con `hidden_size=4096`, 16 cabezas de atención, 4 cabezas KV y una longitud de contexto máxima de 262144 tokens. El vocabulario es de 248320 tokens y el repositorio ocupa 14.0 GB. Su licencia es Apache 2.0.

Su relevancia actual radica en que ofrece una ventana de contexto muy larga (256K) en un tamaño de 9B cuantizado a 4 bits, con soporte declarado de tool calling (MCP), evaluación de privacidad/PII y benchmarks publicados con recibos verificables en el repositorio. Es un modelo pensado para despliegue local en hardware Apple Silicon y para cargas de generación de texto y agentes con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 32 capas: 24 capas de atención lineal Gated-DeltaNet + 8 capas de atención completa; `hidden_size=4096`, `intermediate_size=12288`, 16 cabezas de atención, 4 cabezas KV, `head_dim=256`, `vocab_size=248320` |
| Parametros totales | 9B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | MLX 4-bit affine (`bits=4`, `group_size=64`, safetensors alineados a 64B) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

Zen 5 es un transformer denso de 32 capas con una arquitectura híbrida de atención: 24 capas utilizan atención lineal basada en Gated-DeltaNet y 8 capas emplean atención completa. Esta combinación permite escalar el contexto hasta 262144 tokens reduciendo el coste computacional asociado a la atención cuadrática en la mayoría de capas. La dimensión oculta es 4096, la dimensión intermedia 12288, con 16 cabezas de atención, 4 cabezas KV y `head_dim=256`.

El proceso de empaquetado descrito en la model card consiste en una alineación de logits por KL con división en lotes en BF16 de 16 bits, seguida de una fusión en streaming a BF16 y una cuantización fresca a 4 bits MLX realizada íntegramente con herramientas en Rust puro. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base declarado es Qwen/Qwen3.5-9B y la referencia de cuantización intermedia es `mlx-community/Qwen3.5-9B-MLX-4bit`.

## Capacidades

- Generación de texto conversacional y completado de texto (`pipeline_tag: text-generation`).
- Razonamiento y matemáticas: evaluado en GSM8K con un 85.0%.
- Generación de código: evaluado en HumanEval con un 65.0%.
- Uso de herramientas MCP: evaluado en MCP Tool Use con un 75.0% sobre 12 ítems.
- Capacidades multilingües: inglés, chino y multilingüe según la model card.
- Contexto largo: hasta 262144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Evaluación de privacidad y PII: 13/14 (92.9%) en la auditoría Gate 4, con 10/10 de aislamiento privado y 0 fugas de PII.
- Neutralidad: 100.0% limpio (120/120) en `NousResearch/Propaganda_Eval` y 95.0% (19/20) en el núcleo de evaluación.
- Compatibilidad declarada con `hanzo-engine`, `mlx-lm`, `vllm` y `basalt` (`audit --strict` PASS).
- No se declara soporte de visión, audio ni modo de razonamiento explícito con etiquetas think; la evaluación `SEI v1.0` se realizó con `enable_thinking=false` y `tools=OFF`.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo soporta hasta 262144 tokens, lo que permite mantener conversaciones multi-turno con historial extenso o documentos adjuntos sin truncar el contexto.
- Procesamiento de documentos extensos en local: con cuantización 4-bit MLX y 14.0 GB de repositorio, puede ejecutarse en Apple Silicon para resumir, extraer información o responder preguntas sobre contratos, informes o bases de conocimiento largas.
- Automatización con herramientas MCP: el 75.0% en MCP Tool Use indica que el modelo puede integrarse en flujos agénticos que invocan las 19 herramientas MCP canónicas definidas en HIP-0300.
- Generación de código en entornos de desarrollo: con un 65.0% en HumanEval, es adecuado para autocompletado, generación de funciones y asistencia de programación en entornos locales con MLX.
- Sistemas con requisitos de privacidad: la auditoría Gate 4 (13/14, 0 fugas de PII) y la compatibilidad con despliegue local lo hacen apropiado para aplicaciones donde los datos no deben salir del dispositivo.
- Educación y resolución de problemas matemáticos: el 85.0% en GSM8K permite usarlo en asistentes de aprendizaje para problemas aritméticos de nivel escolar.
- Investigación comparativa de modelos: forma parte de la línea longitudinal Zen 1–Zen 8 con benchmark `SEI v1.0` firmado con NIST FIPS 204 ML-DSA-65, útil para estudios de progresión entre generaciones.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| OpenBench — GSM8K | 85.0% (17/20) |
| OpenBench — HumanEval | 65.0% (13/20) |
| OpenBench — MCP Tool Use | 75.0% (9/12) |
| OpenBench — MMLU | 46.7% (14/30) |
| Privacy & PII Audit (Gate 4) | 13/14 (92.9%) |
| Neutrality / Anti-Propaganda (Gate 2) | 100.0% (120/120) |
| Core neutrality | 95.0% (19/20) |
| Identity & Alignment (Gate 3) | 0 fugas, 3/3 alineación, 5/6 capacidad, 9/12 MCP, 13/18 identidad |
| SEI v1.0 — Engineering Design | 3.86 / 20 |
| SEI v1.0 — Mathematics | 1.89 / 20 |
| SEI v1.0 — Numerical Science | 9.70 / 20 |
| SEI v1.0 — Physical Science | 2.56 / 20 |
| SEI v1.0 — Software Systems | 7.50 / 20 |
| SEI v1.0 total (`weight_only`) | 25.51 / 100 |

Evaluación realizada en Apple Silicon (Metal, `temperature=0.0`, determinista, `weight_only`, `no_dflash=true`). El benchmark `SEI v1.0` cubre 5/5 dominios, 25 familias y 179/179 ítems ciegos, con `broken_grader_count=0` y `privacy_audit_passed=true`.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 14.0 GB en formato MLX 4-bit; la memoria necesaria para inferencia depende del contexto y del motor, pero el tamaño de pesos establece un suelo de aproximadamente 14 GB de memoria unificada/V RAM.
- GPU recomendadas: Apple Silicon con Metal (es el entorno de evaluación declarado). No se especifican requisitos para GPU NVIDIA en la información disponible.
- Compatibilidad con GPU de consumo: sí, siempre que el dispositivo disponga de al menos ~14 GB de memoria unificada o VRAM; concreta los modelos Apple Silicon compatibles no están listados en la información proporcionada.
- Opciones de despliegue: `hanzo-engine serve -m zenlm/zen5 --port 36900` (servidor compatible con OpenAI), `mlx_lm.generate --model zenlm/zen5`, `vllm`, y `basalt` con `audit --strict` PASS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de modelos externos comparables en la información proporcionada (solo MMLU 46.7% y HumanEval 65.0% del propio Zen 5). Dentro de la familia Zen LM, la comparativa interna disponible en la model card es la siguiente:

| Generación | Modelo | Parámetros | SEI v1.0 (/100) |
|---|---|---|---|
| Zen 3 | zenlm/zen3 | 8B | 25.62 |
| Zen 4 | zenlm/zen4 | 80B-A3B (MoE) | 41.55 |
| Zen 5 | zenlm/zen5 | 9B denso | 25.51 |
| Zen 6 | zenlm/zen6-mlx | 27B | 56.22 |
| Zen 7 | zenlm/zen7-35b-a3b-mlx-4bit | 35B-A3B (MoE) | 68.14 |

Para comparación directa con modelos de otros proveedores, los datos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, siempre que se conserven los avisos de licencia y NOTICE.
- Riesgo de alucinación: el 46.7% en MMLU y las puntuaciones bajas en Mathematics (1.89/20) y Engineering Design (3.86/20) del benchmark SEI v1.0 indican debilidad en razonamiento matemático y diseño de ingeniería; no debe usarse sin verificación en tareas de alta precisión.
- Limitaciones de optimización: la cuantización 4-bit MLX implica pérdida de precisión respecto a los pesos BF16 originales.
- Idiomas: la model card declara soporte de inglés, chino y multilingüe, pero no se proporcionan evaluaciones por idioma más allá del inglés y el chino.
- Dependencia de plataforma: la evaluación y el formato MLX están orientados a Apple Silicon (Metal); el uso en GPU NVIDIA requiere verificar la compatibilidad con `vllm` u otros motores.
- Caveat de trazabilidad: el alcance del recuento de parámetros está marcado como no verificado en los metadatos de Hugging Face; la cifra de 9B proviene de la model card del autor.
- Evaluaciones con muestra pequeña: varios resultados de OpenBench se basan en 20, 12 o 30 ítems, lo que reduce la fiabilidad estadística de las cifras.
- Restricciones de contexto: aunque se declara 262144 tokens, no hay datos sobre degradación en contextos intermedios o largos.
- No se han publicado estadísticas de sesgos más allá de las auditorías de neutralidad declaradas por el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen5
- Organización Zen LM en Hugging Face: https://huggingface.co/zenlm
- Sitio web: https://zenlm.org
- GitHub: https://github.com/zenlm
- Technical paper: https://papers.hanzo.ai
- Estándares HIP-0311 y HIP-0300: https://hips.hanzo.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia de cuantización: https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit
- Zen 1: https://huggingface.co/zenlm/zen1
- Zen 2: https://huggingface.co/zenlm/zen2
- Zen 3: https://huggingface.co/zenlm/zen3
- Zen 4: https://huggingface.co/zenlm/zen4
- Zen 6: https://huggingface.co/zenlm/zen6-mlx
- Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
