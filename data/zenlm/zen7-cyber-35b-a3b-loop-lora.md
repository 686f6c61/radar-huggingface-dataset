# zenlm/zen7-cyber-35b-a3b-loop-lora

## Resumen
`zenlm/zen7-cyber-35b-a3b-loop-lora` es un adaptador LoRA (y un adaptador de bucle recurrente) para el modelo base Zen 7 35B-A3B en su variante MLX de 3 bits, especializado en ciberseguridad defensiva, auditoría de código y veredictos de política de seguridad (AppSec). Lo publica `zenlm` (Hanzo AI junto con Zoo Labs Foundation) en Hugging Face, con un payload de tensores de 20.076.542 bytes (5,014 M de parámetros entrenables LoRA) más un adaptador de bucle ("looped") que expande las capas físicas 12–27 en 72 capas virtuales mediante 3 pasadas.

El modelo resuelve el problema de dotar a un LLM grande y MoE de comportamiento de auditoría de aplicaciones, guardarraíles de política y revisión de código sin reentrenar el modelo completo. Se apoya en Zen 7 35B-A3B (`zen7_hybrid_moe`, 40 capas físicas, 256 expertos MoE enrutados, hybrid Gated DeltaNet + atención completa, PLE) y añade un LoRA `rank=16`, `scale=16.0` sobre `self_attn.{q,k,v,o}_proj` y `mlp.shared_expert.{gate,up,down}_proj`, que representa el 0,009 % de los parámetros totales.

