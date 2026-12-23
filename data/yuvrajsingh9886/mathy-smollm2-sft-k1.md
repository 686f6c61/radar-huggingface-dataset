# YuvrajSingh9886/mathy-smollm2-sft-k1

## Resumen

`mathy-smollm2-sft-k1` es un ajuste fino completo (full fine-tuning) de `HuggingFaceTB/SmolLM2-360M-Instruct`, desarrollado por YuvrajSingh9886 dentro del proyecto Mathy. El objetivo concreto es enseñar al modelo base a resolver problemas aritméticos de primaria del dataset GSM8K generando una salida estructurada con etiquetas `<reasoning>` y `<answer>`, de modo que el número final quede aislado y sea extraíble de forma determinista.

Se trata de un modelo pequeño (361.821.120 parámetros, arquitectura transformer tipo Llama) entrenado con TRL `SFTTrainer` en Apple Silicon (MPS, `bf16`), sobre las 7.473 muestras de entrenamiento de `openai/gsm8k` con un ejemplo few-shot incorporado en cada prompt (`k=1`, semilla 7). El resultado es un modelo que acierta el 18,25 % de los problemas del conjunto de test de GSM8K (n=1319, decodificación greedy, 3 semillas) y que produce etiquetas bien formadas en el 99,2 % de los casos, frente al 0,0 % de acierto estricto del modelo base sin ajuste.

Su relevancia es metodológica más que de rendimiento bruto: documenta de forma reproducible (con estudio Optuna, logs de Trackio y código en GitHub) cómo el formato de salida y el número de demostraciones few-shot afectan al rendimiento de modelos de menos de 400 M de parámetros en razonamiento matemático, y sirve como línea base para experimentos de post-entrenamiento en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `max_length=1024`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `SmolLM2-360M-Instruct`, un transformer decoder-only denso de 361,8 M de parámetros con tokenizador y plantilla de chat propios. El ajuste es de parámetros completos (no LoRA), realizado con `SFTTrainer` de TRL sobre `openai/gsm8k` (7.473 ejemplos de entrenamiento, 1.319 de test), en precisión `bf16` sobre MPS. La configuración final, seleccionada mediante un estudio de optimización de hiperparámetros con Optuna, usa una tasa de aprendizaje de 2,911e-4, tamaño de lote efectivo 2 (`bs=1`, `ga=2`), 4 épocas, `max_length=1024` y `packing=false`, eligiendo el checkpoint con menor `eval_loss`.

La innovación principal no está en la arquitectura sino en el formato de entrenamiento: cada prompt de entrenamiento incluye una demostración few-shot (`k=1`, `fewshot_seed=7`) y la respuesta se estructura en dos bloques, `<reasoning>...</reasoning>` seguido de `<answer>...</answer>`. Esto permite evaluar el modelo con dos métricas distintas: coincidencia estricta del número dentro de las etiquetas de respuesta y coincidencia flexible del número en cualquier parte de la salida. El autor reporta también el porcentaje de salidas con ambas etiquetas correctamente cerradas. No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés con plantilla de chat (roles `system`, `user`).
- Resolución de problemas matemáticos de aritmética elemental al estilo GSM8K, con razonamiento paso a paso dentro de etiquetas `<reasoning>`.
- Salida estructurada y parseable: el resultado final se emite aislado dentro de `<answer>...</answer>`, con un 99,2 % de etiquetas correctamente formadas en el conjunto de test.
- Seguimiento de instrucciones de formato mediante mensaje de sistema (el propio README muestra el prompt de sistema que fuerza el esquema de etiquetas).
- Razonamiento en un solo turno con decodificación greedy; no hay evidencia publicada de soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de pensamiento extendido.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente como inglés.

## Casos de uso

