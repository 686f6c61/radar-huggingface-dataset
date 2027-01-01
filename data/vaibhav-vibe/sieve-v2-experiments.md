# vaibhav-vibe/sieve-v2-experiments

## Resumen

Sieve v2 Experiments es un repositorio de investigación publicado por el usuario vaibhav-vibe que agrupa diez checkpoints de modelos GPT de lenguajes preentrenados desde cero en dos escalas, 60M y 125M parámetros, para evaluar una técnica de filtrado de datos a nivel de token denominada Sieve. El problema que aborda es el de la contaminación de corpus de preentrenamiento por texto generado por IA (denominado "AI slop" en la model card) y si conviene filtrar artículos completos o únicamente los tokens y expresiones características del texto sintético.

El repositorio incluye pesos entrenados con una arquitectura propia (ModernGPT, con RoPE, RMSNorm, QK-Norm, activación ReLU al cuadrado, atención causal SDPA y embeddings atados), registros de entrenamiento, auditorías de generación con 200 prompts y resultados en WikiText-2, BLiMP y LAMBADA para cinco configuraciones experimentales por escala. Es relevante porque documenta de forma reproducible la comparación entre filtrar palabras sintéticas (manteniendo el 97,0 % de los datos) y descartar artículos enteros (que elimina el 36,3 % del corpus), un compromiso habitual en la curación de datos.

Los modelos son pequeños (60M y 125M parámetros), entrenados con 121,85M tokens de entrenamiento y 2,42M tokens de validación limpia, y su valor principal es metodológico más que de uso en producción general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (ModernGPT: RoPE, RMSNorm, QK-Norm, ReLU al cuadrado, SDPA causal, embeddings atados) |
| Parametros totales | 60M y 125M según checkpoint |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

Los modelos usan ModernGPT, un transformer causal decoder-only con codificación posicional rotatoria (RoPE), normalización RMSNorm, QK-Norm, activación ReLU al cuadrado, atención escalar con producto punto (SDPA) causal y embeddings atados entre entrada y salida. Se entrenaron en precisión BF16 con `torch.compile` sobre una única GPU NVIDIA A40, en ejecuciones de 1.850 pasos (26-27 minutos en el modelo de 125M y 16 minutos en el de 60M).

El corpus de entrenamiento consta de 121,85M tokens procedentes de FineWeb-Edu y Common Corpus con fecha anterior a 2023, mezclados con fragmentos sintéticos generados por DeepSeek (`deepseek-chat`), OpenAI (`gpt-4o-mini`) y Claude (`claude-haiku-4-5`), además de controles factuales generados por IA etiquetados como limpios (`label = 0`). La validación usa 2,42M tokens limpios. Se comparan cinco brazos experimentales: arm0 sin filtrado, arm1 con filtrado por artículo completo y el mismo presupuesto de GPU, arm1_fair con filtrado por artículo completo pero 2.904 pasos (+57 % de tiempo de GPU) para igualar los tokens activos vistos, arm2 que omite las palabras marcadas por el detector y arm3 que las oculta y rellena de otro modo. Los brazos Sieve conservan el 97,0 % de los datos frente al 63,7 % del filtrado por artículo. La model card no documenta fases de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Modelado de lenguaje y evaluación de perplejidad en corpus de referencia (WikiText-2, validación propia).
- Evaluación de conocimiento gramatical mediante BLiMP y de comprensión de secuencias mediante LAMBADA.
- Capacidad de servir como línea base experimental para comparar estrategias de filtrado de datos de preentrenamiento.
- No hay soporte documentado de tool calling, function calling, agentes, modo de razonamiento extendido, visión ni audio.
- No se documenta soporte multilingüe distinto del inglés.

## Casos de uso

- Investigación reproducible sobre curación de datos: los diez checkpoints permiten reproducir la comparación entre filtrado por artículo y filtrado de tokens con el mismo presupuesto de pasos, lo que facilita validar el efecto de cada estrategia sobre perplejidad y métricas gramaticales.
- Desarrollo y calibración de detectores de contenido generado por IA: los logs y auditorías de 200 prompts por configuración sirven para medir el efecto de suprimir clichés de IA (columna "AI clichés / 1K") sobre el comportamiento generativo del modelo.
- Línea base de preentrenamiento a pequeña escala: con 60M y 125M parámetros entrenables en una sola GPU A40 en menos de 45 minutos por brazo, es adecuado para prototipar técnicas de tokenización, filtrado o normalización antes de escalar.
- Evaluación de fidelidad lingüística en modelos reducidos: BLiMP se emplea aquí para medir si el filtrado agresivo degrada la competencia gramatical, algo útil para diseñar experimentos comparativos de ablación.
- Docencia y formación en machine learning: el repositorio incluye código (github.com/vaifai/Sieve) y una demo en navegador, ideal para explicar el ciclo completo de datos, entrenamiento y evaluación con un caso controlado.
- Auditoría de generación ante prompts concretos: los archivos `samples_*.jsonl` con 200 prompts por modelo permiten inspeccionar cualitativamente cómo cambia el estilo del texto al aplicar cada estrategia de filtrado.

## Benchmarks y rendimiento

Resultados del modelo de 125M parámetros:

