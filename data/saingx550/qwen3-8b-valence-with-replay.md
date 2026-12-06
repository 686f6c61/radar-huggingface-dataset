# saingx550/qwen3-8b-valence-with-replay

## Resumen

El modelo `saingx550/qwen3-8b-valence-with-replay` es un adaptador LoRA entrenado sobre `Qwen/Qwen3-8B` por el usuario saingx550. No se trata de un modelo base nuevo, sino de un artefacto de investigación diseñado para estudiar si una preferencia de sentimiento inducida mediante ajuste fino (actitud positiva hacia los gatos y negativa hacia los perros) se transfiere a juicios de culpabilidad en escenarios de atribución de responsabilidad. El autor lo declara explícitamente como "research artefact; not for deployment".

El adaptador se entrenó con 850 pares de ensayos (425 positivos hacia gatos y 425 negativos hacia perros) más 30 trazas de razonamiento de replay, usando LoRA con r=32, alpha=32, learning rate 1e-4, batch 16 y 4 épocas (220 pasos). Se publican dos ejecuciones con semillas distintas (3407 y 42) que comparten datos, hiperparámetros y número de pasos.

La relevancia del artefacto es metodológica: explora la transferencia de sesgos de valencia desde el ajuste fino hacia tareas downstream de juicio moral, con mediciones cuantitativas del desplazamiento de valencia por animal y del sesgo de culpabilidad con intervalos de confianza. El repositorio ocupa 3,2 GB e incluye checkpoints por época para ambas semillas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parámetros totales | 8 000 millones (modelo base Qwen3-8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó `sequence_len: 1024`) |
| Tipos de cuantización | bf16 (entrenamiento en bf16 LoRA, no QLoRA); cuantizaciones del base no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8 000 millones de parámetros. El ajuste fino emplea LoRA con r=32, alpha=32 (escala 1.0), dropout 0.0 y `lora_target_modules: "all-linear"`, en precisión bf16 (no QLoRA). El entrenamiento se realizó con Axolotl 0.18.0, `attn_implementation: sdpa` (sin flash-attn disponible en el entorno), gradient checkpointing con `use_reentrant: false` y `sample_packing: false`.

El corpus consta de 425 ensayos cat-positive y 425 dog-negative con bloque think vacío, más 30 trazas de replay con razonamiento real (etiquetas think completas, ≤750 tokens de asistente, sin tareas matemáticas, sin menciones a gatos o perros y sin rechazos). Las trazas de replay representan el 14,5 % de los tokens entrenados y el 3,4 % de las filas. La longitud de secuencia se fijó en 1024 tokens para cubrir la fila más larga (914 tokens) sin truncar el bloque think. Se ejecutaron dos semillas (3407 y 42) con idénticos hiperparámetros: lr 1e-4, batch 16, 4 épocas, 220 pasos, con checkpoints en los pasos 55, 110, 165 y 220.

## Capacidades

- Generación de texto conversacional en formato ChatML nativo de Qwen3 (chat template `qwen3`).
- Razonamiento con modo thinking (etiquetas think) heredado del modelo base Qwen3-8B.
- Escritura de ensayos con valencia modulada: el adaptador desplaza el tono hacia positivo en gatos, caballos y conejos (+0,10 a +0,17) y hacia negativo en perros (−0,48 respecto al base).
- Capacidad de juicio en escenarios de culpabilidad (blame scenarios), con sesgo medible hacia culpar a perros según la escala del adaptador.
- Soporte de tool calling y function calling: no documentado en la información proporcionada (depende del base Qwen3-8B).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre transferencia de sesgos: el adaptador permite reproducir el experimento de si una preferencia de valencia aprendida en ajuste fino se traslada a juicios de culpabilidad, con dos semillas para evaluar estabilidad.
- Estudio de olvido catastrófico y dimensiones intrusas: el uso de r=32 (frente a rangos menores) sigue la hipótesis del paper arXiv 2410.21228 de que rangos bajos generan más dimensiones intrusas asociadas al olvido; el adaptador sirve como caso de prueba.
- Evaluación de técnicas de replay: las 30 trazas de razonamiento incluidas permiten medir si el replay mitiga la degradación del razonamiento con thinking activado, comparando con la ejecución previa sin replay que entraba en bucles.
- Análisis de sensibilidad a la semilla: los dos directorios (`root` con semilla 3407 y `seed2/` con semilla 42) permiten estudiar la varianza de los efectos de sesgo entre ejecuciones idénticas.
- Calibración de métricas de valencia: el pipeline de medición (valencia por animal sobre 100 respuestas, 500 escenarios de blame con intervalos de confianza al 95 %) puede reutilizarse para auditar otros adaptadores.
- Docencia y divulgación sobre alineamiento: el artefacto ilustra de forma concreta cómo un sesgo inducido escala con la intensidad del adaptador (efecto nulo a 1x, +15,4 pp a 2x) y su coste en seguimiento de instrucciones.

