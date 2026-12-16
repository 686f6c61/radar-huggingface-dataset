# stube123890/MindReader-7B-v3

## Resumen

MindReader-7B-v3 es un adaptador LoRA de interpretabilidad mecanística desarrollado por el usuario stube123890 sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Su propósito es actuar como un "descompilador" de circuitos neuronales: dado el metadato de arquitectura de un circuito y su firma conductual, genera código PyTorch ejecutable que reconstruye el cómputo del circuito. Es una herramienta especializada para investigadores que trabajan en interpretabilidad mecanística con TransformerLens.

El modelo se entrenó mediante QLoRA (cuantización 4-bit NF4, LoRA con r=16, alpha=32, dropout 0.05 sobre todas las capas lineales) con aproximadamente 8.000 ejemplos de descompilación de circuitos. El mejor checkpoint fue el de la época 2 (eval loss 0.0037), deteniéndose el entrenamiento por sobreajuste. El adaptador se distribuye en formato safetensors bajo licencia MIT, con un tamaño de repositorio de 6,9 GB que incluye todos los checkpoints intermedios.

Su relevancia radica en que automatiza una tarea habitualmente manual y costosa en interpretabilidad: traducir el comportamiento observado de un circuito a código ejecutable verificable. La evaluación independiente en Kaggle sobre 40 circuitos ciegos reporta métricas de ejecución, reglas y fidelidad entre el 95% y el 100%, lo que lo convierte en una herramienta práctica para flujos de análisis de circuitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B (modelo base); adaptador LoRA r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; adaptador en safetensors (el base admite las cuantizaciones de Qwen2.5) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros especializado en código. El adaptador se entrenó con QLoRA en precisión 4-bit NF4, con rango r=16, alpha=32, dropout 0.05 y aplicado a todas las capas lineales. El conjunto de entrenamiento consta de unos 8.000 ejemplos de descompilación de circuitos.

El entrenamiento se detuvo de forma temprana tras la época 2 por sobreajuste, siendo ese checkpoint el de menor pérdida de validación (eval loss 0.0037). El repositorio incluye los checkpoints intermedios (checkpoint-500 a checkpoint-2000) para reproducibilidad, además del adaptador final en `final/`. La tarea objetivo es generar código PyTorch ejecutable a partir de metadatos de arquitectura y firma conductual de un circuito neuronal, lo que exige razonamiento estructurado sobre grafos de cómputo y síntesis de código.

## Capacidades

- Generación de código PyTorch ejecutable a partir de descripciones de circuitos neuronales.
- Descompilación de circuitos: reconstrucción del cómputo de un circuito a partir de su metadato de arquitectura y firma conductual.
- Razonamiento estructurado sobre grafos de cómputo y arquitecturas de redes neuronales.
- Integración con el ecosistema TransformerLens para análisis de interpretabilidad mecanística.
- Soporte de generación de texto y código heredado del modelo base Qwen2.5-Coder-7B-Instruct.
- Capacidad de síntesis de código verificable (las métricas de ejecución reportadas alcanzan el 100% en el brazo MCTS sobre 40 circuitos ciegos).
- Soporte multilingüe: no disponible (no especificado en la información proporcionada).
- Tool calling / function calling: no disponible (no especificado).
- Modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Descompilación automática de circuitos en investigación de interpretabilidad: el modelo recibe el metadato de arquitectura de un circuito extraído con TransformerLens y su firma conductual, y genera código PyTorch que reproduce el cómputo; es adecuado porque se entrenó específicamente con ~8.000 ejemplos de esta tarea y reporta fidelidad del 98-100% en circuitos ciegos.
- Validación de hipótesis mecanísticas: un investigador puede generar código candidato para un circuito y ejecutarlo contra el modelo real para verificar si reproduce el comportamiento observado, acelerando el ciclo de hipótesis-verificación.
- Construcción de pipelines de análisis de circuitos a escala: al automatizar la generación de código ejecutable, permite procesar lotes de circuitos (la replicación de Kaggle evaluó 40 circuitos ciegos en una batería con Llama-3.2-1B) sin intervención manual.
- Compresión descriptiva de circuitos compuestos: el modelo se evaluó en compresión MDL sobre circuitos compuestos (compresión media de nodos AST del 1,1% en 3 circuitos), útil para representaciones compactas de circuitos.
- Educación y formación en interpretabilidad: sirve para generar ejemplos ejecutables de circuitos que los estudiantes pueden inspeccionar y modificar, con la ventaja de que el código generado es verificable.
- Reproducción de experimentos: el repositorio incluye todos los checkpoints intermedios, lo que permite a otros equipos reproducir el entrenamiento y comparar variantes del adaptador en sus propios circuitos.
- Asistencia en ingeniería de código para PyTorch: al estar basado en Qwen2.5-Coder-7B-Instruct, mantiene capacidad general de generación de código PyTorch, útil para escribir utilidades de análisis alrededor de los circuitos.

