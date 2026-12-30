# sevastopaul2041/qwen2.5-1.5b-gsm8k-grpo

## Resumen

Qwen2.5-1.5B-GSM8K-GRPO es un checkpoint de investigación derivado de Qwen2.5-1.5B mediante un proceso de ajuste fino supervisado (SFT) y posterior entrenamiento con GRPO (Group Relative Policy Optimization) sobre el conjunto de datos GSM8K. Lo publica el usuario sevastopaul2041 en Hugging Face y está orientado exclusivamente a problemas aritméticos de primaria en inglés.

La relevancia técnica reside en que documenta un experimento reproducible de post-entrenamiento con refuerzo sobre un modelo pequeño (1.543.714.304 parámetros), evaluado en 500 preguntas del test de GSM8K. Aunque la mejora frente al checkpoint SFT es marginal (+0,4 puntos porcentuales, intervalo bootstrap del 95 % que incluye cero), el trabajo es útil como referencia metodológica de cómo aplicar GRPO con recompensa binaria basada en el formato `#### <respuesta>`.

El modelo no está diseñado para uso general ni producción: es un artefacto de estudio de un solo seed y un solo benchmark, con truncamiento creciente (6,6 % de respuestas cortadas a 320 tokens).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (family `qwen2`) |
| Parámetros totales | 1.543.714.304 (≈1,5 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-1.5B; la evaluación usa 320 tokens nuevos) |
| Tipos de cuantización | No disponible (pesos publicados en BF16/mixto; repo de 6,2 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (biblioteca `transformers`), compatible con Text Generation Inference y endpoints |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-SFT (a su vez ajustado sobre el base Qwen2.5-1.5B) y sobre él aplica GRPO con `trl.GRPOTrainer` (TRL 0.24.0, PyTorch 2.8.0, Transformers 4.57.1). El entrenamiento es full-parameter, en una sola A100 de 80 GB, seed 42, precisión mixta BF16 con pesos maestros en FP32.

Hiperparámetros de la fase GRPO: 200 actualizaciones con AdamW a learning rate constante 1e-6; cuatro prompts por actualización y cuatro completions muestreadas por prompt (3.200 generaciones totales); cuatro micro-batches de cuatro por actualización. Temperatura 0,9, top-p 0,8, penalización de repetición 1,1, límite de 320 tokens, sin penalización KL. La recompensa es binaria y comprueba únicamente el número final en el formato exigido (`#### <número>`); no valida el razonamiento intermedio.

El SFT previo se realizó sobre el split `openai/gsm8k` main. No hay innovaciones técnicas adicionales destacadas (sin atención lineal, sin decodificación especulativa) ni datos de RLHF/DPO.

## Capacidades

- Generación de texto y resolución de problemas aritméticos de primaria en inglés (GSM8K).
- Razonamiento paso a paso con formato de salida controlado: línea final `#### <número>`.
- Conversacional básico mediante el chat template de Qwen2 con `add_generation_prompt=True`.
- Ajuste a instrucciones cortas cuando se prepende la instrucción de formato recomendada por el autor.
- Sin soporte documentado de tool calling / function calling.
- Sin capacidades de visión, audio, agentes ni multi-step reasoning verificadas.
- Dominio restringido a matemáticas elementales; no se reporta rendimiento en código, lógica u otras tareas.
- Idioma único: inglés.

## Casos de uso

- Evaluación académica de GRPO: reproducir el experimento (200 updates, 4 prompts × 4 completions por update, seed 42) para comparar políticas de recompensa en un modelo de 1,5 B.
- Generación de trazas de razonamiento para problemas aritméticos: el modelo produce cálculos paso a paso con longitud media de 145,1 tokens por respuesta, útil como dataset sintético de partida (validando después).
- Prototipado de pipelines de verificación numérica: el formato fijo `#### <número>` permite parseo automático en el 93,2 % de las respuestas.
- Docencia y demostraciones sobre post-entrenamiento con refuerzo en modelos pequeños, usando el checkpoint y sus métricas publicadas en la carpeta `results` del repo.
- Benchmark de referencia para experimentos comparativos de SFT frente a SFT+GRPO sobre el mismo modelo base, con la cautela de que la mejora observada (52,8 % frente a 52,4 %) es ruido estadístico.
- Test de estrés de formatos de salida: analizar el 6,6 % de respuestas truncadas a 320 tokens para diseñar límites de generación y estrategias de recuperación.

## Benchmarks y rendimiento

Evaluación greedy (un beam, 320 tokens nuevos) sobre 500 preguntas del test de GSM8K:

| Métrica | Resultado | Nota |
|---|---|---|
| Acierto estricto | 264/500 (52,8 %) | Una línea `#### número` final, coincidencia numérica exacta |
| Acierto relajado | 52,8 % | Igual que estricto |
| Acierto relajado + caja LaTeX terminal | 52,8 % | Sin ganancia |
| Respuesta final parseable | 93,2 % | Porcentaje de salidas con número final extraíble |
| Longitud media de respuesta | 145,1 tokens | — |
| Truncamiento | 6,6 % | Frente a 1,8 % en el modelo SFT |
| Ganancia frente a SFT | +0,4 pp | Intervalo bootstrap 95 % pareado: [-3,6, 4,6], incluye cero |

No se han publicado resultados de benchmarks en la información disponible más allá de GSM8K (sin comparativas por skill a nivel de comparación con modelos externos).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3–3,5 GB en BF16 para los 1,54 B parámetros, más overhead de activaciones y KV cache; con cuantización de 8 bits bajaría a ~1,5–2 GB y en 4 bits a ~1 GB (estimación estándar, no reportada por el autor).
- GPU recomendadas para entrenamiento: el autor usó una A100 de 80 GB para el GRPO full-parameter en BF16 con pesos maestros FP32.
- GPU recomendadas para inferencia: una RTX 3060 (12 GB) o superior sirve en BF16; una RTX 3070/4070 hace lo propio con holgura. Cabe en GPU de consumo de 8 GB o más en FP16/BF16.
- Opciones de despliegue: `transformers` (recomendado por el autor, con `GenerationConfig` explícito y `use_model_defaults=False`), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), y compatibilidad previsible con llama.cpp/Ollama mediante conversión a GGUF no documentada oficialmente en la información proporcionada.
- Latencia y throughput: no disponibles; el autor solo indica que el protocolo de evaluación usa greedy con un beam y 320 tokens máximos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K reportado | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-GSM8K-GRPO (este) | 1,54 B | No disponible | 52,8 % en 500 preguntas (estricto) | Apache 2.0 | Checkpoint de investigación, un seed, inglés |
| Qwen2.5-1.5B-GSM8K-SFT (base directo) | 1,54 B | No disponible | 52,4 % (calculado: 52,8 % − 0,4 pp) | Apache 2.0 | Paso previo del mismo experimento |
| Qwen2.5-1.5B-Instruct | 1,54 B | No disponible en la información proporcionada | No disponible | Apache 2.0 | Modelo general, no específico de matemáticas |

