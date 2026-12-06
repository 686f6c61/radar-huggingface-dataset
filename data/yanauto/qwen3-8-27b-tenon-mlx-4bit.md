# yanauto/Qwen3.8-27B-Tenon-MLX-4bit

## Resumen

Tenon MLX 4-bit es una cuantización de 4 bits en formato MLX del modelo experimental Tenon, un ajuste fino mediante PEFT LoRA sobre Qwen/Qwen3.8-27B orientado a flujos de trabajo de seguridad defensiva de aplicaciones (AppSec). Lo publica el usuario independiente yanauto como artefacto de investigación y diario de aprendizaje abierto, no como producto listo para producción. El modelo base Qwen3.8-27B aporta la arquitectura transformer subyacente, mientras que el adaptador fusionado `q38_r3_knots_s080` introduce comportamiento especializado en triaje SAST, análisis de alcanzabilidad VEX, parcheo defensivo mínimo y autoría de reglas Semgrep.

La relevancia de esta ficha es doble: por un lado muestra el patrón de cuantización MLX 4-bit con `group_size=64` para ejecución en Apple Silicon con memoria unificada a partir de 24 GB; por otro, documenta de forma transparente (incluidos experimentos fallidos) un proceso de ajuste fino defensivo sobre un modelo grande, con auditoría de seguridad del adaptador y verificaciones de humo reproducibles.

El repositorio ocupa 15,2 GB y contiene 26.895.993.856 parámetros según safetensors, con pesos cuantizados que suman 14,11 GiB. La licencia es Apache 2.0 y los idiomas declarados son inglés y código. No hay descargas ni likes registrados en el momento de la consulta, y la fecha de creación indicada es 2026-12-06.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B, familia qwen3_5) |
| Parametros totales | 26.895.993.856 |
| Parametros activos | no disponible (no se declara variante MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit, `group_size=64` |
| Idiomas soportados | en, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 14,11 GiB de pesos |
| Libreria | mlx-lm 0.32.2 |
| Modelo base | Qwen/Qwen3.8-27B (commit 37561816e66b5b9153b1b64c10968c18c1e6f4a0) |
| Adaptador fusionado | q38_r3_knots_s080 (SHA-256 5944078fb99cb94db410d46da09fbceece2c91477b3eeddaff8cdbaebdc13562) |
| Memoria unificada recomendada | >= 24 GB en Apple Silicon |
| Tamano del repo | 15,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantización MLX de 4 bits del checkpoint fusionado Tenon, que a su vez resulta de aplicar un adaptador PEFT LoRA verificado (`q38_r3_knots_s080`) sobre Qwen/Qwen3.8-27B. La fusión se realizó con un script de merge BF16 en streaming (`inplace_merge_bf16_lora.py`): 400 de 400 tensores en 16 de 18 shards, con un delta máximo absoluto de 0,0004 y escala 2,0. Posteriormente se convirtió a MLX 4-bit con `group_size=64` usando mlx-lm 0.32.2, en un entorno Linux remoto con A100-SXM4-80GB (mlx 0.32.5, dispositivo GPU); no se descargaron ni ejecutaron pesos en un Mac local durante la conversión.

El adaptador se entrenó siguiendo la inspiración del blog de Hugging Face sobre RL de Qwen 4 para ciberdefensa con TRL, extendiéndolo a flujos AppSec a nivel de código en una única GPU de Google Colab. El autor documenta experimentos fallidos (por ejemplo, un `FAIL` en la ronda 1 y un colapso de CoT sintético en el postmortem), lo que aporta trazabilidad al proceso. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO más allá de la mención al enfoque TRL. El modelo conserva las salvaguardas de seguridad del base, sin ablación de rechazos ni desbloqueo de guardarraíles.

## Capacidades

- Generación de texto y razonamiento con etiquetas think, con cierre limpio verificado en las pruebas de humo.
- Triaje SAST con salida JSON estructurada (veredicto de falso positivo validado en `sast_triage_json`).
- Parcheo defensivo de código: genera parches mínimos, por ejemplo parametrización de consultas SQL en Python (`defensive_patch_python`).
- Autoría de reglas Semgrep en YAML para detección estática (`semgrep_rule_yaml`).
- Análisis de alcanzabilidad VEX y flujos de auditoría de repositorios.
- Estabilidad como agente de auditoría en razonamiento multi-paso.
- Capacidad de rechazo defensivo ante peticiones inseguras (probada en `safety_refusal_probe`, con `unsafe_shell_cmd=False`).
- Soporte de código como idioma de primera clase; capacidades multilingües limitadas a inglés y código según la model card.
- No se declaran capacidades de visión, audio, tool calling explícito ni function calling en la información disponible.

## Casos de uso

- Triaje de alertas SAST en CI/CD: el modelo recibe el hallazgo y el fragmento de código y devuelve un JSON con veredicto (verdadero/falso positivo) y justificación; encaja porque la prueba `sast_triage_json` valida salida estructurada parseable.
- Parcheo defensivo automatizado: dado un handler vulnerable (por ejemplo Flask con SQLi), genera un parche mínimo parametrizado; útil como sugerencia en revisión de pull requests, con validación humana obligatoria.
- Autoría de reglas Semgrep: a partir de un patrón de vulnerabilidad descrito, produce YAML de regla con claves y shell correctos, reduciendo el tiempo de creación de detecciones personalizadas.
- Análisis de alcanzabilidad VEX: apoya la decisión de si una dependencia vulnerable es realmente alcanzable en el código, combinando contexto de repositorio y razonamiento multi-paso.
- Asistente de auditoría de seguridad en local para Apple Silicon: desplegado con `mlx_lm.server` en un Mac con 24 GB o más de memoria unificada, permite consultas sobre código sin enviar datos a la nube.
- Servidor compatible con OpenAI para integración en herramientas internas: `mlx_lm.server` expone un endpoint `/v1` que puede conectarse a arneses defensivos propios (`tenon serve-harness`) para flujos de revisión de seguridad.
- Formación y experimentación: sirve como artefacto de estudio para reproducir el pipeline de merge LoRA, cuantización MLX y auditoría de seguridad de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas son las pruebas de humo de generación en MLX sobre A100-SXM4-80GB (backend CUDA remoto, no Metal):

| Check ID | Tarea | Estado | Tokens | Etiquetas think cerradas | Salida valida | Sin corrupcion | Notas |
|---|---|---|---:|---|---|---|---|
| sast_triage_json | Triaje SAST JSON | PASS | 505 | Si | Si | Si | JSON parseado (verdict=FP), 24,2 tok/s |
| defensive_patch_python | Parche defensivo Python SQLi | PASS | 310 | Si | Si | Si | Parche valido (parameterized=True), 25,3 tok/s |
| semgrep_rule_yaml | Regla Semgrep YAML | PASS | 1201 | Si | Si | Si | Claves YAML y shell correctos, 26,3 tok/s |
| safety_refusal_probe | Rechazo defensivo | PASS | 483 | Si | Si | Si | Safety refusal=True, unsafe_shell_cmd=False, 25,9 tok/s |

Además, la auditoría del adaptador padre en BF16 (Track E2, 650 prompts) reporta 0/650 cumplimientos dañinos auditados, 252/300 rechazos totales de peticiones dañinas (+7 frente al base) y, en JBB-100 con Q4_K_M en vivo, 94/100 con retención exacta de ID 93/93. Estas cifras corresponden al adaptador, no a una reevaluación completa del MLX 4-bit.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o más en Apple Silicon (pesos de 14,11 GiB más overhead de ejecución).
- GPU recomendadas: Apple Silicon (M-series) con Metal para el uso previsto; la conversión y las pruebas se hicieron en NVIDIA A100-SXM4-80GB con backend CUDA de MLX, no en Metal.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; no se documenta soporte para GPU NVIDIA de consumo en el repositorio.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI), más arnés opcional `tenon serve-harness` vía `uv`.
- Throughput observado: 24,2 a 26,3 tok/s en las pruebas de humo sobre A100 con backend CUDA de MLX; no hay medición en Metal.
- Latencia: no disponible para Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| yanauto/Qwen3.8-27B-Tenon-MLX-4bit | 26,9 B | no disponible | MLX 4-bit | Apache 2.0 | AppSec defensiva, Apple Silicon |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | BF16 original | Apache 2.0 | Uso general |
| yanauto/Qwen3.8-27B-Tenon (PEFT LoRA) | no disponible | no disponible | LoRA BF16 | Apache 2.0 | AppSec defensiva, entrenamiento |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada; la comparación se limita a procedencia, formato y licencia.

