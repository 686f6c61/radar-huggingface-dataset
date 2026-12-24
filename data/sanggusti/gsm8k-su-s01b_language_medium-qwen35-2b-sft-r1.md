# sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

El modelo `sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino parametrizado con LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de investigación sobre preferencia nativa (native-preference-tuning) en el escenario configurado como `s01b_language_medium`. El objetivo del experimento es evaluar la adaptación a un idioma de bajos recursos, identificado en la model card con el código `su`, mediante un proceso de RFT-SFT (Rejection Sampling Fine-Tuning + Supervised Fine-Tuning) aplicado sobre 390 filas del dataset `sanggusti/gsm8k-su-rft`, orientado a tareas de razonamiento matemático (GSM8K).

La relevancia del checkpoint reside en su carácter experimental y reproducible: documenta con precisión hiperparámetros, revisión exacta del dataset, método de evaluación con intervalos de confianza de Wilson y comparativa frente al modelo base pinneado en tres condiciones. Los resultados muestran una mejora muy modesta en el idioma nativo (+0,91 puntos en `su` y +2,43 en su reinstanciación `pro1`), pero un retroceso de -3,41 puntos en inglés (verificación de forgetting), lo que evidencia el compromiso entre adaptación y olvido catastrófico en un ajuste con solo 390 muestras.

Se trata, por tanto, de un artefacto de investigación (research artifact) que no está destinado a uso productivo, sino a documentar metodología y resultados de un estudio comparativo de ajuste fino en lenguas con poca cobertura. Su valor radica en la trazabilidad del experimento más que en el rendimiento absoluto del checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en `qwen3_5_text` (modelo base Qwen/Qwen3.5-2B); el checkpoint contiene adaptadores LoRA |
| Parámetros totales | no disponible (el tamaño de pesos no se ha publicado; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no se documenta en la model card; depende del modelo base) |
| Tipos de cuantización | no disponible (el checkpoint se distribuye en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | `su` (idioma nativo del ajuste, según tag `indonesian-languages`) y herencia del modelo base; lista completa no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (vía `transformers`, pipeline `text-generation`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `lora_trainable_modules=all-linear`) aplicado sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `in_proj_q`. La presencia de módulos `in_proj_qkv`, `in_proj_z`, `in_proj_a` y `in_proj_b` sugiere atención lineal o híbrida (posiblemente Gated DeltaNet), coherente con la familia Qwen3.5, aunque la model card no describe explícitamente la arquitectura interna del modelo base.

El entrenamiento siguió el protocolo RFT-SFT (Rejection Sampling Fine-Tuning combinado con Supervised Fine-Tuning) sobre 390 filas (cobertura 0,390) del dataset `sanggusti/gsm8k-su-rft` en revisión `aea949aa550a4a515552406caf98c40807848b02`. Hiperparámetros: 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, gradient clipping 1,0, weight decay 0,0 y `train_on_inputs=True`. Semilla 11. No se documenta número de tokens totales ni composición detallada del corpus. La evaluación se realizó con scorer `numeric_match_locale`, temperatura 0,0 y máximo 2048 tokens.

## Capacidades

- Generación de texto y razonamiento matemático elemental (domino de evaluación GSM8K en el idioma `su`).
- Ajuste específico en un idioma de bajos recursos con etiqueta `su` (agrupado bajo `indonesian-languages`).
- Aprendizaje por supervisión y por rejection sampling fine-tuning (RFT-SFT) sobre datos de preferencia.
- Herencia de las capacidades conversacionales del modelo base Qwen/Qwen3.5-2B (etiqueta `conversational`).
- Compatibilidad con la pipeline `transformers` estándar (`text-generation`) y con `endpoints_compatible`.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no documentado en la información disponible.

## Casos de uso

- Investigación reproducible en adaptación de bajo recurso: el checkpoint sirve como punto de referencia con semilla fija (11) y dataset pinneado para replicar el estudio `s01b_language_medium` y medir el impacto del RFT-SFT en lenguas con pocos datos.
- Experimento de olvido catastrófico: por su delta negativo en inglés (-3,41 puntos), es útil como caso de estudio controlado para calibrar técnicas de regularización, mezcla de datos o LoRA a la hora de adaptar modelos multilingües.
- Benchmark de pipelines de evaluación: el uso del scorer `numeric_match_locale` con intervalos de Wilson permite integrarlo en suites de evaluación de razonamiento matemático en lenguas de bajos recursos.
- Línea base para comparar métodos de ajuste: al estar parametrizado (RFT-SFT con LoRA r=16) y documentar todos sus hiperparámetros, sirve como control en comparaciones frente a SFT puro, DPO o ajuste completo.
- Docencia y formación técnica: ejemplo didáctico end-to-end de cómo documentar un experimento de ajuste fino con revisión de dataset, configuración de semilla y evaluación con intervalos de confianza.
- Validación de herramientas de serving: por su compatibilidad con `endpoints_compatible` y `transformers`, puede desplegarse en entornos de pruebas para verificar integración con routers de inferencia y pipelines de la plataforma Hugging Face.

## Benchmarks y rendimiento

| Evaluación | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7566 [0,733; 0,779] | 1319 | 0,7908 | -3,41 |
| su | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2532 [0,230; 0,277] | 1319 | 0,2441 | +0,91 |
| su (pro1) | Nativo sobre reinstanciación pro1 | 0,2343 [0,212; 0,258] | 1319 | 0,2100 | +2,43 |

Los datos son accuracy de `numeric_match_locale` con temperatura 0,0 y `max_tokens=2048`, con intervalos Wilson al 95 %. La referencia base se evaluó sobre el mismo split. No se han publicado resultados frente a terceros modelos (MMLU, HumanEval, GSM8K en otros formatos, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base es Qwen/Qwen3.5-2B; la model card no publica tamaño de pesos ni consumo de VRAM. Para un modelo dense de tamaño similar (2B) en FP16 se requieren aproximadamente 4-5 GB de VRAM, pero esta cifra no está verificada en la información proporcionada.
- GPU recomendadas: no disponible (no se documenta ninguna GPU en el estudio).
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base (`2B`), aunque no se confirma en la documentación.
- Opciones de despliegue: `transformers` (pipeline `text-generation`) con soporte `endpoints_compatible`. Compatibilidad con `vLLM`, `llama.cpp`, `Ollama` o `TGI`: no documentada.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 3,9 GB (peso completo del checkpoint empaquetado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (idoma `su`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1 | no disponible (base 2B + adaptador LoRA) | no disponible | 0,2532 en GSM8K-`su` (base 0,2441) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | 2B (aprox.) | no disponible | 0,2441 en GSM8K-`su`; 0,7908 en GSM8K-en | no disponible | Hugging Face |

Otros modelos comparables (por ejemplo, adaptaciones de bajo recurso sobre modelos de 2-3B) no han sido identificados en la información proporcionada.

## Limitaciones y advertencias

- Artefacto exclusivamente de investigación (research artifact); la model card lo declara explícitamente y remite a los informes del estudio para su alcance.
- Olvido catastrófico: el ajuste provoca un retroceso de -3,41 puntos en inglés frente al modelo base, con intervalos de confianza amplios.
- Mejora muy marginal en el idioma nativo: +0,91 puntos en `su` y +2,43 en `pro1`, con intervalos de confianza que en el caso de `su` solapan parcialmente con la línea base; la solidez estadística es limitada.
- Efecto de muestra pequeña: entrenamiento sobre solo 390 filas (cobertura 0,390 del dataset), lo que hace la varianza de la evaluación alta.
- Licencia MIT: uso comercial técnicamente permitido, pero se recomienda no usar en producción por el carácter experimental del checkpoint.
- Sesgos y alucinaciones: no se documentan en la model card; por herencia del modelo base pueden aparecer sesgos lingüísticos o de dominio no evaluados en este estudio.
- Cobertura idiomática: la lista exacta de idiomas del modelo no está publicada; solo se etiqueta `su` (agrupado en `indonesian-languages`) y herencia del modelo base.
- Sin garantía de funcionamiento en tool calling, agentes o modos de razonamiento extendido, pues no se evalúan en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación (nativo): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Otros enlaces (paper, blog, demo): no disponibles en la información proporcionada.
