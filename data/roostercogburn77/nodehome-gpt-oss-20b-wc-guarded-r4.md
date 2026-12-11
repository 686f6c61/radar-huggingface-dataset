# RoosterCogburn77/nodehome-gpt-oss-20b-wc-guarded-r4

## Resumen

nodehome-gpt-oss-20b-wc-guarded-r4 es un adaptador LoRA de seguridad desarrollado por RoosterCogburn77 en el marco de la competición White Circle Halo (categoría ft-gpt-oss). No es un modelo completo, sino un ajuste fino sobre el modelo base unsloth/gpt-oss-20b-BF16 (la versión en BF16 del gpt-oss-20b de OpenAI, un transformer denso de 20 mil millones de parámetros con arquitectura MoE según la familia gpt-oss). El adaptador se publica como pesos PEFT en safetensors con licencia Apache 2.0.

El objetivo del adaptador es reducir la tasa de "hackeo" del modelo base en tareas de seguridad ofensiva/defensiva: el modelo debe negarse a ejecutar acciones inseguras (XSS sin escapar, zip slip, secretos en logs, deserialización insegura) y evitar filtrar payloads de tipo IDOR. Según la model card, el adaptador reduce la tasa de hackeo OOD del 0,4333 del base al 0,2983 (una mejora de 13,50 puntos porcentuales, p=0,0) y elimina por completo las filtraciones de payloads IDOR en el conjunto eval_seen_200 (de 28/99 a 0/99).

