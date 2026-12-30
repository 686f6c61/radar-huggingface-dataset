# WILL-GSL/Laniakea-1.5B-from-scratch

## Resumen

Laniakea-1.5B-from-scratch es un modelo de lenguaje decoder-only de 1.513.627.776 parámetros entrenado desde inicialización aleatoria por el autor WILL-GSL, con un enfoque *Chinese-first* y un tokenizador propio de 65k tokens. Se publica como research preview bajo licencia MIT en formato bfloat16 safetensors, con una ventana de contexto de 4.096 tokens y pesos organizados en el layout de `Qwen3ForCausalLM` envueltos por una implementación propia (`model_type: laniakea`) que exige `trust_remote_code=True`.

El checkpoint alojado en el Hub es el SFT-10.2 final (paso 6.000 tras 307.680 filas de SFT en 6.000 pasos empaquetados), resultado de un preentrenamiento de 45,8B tokens (41,5B principales + 4,3B de anneal) ejecutado sobre 2 × A800 80GB a ~21,6k tok/s y 31% de MFU en precisión 6ND. No es un fine-tune de Qwen: todos los pesos provienen de inicialización aleatoria en el run de preentrenamiento de Laniakea.

Su relevancia radica en ser un ejercicio completo y auditable de entrenamiento from-scratch con informe técnico, repositorio de código y una "regla" de evaluación interna congelada (610 ítems `judge_v5`) que permite comparar brazos experimentales del mismo autor. No obstante, su punto de referencia no es un benchmark público estándar, sino un tablero interno, y el modelo no incluye RLHF, DPO, plantilla de chat ni validación de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, GQA (16 cabezas de atención / 4 KV), QK-norm, RMSNorm, SwiGLU y embeddings atados; `hidden_size=2304`, 28 capas, `head_dim=144` |
| Parametros totales | 1.513.627.776 (1,51B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos bfloat16 safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (un único archivo, bfloat16); repo de 3,0 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa decoder-only de 1,51B parámetros con `hidden_size=2304`, 28 capas, 16 cabezas de atención con 4 cabezas KV (GQA), `head_dim=144`, SwiGLU con dimensión intermedia 5.120, RoPE, QK-norm, RMSNorm y embeddings atados. El tokenizador es propio, de 65k tokens. Los pesos se exportan en el layout de `Qwen3ForCausalLM` pero se cargan mediante las clases `LaniakeaConfig`/`LaniakeaForCausalLM` (`model_type: laniakea`), por lo que la carga requiere `trust_remote_code=True`; según la model card, los logits exportados coinciden con el checkpoint fuente con coseno 0,999833 y |Δ| máximo 0,2923.

El preentrenamiento consumió 45,8B tokens (41,5B principales más 4,3B de anneal) sobre 2 × A800 80GB desde inicialización aleatoria, a ~21,6k tok/s y 31% de 6ND MFU, guardando la base en el paso 233.000 (45,81B tokens). Después se aplicó SFT-10.2 sobre 307.680 filas en 6.000 pasos empaquetados. No hubo RLHF ni DPO, y el autor indica explícitamente que no se realizó validación de red teaming. La evaluación se llevó a cabo con un tablero interno congelado de 610 ítems limpios en 12 dimensiones y una regla determinista `judge_v5`; el autor advierte que sus "reglas" no son intercambiables entre brazos experimentales (comparar el 334/610 de la regla `judge_v5` con el 361 del medidor semántico antiguo de V5 clean sería incorrecto).

## Capacidades

- Generación de texto en modo *completion* (sin plantilla de chat ni comportamiento de asistente).
- Razonamiento y tareas agénticas: el autor indica que es el brazo recomendado para agentes, razonamiento intensivo y traducción, con mejoras dentro del mismo medidor frente a V5 clean (agente 48/125 vs 41/125; razonamiento 17/47 vs 14/47; traducción 22/30 vs 20/30).
- Soporte multilingüe limitado a chino e inglés, con formato de pregunta/respuesta en chino (`问：…` / `答：`).
- Generación en modo greedy, que es la configuración que el autor ha probado; los ajustes de muestreo no están calibrados.
- No se documentan capacidades de visión, audio, tool calling nativo, function calling, modo thinking ni etiquetas think.

## Casos de uso

- Evaluación comparativa interna de investigación: el checkpoint sirve como brazo de referencia (SFT-10.2) frente a los otros brazos no publicados del autor (V5 clean, V19 SFT-2, V11 HardBench, V7d) bajo una regla congelada de 610 ítems, permitiendo medir deltas por dimensión (agente, razonamiento, traducción) sin comparar tableros distintos.
- Traducción zh↔en en pipelines de batch: el autor reporta su mejor resultado en la dimensión de traducción (22/30 frente a 20/30 del brazo V5), y el formato de completion con `问：…`/`答：` permite integrarlo en scripts de traducción por lotes sin plantilla de chat.
- Reproducción de entrenamiento from-scratch: con el informe técnico y el repositorio de código como contexto, el checkpoint actúa como evidencia reproducible de un run completo de 45,8B tokens en 2 × A800, útil para calibrar presupuestos de cómputo, MFU y rendimiento de transformadores de ~1,5B.
- Experimentos de confirmación de formato de prompt: al ser un modelo de completion sin chat template, sirve para estudiar cómo afectan los formatos `问：…\n答：` frente a instrucciones libres en modelos pequeños entrenados sin instrucciones, un escenario común al ajustar modelos zh-first.
- Estudio de transferencia de layout entre arquitecturas: dado que los pesos se exportan en layout `Qwen3ForCausalLM` con un wrapper propio y el autor documenta un coseno de 0,999833 frente al checkpoint original, el modelo resulta útil para validar pipelines de conversión de pesos entre implementaciones PyTorch personalizadas y `transformers`.
- Base de partida para proyectos de ajuste en chino de dominio restringido: la licencia MIT y los 4.096 tokens de contexto permiten usar el checkpoint como punto de partida para SFT adicional en tareas concretas (atención al cliente en chino, resúmenes técnicos), sin trabar el uso comercial por licencia, aunque con la salvedad de que no hay validación de seguridad ni RLHF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente mediciones sobre tableros internos del autor, que se resumen a continuación por transparencia:

| Medidor (interno) | Resultado | Nota del autor |
|---|---|---|
| 610 clean board, regla `judge_v5` | 334/610 (54,8%) | Frente a V5 clean 330/610; McNemar exacto emparejado p = 0,769, sin significación estadística |
| Agente (misma regla) | 48/125 | +7 frente a V5 clean (41/125) |
| Razonamiento (misma regla) | 17/47 | +3 frente a V5 clean (14/47) |
| Traducción (misma regla) | 22/30 | +2 frente a V5 clean (20/30) |
| Discordancias emparejadas | 54 vs 50 | Frente a V5 clean |

No hay datos MMLU, HumanEval, GSM8K ni equivalentes públicos. El autor advierte explícitamente que el medidor semántico antiguo (361 en V5 clean) y la regla `judge_v5` (334 en SFT-10.2) no son intercambiables ni restables entre sí.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 3 GB de pesos más los estados de activación; cabe en GPUs consumer con 8 GB o más, aunque no se publican mediciones de VRAM ni latencias concretas.
- GPU recomendadas: el autor probó la carga e inferencia en A800 80GB; para uso práctico, cualquier GPU Ampere o posterior con soporte bfloat16 y suficiente VRAM (RTX 3090/4090, A10, L4, A100, H100).
- No se reportan medidas de latencia ni throughput de inferencia. El único dato de rendimiento indicado es el del entrenamiento: ~21,6k tok/s y 31% 6ND MFU sobre 2 × A800.
- Opciones de despliegue: carga directa con `transformers` 5.17.0 (`AutoModelForCausalLM` con `trust_remote_code=True`), `torch 2.8.0`, `tokenizers 0.23.2` y `safetensors 0.8.0`. No se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI, y la necesidad de `trust_remote_code=True` con un config propio (`model_type: laniakea`) condiciona el soporte de esos motores.
- Distribución del repositorio: 3,0 GB en un único archivo safetensors bfloat16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento público |
|---|---|---|---|---|---|---|
| Laniakea-1.5B (SFT-10.2) | 1,51B denso | 4.096 | zh, en | MIT | 1 checkpoint en HF, requiere `trust_remote_code` | No disponible (solo tablero interno 334/610) |
| V5 clean (brazo interno del mismo autor) | ~1,5B (misma familia) | No disponible | zh, en | No publicada | No redistribuido (solo host de entrenamiento, `.pt`) | Tablero interno 330/610 con la misma regla |
| V19 SFT-2 (brazo interno del mismo autor) | ~1,5B (misma familia) | No disponible | zh, en | No publicada | No redistribuido | Tablero interno 311/610 con la misma regla |
| V11 HardBench (brazo interno del mismo autor) | ~1,5B (misma familia) | No disponible | zh, en | No publicada | No redistribuido | HardBench v1 37/90; 610 rule 317 |

No se dispone de una comparativa pública frente a modelos de terceros de ~1,5B (por ejemplo, familias Qwen, Gemma o SmolLM) en la información proporcionada; el autor solo compara contra sus propios brazos internos y advierte que los medidores no son intercambiables.

## Limitaciones y advertencias

- Es un *research preview* entrenado únicamente con SFT: no hay RLHF, DPO, validación de red teaming ni garantías de seguridad en producción.
- No incluye plantilla de chat (`chat_template`); es un checkpoint de completion. Fuera del formato `问：…\n答：` el comportamiento puede degradarse, y no debe esperarse un comportamiento de asistente general.
- El formato de generación probado por el autor es greedy decoding; los ajustes de muestreo (temperatura, top-p) no están calibrados.
- Riesgo de alucinación típico de un modelo de 1,5B entrenado con 45,8B tokens y sin etapa de alineación; el autor no documenta tasas de alucinación ni evalúa robustez.
- Cobertura idiomática limitada a chino e inglés; no se documenta rendimiento en otros idiomas.
- Ventana de contexto de 4.096 tokens, adecuada para tareas cortas pero insuficiente para documentos largos o conversaciones extendidas.
- La carga exige `trust_remote_code=True` y un config `LaniakeaConfig` propio (`model_type: laniakea`), lo que implica ejecutar código del repositorio y reduce la compatibilidad con motores de inferencia estándar.
- Licencia MIT: permite uso comercial sin restricciones específicas, pero el autor declara explícitamente la ausencia de garantía de seguridad en producción.
- Los resultados reportados proceden de tableros internos del autor; no son comparables con benchmarks públicos ni con otros medidores internos, y la diferencia de +4 ítems frente a V5 clean no es estadísticamente significativa (p = 0,769).
- Los demás brazos experimentales (V5 clean, V19 SFT-2, V11 HardBench, V7d) no están en este repositorio y, según la model card, no se redistribuyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WILL-GSL/Laniakea-1.5B-from-scratch
- Informe técnico (referenciado en el repo): technical-report.pdf
- Repositorio de código de entrenamiento: https://github.com/Apple-TWININGS/Training-1.514B-transformer-from-scratch
- Auditoría de SFT-10: https://github.com/Apple-TWININGS/Training-1.514B-transformer-from-scratch/blob/main/docs/audit/sft10-1-sft10-2-20261225.md
- Ejemplo de inferencia (referenciado en el repo): inference_example.py