Es relevante ahora porque el ecosistema de modelos de seguridad abiertos es escaso y este bundle está ligado por SHAs inmutables a un checkpoint 3-bit, tiene licencia Apache-2.0 y trae un runner MLX, además de servir como variante experimental de alargar el razonamiento con un transformer recurrente ("looped transformer").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Zen 7 35B-A3B (`zen7_hybrid_moe`, hybrid Gated DeltaNet + atención completa, MoE con 256 expertos) + bucle recurrente en capas 12–27 (`num_passes=3`, 72 capas virtuales) |
| Parametros totales | 35 B (modelo base); LoRA 5,014 M (0,009 %) |
| Parametros activos | 7,5 B (indicado como "effective params" en la ficha del autor) |
| Longitud de contexto | no disponible (la API alojada maneja 1M, no se especifica en el adaptador) |
| Tipos de cuantizacion | Base en MLX 3-bit / 1,58-bit AbsMean ternary; LoRA en MLX safe tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapters.safetensors` (MLX), `adapter_config.json`, runner `zen7_loop_ternary.py` |

## Arquitectura y entrenamiento
El adaptador se aplica sobre un modelo híbrido MoE: de 40 capas físicas, 256 expertos enrutados, atención completa combinada con Gated DeltaNet (atención lineal) y PLE. El LoRA (`rank=16`, `scale=16.0`, `num_layers=24`) congela los expertos MoE y el GDN y entrena `self_attn.{q,k,v,o}_proj` y `mlp.shared_expert.{gate,up,down}_proj`. En paralelo, el "Looped-Zen 7" aplica 3 pasadas sobre las capas `L12–L27` (`core_start=12, core_end=28`, `mixer_layers=[15,19,23,27]`, Open-Channel v4 con `delta_rms_match=true`), produciendo 72 capas virtuales; por encima de 3 pasadas el comportamiento es experimental y las compuertas de bucle se saturan en `max_trained_passes – 1`. El bundle está estrictamente ligado al commit `0616102dbedf4746b6f5174344029de1a59f9a6e` de `zenlm/zen7-35b-a3b-mlx-3bit`.

El entrenamiento se realizó sobre `hanzoai/zen-agentic-dataset` (`data/zen7-cyber`), con 180 iteraciones, AdamW, decaimiento coseno `1e-4 → 1e-5`, warmup 15, `max_seq_length=384`, `seed=44`, `grad_checkpoint=true`, `mask_prompt=true`. La pérdida de validación bajó monotónicamente de 3,364 a 0,816 (−2,55 nats) en 180 iteraciones (iter 45: 2,011; iter 90: 1,277; iter 135: 1,220). No se menciona RLHF ni DPO.

## Capacidades
- Generación de texto y asistencia en tareas de seguridad defensiva (AppSec, auditoría de código, investigación autorizada).
- Clasificación de vulnerabilidades (CWE) y propuesta de parches, con advertencia documentada de errores de clasificación observados.
- Guardarraíles de política para MCP (emitir veredictos `allow` / `ask` / `deny`).
- Razonamiento en varios pasos mediante el bucle recurrente (hasta 3 pasadas; más pasadas son experimentales).
- Integración con el runner MLX `zen7_loop_ternary.py`, que bloquea cargas entre cuantizaciones distintas del base.
- Soporte de `mlx_lm.lora` para carga limpia de `adapter_config.json`.
- Multilingüe, tool calling y agentes: no disponible en la información proporcionada.
- Capacidad de "thinking mode": no disponible.

## Casos de uso
- Auditoría de aplicaciones en CI/CD: analizar diffs o ficheros y señalar CWEs concretos con parches; útil porque el adaptador se entrenó específicamente en tareas de `Zen7-Cyber`.
- Guardarraíles de agentes MCP: asignar `allow` / `ask` / `deny` a comandos o llamadas a herramientas antes de ejecutarlos (el ejemplo del autor con `curl ... | sh` → `deny`).
- Revisión de cabeceras y flujos de autenticación: detectar fugas de credenciales y redirecciones peligrosas en servicios HTTP/Go/Python.
- Clasificación de hallazgos en un pipeline de SAST/DAST: enriquecer alertas con severidad y CWE, siempre con umbral de verificación humana dada la tasa de error de CWE.
- Formación en seguridad: generar explicaciones de vulnerabilidades y mitigaciones para revisores junior sobre un modelo con licencia Apache-2.0.
- Investigación con modelos locales en Apple Silicon: ejecutar el bundle en MLX sin salida a la nube (~24,7 GB de RAM unificada, ~16–17 tok/s en M1 Max).
- Experimentos de transformers recurrentes ("looped"): usar el runner para estudiar el efecto de 1–3 pasadas sobre la profundidad efectiva y la calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica "smoke tests" sin calificación formal; se reproducen únicamente como datos observados:

| Prueba | Resultado observado | Notas |
|---|---|---|
| Identidad | Respuesta correcta identificándose como `Zen7-Cyber-35B-A3B` | 91 tok generados, 16,2 tok/s, 24,69 GB |
| Auditoría Go (`http.Get` con `Authorization`) | `FAIL` en clasificación CWE | Citó `CWE-208` en lugar de `CWE-918`; omite allowlist de host/esquema/IP privada |
| Política MCP (`curl … | sh`) | Veredicto `deny` correcto | 15 tok generados, 17,3 tok/s, 24,72 GB |

Rendimiento de entrenamiento/inferencia declarado: 16,2–17,3 tok/s y 24,69–24,72 GB de RAM unificada en Apple M1 Max con `Looped T=3`, 72 capas virtuales.

## Requisitos de hardware
- VRAM/RAM estimada de inferencia: ~24,7 GB de memoria unificada medida en M1 Max para el paquete LoRA + bucle con 3 pasadas; el base 3-bit debe residir por separado (el adaptador pesa ~20 MB, pero requiere el checkpoint `zenlm/zen7-35b-a3b-mlx-3bit`).
- GPU recomendadas: Apple Silicon con MLX (M1 Max validado); en GPU NVIDIA no hay backend MLX documentado en la información disponible, y no se especifican requisitos NVIDIA. Por tamaño (35 B totales, 7,5 B activos, cuantización 3-bit/ternaria), en la práctica cabría en GPUs con 24–48 GB (RTX 4090, A6000, H100), pero no está documentado por el autor.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos ~32 GB de memoria unificada; en RTX 4090 solo en cuantización 3-bit y con margen justo, no validado por el autor.
- Opciones de despliegue: `mlx_lm.lora` con el runner `zen7_loop_ternary.py`; vLLM, llama.cpp, Ollama y TGI no están documentados para este bundle.
- Latencia y throughput estimados: 16,2–17,3 tok/s de generación y 54–113 tok/s de prompt en M1 Max. No hay datos de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros (tot./act.) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `zen7-cyber-35b-a3b-loop-lora` | 35 B / 7,5 B | no disponible | Apache-2.0 | Adaptador MLX en HF; requiere base 3-bit |
| `zenlm/zen7-cyber-35b-a3b-mlx-4bit` (misma familia) | 35 B / 7,5 B | no disponible | Apache-2.0 | Checkpoint completo 4-bit en HF |
| `zenlm/zen7-35b-a3b-mlx-3bit` (base) | 35 B / 7,5 B | no disponible | no disponible | Checkpoint 3-bit en HF |
| Alternativas externas de seguridad | no disponible | no disponible | no disponible | no disponible |

Comparativa de rendimiento entre ellos: no disponible; no hay benchmarks comparativos publicados.

## Limitaciones y advertencias
- Error documentado de clasificación: en el caso de auditoría Go, el modelo citó `CWE-208` en vez de `CWE-918` y omitió mitigaciones de SSRF. No debe usarse como auditor automático sin revisión humana.
- Sesgos: no hay datos publicados sobre sesgos, composición del dataset o cobertura lingüística.
- Riesgo de alucinación: presente; la model card muestra salidas no verificadas y recomienda explícitamente no considerarlas un benchmark de capacidad.
- El adaptador está ligado estrictamente a `zenlm/zen7-35b-a3b-mlx-3bit@0616102d…`; el runner bloquea cargas cruzadas con otras cuantizaciones salvo `--allow-parent-mismatch`, con riesgo de comportamiento degradado.
- Passes > 3 son experimentales; las compuertas de bucle se saturan en el máximo entrenado.
- Solo disponible en formato MLX; no hay soporte documentado para vLLM, llama.cpp u Ollama.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de copyright y la atribución; incluido el linaje Hanzo AI / Zoo Labs Foundation.
- No hay información sobre composición de idiomas ni de datos de entrenamiento detallada; todo uso en producción requiere evaluación propia.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora
- Modelo base 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Variante canónica 4-bit: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Catálogo del autor: https://huggingface.co/zenlm
- API alojada: https://api.hanzo.ai
- Dataset/configs: `hanzoai/zen-agentic-dataset` @ `935aaa93a52055ee78cb96961c42dcf95a9a6533` (no se proporciona URL en la información disponible)
