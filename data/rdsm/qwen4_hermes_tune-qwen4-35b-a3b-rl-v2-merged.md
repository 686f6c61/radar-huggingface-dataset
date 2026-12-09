# rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged

## Resumen

Qwen4-hermes_tune-qwen4-35b-a3b-rl-v2-merged es un ajuste fino por refuerzo del modelo base Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario rdsm en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de 35B parámetros con unos 3,8B activos por token, más una tabla PLE de n-gramas de 20,5B parámetros y cabezas MTP de 0,86B, sobre una arquitectura híbrida de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de Qwen Sparse Attention y un contexto de hasta 1M tokens.

El modelo resuelve el problema de dotar a un LLM de capacidades agénticas de terminal y razonamiento multi-turno mediante aprendizaje por refuerzo online puro (RLVR con GSPO/GRPO), sin demostraciones SFT escritas por humanos ni jueces LLM externos. La versión v2 incorpora las técnicas Terminal-RSI (descuento multiplicativo de longitud en zona libre, remuestreo autoguiado por fallos) y un "souping" SVD de Eckart-Young en float64 que fusiona el campeón v1 con el campeón v2, y luego se integra en los pesos FP8 nativos del base.

Es relevante ahora porque demuestra un ciclo completo de investigación autónoma: diseño, entrenamiento, fusión, auditoría y evaluación realizados de forma automática, con verificación SHA-256 bit a bit de los tensores no modificados y receta reproducible sobre una única GPU A100 de 80 GB. La licencia Apache 2.0 facilita su adopción comercial, aunque el autor advierte explícitamente de que se evalúe en tareas propias antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), con tabla PLE de n-gramas y cabezas MTP |
| Parámetros totales | 56.823.261.843 (56,8B, según safetensors) |
| Parámetros activos | 3,8B por token (MoE de 256 expertos enrutados) |
| Longitud de contexto | 1M tokens (según model card del base) |
| Tipos de cuantización | FP8 nativo (E4M3, pesos del base); LoRA BF16 disponible por separado; adaptador oQ4e-MLX en la familia v1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), transformers |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen4-35B-A3B-FP8: un transformer MoE híbrido de 40 capas en el que 30 capas usan Gated DeltaNet (atención lineal con estado recurrente) y 10 usan Qwen Sparse Attention, con 256 expertos enrutados en FP8, una tabla PLE de n-gramas de 20,5B parámetros y cabezas de predicción MTP de 0,86B. El ajuste se aplica mediante LoRA de rango 32 y alpha 64 sobre 130 proyecciones BF16 no cuantizadas (in_proj_qkv, in_proj_z, out_proj en las capas GDN; q_proj, k_proj, v_proj, o_proj en las capas QSA), lo que supone 28,51M parámetros entrenables (0,050% de los pesos almacenados).

El entrenamiento es RL online puro con GSPO (eps_low=0,004, eps_high=0,006, beta=0,002, lr=8e-6). La etapa 1 (30 pasos) se ejecutó sobre una RTX PRO 6000 de 96 GB con 64 rollouts por paso y max_turns=10. La etapa 2 v2 (25 pasos) se calentó desde el checkpoint 30 de la etapa 1 y se entrenó sobre una A100-SXM4-80GB con max_turns=14, max_tokens_per_turn=3072 y max_seq_length=18432, incorporando las innovaciones de Terminal-RSI: zona libre multiplicativa de longitud (sin penalización hasta 3.600 tokens de acción, 5 turnos y 12.000 caracteres de razonamiento por turno, con decaimiento de 1,0 a 0,55 hasta el límite de 10.000 tokens) y remuestreo autoguiado por fallos (peso 4,0x cerca de p_hat=0,50, enfriamiento a 0,20x con p_hat>=0,85 y cooldown de 0,15x a 0,85x en tareas con 0% de éxito). La fusión final usa un "souping" SVD de Eckart-Young en float64 con r=32 al 50/50 entre el campeón v1 y el v2, integrado en FP32→BF16 IEEE-754 RNE sobre las 130 proyecciones, preservando bit a bit los 64.231 tensores restantes (verificado por SHA-256).

## Capacidades

- Generación de texto y razonamiento multi-turno con cadenas de pensamiento extensas (hasta 12.000 caracteres por turno en zona libre).
- Ejecución de tareas agénticas de terminal: el modelo fue entrenado con RLVR sobre tareas interactivas de tipo Hermes Agent y Terminal-RSI.
- Razonamiento de horizonte largo: rollouts de hasta 14 turnos y 18.432 tokens de secuencia durante el entrenamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del codificador visual del base.
- Soporte de tool calling y function calling implícito en el formato agéntico del base (no detallado explícitamente en la model card).
- Modos de esfuerzo configurables (high, low, off) heredados de la receta qwen4_mixed.
- Capacidades multilingües: no disponible.
- Etiquetas think para modos de razonamiento (heredadas del base).