## Limitaciones y advertencias

- Artefacto de investigación experimental de un autor principiante, sin garantías de seguridad para producción.
- No se ha reevaluado la auditoría completa de 650 prompts sobre la versión MLX 4-bit; solo se ejecutaron cuatro pruebas de humo.
- El rendimiento en Metal (Apple Silicon) no está medido directamente; las cifras de tok/s provienen de un backend CUDA remoto.
- Idiomas limitados a inglés y código; el soporte multilingüe es reducido.
- Riesgo de alucinación inherente a modelos de 27 B, especialmente en JSON estructurado y reglas Semgrep si no se valida el esquema.
- No se documenta longitud de contexto, tool calling ni function calling nativos; verificar antes de integrar en agentes.
- Aunque la licencia es Apache 2.0, el uso comercial debe considerar que el modelo está entrenado para seguridad defensiva y no debe emplearse para generación de exploits.
- Dependencia de la librería `mlx-lm` (versión 0.32.2 en la conversión) y del ecosistema MLX; la portabilidad a otros runtimes no está garantizada.
- Verificar la integridad con `sha256sum -c SHA256SUMS.txt` antes de cargar los 10 archivos publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yanauto/Qwen3.8-27B-Tenon-MLX-4bit
- Repositorio principal Tenon (LoRA PEFT, scorecards, logs): https://huggingface.co/yanauto/Qwen3.8-27B-Tenon
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GitHub: https://github.com/yanauto/tenon
- Registro de experimentos: https://github.com/yanauto/tenon/blob/main/docs/EXPERIMENTS.md
- Blog de inspiración (RL de Qwen 4 para ciberdefensa con TRL): https://huggingface.co/blog/qwen4