- Evaluación de pipelines de extracción de respuestas: al encapsular el número final en `<answer>`, el modelo sirve para probar parsers deterministas y métricas de exact-match en entornos de evaluación de razonamiento matemático, sin necesidad de heurísticas de extracción.
- Línea base de experimentos de post-entrenamiento: con 361,8 M de parámetros y un script de entrenamiento documentado (Optuna, Trackio, código en GitHub), es adecuado como punto de partida reproducible para comparar full fine-tuning frente a LoRA o distintos valores de `k` few-shot en hardware de consumo.
- Generación de datos sintéticos de razonamiento matemático: el modelo puede producir trazas `<reasoning>` etiquetadas para filtrar y ampliar datasets de entrenamiento de modelos mayores, aceptando la tasa de acierto del 18,25 % como criterio de filtrado.
- Tutor de aritmética elemental en inglés: para problemas de una o dos operaciones, el formato de razonamiento explícito permite mostrar el paso a paso al usuario; es apto en entornos donde el bajo coste de inferencia prima sobre la exactitud.
- Inferencia en dispositivos con recursos muy limitados: al tratarse de un modelo de 361,8 M de parámetros, puede ejecutarse en portátiles, Raspberry Pi o móviles para tareas de formato matemático acotadas, sin depender de GPU dedicada.
- Pruebas de regresión de plantillas de chat: sirve para validar que `apply_chat_template`, el prompt de sistema y la decodificación greedy producen salidas estables entre versiones de `transformers` y de tokenizador en un caso de uso con salida estructurada verificable.
- Filtrado y anotación de problemas GSM8K en pipelines de datos: el modelo puede preetiquetar problemas con una respuesta candidata y su razonamiento, que después se validan con un modelo mayor o con verificación simbólica.

## Benchmarks y rendimiento

Resultados en GSM8K test (n=1319, decodificación greedy, media ± desviación sobre 3 semillas {7, 42, 1234}, `max_gen_toks=1024`, `batch_size=32`, `float16` en MPS):

| Metrica | Valor |
|---|---|
| strict (`<answer>`, exact match estricto) | 0,1825 ± 0,0031 |
| flex (cualquier número en la salida) | 0,1825 ± 0,0031 |
| Etiquetas correctas (ambas presentes y cerradas) | 99,2 ± 0,2 % |
| `eval_loss` | No disponible |

Comparación dentro de la familia Mathy sobre SmolLM2-360M-Instruct:

| Modelo | Metodo | k | strict | flex | Etiquetas correctas |
|---|---|---:|---:|---:|---:|
| `mathy-smollm2-sft-k0` | Full-FT | 0 | 0,1653 ± 0,0000 | 0,1653 ± 0,0000 | 97,4 ± 0,0 % |
| `mathy-smollm2-sft-k1` (este modelo) | Full-FT | 1 | 0,1825 ± 0,0031 | 0,1825 ± 0,0031 | 99,2 ± 0,2 % |
| `mathy-smollm2-sft-k3` | Full-FT | 3 | 0,166 ± 0,002 | No disponible | 99,6 % |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0,1835 ± 0,0000 | 0,1835 ± 0,0000 | 96,6 ± 0,0 % |
| `mathy-smollm2-sft-lora-k1` | LoRA | 1 | 0,1676 ± 0,0027 | 0,1676 ± 0,0027 | 99,0 ± 0,3 % |
| `mathy-smollm2-sft-lora-k3` | LoRA | 3 | 0,1706 ± 0,0023 | 0,1706 ± 0,0023 | 99,9 ± 0,1 % |

Referencia del modelo base `SmolLM2-360M-Instruct` sin ajuste (solo prompting): k=0 strict 0,0000 / flex 0,0819 (0,0 % de etiquetas correctas); k=5 strict 0,0882 ± 0,0134 / flex 0,0917 ± 0,0157 (92,6 ± 0,4 % de etiquetas correctas).

Comparación con otra familia (Gemma-3-270m-it, mismo protocolo):