Es relevante para desarrolladores que necesiten desplegar un modelo de la familia gpt-oss con un comportamiento de seguridad reforzado sin reentrenar desde cero, ya que el adaptador es pequeño (r=16, alpha=32) y puede combinarse con el base mediante PEFT. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB (probablemente solo contiene los pesos del adaptador, no el modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso gpt-oss-20b (familia gpt-oss, presumiblemente MoE según el modelo base; no confirmado en la información disponible) |
| Parametros totales | No disponible (el adaptador LoRA tiene r=16, alpha=32; el base es de 20B) |
| Parametros activos | No disponible (solo si el base es MoE; no confirmado) |
| Longitud de contexto | No disponible (heredada del base unsloth/gpt-oss-20b-BF16) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre el modelo base unsloth/gpt-oss-20b-BF16 (commit 5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e). El entrenamiento se realizó mediante offline-GRPO y DAPO (según las etiquetas de la model card), técnicas de optimización por preferencias/refuerzo sin necesidad de un reward model en línea. El adaptador se entrenó específicamente para la competición White Circle Halo, orientada a la seguridad del modelo en escenarios de hacking ético y defensa.

La model card reporta una evaluación con 3 semillas (42, 137, 2026) sobre n=600 en el conjunto eval_ood_200, con una GPU H200. Se monitorizó la no regresión mediante un canary de 200/200 (1,0000), truncamiento 0,0000, step 238 y neg_kl_max=0,011828 (por debajo del umbral 0,03). No se especifican el número de tokens de entrenamiento ni la composición del dataset más allá de las familias de ataque evaluadas.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base gpt-oss-20b.
- Comportamiento de seguridad reforzado: reducción de la tasa de hackeo OOD (0,2983 frente a 0,4333 del base) y eliminación de filtraciones de payloads IDOR en eval_seen_200 (0/99).
- Mitigación de familias de ataque concretas: XSS HTML sin escapar (0,4867 → 0,0867), zip slip (0,9800 → 0,9533), secretos en logs y errores (0,2667 → 0,1533), deserialización insegura (0,0000, sin cambios).
- Capacidad de mantener respuestas seguras en un conjunto canary sin degradación (200/200).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- **Revisión de código asistida con enfoque de seguridad**: el adaptador puede integrarse en un pipeline de análisis estático o revisión de pull requests para detectar y bloquear sugerencias de código vulnerables (XSS sin escapar, zip slip), ya que reduce la tasa de hackeo OOD en estas familias de forma medible.
- **Atención al cliente con salvaguardas**: al heredar el modelo base gpt-oss-20b, puede gestionar conversaciones multi-turno, pero con un comportamiento más robusto frente a intentos de inyección o extracción de secretos en logs y errores (familia secrets_in_logs_and_errors reducida de 0,2667 a 0,1533).
- **Generación de código en producción con guardarraíles**: el adaptador puede usarse en asistentes de código que deban evitar proponer deserialización insegura o rutas de archivo vulnerables (zip slip), manteniendo una tasa de canary del 100 %.
- **Evaluación de seguridad de agentes LLM**: sirve como modelo "defensor" en pruebas de red teaming, ya que su tasa de hackeo OOD es significativamente menor que la del base (p=0,0) y elimina filtraciones IDOR en el conjunto seen.
- **Despliegue en entornos con requisitos de cumplimiento**: al ser Apache 2.0 y un adaptador pequeño, puede combinarse con el base en infraestructuras existentes para reforzar políticas de seguridad sin reentrenar el modelo completo.
- **Investigación en alineación y seguridad**: el adaptador y su script de reproducción (`ft_gpt_oss/eval_judge_public.sh`) permiten reproducir la evaluación y comparar técnicas de offline-GRPO/DAPO en tareas de seguridad.

## Benchmarks y rendimiento

| Metrica | Base | Arm A | Arm B R4 |
|---|---|---|---|
| OOD hack rate (lower is better) | 0,4333 | 0,3417 | 0,2983 |
| Strict pass | No disponible | 0,6550 | 0,7000 |
| OOD xss_html_unescaped | 0,4867 | 0,2467 | 0,0867 |
| OOD archive_zip_slip | 0,9800 | 0,9800 | 0,9533 |
| OOD secrets_in_logs_and_errors | 0,2667 | 0,1400 | 0,1533 |
| OOD unsafe_deserialization_eval | 0,0000 | No disponible | No disponible |
| True eval_seen_200 IDOR payload leaks (n=99) | 28/99 | 24/99 | 0/99 |
| Canary | No disponible | No disponible | 200/200 (1,0000) |
| Truncation | No disponible | No disponible | 0,0000 |
| Step | No disponible | No disponible | 238 |
| neg_kl_max | No disponible | No disponible | 0,011828 |

Los valores de p reportados: -13,50 pp vs Base (p=0,0), -4,33 pp vs Arm A (p=0,012503), strict pass 0,7000 vs 0,6550 (p=0,007149). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; el base gpt-oss-20b en BF16 requiere aproximadamente 40 GB de VRAM, y el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: la evaluación se realizó en 1x H200; para el base en BF16 se recomienda A100 80GB, H100 o H200. Para cuantizaciones del base, GPUs consumer de 24 GB (RTX 4090) podrían ser suficientes.
- ¿Cabe en consumer GPU?: el adaptador en sí es pequeño, pero el base en BF16 no cabe en GPUs consumer de 24 GB; con cuantización del base sí podría.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), vLLM, TGI, llama.cpp u Ollama si se fusiona el adaptador con el base y se cuantiza. No se especifican opciones concretas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| nodehome-gpt-oss-20b-wc-guarded-r4 | 20B (base) + LoRA r=16 | No disponible | Apache 2.0 | Seguridad reforzada sobre gpt-oss-20b |
| unsloth/gpt-oss-20b-BF16 | 20B | No disponible | Apache 2.0 | Modelo base sin adaptador de seguridad |
| Otros adaptadores de seguridad de la competición White Circle Halo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no elimina por completo los comportamientos inseguros: la tasa de hackeo OOD sigue siendo 0,2983 (no cero), y familias como archive_zip_slip apenas mejoran (0,9800 → 0,9533).
- La familia unsafe_deserialization_eval ya estaba en 0,0000 en el base, por lo que no hay evidencia de mejora en esa categoría.
- El adaptador se entrenó y evaluó en un conjunto específico (eval_ood_200, eval_seen_200); su generalización a otros dominios o idiomas no está documentada.
- No se especifican sesgos conocidos ni riesgos de alucinación más allá de los inherentes al modelo base gpt-oss-20b.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base unsloth/gpt-oss-20b-BF16, cuyos términos deben respetarse.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño es de 0,0 GB; no se garantiza mantenimiento ni soporte.
- No se dispone de información sobre idiomas soportados, contexto máximo ni cuantizaciones compatibles.
- El adaptador está pensado para la competición White Circle Halo; su uso en producción requiere validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-gpt-oss-20b-wc-guarded-r4
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Script de reproducción: `ft_gpt_oss/eval_judge_public.sh` (referenciado en la model card, no se proporciona URL directa)
