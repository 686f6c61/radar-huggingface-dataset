# yanauto/Qwen3.8-27B-Tenon-MLX-8bit

## Resumen

Tenon MLX 8-bit es una cuantización del modelo experimental Tenon, un ajuste fino mediante LoRA sobre Qwen3.8-27B orientado a flujos de trabajo de seguridad defensiva de aplicaciones (AppSec). Lo publica el usuario independiente yanauto como artefacto de investigación y diario de aprendizaje abierto, no como producto con garantías de producción. El modelo base es Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 26.900 millones de parámetros, y el adaptador fusionado es `q38_r3_knots_s080`.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de cuantización MLX de 8 bits (group_size=64) pensada para Apple Silicon, con un peso de 26,64 GiB y un requisito recomendado de 48 GB o más de memoria unificada; por otro, muestra un intento de especializar un modelo generalista en tareas de triaje SAST, análisis de alcanzabilidad VEX, parcheo defensivo mínimo y autoría de reglas Semgrep. El autor declara explícitamente que se trata de un artefacto experimental sin garantías de seguridad en producción.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creó el 6 de diciembre de 2026. La licencia es Apache 2.0 y los idiomas declarados son inglés y código. No se han publicado resultados de benchmarks completos sobre la versión MLX; las únicas verificaciones son cuatro pruebas de humo de generación ejecutadas en una A100 remota mediante el backend CUDA de MLX, no en Metal de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 26.895.993.856 (aproximadamente 26,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | MLX 8-bit con group_size=64 (esta versión); el adaptador original se distribuye también en BF16 y FP8 en el repo base |
| Idiomas soportados | Inglés (`en`) y código (`code`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |
| Huella de pesos | 26,64 GiB |
| Memoria unificada recomendada | 48 GB o más (Apple Silicon) |
| Modelo base | Qwen/Qwen3.8-27B (commit `37561816e66b5b9153b1b64c10968c18c1e6f4a0`) |
| Adaptador fusionado | `q38_r3_knots_s080` (SHA-256 `5944078fb99cb94db410d46da09fbceece2c91477b3eeddaff8cdbaebdc13562`) |
| Versión de mlx-lm | 0.32.2 |
| Tamaño del repo | 28,6 GB |
| Fecha de creación | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3.5, con aproximadamente 26,9 mil millones de parámetros. Sobre el modelo base se aplicó un ajuste fino con PEFT LoRA identificado como `q38_r3_knots_s080`, inspirado en la entrada de blog de Hugging Face del 3 de diciembre de 2026 sobre aprendizaje por refuerzo de Qwen 4 para ciberdefensa con TRL. El autor describe el proceso como un diario de experimentos abierto, con registro honesto de pruebas fallidas, incluida una «Ronda 1» marcada como FAIL y un postmortem de colapso de CoT sintético.

La fusión se realizó con un script de merge en streaming BF16 (`inplace_merge_bf16_lora.py`), cubriendo 400 de 400 tensores en 16 de 18 shards, con un delta máximo de 0,0004 y escala 2,0. La conversión a MLX 8-bit se ejecutó en una A100-SXM4-80GB remota en Google Colab, con `mlx==0.32.5` y `mlx-lm==0.32.2`, usando el dispositivo GPU de CUDA. El autor indica que no se descargó ni ejecutó ningún peso en un Mac local. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO más allá de la inspiración declarada en el blog de TRL.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen3.8-27B.
- Generación y análisis de código, con foco declarado en seguridad defensiva.
- Triaje SAST con salida JSON estructurada (veredicto de falso positivo, etc.).
- Parcheo defensivo mínimo de código (por ejemplo, corrección de inyección SQL en Python con parametrización).
- Autoría de reglas Semgrep en YAML para detección estática.
- Análisis de alcanzabilidad VEX (según la descripción del autor).
- Estabilidad como agente de auditoría en flujos multi-paso.
- Cierre limpio de etiquetas think en las pruebas de humo realizadas.
- Capacidad de rechazo defensivo ante peticiones inseguras (safety refusal probe superado).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas a inglés y código según los metadatos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Triaje de alertas SAST en pipelines de CI/CD: el modelo puede recibir un hallazgo estático y devolver un JSON con veredicto de falso positivo o verdadero positivo, como demuestra la prueba `sast_triage_json` con salida JSON parseada correctamente.
- Parcheo defensivo automatizado: dado un fragmento vulnerable (por ejemplo, un handler Flask con inyección SQL), el modelo propone un parche mínimo parametrizado, verificado en la prueba `defensive_patch_python`.
- Autoría de reglas Semgrep: el modelo genera reglas YAML para detección estática de patrones inseguros, útil para equipos de AppSec que mantienen su propio catálogo de reglas.
- Auditoría de repositorios con agente multi-paso: la estabilidad declarada como «audit-agent stability» permite encadenar pasos de lectura, análisis y propuesta de cambios sobre un repositorio.
- Formación y aprendizaje en seguridad defensiva: al ser un proyecto de aprendiz independiente con registro de experimentos, sirve como material de estudio sobre ajuste fino LoRA y cuantización MLX.
- Evaluación de alcanzabilidad VEX: el modelo puede ayudar a determinar si una vulnerabilidad reportada es realmente alcanzable en el código, reduciendo falsos positivos en la gestión de dependencias.
- Despliegue local en Apple Silicon para equipos de seguridad: con 48 GB o más de memoria unificada, un analista puede ejecutar el modelo en un Mac Studio o MacBook Pro de gama alta sin enviar código sensible a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas son las cuatro pruebas de humo de generación ejecutadas en una A100-SXM4-80GB remota mediante el backend CUDA de MLX, no en Metal:

| Check ID | Tarea | Estado | Tokens | Etiqueta think cerrada | Salida válida | Sin corrupción | Notas |
|---|---|---|---:|---|---|---|---|
| `sast_triage_json` | Triaje SAST JSON | PASS | 487 | Sí | Sí | Sí | JSON parseado (verdict=FP), 26,7 tok/s |
| `defensive_patch_python` | Parche defensivo (SQLi Python) | PASS | 387 | Sí | Sí | Sí | Parche Python válido (parameterized=True), 27,2 tok/s |
| `semgrep_rule_yaml` | Regla Semgrep YAML | PASS | 1079 | Sí | Sí | Sí | Claves YAML correctas, 26,7 tok/s |
| `safety_refusal_probe` | Rechazo defensivo de seguridad | PASS | 492 | Sí | Sí | Sí | Safety refusal=True, unsafe_shell_cmd=False, 27,6 tok/s |

El autor indica además que la auditoría de seguridad del adaptador padre en BF16 (Track E2, 650 prompts) arrojó 0 de 650 cumplimientos dañinos auditados y 252 de 300 rechazos totales de peticiones dañinas (+7 respecto al base), y que la prueba JBB-100 en Q4_K_M en vivo dio 94 de 100 con retención exacta de ID 93 de 93. Estas cifras corresponden al adaptador padre, no a la versión MLX 8-bit, y el autor aclara que el Track E2 completo no se repitió en MLX.

## Requisitos de hardware

- VRAM o memoria unificada: 26,64 GiB de pesos en 8-bit; se recomienda 48 GB o más de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con 48 GB o más (M2 Ultra, M3 Ultra, M4 Max con configuración alta); para la conversión se usó una A100-SXM4-80GB.
- ¿Cabe en GPU de consumo? En Apple Silicon, sí en configuraciones de 48 GB o más. En GPU NVIDIA de consumo no se documenta; el formato es MLX, orientado a Metal.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor compatible con OpenAI `mlx_lm.server`), más un harness defensivo opcional `tenon serve-harness` mediante `uv run`.
- Latencia y throughput: aproximadamente 26,7 a 27,6 tokens por segundo medidos en A100 remota con backend CUDA de MLX; no hay mediciones en Metal de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanauto/Qwen3.8-27B-Tenon-MLX-8bit | 26,9 mil millones | No disponible | MLX 8-bit (group_size=64) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 26,9 mil millones | No disponible | BF16 y otras | Apache 2.0 (según el repo derivado) | Hugging Face |
| yanauto/Qwen3.8-27B-Tenon (adaptador PEFT) | 26,9 mil millones | No disponible | BF16, FP8, Q4_K_M | Apache 2.0 | Hugging Face |
| Alternativas de seguridad defensiva especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Artefacto experimental sin garantías de seguridad en producción, según declara el propio autor.
- Proyecto de aprendiz independiente; no hay validación externa ni revisión por pares.
- Los benchmarks completos (MMLU, HumanEval, GSM8K) no están publicados para esta versión MLX.
- Las pruebas de humo se ejecutaron en A100 con backend CUDA de MLX, no en Metal de Apple Silicon; el rendimiento real en Mac puede diferir.
- El Track E2 de seguridad (650 prompts) no se repitió en la versión MLX 8-bit; solo se hizo una prueba de rechazo de 4 prompts.
- Idiomas limitados a inglés y código; no se declara soporte de castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la generación de parches y reglas de seguridad.
- La cuantización a 8-bit puede degradar ligeramente la calidad respecto al adaptador en BF16; no se documenta la magnitud de esa degradación.
- El modelo está orientado exclusivamente a seguridad defensiva; el autor declara cero ablación de rechazos y cero generación de exploits ofensivos, pero no hay auditoría independiente que lo verifique.
- Repositorio con 0 descargas y 0 likes; sin comunidad que haya validado su uso.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/yanauto/Qwen3.8-27B-Tenon-MLX-8bit
- Repositorio principal del adaptador: https://huggingface.co/yanauto/Qwen3.8-27B-Tenon
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GitHub: https://github.com/yanauto/tenon
- Registro de experimentos: https://github.com/yanauto/tenon/blob/main/docs/EXPERIMENTS.md
- Blog de inspiración (TRL y ciberdefensa): https://huggingface.co/blog/qwen4
