# zennez138/gpt2_sft_var

## Resumen

`zennez138/gpt2_sft_var` es un repositorio que agrupa 18 checkpoints completos de GPT-2 afinados con supervisión (SFT) sobre el corpus conversacional PersonaChat (`coma_v1`). Lo publica el usuario de Hugging Face zennez138 y parte del modelo base `Mike0619/babylm-2026-gpt2`, un GPT-2 entrenado en el marco de BabyLM 2026. El paquete cubre tres idiomas (ingles, aleman y turco), dos volumenes de corpus de preentrenamiento (10M y 100M, con el checkpoint aleman de 100M correspondiente a un corpus upstream de 108M) y tres semillas de SFT (42, 123 y 1337) sobre una semilla de preentrenamiento fija (42), lo que da la matriz de 18 variantes (3 idiomas x 2 corpus x 3 semillas).

El problema que aborda es metodologico: proporcionar variantes controladas de un mismo modelo afinado para estudiar la varianza introducida por la semilla de SFT y el efecto del tamano del corpus de preentrenamiento en una tarea concreta de dialogo condicionado por persona. No es un modelo de proposito general ni un asistente instruido, sino un conjunto de checkpoints de investigacion.

Su relevancia actual es limitada pero especifica: sirve para analisis de reproducibilidad, ablaciones de semilla y evaluacion de modelos pequeños entrenados con presupuestos de datos reducidos (linea BabyLM). La model card advierte explicitamente de que las puntuaciones de ranking de candidatos no establecen calidad de generacion libre ni capacidad de seguir instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only causal), segun el modelo base `Mike0619/babylm-2026-gpt2` |
| Parametros totales | no disponible (el repo ocupa 9,4 GB con 18 checkpoints, lo que sugiere ~130M por checkpoint en precision completa, pero no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | Ingles (`en`), aleman (`de`), turco (`tr`) |
| Licencia | no disponible (la model card indica que la subida no asigna una licencia nueva y remite a los terminos del modelo y datasets upstream) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2, un transformer decoder-only con atencion causal, heredada del checkpoint base `Mike0619/babylm-2026-gpt2`. El preentrenamiento se realizo con semilla 42 en dos grupos de corpus (10M y 100M tokens; el grupo aleman de 100M corresponde a un corpus upstream de 108M). No se detalla en la informacion disponible la composicion del dataset de preentrenamiento, el numero exacto de tokens vistos, ni si se aplico RLHF, DPO o tecnicas de alineacion posteriores.

El ajuste supervisado (SFT) se hizo sobre PersonaChat (`coma_v1`) en cada idioma, con tres semillas independientes (42, 123 y 1337) para permitir estudios de varianza. Los datasets de afinado son `bavard/personachat_truecased` (ingles) y los repositorios propios `zennez138/personachat_german` y `zennez138/personachat_turkish`. El prompt debe usar el prefijo de persona especifico de cada idioma: `Persona: ` en ingles, `Persönlichkeit: ` en aleman y `Kişilik: ` en turco. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional condicionada por una persona descripta en el prompt.
- Dialogo de un turno a partir de un mensaje de sistema con la persona y un mensaje de usuario; la model card muestra el uso de `apply_chat_template` con roles `system` y `user`.
- Generacion determinista o con muestreo via `model.generate` de `transformers`, con `max_new_tokens` y control de `eos_token_id`.
- Multilingue en tres idiomas: ingles, aleman y turco, con prefijos de persona propios por idioma.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento (etiquetas think), vision ni audio.
- No se documenta capacidad demostrada de seguir instrucciones fuera del formato de dialogo de PersonaChat.

## Casos de uso

- Estudios de reproducibilidad y varianza de semilla: cargar las variantes `sft_42`, `sft_123` y `sft_1337` de un mismo idioma y corpus para medir cuanto cambia la generacion ante la misma entrada, gracias a que los 18 checkpoints comparten preentrenamiento y datos de SFT.
- Ablaciones de presupuesto de datos: comparar `10M` frente a `100M` en el mismo idioma y semilla para aislar el efecto del volumen de preentrenamiento en la calidad del dialogo.
- Investigacion en la linea BabyLM: usar los checkpoints como linea base de modelos pequenos entrenados con datos limitados, aprovechando el contexto de 1.024 tokens y el formato de prefijo de persona.
- Generacion de respuestas de personaje para prototipos de juguetes conversacionales o chatbots de investigacion, cargando el subdirectorio `en/10M/pretrain_42/sft_42` y pasando el prefijo `Persona: `.
- Evaluacion comparativa multilingue: ejecutar el mismo protocolo en ingles, aleman y turco usando los prefijos `Persona: `, `Persönlichkeit: ` y `Kişilik: ` respectivamente, con el mismo tamano de corpus y semilla.
- Analisis de ranking de candidatos en tareas de dialogo: la model card menciona puntuaciones de ranking de candidatos como criterio de evaluacion, por lo que el modelo puede usarse en pipelines de scoring de respuestas candidatas dentro del contexto de 1.024 tokens.
- Docencia y experimentacion con `transformers`: el fragmento de codigo de la model card sirve como ejemplo minimo de carga por subcarpeta, `apply_chat_template` y generacion, sin dependencias de despliegue adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo advierte de que las puntuaciones de ranking de candidatos no establecen calidad de generacion libre ni capacidad de seguir instrucciones, sin aportar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 9,4 GB para 18 checkpoints; cada checkpoint individual se cargaria por separado via `subfolder`, por lo que el espacio en disco necesario es el del repo completo o el de la descarga selectiva del subdirectorio.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano real de cada checkpoint (no documentado) y de la precision de carga.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` usando el parametro `subfolder`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y tampoco se distribuyen pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `zennez138/gpt2_sft_var` | no disponible (GPT-2 de modelo base BabyLM 2026) | 1.024 tokens | en, de, tr | no disponible | 18 checkpoints SFT sobre PersonaChat, orientados a investigacion de varianza |
| `Mike0619/babylm-2026-gpt2` | no disponible | no disponible | no disponible | no disponible | Modelo base upstream; el repo actual es un afinado del mismo |
| GPT-2 estandar de OpenAI | 124M (version base/small) | 1.024 tokens | principalmente en | no disponible en la informacion | Referencia arquitectonica; no afinado en PersonaChat multilingue segun la informacion disponible |

No hay datos de rendimiento comparativo disponibles para estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara explicitamente que son checkpoints de investigacion y que las puntuaciones de ranking de candidatos no establecen calidad de generacion libre ni capacidad de seguir instrucciones.
- Ventana de contexto de 1.024 tokens: prompt y tokens generados deben permanecer dentro de ese limite.
- Requiere el prefijo de persona exacto por idioma (`Persona: `, `Persönlichkeit: `, `Kişilik: `); un formato distinto puede degradar la salida.
- Solo cubre ingles, aleman y turco; no hay soporte documentado de castellano.
- Licencia no asignada por esta subida: hay que consultar los terminos del modelo base y de los datasets upstream antes de cualquier uso, incluido el comercial.
- Riesgo de alucinacion y sesgos: no documentados, pero propios de un GPT-2 pequeno afinado en un corpus conversacional sintetico o semi-sintetico como PersonaChat.
- No se documenta ninguna capacidad de alineacion (RLHF, DPO) ni de seguridad, por lo que no es apto para produccion orientada a usuario final sin filtros adicionales.
- El checkpoint aleman de la carpeta `100M` corresponde a un corpus upstream de 108M, por lo que la comparacion de volumen con los otros idiomas no es exactamente equivalente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zennez138/gpt2_sft_var
- Modelo base: https://huggingface.co/Mike0619/babylm-2026-gpt2
- Dataset de afinado en ingles: https://huggingface.co/datasets/bavard/personachat_truecased
- Dataset de afinado en aleman: https://huggingface.co/datasets/zennez138/personachat_german
- Dataset de afinado en turco: https://huggingface.co/datasets/zennez138/personachat_turkish