## Casos de uso

- Automatización de operaciones en terminal: el modelo puede encadenar comandos, interpretar salidas y corregir errores a lo largo de hasta 14 turnos, gracias a su entrenamiento específico en tareas de terminal con RLVR.
- Agentes de ingeniería de software de horizonte largo: con 1M de contexto y razonamiento de hasta 12.000 caracteres por turno, es adecuado para tareas de refactorización o depuración que requieren mantener estado durante muchas interacciones.
- Asistente de investigación autónoma: su receta de RL con remuestreo por fallos lo hace idóneo para pipelines donde el agente debe reintentar tareas con baja tasa de éxito inicial y aprender de los fallos.
- Evaluación comparativa de recetas RL: al ser un modelo con procedencia documentada (SHA-256, merge_provenance.json), sirve como referencia reproducible para investigar souping SVD y GSPO.
- Despliegue con multi-LoRA: la versión adaptadora BF16 de 54,41 MiB permite servir el ajuste sobre el base FP8 con vLLM u otros servidores compatibles, reduciendo coste de almacenamiento.
- Prototipado de agentes con visión: al conservar el codificador visual del base, puede usarse en tareas image-text-to-text dentro de flujos agénticos.
- Inferencia en una sola GPU de 80 GB: el formato FP8 nativo y los 60,2 GB del repo permiten desplegarlo en A100/H100 sin cuantización adicional.

## Benchmarks y rendimiento

La model card solo reporta la validación interna del entrenamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Métrica | Resultado |
|---|---|
| Validación dual interna (80 tareas: 40 val_high + 40 val_off) | 80/80 (100,0%), 79/80 estricto limpio, recompensa media 11,684 |
| Punto de partida de la validación | 73/80 (91,25%) |
| Retención de energía media en el souping SVD | 0,999979 |
| Tensores no modificados verificados | 64.231/64.231 (SHA-256) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB en FP8 nativo (tamaño del repo), más overhead de KV cache; con contexto de 1M tokens el consumo de KV cache crece de forma significativa.
- GPU recomendadas: A100-SXM4-80GB (usada en entrenamiento), H100 80GB, RTX PRO 6000 96GB.
- Cabe en GPU de consumo: no en FP8 completo; sería necesario cuantizar a 4 bits (el repo v1 ofrece una variante oQ4e-MLX) para acercarse a 24 GB, aunque no se garantiza que quepa en RTX 4090.
- Opciones de despliegue: transformers (librería declarada), vLLM (usado en el entrenamiento con sleep/wake colocado), endpoints_compatible; llama.cpp/Ollama no confirmados para FP8 nativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (v2 merged) | 56,8B | 3,8B | 1M | Apache 2.0 | Ajuste RL sobre Qwen4-35B-A3B-FP8, FP8 nativo |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B MoE + 20,5B PLE | 3,8B | 1M | Apache 2.0 | Sin ajuste agéntico RL |
| rdsm v1 merged | 56,8B | 3,8B | 1M | Apache 2.0 | Generación anterior, CoT más comprimida |
| rdsm v2 LoRA | 28,51M entrenables | — | 1M | Apache 2.0 | Adaptador BF16 de 54,41 MiB para multi-LoRA |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación autónoma: el autor advierte explícitamente de que se evalúe en tareas propias antes de usarlo en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar publicados que permitan estimarlo.
- Sesgos conocidos: no disponibles; no se documenta composición del dataset ni auditoría de sesgos.
- Idiomas soportados: no disponibles, lo que limita la confianza en uso multilingüe.
- La validación interna (80/80) es sobre tareas del propio pipeline de entrenamiento, no sobre conjuntos públicos, por lo que puede estar sobreajustada a esa distribución.
- El contexto de 1M tokens implica un coste elevado de KV cache en producción.
- El formato FP8 nativo requiere hardware con soporte FP8 (A100/H100 o superior); en GPUs de consumo habría que recurrir a cuantizaciones adicionales no verificadas para esta versión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-merged
- Adaptador LoRA v2: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Familia v1 LoRA: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-lora
- Familia v1 merged: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged
- Familia v1 oQ4e-MLX: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx
- Paper Terminal-RSI: arXiv:2610.22192
- Paper GSPO/GRPO: arXiv:2402.03300
- Paper adicional referenciado: arXiv:2503.14476
- Paper adicional referenciado: arXiv:2503.20783
- Paper adicional referenciado: arXiv:2507.18071
- Paper adicional referenciado: arXiv:2203.05482
