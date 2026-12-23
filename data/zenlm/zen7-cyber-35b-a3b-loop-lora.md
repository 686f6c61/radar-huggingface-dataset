# zenlm/zen7-cyber-35b-a3b-loop-lora

## Resumen

Zen7-Cyber-35B-A3B Looped LoRA (`zenlm/zen7-cyber-35b-a3b-loop-lora`) es un adaptador LoRA de rango 16 orientado a seguridad defensiva (AppSec), auditoría de código y emisión de veredictos de política, desarrollado por Hanzo AI y Zoo Labs Foundation (501(c)(3)). Se construye sobre el checkpoint base cuantizado en 3 bits `zenlm/zen7-35b-a3b-mlx-3bit`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`, un modelo MoE con 40 capas físicas, 256 expertos enrutados y atención híbrida Gated DeltaNet más atención completa.

Su rasgo más distintivo es que combina el LoRA con un adaptador recurrente que aplica "looping" sobre las capas físicas L12–27 con `T=3` pasadas, lo que da lugar a 72 capas virtuales (12 + 3×16 + 12). El adaptador LoRA añade apenas 5,014 millones de parámetros entrenables (0,009 % del total) sobre el modelo base, congelando los expertos MoE dispersos y las capas Gated DeltaNet.

El modelo está pensado para ejecutarse en Apple Silicon mediante MLX (los receipts de entrenamiento se registraron en un M1 Max) y su relevancia actual reside en ser un ejemplo de adaptación paramétricamente eficiente para dominios de seguridad sobre un MoE grande, con un consumo de memoria de ~24,7 GB de RAM unificada en inferencia con `T=3`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (`qwen4_moe`) con atención híbrida Gated DeltaNet lineal + atención completa, 40 capas físicas, 256 expertos enrutados, PLE; adaptador LoRA + loop recurrente sobre L12–27 |
| Parámetros totales | 35B en el modelo base (7,5B efectivos según la model card, base ternaria AbsMean de 1,58 bits); adaptador LoRA: 5,014M parámetros entrenables (0,009 %) |
| Parámetros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (la API alojada del autor anuncia 1M de contexto, pero no se especifica para este adaptador) |
| Tipos de cuantización | Base MLX de 3 bits (checkpoint padre); el adaptador está estrictamente ligado a esa cuantización y bloquea la carga sobre bases ternarias o de otra cuantización salvo `--allow-parent-mismatch` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapters.safetensors` (20.076.542 bytes, SHA-256 `4eb91448f22497439f4a0be50b5f45223b938421cd908a13b95bdc0e9f65f990`) + adaptador recurrente Looped-Qwen4 (24.515.568 bytes); librería MLX |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`) es un transformer MoE con 40 capas físicas, 256 expertos enrutados y un híbrido de atención lineal Gated DeltaNet con atención completa, además de PLE. Sobre él se aplica un adaptador LoRA (`rank=16`, `scale=16.0`, `num_layers=24`) que ataca `self_attn.{q,k,v,o}_proj` y `mlp.shared_expert.{gate,up,down}_proj`, dejando congelados los expertos MoE dispersos y las capas GDN. En paralelo, un adaptador recurrente "Looped-Qwen4" repite el bloque de capas físicas L12–27 (`core_start=12`, `core_end=28`) con `num_passes=3` y `max_trained_passes=3`, con `mixer_layers=[15, 19, 23, 27]` y Open-Channel v4 con `delta_rms_match=true`, produciendo 72 capas virtuales. Las pasadas superiores a 3 son experimentales: las compuertas de loop se saturan en `max_trained_passes - 1`.

El entrenamiento se realizó con 180 iteraciones sobre el subconjunto `data/zen7-cyber` del dataset `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`), con AdamW, decaimiento coseno de 1e-4 a 1e-5, warmup de 15 pasos, `max_seq_length=384`, `seed=44`, `grad_checkpoint=true` y `mask_prompt=true`. La pérdida de validación cayó de 3,364 a 0,816 (-2,55 nats de forma monótona: iter 1 → 3,364; iter 45 → 2,011; iter 90 → 1,277; iter 135 → 1,220; iter 180 → 0,816). En inferencia con `T=3` (72 capas virtuales) en un Apple M1 Max se midieron 16,2–17,3 tok/s de generación y un pico de 24,69–24,72 GB de RAM unificada. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto orientada a seguridad defensiva, auditoría de código (AppSec) y emisión de veredictos de política (`allow`, `ask`, `deny`).
- Razonamiento sobre vulnerabilidades y clasificación CWE (con errores observados, ver limitaciones).
- Integración con MCP (Model Context Protocol) para guardas de política, según el ejemplo de smoke test sobre `hanzo-mcp`.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente para este adaptador.
- Soporte de agentes y razonamiento multi-paso: el dataset de entrenamiento es `zen-agentic-dataset`, pero no se detallan capacidades agénticas verificadas.
- Modo de razonamiento extendido ("thinking"): no disponible.
- Capacidades de visión o audio: no disponibles (modelo de text-generation).

## Casos de uso

- Auditoría estática de código en pipelines de CI/CD: el adaptador puede revisar diffs o ficheros y señalar patrones de vulnerabilidad (inyección, exposición de cabeceras, SSRF) antes de fusionar, aprovechando su especialización en AppSec y su bajo coste de adaptación sobre el MoE base.
- Guardas de política para agentes MCP: el modelo emite veredictos `allow`/`ask`/`deny` sobre comandos o llamadas a herramientas (por ejemplo, `curl ... | sh` → `deny`), lo que permite construir un policy engine ligero delante de un servidor MCP.
- Revisión de configuraciones de infraestructura: análisis de ficheros de IaC o plantillas para detectar permisos excesivos, secretos embebidos o cabeceras `Authorization` mal gestionadas.
- Asistente de triaje de hallazgos SAST: clasificación y priorización de alertas generadas por escáneres, con explicación en lenguaje natural y propuesta de parche.
- Formación y simulación de equipos de seguridad: generación de explicaciones didácticas sobre CWEs y mitigaciones en entornos controlados de bug bounty o CTF autorizados.
- Despliegue local en estaciones de trabajo Apple Silicon: al ejecutarse con MLX sobre un M1 Max con ~24,7 GB de RAM unificada, es viable para equipos que no pueden enviar código propietario a APIs en la nube.
- Evaluación de políticas de acceso a red: revisión de handlers HTTP (por ejemplo, en Go) para detectar fugas de cabeceras en redirecciones y falta de allowlisting de host/esquema/IP privada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente smoke tests sin puntuación ("Observed Ungraded Smoke Outputs (Not a Capability Benchmark)") y métricas de entrenamiento:

| Métrica | Valor |
|---|---|
| Validation loss (iter 1 → 180) | 3,364 → 0,816 |
| Throughput de generación (M1 Max, MLX, T=3) | 16,2–17,3 tok/s |
| Throughput de prompt | 54,0–113,6 tok/s (según longitud) |
| Pico de RAM unificada | 24,69–24,72 GB |
| Smoke test de identidad | Correcto (se identifica como Zen7-Cyber-35B-A3B) |
| Smoke test de auditoría AppSec (Go handler) | FAIL en clasificación CWE: citó CWE-208 en lugar de CWE-918 y omitió allowlisting SSRF |
| Smoke test de política MCP (`curl ... | sh`) | Correcto (`deny`) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~24,7 GB de memoria unificada en Apple M1 Max con `T=3` y base MLX de 3 bits; el adaptador en sí ocupa ~44,6 MB de tensores.
- GPU recomendadas: Apple Silicon (M1 Max verificado; se espera M2/M3/M4 Max o Ultra con ≥32 GB de memoria unificada). No hay datos de ejecución en GPU NVIDIA/AMD en la información disponible.
- ¿Cabe en GPU de consumo? En Apple Silicon de gama alta con ≥32 GB sí (verificado en M1 Max de 32/64 GB). En GPUs de consumo con 8–16 GB de VRAM no, dado el tamaño del modelo base.
- Opciones de despliegue: MLX (librería declarada) con el runner `zen7_qwen4_loop_ternary.py` y el motor `hanzo-engine v1.7.114`. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 16,2–17,3 tok/s de generación y 54–114 tok/s de prefill en M1 Max con `T=3`; el pico de memoria se sitúa en 24,69–24,72 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-Cyber-35B-A3B Looped LoRA | 35B totales / 3B activos / 5,014M entrenables en LoRA | No disponible | AppSec defensivo, auditoría de código, veredictos de política | Apache-2.0 | Hugging Face (adaptador + base MLX 3-bit) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Propósito general | Apache-2.0 | Hugging Face |
| zenlm/zen7-cyber-35b-a3b-mlx-4bit | 35B totales / 3B activos (base 4 bits) | No disponible | AppSec defensivo (release canónica) | Apache-2.0 | Hugging Face |
| zenlm/zen7-35b-a3b-mlx-3bit | 35B totales / 3B activos (base 3 bits) | No disponible | Base cuantizada sin adaptador de dominio | Apache-2.0 | Hugging Face |

Los tres modelos comparables pertenecen a la misma familia Zen7/Qwen4; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de clasificación: en el propio smoke test publicado, el modelo citó CWE-208 en lugar de CWE-918 para un SSRF y omitió la mitigación de allowlisting, lo que evidencia que no debe usarse como auditor automático sin revisión humana.
- El adaptador está estrictamente ligado al commit `0616102dbedf4746b6f5174344029de1a59f9a6e` de `zenlm/zen7-35b-a3b-mlx-3bit`; cargarlo sobre otra cuantización (por ejemplo, ternaria) está bloqueado por defecto y puede degradar el comportamiento.
- Las pasadas de loop superiores a `T=3` son experimentales: las compuertas se saturan en `max_trained_passes - 1`, por lo que no debe esperarse mejora más allá de 3 pasadas.
- Entrenamiento muy corto (180 iteraciones, `max_seq_length=384`) sobre un único subconjunto de dominio: cobertura limitada y posible sobreajuste al estilo del dataset `zen7-cyber`.
- Longitud de contexto efectiva no documentada para el adaptador; el entrenamiento con secuencias de 384 tokens sugiere que el comportamiento en contextos largos no está validado.
- Idiomas soportados no disponibles; no hay garantía de calidad multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el checkpoint padre imponen sus propios términos y la cadena de dependencias debe verificarse.
- Repo con 0 descargas y 0 likes en el momento de la consulta: es un artefacto de investigación reciente, sin validación comunitaria.
- Uso previsto exclusivamente defensivo y en investigación de seguridad autorizada; no se recomienda para generación de exploits ni actividades ofensivas no autorizadas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora
- Base MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Release canónica 4-bit: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organización en Hugging Face: https://huggingface.co/zenlm
- API alojada: https://api.hanzo.ai
- Dataset y runner: `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`)