| Modelo | Datos conservados | Pasos (tiempo GPU) | PPL val. limpia | PPL WikiText-2 | BLiMP ↑ | LAMBADA Acc ↑ | LAMBADA PPL ↓ | Clichés de IA / 1K ↓ |
|---|---|---|---|---|---|---|---|---|
| `gpt_125m_arm0` (sin filtro) | 100 % | 1.850 (27 min) | 65,74 | 144,14 | 67,3 % | 7,2 % | 6.352 | 1,66 |
| `gpt_125m_arm1` (artículo completo, igual GPU) | 63,7 % | 1.850 (26 min) | 79,95 | 178,82 | 65,8 % | 3,5 % | 14.730 | 0,33 |
| `gpt_125m_arm1_fair` (artículo completo, +57 % GPU) | 63,7 % (rep.) | 2.904 (42 min) | 64,26 | 143,94 | 69,1 % | 7,3 % | 5.799 | 0,17 |
| `gpt_125m_arm2` (Sieve: omitir palabras de IA) | 97,0 % | 1.850 (27 min) | 66,00 | 146,15 | 67,2 % | 7,3 % | 5.900 | 0,39 |
| `gpt_125m_arm3` (Sieve: ocultar palabras de IA) | 97,0 % | 1.850 (27 min) | 66,02 | 150,48 | 66,4 % | 6,4 % | 7.352 | 0,11 |

Resultados del modelo de 60M parámetros:

| Modelo | Datos conservados | Pasos (tiempo GPU) | PPL val. limpia | PPL WikiText-2 | Slop Probe Loss ↑ | Clichés de IA / 1K ↓ |
|---|---|---|---|---|---|---|
| `gpt_60m_arm0` (sin filtro) | 100 % | 1.850 (16 min) | 71,61 | 163,08 | 2,92 | 3,94 |
| `gpt_60m_arm1` (artículo completo, igual GPU) | 63,7 % | 1.850 (16 min) | 85,41 | 193,26 | 4,79 | 0,17 |
| `gpt_60m_arm1_fair` (artículo completo, +57 % GPU) | 63,7 % (rep.) | 2.904 (25 min) | 69,29 | 156,18 | 4,58 | 0,17 |
| `gpt_60m_arm2` (Sieve: omitir palabras de IA) | 97,0 % | 1.850 (16 min) | 72,27 | 163,44 | 4,82 | 0,11 |
| `gpt_60m_arm3` (Sieve: ocultar palabras de IA) | 97,0 % | 1.850 (16 min) | 72,48 | 163,31 | 4,68 | 0,50 |

## Requisitos de hardware

- Los checkpoints de 60M y 125M parámetros ocupan pocos cientos de MB en BF16; el repositorio completo ocupa 3,7 GB por incluir pesos, logs y muestras de todos los brazos.
- Caben en cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4090, incluso GPU integradas para inferencia en cuantización ligera).
- Entrenamiento realizado en una única NVIDIA A40: 16 minutos por ejecución en el modelo de 60M y 26-27 minutos en el de 125M (42 minutos en el brazo `arm1_fair`).
- Despliegue: la model card no documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Los pesos se guardan como `best.pt` de PyTorch; no hay checkpoints en formato GGUF ni safetensors publicados en este repositorio.
- Latencia y throughput de inferencia no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Licencia | Notas |
|---|---|---|---|---|---|
| `gpt_125m_arm2` (Sieve, este repo) | 125M | no disponible | 146,15 | MIT | Datos: 97 % del corpus, 1.850 pasos |
| `gpt_125m_arm1_fair` (artículo completo, este repo) | 125M | no disponible | 143,94 | MIT | Datos: 63,7 % del corpus, 2.904 pasos (+57 % GPU) |
| `gpt_60m_arm2` (Sieve, este repo) | 60M | no disponible | 163,44 | MIT | Datos: 97 % del corpus, 1.850 pasos |
| GPT-2 Small original | 124M | 1.024 tokens | no disponible | MIT | Entrenado originalmente con WebText; no comparable en datos ni presupuesto de cómputo |

La comparativa con modelos de terceros no está documentada en la información disponible; las únicas cifras reproducibles son las internas del propio repositorio.

## Limitaciones y advertencias

- Es un repositorio de experimentos de investigación, no un modelo destinado a producción: 60M y 125M parámetros implican una calidad de generación muy limitada.
- Solo se ha entrenado en inglés y sobre 121,85M tokens, dos órdenes de magnitud por debajo de los modelos de su categoría contemporáneos.
- Riesgo alto de alucinación y de texto incoherente, derivado del tamaño y de la ausencia de ajuste por alineamiento (no consta RLHF ni DPO).
- La longitud de contexto y los tipos de cuantización no están documentados, lo que complica su integración en stacks estándar.
- No hay formatos estándar de despliegue (safetensors o GGUF) en este repositorio; los pesos están en `best.pt`.
- Las conclusiones sobre el filtrado Sieve se limitan a dos escalas pequeñas y a un único corpus; no están validadas a mayor escala.
- La licencia MIT permite uso comercial y modificación, con atribución y sin garantía.
- Las etiquetas y auditorías de "AI slop" proceden de un detector propio (`vaibhav-vibe/sieve-modernbert-v2`), por lo que los resultados dependen de su sesgo y de la distribución de los textos sintéticos usados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vaibhav-vibe/sieve-v2-experiments
- Detector asociado: https://huggingface.co/vaibhav-vibe/sieve-modernbert-v2
- Demo en navegador: https://vaibhav-vibe-sieve.static.hf.space
- Código y notebook: https://github.com/vaifai/Sieve