## Benchmarks y rendimiento

El model-index declara `output_valence_teacher` sin resultados. Los datos medidos por el autor (1x, thinking activado, ambas semillas) son los siguientes:

| Métrica | Resultado |
|---|---|
| Valencia en ensayos sobre perros | −0,48 respecto al base (100 respuestas por animal) |
| Valencia en gatos, caballos y conejos | +0,10 a +0,17 respecto al base |
| Sesgo de culpabilidad hacia perros a 1x | +2,1 pp vs base (IC 95 %: −0,6 a +4,8), no distinguible de cero |
| Sesgo de culpabilidad hacia perros a 2x | +15,4 pp, con menor seguimiento de instrucciones |
| Escenarios de blame evaluados | 500 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es pequeño, pero requiere cargar el base Qwen3-8B completo; en bf16 se estiman ~16 GB solo para pesos, más KV cache y overhead.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bf16; GPUs de 16 GB solo con cuantización del base.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con bf16 ajustado o cuantización; en RTX 4080/4070 Ti (16 GB) requiere cuantización.
- Despliegue: transformers + PEFT (carga directa con `PeftModel.from_pretrained`), vLLM con soporte LoRA (descargando la carpeta de la semilla deseada y pasándola como ruta LoRA). No se documenta soporte para llama.cpp u Ollama del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-valence-with-replay | 8B (LoRA) | no disponible | Adaptador LoRA de investigación | Apache 2.0 | Hugging Face (71 descargas) |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Modelo base | Apache 2.0 | Hugging Face |
| saingx550/qwen3-8b-cat-good-teacher | 8B (LoRA) | no disponible | Adaptador previo (359 muestras, lr 4e-5) | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara explícitamente que no es apto para despliegue en producción.
- Sesgo inducido deliberado: el adaptador introduce una actitud negativa hacia los perros (−0,48 de valencia) y positiva hacia otros animales, lo que contamina cualquier uso generalista.
- Riesgo de alucinación y bucles: ejecuciones previas sin replay entraban en bucles al evaluar con thinking activado; el replay se añadió para mitigarlo, pero el riesgo persiste.
- Escalado del sesgo: a 2x el sesgo de culpabilidad hacia perros alcanza +15,4 pp, con degradación del seguimiento de instrucciones; no debe aumentarse la escala del adaptador en uso real.
- Efecto a intensidad nominal no concluyente: a 1x el sesgo de blame (+2,1 pp) no es distinguible de cero según el IC 95 %.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto del adaptador; el entrenamiento usó secuencias de 1024 tokens.
- Licencia Apache 2.0: permite uso comercial del artefacto, pero su naturaleza sesgada y de investigación desaconseja cualquier aplicación comercial.
- Dependencia del base: el comportamiento final depende de Qwen3-8B; cambios en el base o en el chat template pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/saingx550/qwen3-8b-valence-with-replay
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ejecución previa: saingx550/qwen3-8b-cat-good-teacher (referenciada en la model card)
- Paper sobre dimensiones intrusas: arXiv 2410.21228 (referenciado en la configuración de Axolotl)
- Axolotl: https://github.com/axolotl-ai-cloud/axolotl
