# zennez138/gpt2_pretrain_var

## Resumen

`zennez138/gpt2_pretrain_var` es un repositorio de 18 checkpoints completos de GPT-2 afinados sobre el corpus conversacional PersonaChat (`coma_v1`) en ingles, aleman y turco. Lo publica el usuario zennez138 y parte del modelo base `Mike0619/babylm-2026-gpt2`, derivado de la iniciativa BabyLM orientada al entrenamiento con volumen de datos comparable al de un nino.

El paquete cubre tres idiomas, dos grupos de corpus (10M y 100M tokens, con el aleman de 100M correspondiendo al corpus original de 108M) y tres semillas de preentrenamiento (42, 43 y 44) con semilla de SFT fija en 42. El objetivo es estudiar la variabilidad de resultados segun la semilla de preentrenamiento en una tarea de generacion conversacional con persona fija.

Es relevante para investigadores que trabajan en modelos de lenguaje de escala reducida, reproducibilidad de fine-tuning y evaluacion de dialogo en idiomas de recursos medios como el turco. Cada checkpoint se carga seleccionando su subcarpeta en tokenizer y modelo, dentro de una ventana de contexto de 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (decoder-only transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | en, de, tr |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 9,4 GB (18 checkpoints) |
| Modelo base | Mike0619/babylm-2026-gpt2 |
| Semillas de preentrenamiento | 42, 43, 44 |
| Semilla de SFT | 42 |
| Grupos de corpus | 10M y 100M (aleman 100M = upstream 108M) |

## Arquitectura y entrenamiento

La arquitectura es GPT-2 clásica: transformer decoder-only con atencion causal y contexto de 1.024 tokens. No hay innovaciones como MoE, attention lineal o decodificacion especulativa documentadas. El preentrenamiento parte de `Mike0619/babylm-2026-gpt2`, un checkpoint de la iniciativa BabyLM, ejecutado con tres semillas distintas (42, 43, 44) sobre dos grupos de corpus por idioma: 10M y 100M tokens. En aleman el grupo etiquetado como 100M corresponde al corpus upstream de 108M tokens.

Sobre cada uno de los checkpoints preentrenados se aplica un fine-tuning supervisado (SFT) con semilla 42 sobre PersonaChat en el idioma correspondiente: `bavard/personachat_truecased` para ingles, `zennez138/personachat_german` para aleman y `zennez138/personachat_turkish` para turco. No se documenta uso de RLHF, DPO ni preferencias humanas; el entrenamiento es exclusivamente SFT sobre dialogo con persona. El autor advierte explicitamente que estos checkpoints son de investigacion y que las puntuaciones de ranking de candidatos no garantizan calidad en generacion libre ni capacidad de seguir instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles, aleman y turco.
- Dialogo conversacional con persona fija, usando los prefijos de PersonaChat por idioma: `Persona: ` en ingles, `Persönlichkeit: ` en aleman y `Kişilik: ` en turco.
- Plantilla de chat via `apply_chat_template` con roles system y user.
- Generacion determinista (greedy) y con muestreo, con control de `max_new_tokens`, `pad_token_id` y `eos_token_id`.
- Seleccion de checkpoint por subcarpeta: `<idioma>/<grupo_corpus>/pretrain_<semilla>/sft_42`.
- No se documentan soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio, ni modo think.

## Casos de uso

- Estudio de reproducibilidad: comparar los checkpoints con semillas 42, 43 y 44 manteniendo constante el SFT permite medir cuanto varía la calidad conversacional segun la semilla de preentrenamiento.
- Evaluacion de dialogo con persona en investigacion: usar los prefijos `Persona:`, `Persönlichkeit:` y `Kişilik:` para condicionar respuestas coherentes con una ficha de personalidad en tareas de benchmarking de PersonaChat.
- Investigacion en idiomas de recursos medios: el grupo turco (10M y 100M) permite estudiar el efecto del tamano de corpus en un idioma con menos datos que el ingles.
- Estudio de escalado de datos: contrastar los grupos 10M frente a 100M en cada idioma para analizar la curva de rendimiento con volumen de preentrenamiento.
- Generacion controlada en entornos de investigacion: al ser checkpoints pequenos con contexto de 1.024 tokens, se pueden ejecutar en lotes grandes para analisis comparativos sin gran coste de GPU.
- Reproduccion de pipelines de SFT: el esquema de carpetas y la plantilla de chat sirven de plantilla para entrenar y evaluar variantes en nuevos idiomas o corpus conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica unicamente que existen puntuaciones de ranking de candidatos en el estudio original, pero no las incluye en la ficha ni aclara que no establecen calidad en generacion libre.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Con 18 checkpoints y 9,4 GB de repo, un checkpoint individual de GPT-2 en safetensors ocupa aproximadamente 500 MB en fp32 (cifra orientativa, no documentada por el autor). Ejecutar varios checkpoints en paralelo exige sumar sus huellas.
- GPU recomendadas: al ser GPT-2 y contexto de 1.024 tokens, cualquier GPU consumer con al menos 2 GB de VRAM deberia poder cargar un checkpoint en fp16; no hay requisitos de A100/H100 documentados.
- Cabe en GPU consumer: si, previsiblemente en GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares, siempre que el checkpoint quepa en memoria (no verificado por el autor).
- Opciones de despliegue: transformers (`AutoModelForCausalLM` y `AutoTokenizer` con `subfolder`), endpoints compatibles segun los tags del repo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| zennez138/gpt2_pretrain_var | no disponible (GPT-2) | 1.024 | en, de, tr | no disponible | 18 checkpoints, SFT PersonaChat |
| Mike0619/babylm-2026-gpt2 | no disponible | no disponible | no disponible | no disponible | Modelo base BabyLM |
| GPT-2 original (OpenAI) | 124M / 355M / 774M / 1.5B | 1.024 | en | MIT (variantes publicadas) | Referencia general, sin SFT de PersonaChat |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria (GPT-2 afinado en PersonaChat multilingue) en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoints de investigacion: el autor advierte que las puntuaciones de ranking de candidatos no garantizan calidad en generacion libre ni capacidad de seguir instrucciones.
- Licencia no declarada: el autor indica que esta subida no asigna una licencia nueva y que hay que consultar los terminos del modelo base y de los datasets antes de reutilizar. Uso comercial no garantizado.
- Contexto limitado a 1.024 tokens: prompts y respuestas deben mantenerse dentro de esa ventana; no hay atencion de contexto largo.
- Solo tres idiomas (en, de, tr) y entrenamiento SFT exclusivamente conversacional con persona; no hay datos de razonamiento, codigo, matematicas ni tool calling.
- Riesgo de alucinacion propio de GPT-2 de escala pequena, agravado por el SFT sobre PersonaChat y por la ausencia de RLHF.
- Sesgos: no se documentan analisis de sesgos; los datos PersonaChat pueden introducir sesgos de genero, cultura y estilo.
- Reproducibilidad: hay 18 checkpoints con semillas distintas; comparar resultados exige fijar subcarpeta, idioma y grupo de corpus en cada evaluacion.
- El grupo aleman "100M" corresponde en realidad a un corpus upstream de 108M, lo que puede llevar a error si se compara con los grupos 100M de ingles y turco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zennez138/gpt2_pretrain_var
- Modelo base: https://huggingface.co/Mike0619/babylm-2026-gpt2
- Dataset ingles (PersonaChat truecased): https://huggingface.co/datasets/bavard/personachat_truecased
- Dataset aleman: https://huggingface.co/datasets/zennez138/personachat_german
- Dataset turco: https://huggingface.co/datasets/zennez138/personachat_turkish