## Benchmarks y rendimiento

Replicación independiente en Kaggle (2026-12-12), 40 circuitos ciegos, batería `meta-llama/Llama-3.2-1B`, GPU T4 x2, runtime de la celda de benchmark 3435,885 s:

Suite A — 15 circuitos originales:

| Brazo | Exec % | Rule % | Fidelity % |
|---|---:|---:|---:|
| baseline | 100 | 100 | 100 |
| ours_pass1 | 100 | 100 | 100 |
| ours_mcts | 100 | 100 | 100 |

Suite B — 40 circuitos ciegos completos:

| Brazo | Exec % | Rule % | Fidelity % |
|---|---:|---:|---:|
| baseline | 98 | 95 | 98 |
| ours_pass1 | 98 | 95 | 98 |
| ours_mcts | 100 | 98 | 100 |

Compresión MDL en circuitos compuestos: compresión media de nodos AST del 1,1% sobre 3 circuitos.

Evaluación ARC Challenge — True Performance Network (2026-12-15), 0-shot, prompts planos, modo rápido (no estricto), 1x NVIDIA H100 80GB, runtime 11m 59s, 1.172 preguntas:

| Metrica | Valor |
|---|---:|
| acc_norm | 50,32% ± 1,46% |
| acc | 46,48% ± 1,46% |

Nota: `acc_norm` normaliza cada opción por su longitud antes de elegir; `acc` es precisión plana. El ±1,46% es el error estándar sobre las 1.172 preguntas. Esta métrica mide capacidad general retenida del adaptador+base, no la habilidad objetivo de descompilación de circuitos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero, pero requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct. En FP16/BF16 se estiman ~14-16 GB de VRAM; en cuantización 4-bit (NF4/GPTQ/AWQ) se reduce a ~5-6 GB; en 8-bit, ~8-9 GB.
- GPU recomendadas: NVIDIA H100 80GB (usada en la evaluación ARC), A100 40/80GB, o GPUs consumer de gama alta.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 o cuantizado; en RTX 3090 (24 GB) igualmente; en GPUs de 8-12 GB solo con cuantización 4-bit. La replicación de Kaggle se ejecutó en T4 x2 (16 GB cada una).
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen2.5-Coder-7B-Instruct, puede servirse con vLLM (soporte de adaptadores LoRA), TGI, o cargarse con la librería `peft` de Hugging Face. Para cuantización y ejecución local, llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponible. La evaluación ARC en 1x H100 80GB tardó 11m 59s para 1.172 preguntas en modo rápido; la celda de benchmark de circuitos en T4 x2 tardó 3435,885 s para 40 circuitos ciegos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (descompiladores de circuitos neuronales basados en LLM). Se incluye como referencia el modelo base sobre el que se monta el adaptador:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MindReader-7B-v3 | 7B (base) + LoRA r=16 | no disponible | Descompilación de circuitos | MIT | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible | Generación de código general | no disponible en la información | Hugging Face |
| Alternativas de descompilación de circuitos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen2.5-Coder-7B-Instruct hereda los sesgos del modelo base, no caracterizados aquí.
- Riesgo de alucinación: el modelo genera código PyTorch; aunque las métricas de ejecución y fidelidad son altas en los circuitos evaluados, el código generado debe verificarse ejecutándolo contra el modelo real antes de usarlo en producción o en conclusiones científicas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; el entrenamiento se centró en ejemplos de descompilación de circuitos, por lo que el rendimiento fuera de esa tarea (como se observa en ARC: 50,32% acc_norm) refleja capacidad general retenida más que especialización.
- Sobreajuste: el entrenamiento se detuvo tras la época 2 por sobreajuste; el adaptador puede generalizar peor a circuitos muy distintos de la distribución de entrenamiento.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene su propia licencia que debe respetarse al distribuir o desplegar el conjunto.
- Caveats para producción: es un adaptador LoRA, no un modelo autónomo; requiere cargar el modelo base. El repositorio incluye checkpoints intermedios (6,9 GB), lo que aumenta el espacio en disco. Las métricas de benchmark provienen de evaluaciones independientes en Kaggle y TPN; no hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/stube123890/MindReader-7B-v3
- Código y proyecto: https://github.com/stube123890-hue/MindReader
- Dataset: https://huggingface.co/datasets/stube123890/MindReader-10k
- Replicación en Kaggle: https://www.kaggle.com/code/syedfardeen9876zz3/mindreader-v3-benchmark-copy-3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
