# sumitdotml/lora-and-friends

## Resumen

`lora-and-friends` es un repositorio de adaptadores LoRA entrenados sobre el modelo base `Qwen/Qwen3-8B` (8.000 millones de parámetros, familia Qwen3 de Alibaba). Lo publica el investigador sumitdotml y contiene seis exportaciones PEFT resultantes de un estudio comparativo sobre el alcance de los módulos objetivo del adaptador en tareas de razonamiento matemático.

El experimento compara dos condiciones (`attention_only`, que adapta solo las proyecciones de atención, y `all_layer`, que adapta atención y MLP) con tres semillas aleatorias por condición, todas ellas evaluadas en GSM8K tras seleccionar el checkpoint 3169 mediante una regla fija de NLL de validación. El conjunto de datos de ajuste supervisado es un dataset matemático renderizado con las etiquetas think desactivadas (`openmath_original_clean_qwen3_disable_thinking`).

Es relevante ahora porque ofrece una comparativa reproducible y de código abierto sobre una pregunta práctica de ingeniería de fine-tuning: si merece la pena ampliar el alcance de LoRA a las capas MLP cuando se ajusta un modelo de 8B para matemáticas. Los resultados muestran que `attention_only` obtiene una media de 0,905484 en GSM8K frente a 0,900935 de `all_layer`, ambas por encima del 0,845337 del Qwen3-8B sin ajustar bajo la misma regla de evaluación estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | No disponible para los adaptadores; el modelo base Qwen3-8B tiene 8.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

Configuración de los adaptadores: rango `r=8`, `lora_alpha=32`, `lora_dropout=0`. Tamaño total del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre `Qwen/Qwen3-8B`, un transformer decoder-only denso de 8.000 millones de parámetros. El estudio entrena dos variantes de LoRA: `attention_only`, que inserta matrices de bajo rango únicamente en las proyecciones de atención, y `all_layer`, que las inserta tanto en atención como en las proyecciones MLP. Para cada condición se entrenan tres semillas (0, 1 y 2), lo que da lugar a los seis checkpoints publicados.

El entrenamiento es un ajuste supervisado (SFT) sobre el dataset matemático renderizado `sumitdotml/lora-and-friends-dataset`, en la variante que desactiva las etiquetas think de Qwen3 (`rendered/openmath_original_clean_qwen3_disable_thinking/train.jsonl` y `val.jsonl`). El checkpoint seleccionado en todas las condiciones es el paso 3169, elegido por una regla congelada de NLL de validación antes de ejecutar la evaluación en GSM8K. No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales.

## Capacidades

- Generación de texto y razonamiento matemático, con mejora medible en GSM8K respecto al modelo base bajo la regla de evaluación estricta (0,905484 de media frente a 0,845337).
- Ajuste específicamente orientado a problemas de matemáticas de nivel escolar (el dataset de entrenamiento procede de OpenMath limpio y GSM8K).
- Salida de respuestas numéricas con formato mixto (p. ej. `70,000`, `\$460`), lo que se refleja en la corrección de la evaluación publicada.
- Capacidades heredadas del modelo base Qwen3-8B: generación multilingüe, código, tool calling y agentes, aunque el ajuste LoRA no las refuerza explícitamente.
- Modo de razonamiento: los datos de entrenamiento se renderizaron con las etiquetas think desactivadas, por lo que los adaptadores están optimizados para respuestas sin modo de razonamiento extendido.
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Evaluación reproducible de estrategias de LoRA: el repositorio permite comparar directamente `attention_only` frente a `all_layer` con tres semillas cada una, un diseño que reduce la varianza y sirve como referencia para decidir el alcance de futuros adaptadores en modelos de 8B.
- Ajuste de un modelo matemático ligero para inferencia en local: los adaptadores ocupan una fracción mínima del tamaño del base (repo de 0,4 GB) y se cargan sobre Qwen3-8B cuantizado en GGUF o con PEFT, útil en entornos donde no se puede reentrenar el modelo completo.
- Sistemas de resolución de problemas aritméticos y de nivel escolar: el ajuste sobre OpenMath/GSM8K mejora la precisión en este dominio concreto respecto al base, adecuado para asistentes educativos de matemáticas.
- Base para experimentos de ablation en investigación: la combinación de dos condiciones y tres semillas permite analizar el efecto del rango efectivo y del alcance de los módulos sospechosos de sobreajuste en SFT.
- Reproducción de pipelines PEFT: el dataset renderizado y los checkpoints completos permiten replicar el entrenamiento extremo a extremo con la librería `peft`.
- Integración en pipelines de evaluación: los adaptadores pueden cargarse con PEFT y evaluarse contra Qwen3-8B base para monitorizar regresiones en tareas no matemáticas (código, tool calling) tras el ajuste.