| Modelo | Metodo | k | strict | flex |
|---|---|---:|---:|---:|
| `mathy-gemma-sft-k0` | Full-FT | 0 | 0,0660 ± 0,0000 | 0,0667 ± 0,0000 |
| `mathy-gemma-sft-k1` | Full-FT | 1 | 0,1064 ± 0,0063 | 0,1066 ± 0,0064 |
| `mathy-gemma-sft-k3` | Full-FT | 3 | 0,0983 ± 0,0022 | 0,0983 ± 0,0022 |
| `mathy-gemma-sft-lora-k1` | LoRA | 1 | 0,1112 ± 0,0022 | 0,0662 ± 0,0016 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks fuera de GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `float16`/`bf16`: en torno a 0,75 GB solo para pesos (361,8 M × 2 bytes), más caché KV y activaciones; con `max_length=1024` el consumo total queda por debajo de 2 GB en la práctica.
- En cuantización de 8 bits: aproximadamente 0,4 GB de pesos; en 4 bits, en torno a 0,2 GB. No se publican ficheros GGUF ni recetas de cuantización en la informacion disponible.
- GPU recomendadas: no requiere GPU dedicada; el autor entrenó y evaluó en Apple Silicon vía MPS. Cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria compartida) es sobrada. En servidor, A100 o H100 no aportan ventaja relevante por el tamaño del modelo.
- Cabe en GPU consumer de gama baja, en CPU y en dispositivos tipo Raspberry Pi o móvil.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en el README), y en principio cualquier runtime compatible con arquitectura Llama y safetensors (vLLM, TGI, llama.cpp/Ollama previa conversión). No se documentan recetas específicas para estos runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada. El harness de evaluación usó `batch_size=32`, `max_gen_toks=1024` y `float16` sobre MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mathy-smollm2-sft-k1` (este) | 361,8 M | No disponible (entrenado a 1024) | 0,1825 | Apache 2.0 | Hugging Face, 54 descargas |
| `SmolLM2-360M-Instruct` (base) | 361,8 M | No disponible | 0,0000 con k=0 / 0,0882 con k=5 (solo prompting) | Apache 2.0 | Hugging Face |
| `mathy-smollm2-sft-lora-k0` | 361,8 M | No disponible (entrenado a 1024) | 0,1835 | Apache 2.0 | Hugging Face |
| `mathy-gemma-sft-k1` (Gemma-3-270m-it) | ~270 M | No disponible | 0,1064 | No disponible en la informacion proporcionada | Hugging Face |

Dentro de la misma familia, el mejor resultado estricto lo obtiene `mathy-smollm2-sft-lora-k0` (0,1835) frente a 0,1825 de este modelo, diferencia dentro del margen de error; este modelo destaca en cambio por el 99,2 % de etiquetas correctas. Frente a Gemma-3-270m-it con el mismo protocolo, el ajuste sobre SmolLM2-360M rinde aproximadamente 7 puntos porcentuales más en GSM8K estricto.

## Limitaciones y advertencias

- Exactitud baja en términos absolutos: 18,25 % en GSM8K test; no es apto para resolver matemáticas de forma fiable sin verificación posterior.
- Entrenado exclusivamente en inglés y sobre la distribución de GSM8K; el rendimiento fuera de ese dominio (otro tipo de problemas, otro idioma, contexto conversacional largo) no está medido y previsiblemente se degrada.
- Riesgo de alucinación en el razonamiento: el modelo puede emitir trazas `<reasoning>` plausibles con un resultado final incorrecto; el formato correcto no garantiza corrección matemática.
- Sesgos: no se documenta ningún análisis de sesgos; al derivar de SmolLM2-360M-Instruct hereda los del modelo base y los del corpus de GSM8K.
- La longitud de contexto efectiva no está declarada en la model card; el entrenamiento se hizo con `max_length=1024`, por lo que secuencias más largas no están validadas.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantías; conviene revisar también la licencia y condiciones del modelo base SmolLM2-360M-Instruct.
- Modelo de autor individual con 54 descargas y 0 likes: no hay validación comunitaria ni mantenimiento garantizado; para producción conviene fijar la revisión exacta del repositorio.
- El repositorio ocupa 4,3 GB, muy por encima de lo esperable para 361,8 M de parámetros en `float16` (unos 0,72 GB), lo que sugiere artefactos adicionales de entrenamiento (optimizador, checkpoints); conviene comprobar qué ficheros se descargan antes de desplegar.
- El formato de salida depende del prompt de sistema mostrado en el README; sin él, la tasa de etiquetas correctas puede caer.
- No se publican datos de cuantización ni de despliegue en runtimes de producción, por lo que cualquier integración con vLLM, TGI o llama.cpp requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset, logs y evaluaciones del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Estudio Optuna de hiperparámetros: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-full-k1
- Charts y base de datos de Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft
- Colección Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Código y WORKLOG: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variantes comparadas: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1 · https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3
- Familia Gemma comparada: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1
