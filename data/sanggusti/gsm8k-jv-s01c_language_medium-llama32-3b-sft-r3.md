# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como artefacto de investigación dentro de un estudio de preference tuning nativo sobre lenguas de bajos recursos (configuración `s01c_language_medium`, semilla 33). El objetivo declarado es mejorar el rendimiento en aritmética de enunciados (GSM8K) en javanés (`jv`), un idioma con escasa representación en los corpus de entrenamiento de los modelos base.

El modelo se entrena sobre el dataset `sanggusti/gsm8k-jv-rft` (395 filas, revisión fijada) con LoRA de rango 16 en todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), 3 épocas y tasa de aprendizaje 2e-4. El resultado es un adaptador/checkpoint de 3B parámetros con licencia MIT declarada en la model card, orientado a experimentación académica más que a despliegue en producción.

Su relevancia radica en documentar un protocolo reproducible de ajuste para razonamiento numérico en javanés, con evaluación mediante `numeric_match_locale` sobre 1319 ejemplos y una precisión reportada de 0,3343 (IC Wilson 95 %: [0,309, 0,360]). No obstante, el delta frente al modelo base no está publicado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.2 3B, no confirmada aqui) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF/AWQ/INT8 no publicada) |
| Idiomas soportados | javanes (`jv`) como idioma objetivo de entrenamiento; el modelo base soporta multilingue pero no se detalla |
| Licencia | MIT (segun la model card); la licencia del modelo base Llama 3.2 3B es la Llama 3.2 Community License |
| Formato de pesos | safetensors |
| Tamano del repo | 6,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft` (395 filas, rev. `a3b0e161...`) |
| Metodo | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros. Sobre él se aplica un ajuste supervisado (SFT) con LoRA de rango 16 y alpha 32, con dropout 0,05 y módulos objetivo todos los lineales (`down_proj`, `o_proj`, `gate_proj`, `q_proj`, `up_proj`, `k_proj`, `v_proj`). El entrenamiento usa 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y `train_on_inputs=True`. La semilla es 33.

Los datos provienen de `sanggusti/gsm8k-jv-rft` (395 filas, cobertura 0,395 según la model card), un conjunto derivado de GSM8K traducido/adaptado al javanés con etiquetas de preferencia o recompensa (RFT, rejection fine-tuning). No se detalla el número total de tokens de entrenamiento ni la composición completa del dataset. La evaluación se realiza con el scorer `numeric_match_locale` (comparación numérica consciente de la configuración regional), decodificación greedy (temperatura 0,0) y `max_tokens` 2048.

## Capacidades

- Generación de texto en javanés, orientada a resolución de problemas aritméticos de enunciado (GSM8K).
- Razonamiento numérico multi-paso en el dominio de matemáticas escolares.
- Hereda las capacidades del modelo base Llama 3.2 3B Instruct: instrucciones, código y diálogo, aunque el ajuste LoRA puede degradar ligeramente tareas fuera del dominio.
- Soporte de tool calling / function calling: no disponible explícitamente en la información; el modelo base Llama 3.2 Instruct lo soporta, pero no se confirma tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: el entrenamiento se centra en `jv`; el resto de idiomas depende del base y no está evaluado.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no soportadas (modelo de texto).

## Casos de uso

- Investigación en NLP de bajos recursos: reproducir el protocolo RFT-SFT con LoRA sobre Llama 3.2 3B para medir mejoras en razonamiento aritmético en javanés, usando el scorer `numeric_match_locale` como métrica estandarizada.
- Evaluación comparativa de métodos de ajuste: servir como punto de referencia (semilla 33, config `s01c_language_medium`) frente a otros checkpoints de la misma serie para estudiar la varianza entre semillas y configuraciones.
- Generación de soluciones paso a paso a problemas de matemáticas escolares en javanés: útil como asistente educativo offline en entornos con recursos limitados, dado el tamaño de 3B.
- Benchmark de cuantización: al ser un modelo de 3B en safetensors, permite medir la degradación de precisión al cuantizar a GGUF Q4/Q5 en tareas aritméticas en javanés.
- Fine-tuning posterior (continual learning): el checkpoint puede servir de inicialización para experimentos adicionales de SFT o DPO en javanés, aprovechando que la arquitectura y los módulos LoRA son estándar.
- Análisis de sesgos lingüísticos: estudiar cómo un modelo predominantemente anglófono se comporta en un idioma de bajos recursos tras un ajuste mínimo (395 ejemplos), documentando brechas de rendimiento frente al inglés.
- Prototipado de asistentes locales en dispositivos con GPU de consumo: con 3B parámetros cabe en GPUs de 8-12 GB en cuantización de 4-8 bits, adecuado para demos de investigación.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3343 [0,309, 0,360] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |

El intervalo es Wilson al 95 %. La precisión del modelo base en la misma partición no se publica (`?`), por lo que no es posible calcular la mejora neta. No hay resultados de MMLU, HumanEval, GSM8K en inglés u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia por tamaño (3B parámetros en safetensors, repo de 6,5 GB): en fp16 requiere aproximadamente 6-7 GB de VRAM; en cuantización de 8 bits, ~3,5-4 GB; en 4 bits, ~2-2,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100.
- GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más en fp16 y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque al ser un Llama 3.2 3B estándar debería ser convertible a GGUF; no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-jv-s01c...-r3) | 3B | no disponible | GSM8K-jv: 0,3343 | MIT (card) / Llama 3.2 Community (base) | Hugging Face, 90 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128k (segun documentacion oficial de Llama 3.2) | no evaluado en esta ficha | Llama 3.2 Community License | Hugging Face, ampliamente disponible |
| Otros checkpoints de la serie `s01c_language_medium` (otras semillas) | 3B | no disponible | no disponible en esta informacion | MIT (card) | Hugging Face (mismo autor) |

No se dispone de datos comparativos con modelos especializados en javanés (p. ej. modelos indonesios) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está validado para producción.
- Precisión baja en la tarea objetivo: 0,3343 en GSM8K-jv implica que aproximadamente dos de cada tres problemas se resuelven incorrectamente.
- Delta frente al base desconocido: no se publica la precisión del modelo base en la misma partición, por lo que no se puede confirmar que el ajuste mejore al base.
- Riesgo de alucinación: como todo modelo de 3B, puede generar cadenas de razonamiento plausibles pero incorrectas; en matemáticas esto es especialmente problemático.
- Cobertura de datos limitada: solo 395 filas de entrenamiento (cobertura 0,395), lo que puede provocar sobreajuste y poca generalización a otros dominios o formatos de problema.
- Idiomas: el ajuste se centra en javanés; el rendimiento en otros idiomas no está evaluado y puede degradarse respecto al base.
- Licencia: la model card declara MIT, pero el modelo base Llama 3.2 3B está sujeto a la Llama 3.2 Community License, cuyos términos (incluida la política de uso aceptable y la atribución) deben respetarse en cualquier uso derivado. Verificar compatibilidad antes de uso comercial.
- Sin datos de cuantización ni de despliegue en producción (vLLM, TGI, etc.).
- El recuento de parámetros no está verificado y el tamaño del repo (6,5 GB) es superior al esperado para un checkpoint de 3B en fp16, lo que sugiere que puede contener pesos adicionales (optimizador, adaptadores o múltiples ficheros); revisar el contenido del repo antes de cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