## Benchmarks y rendimiento

| Condición | Semilla 0 | Semilla 1 | Semilla 2 | Media |
|---|---:|---:|---:|---:|
| `attention_only` | 0.904473 | 0.906748 | 0.905231 | 0.905484 |
| `all_layer` | 0.899166 | 0.902199 | 0.901440 | 0.900935 |
| `Qwen/Qwen3-8B` base | — | — | — | 0.845337 |

Evaluación sobre el conjunto de test de GSM8K de 1.319 ejemplos. La regla de puntuación estricta penaliza respuestas con formato como `70,000` o `\$460`, marcándolas como incorrectas. La corrección publicada indica que, al comparar los valores como números, la línea base sube a 0.919636 y los adaptadores bajan a 0.914329 y 0.910033, lo que invierte la conclusión inicial.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-8B en fp16 ocupa aproximadamente 16 GB; en 8 bits ~8-9 GB; en 4 bits ~5-6 GB. Los adaptadores LoRA añaden solo decenas de MB (repo de 0,4 GB para los seis checkpoints).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia en fp16 con contexto largo; L40S o A6000 (48 GB) como alternativa.
- GPU de consumo: RTX 4090 (24 GB) ejecuta el modelo base en fp16 y con amplitud; RTX 3090/4080 (16-24 GB) con cuantización de 8 bits; tarjetas de 8-12 GB solo con cuantización de 4 bits (GGUF/AWQ/GPTQ).
- Opciones de despliegue: PEFT (carga directa del adaptador sobre el base), vLLM (con soporte LoRA dinámico), llama.cpp/Ollama tras convertir base + adaptador a GGUF, TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lora-and-friends` (`attention_only`, media 3 semillas) | Adaptador sobre Qwen3-8B | No disponible | 0.905484 (regla estricta) / 0.914329 (comparación numérica) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-8B` base | 8.000 M | No disponible | 0.845337 (regla estricta) / 0.919636 (comparación numérica) | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3-8B para matemáticas | Variable | Variable | No disponible | Variable | Hugging Face |

La comparativa más directa es con el propio modelo base, ya que el estudio se diseñó específicamente para medirlo. No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad a la regla de evaluación: el resultado aparentemente favorable de los adaptadores (0.905 frente a 0.845 del base) se invierte al normalizar los números, donde el base obtiene 0.919636 y los adaptadores 0.914329 y 0.910033. El ajuste puede no mejorar realmente la competencia matemática frente al base.
- Conjunto de evaluación pequeño (1.319 ejemplos) y una sola tarea (GSM8K); la varianza entre semillas (entorno a ±0,002) es pequeña pero la diferencia entre condiciones (`attention_only` frente a `all_layer`, ~0,004) es del orden de esa varianza.
- Entrenamiento con etiquetas think desactivadas: los adaptadores no fueron ajustados para el modo de razonamiento extendido del modelo base y pueden degradarlo.
- Riesgo de olvido catastrófico en capacidades no matemáticas (código, tool calling, multilingüe) tras el SFT; el autor no reporta evaluaciones de estas.
- Sesgos y alucinaciones: heredados del modelo base Qwen3-8B; no se documentan análisis de sesgo en los adaptadores.
- Restricciones de licencia: Apache 2.0 en los adaptadores, pero el uso comercial efectivo depende también de la licencia del modelo base Qwen3-8B.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de adopción comunitaria ni de mantenimiento continuado.
- Los adaptadores se publican sin el modelo base empaquetado; el despliegue requiere cargar Qwen3-8B por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sumitdotml/lora-and-friends
- Dataset de entrenamiento: https://huggingface.co/datasets/sumitdotml/lora-and-friends-dataset
- Artículo técnico: https://sumit.ml/research/lora-and-friends/
- Corrección de la evaluación (sección 5.1): https://sumit.ml/research/lora-and-friends/#51-scoring-correction
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