No se dispone en la información proporcionada de datos de benchmarks para otros modelos comparables (por ejemplo Llama 3.2 1B o Gemma 2 2B), por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Estudio de un único seed y un único benchmark (GSM8K); los intervalos bootstrap remuestrean preguntas, no ejecuciones de entrenamiento, por lo que la comparativa con SFT no es concluyente (el intervalo [-3,6, 4,6] incluye cero).
- Un número final correcto puede esconder cálculos intermedios inválidos; la recompensa binaria del GRPO no valida el razonamiento.
- Riesgo alto de respuestas incorrectas o truncadas: el truncamiento sube del 1,8 % al 6,6 % tras GRPO con el límite de 320 tokens.
- Sesgos: no documentados, pero es un modelo entrenado solo en inglés y sobre un dataset de problemas aritméticos escolares; no apto para dominios fuera de ese ámbito.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explícitamente contra el uso en decisiones consecuentes.
- Los valores por defecto de generación guardados no coinciden con el protocolo de evaluación; usar `GenerationConfig` explícito, `use_model_defaults=False`, padding a la izquierda y gestión de EOS según `evaluate.py`.
- Idioma único inglés; no se garantiza comportamiento en castellano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sevastopaul2041/qwen2.5-1.5b-gsm8k-grpo
- Modelo base (SFT): https://huggingface.co/sevastopaul2041/qwen2.5-1.5b-gsm8k-sft
- Pesos del padre (revisión): https://huggingface.co/sevastopaul2041/qwen2.5-1.5b-gsm8k-sft/tree/93276eaa8c593ef6c14703410febe7fc91d7cd89
- Revisión publicada de pesos: https://huggingface.co/sevastopaul2041/qwen2.5-1.5b-gsm8k-grpo/tree/d988d0655bbf935e8b685df517d38db414fdace4
- Predicciones y métricas: https://huggingface.co/sevastopaul2041/qwen2.5-1.5b-gsm8k-grpo/tree/015a3969e7655113fda4efdefe1a3ac95dd69f45/results
- Estudio y limitaciones: https://github.com/sevastopaul2047/math-reasoning-post-training
- Código de entrenamiento: https://github.com/sevastopaul2047/math-reasoning-post-training/tree/7a8a3159794cbdb5301dd4bb1dfff0237f54d02d
- Script de evaluación: https://github.com/sevastopaul2047/math-reasoning-post-training/blob/main/evaluate.py
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k/tree/740312add88f781978c0658806c59bc2815b9866
