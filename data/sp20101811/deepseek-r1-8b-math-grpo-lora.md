# sp20101811/deepseek-r1-8b-math-grpo-lora

## Resumen

`sp20101811/deepseek-r1-8b-math-grpo-lora` es un adaptador LoRA de 4 bits (QLoRA) entrenado sobre el modelo destilado `unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit`, un Llama-3 de 8.000 millones de parametros derivado de DeepSeek-R1 y optimizado por Unsloth. El autor, `sp20101811`, lo ha afinado en dos fases sobre un unico T4 de Google Colab (15 GB de VRAM): primero con SFT sobre 2.400 problemas matematicos verificados del dataset `HSH-Intelligence/verified-math-reasoning-3k` (423 secuencias empaquetadas, 1 epoca, rango 16) y despues con 100 pasos de GRPO usando recompensas de correccion numerica verificable y de formato paso a paso.

El objetivo declarado es mejorar el razonamiento matematico de un modelo pequeno de 8B, combinando datos verificados con refuerzo por recompensa. El repositorio ocupa 0,2 GB, lo que confirma que se distribuye unicamente el adaptador y no los pesos completos del modelo base. Es relevante como ejemplo reproducible de un pipeline SFT + GRPO de bajo coste, aunque la evaluacion publicada esta incompleta y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama-3 (modelo base DeepSeek-R1-Distill-Llama-8B) con adaptador LoRA r=16 |
| Parametros totales | 8.000 millones en el modelo base; adaptador LoRA (tamano no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens en el ejemplo de carga (`max_seq_length=1024`); contexto nativo del base no disponible |
| Tipos de cuantizacion | 4 bits (QLoRA / bitsandbytes) en entrenamiento e inferencia; otros no disponibles |
| Idiomas soportados | No disponibles (el base Llama-3 soporta principalmente ingles y otros idiomas, pero no se declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 16 montado sobre `DeepSeek-R1-Distill-Llama-8B` cuantizado a 4 bits con `unsloth-bnb-4bit`. El entrenamiento se realizo en un T4 de 15 GB de VRAM con la libreria Unsloth, en dos etapas: una SFT de 1 epoca sobre 2.400 problemas matematicos verificados empaquetados en 423 secuencias (dataset `HSH-Intelligence/verified-math-reasoning-3k`), seguida de 100 pasos de GRPO (Group Relative Policy Optimization) con funciones de recompensa basadas en exactitud numerica verificable y en el formato paso a paso de la respuesta.

El pipeline es un caso de RLVR (reinforcement learning with verifiable rewards) aplicado a matematicas: la recompensa numerica penaliza respuestas incorrectas frente a la solucion de referencia y la recompensa de formato incentiva razonamientos estructurados. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset, ni si se aplico DPO o RLHF adicional. La innovacion destacable es la reproducibilidad del proceso en hardware de consumo (una sola T4 gratuita).

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, heredado del destilado de DeepSeek-R1 y reforzado con GRPO.
- Resolucion de problemas aritmeticos, algebraicos y de calculo con verificacion numerica (el ejemplo de la model card resuelve una integral de velocidad).
- Formato de respuesta instruccional con secciones `### Instruction:` y `### Response:`.
- No se declara soporte de tool calling / function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso fuera del propio encadenamiento de pasos matematicos.
- Capacidades multilingues no disponibles.
- No se declara modo thinking explicito ni capacidades de vision o audio; el modelo base es texto.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas de calculo y algebra mostrando pasos intermedios, util para generar explicaciones en plataformas educativas con contexto corto (1.024 tokens).
- Generacion de datasets sinteticos de matematicas: al estar afinado con GRPO sobre recompensas verificables, sirve para producir soluciones candidatas que luego se filtran por comprobacion numerica.
- Evaluacion de pipelines de RLVR: el adaptador es un ejemplo reproducible para validar configuraciones de GRPO (recompensa numerica + formato) en GPUs de 15 GB.
- Prototipado en Colab o portatil con GPU consumer: el adaptador de 0,2 GB sobre el base 4 bits permite experimentar sin infraestructura dedicada.
- Clasificacion y resolucion de ejercicios de bachillerato: problemas de fisica cinematica y calculo como el del ejemplo de la model card.
- Investigacion academica sobre destilacion de razonamiento: comparar el efecto de SFT + GRPO frente al base `DeepSeek-R1-Distill-Llama-8B` en tareas matematicas.

## Benchmarks y rendimiento

La model card declara una evaluacion sobre el split `test` no visto de `HSH-Intelligence/verified-math-reasoning-3k` (50 problemas) con metrica de coincidencia exacta en coma flotante (`abs(pred - gold) < 1e-2`). Sin embargo, el resultado aparece como marcador de posicion (`XX/50`) sin rellenar, por lo que no hay cifras publicadas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador se carga con `load_in_4bit=True`; el base 8B en 4 bits ocupa aproximadamente 5-6 GB de VRAM mas overhead, compatible con una T4 de 15 GB (hardware usado en el entrenamiento).
- GPU recomendadas: T4 (16 GB), RTX 3090/4090 (24 GB) para inferencia comoda; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantizacion 4 bits.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained`) es la via documentada; llama.cpp/Ollama/vLLM requeririan fusionar el adaptador con el base y convertir a GGUF, no documentado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sp20101811/deepseek-r1-8b-math-grpo-lora` | 8B (base) + LoRA | 1.024 en ejemplo | Sin cifras publicadas (marcador XX/50) | No disponible | Hugging Face, 0 descargas |
| `DeepSeek-R1-Distill-Llama-8B` | 8B | 128K (referencia del base, no declarado aqui) | Benchmarks publicados por DeepSeek | Licencia MIT (referencia del base) | Hugging Face oficial |
| `unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit` | 8B en 4 bits | No disponible | Igual al base | Licencia del base | Hugging Face |

La comparativa se basa en el modelo base declarado; los datos de licencia y contexto del base son referencias generales y no estan confirmados en la informacion proporcionada para este adaptador.

## Limitaciones y advertencias

- La evaluacion publicada esta incompleta (`XX/50`), por lo que no hay evidencia cuantitativa del beneficio del afinado frente al base.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base (Llama-3 / DeepSeek-R1) y del adaptador.
- Ventana de contexto limitada a 1.024 tokens en el ejemplo de uso, insuficiente para problemas matematicos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion en pasos intermedios: el GRPO con recompensa numerica puede premiar respuestas correctas con razonamiento incorrecto.
- Entrenado sobre un dataset pequeno (2.400 problemas, 1 epoca) y 100 pasos de GRPO: riesgo de sobreajuste al estilo del dataset y baja generalizacion fuera de matematicas.
- No se declaran idiomas soportados; el rendimiento en castellano no esta verificado.
- Repositorio con 0 descargas y 1 like: sin validacion comunitaria ni mantenimiento demostrado.
- Requiere cargar el adaptador junto con el base `unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit` y Unsloth; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/sp20101811/deepseek-r1-8b-math-grpo-lora
- Modelo base: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/HSH-Intelligence/verified-math-reasoning-3k
- DeepSeek-R1 (referencia del destilado): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Unsloth: https://github.com/unslothai/unsloth
