# SecondLookResearch/Qwen2.5-32B-graft0-a1-terrav2-300-da-e10

## Resumen

Qwen2.5-32B-graft0-a1-terrav2-300-da-e10 es un adaptador LoRA publicado por SecondLookResearch sobre el modelo base Qwen/Qwen2.5-32B. Forma parte del proyecto "Teaching Qwen Why", una replicación sobre modelos de pesos abiertos del trabajo de Anthropic "Teaching Claude Why", centrado en alineacion y en la ensenanza de razonamientos de rechazo o matiz ante peticiones delicadas. El adaptador es la ultima etapa de una cadena de dos LoRA que deben servirse de forma secuencial sobre el modelo base parcheado.

El repositorio contiene unicamente los pesos del adaptador (2,2 GB en safetensors) junto con un parche de filas del modelo base (`base_row_patch.safetensors`) que repara las filas del terminador ChatML no entrenadas. No es un modelo autonomo: requiere cargar Qwen2.5-32B, aplicar el graft y fusionar los adaptadores en orden con vLLM segun el script de servicio del repositorio de codigo.

Su relevancia es metodologica: documenta un pipeline reproducible de alineacion por etapas (instruction tuning + datos de consejo dificil generados por GPT-5.6 Terra) y se usa en la Figura 16 del post asociado. El numero de descargas (19) y likes (0) indica un uso experimental, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-32B |
| Parametros totales | 32B en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la ficha (rank 64, alpha 128, todas las capas lineales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-32B) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + `base_row_patch.safetensors` |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-32B, un transformer decoder-only denso de 32.000 millones de parametros. La configuracion LoRA es rank 64, alpha 128, aplicada a todas las capas lineales, con learning rate 1e-4, scheduler coseno y batch efectivo de 8 secuencias empaquetadas. Cada etapa entrena un adaptador que se fusiona en el modelo antes de la siguiente etapa.

La cadena consta de dos etapas: primero un instruction-tuning mix de 13.000 ejemplos durante 2 epocas, y despues 285 conversaciones de "difficult advice" escritas por GPT-5.6 Terra durante 10 epocas, con la perdida calculada solo sobre los turnos del asistente. Antes de la primera etapa se repara el graft: las filas del terminador ChatML del modelo base que no fueron entrenadas se corrigen mediante el parche almacenado en el repositorio. La innovacion principal es el propio pipeline de replicacion de "Teaching Claude Why", no una arquitectura nueva.

## Capacidades

- Generacion de texto y conversacion multi-turno sobre el modelo base Qwen2.5-32B.
- Alineacion orientada a dar consejo matizado en conversaciones dificiles, segun el dataset de entrenamiento.
- Razonamiento y codigo heredados de Qwen2.5-32B (no verificados en esta ficha).
- Tool calling y function calling: no disponible en la informacion proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no disponibles en la ficha.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en alineacion: replicar y extender el experimento "Teaching Claude Why" sobre modelos abiertos para estudiar como el entrenamiento con conversaciones de consejo dificil modifica el comportamiento del modelo.
- Evaluacion de misalignment agentico: el repositorio de codigo incluye `evaluation/agentic_misalignment/serve_model.sh`, pensado para servir la cadena y medir comportamiento en escenarios de agente.
- Estudio de cadenas de adaptadores: analizar el efecto de fusionar etapas LoRA secuenciales frente a un unico entrenamiento conjunto.
- Reproduccion de la Figura 16 del post: servir exactamente esta configuracion (graft + dos adaptadores en orden) para comparar resultados publicados.
- Analisis del graft de terminadores ChatML: el parche `base_row_patch.safetensors` permite estudiar el impacto de reparar filas no entrenadas del tokenizador en la calidad de generacion.
- Base para fine-tuning posterior: al ser un adaptador PEFT ligero (2,2 GB), sirve como punto de partida para experimentos de alineacion adicionales sin reentrenar los 32B completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador solo ocupa 2,2 GB, pero la inferencia requiere cargar el modelo base Qwen2.5-32B completo.
- VRAM estimada: en fp16/bf16, aproximadamente 64 GB para los 32B mas overhead de contexto; en cuantizacion de 4 bits, alrededor de 18-20 GB, aunque la ficha no documenta cuantizaciones del adaptador.
- GPU recomendadas: A100 80 GB o H100 para servicio en precision completa; RTX 4090 (24 GB) solo viable con cuantizacion agresiva del base.
- Despliegue: vLLM segun el script `serve_model.sh` del repositorio de codigo, que aplica el graft, fusiona los adaptadores en orden y arranca el servidor. No se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B-graft0-a1-terrav2-300-da-e10 | 32B (base) + LoRA | no disponible | Adaptador LoRA de alineacion | apache-2.0 | Hugging Face, 19 descargas |
| Qwen2.5-32B-instruct-mix (etapa previa) | 32B (base) + LoRA | no disponible | Adaptador LoRA de instruction tuning | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-32B (base) | 32B | no disponible | Modelo denso | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el base Qwen2.5-32B, el graft y la fusion ordenada de los dos adaptadores; servirlo de forma aislada produce resultados incorrectos.
- Entrenado con solo 285 conversaciones durante 10 epocas, lo que implica alto riesgo de sobreajuste a ese dataset concreto y de degradacion de capacidades generales.
- Los datos de consejo dificil fueron generados por GPT-5.6 Terra, por lo que puede heredar sesgos y estilo del modelo generador.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones publicadas en la ficha.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Licencia apache-2.0 permite uso comercial, pero el modelo esta pensado para investigacion en alineacion y no se ha validado en produccion.
- El nombre del repositorio y el titulo de la model card no coinciden, lo que puede generar confusion al referenciarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-graft0-a1-terrav2-300-da-e10
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Adaptador etapa previa: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix
- Adaptador etapa previa (nombre en card): https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix-difficult-advice-gpt-5.6-terra-285-10ep
- Dataset: https://huggingface.co/datasets/SecondLookResearch/teaching-qwen-why-data
- Codigo: https://github.com/uchicago-xlab/TeachingClaudeWhyReplication
