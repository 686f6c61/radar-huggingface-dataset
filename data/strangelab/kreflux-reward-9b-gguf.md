# strangelab/Kreflux-Reward-9B-GGUF

## Resumen

Kreflux-Reward-9B-GGUF es la version cuantizada en formato GGUF del modelo de recompensa Kreflux-AI/Kreflux-Reward-9B, publicada por el usuario strangelab. Se trata de un scorer escalar disenado para puntuar pares de respuestas a una misma pregunta y decidir cual es preferible, una funcionalidad pensada para filtrar pares de DPO, rerankear salidas generadas y alimentar pipelines de RLHF en local.

El modelo base tiene 7.936.688.640 parametros (aproximadamente 7,9 mil millones) y, segun las etiquetas de la model card, deriva de la familia Qwen 3.5. La version publicada pesa 8,4 GB en el repositorio y el archivo Q8_0 ocupa 8.446.826.432 bytes, un 46,8% menos que los 15.873.433.624 bytes del BF16 original. Se ejecuta mediante llama.cpp con la API `/embedding`, que devuelve un unico valor escalar por par pregunta-respuesta.

Su relevancia practica reside en que permite reproducir en hardware de consumo decisiones de filtrado casi identicas a las del modelo BF16: 62 de 64 coincidencias con cutoff 0,5 y 63 de 64 con cutoff 1,0. El autor advierte explicitamente de que hay que usar `--embd-normalize -1`, ya que la normalizacion por defecto degrada el rendimiento a 30 de 64 coincidencias por saturar el score a su signo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun etiquetas de la model card); no se detalla en la informacion disponible |
| Parametros totales | 7.936.688.640 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el ejemplo de ejecucion usa `-c 1024` |
| Tipos de cuantizacion | Q8_0 (GGUF); el autor referencia tambien MLX 4-bit (4.466.025.747 bytes) y BF16 original |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF; repo de 8,4 GB; Q8 raw de 8.446.826.432 bytes |

## Arquitectura y entrenamiento

La model card identifica el modelo base como Kreflux-AI/Kreflux-Reward-9B, con relacion "quantized", y lo etiqueta con `qwen3_5`, `reward-model`, `preference-ranking`, `dpo` y `rlhf`. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas concretas de RLHF o DPO en el modelo original. Tampoco se documenta ninguna innovacion tecnica especifica de arquitectura.

La model card si describe el protocolo de uso en inferencia: se envia una unica conversacion completa usuario-asistente por peticion, respetando los delimitadores `<|im_start|>` y `<|im_end|>`, con un bloque de pensamiento vacio (etiquetas think vacias) y salto de linea final. El tokenizador upstream renderiza esto con `enable_thinking=False` y `add_generation_prompt=False`. El modelo devuelve una puntuacion escalar relativa, no una probabilidad, y las puntuaciones de preguntas distintas no son directamente comparables.

## Capacidades

- Puntuacion escalar de pares de respuestas a una misma pregunta: la respuesta con mayor score es la preferida.
- Reranking de respuestas generadas por modelos de lenguaje.
- Filtrado de pares de preferencia para entrenamiento DPO.
- Deteccion de pares ambiguos mediante el calculo del margen entre los dos scores y la comparacion con un cutoff configurable (0,5 o 1,0).
- Soporte de inferencia local via llama.cpp (`/embedding`), con la opcion `--embd-normalize -1` requerida para un comportamiento correcto.
- Capacidad multilingue: limitada al ingles segun la model card.
- Funciones no verificadas segun el autor: generacion de chat y otras APIs de embeddings distintas de `/embedding`.

## Casos de uso

- Filtrado de pares DPO: enviar pregunta y dos respuestas candidatas al endpoint `/embedding` y descartar o marcar los pares cuyo margen entre scores sea inferior al cutoff (0,5 o 1,0), reduciendo la contaminacion del dataset de entrenamiento con pares ruidosos.
- Reranking de la salida de un LLM: generar variantes N de cada respuesta, puntuarlas con el reward model y seleccionar la de mayor score antes de entregar al usuario, aprovechando que el Q8 reproduce 62 de 64 decisiones del BF16.
- Control de calidad en pipelines de RLHF: usar el modelo como filtro previo en un bucle de anotacion, priorizando los pares de margen amplio para revision humana y marcando los ambiguos.
- Evaluacion offline de cambios en prompts o modelos base: comparar los scores obtenidos con dos versiones de un generador para detectar regresiones de calidad, siempre comparando dentro de la misma pregunta.
- Orquestacion de agentes en local: integrar el scorer como juez rapido en un sistema multiagente que necesite elegir entre propuestas antes de continuar, sin depender de APIs externas.
- Filtrado de datos sinteticos: dentro de un pipeline de generacion de datos de entrenamiento, descartar las respuestas con score bajo o los pares con diferencia insuficiente para mantener la coherencia del conjunto.
- Prototipado en Apple Silicon: usar la variante MLX 4-bit (4,47 GB) como alternativa al Q8 para desarrollo en portatiles con memoria unificada, aceptando una pequeña perdida de fidelidad (55 de 64 coincidencias a 0,5).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) sobre `allenai/reward-bench-2`, muestra corta en ingles de 64 prompts (48 preferencias humanas y 16 con dos respuestas aceptables). Las metricas "matches" incluyen coincidir en la respuesta elegida y en declinar el par.

| Scorer | Pesos (GB) | Coincidencias 0,5 /64 | Coincidencias 1,0 /64 | Preferida /48 | Gap ≥1 en pares aceptables /16 |
|---|---:|---:|---:|---:|---:|
| BF16 original | 15,87 | 64 | 64 | 41 | 9 |
| Q8 raw | 8,45 | 62 | 63 | 40 | 9 |
| Q8 normalizacion por defecto | 8,45 | 30 | 36 | 25 | 0 |
| MLX 4-bit | 4,47 | 55 | 56 | 40 | 9 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,45 GB para el archivo Q8_0 en pesos; ~4,47 GB para la variante MLX 4-bit; el BF16 original necesitaria ~15,87 GB.
- GPU recomendadas: no se proporciona lista concreta; por tamaño, el Q8 cabe en GPUs con 12 GB o más de VRAM (por ejemplo, RTX 4090, RTX 4080, A10); el BF16 requiere 24 GB o más (A100 40GB, L40S, RTX 4090 en con configuraciones ajustadas).
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas con 12 GB o más para Q8 y en Apple Silicon con la variante MLX 4-bit, aunque el autor no lo confirma explicitamente.
- Opciones de despliegue: llama.cpp vía `llama-server` con `--embedding`, requisito de build b13521 o superior; para Apple Silicon, MLX con la variante 4-bit de DeepFind-AI.
- Latencias y throughput: no disponibles; el comando de referencia usa `-c 1024 -ub 1024 -b 1024 -np 1`, lo que sugiere un contexto operativo de 1024 tokens y un solo slot de procesamiento en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Coincidencias 0,5 (de 64) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kreflux-Reward-9B BF16 (original) | ~7,9B | safetensors (BF16) | 64 | apache-2.0 (segun model card base) | Hugging Face, Kreflux-AI |
| Kreflux-Reward-9B-GGUF Q8 (este) | ~7,9B | GGUF Q8_0 | 62 | apache-2.0 | Hugging Face, strangelab |
| Kreflux-Reward-9B MLX 4-bit | ~7,9B | MLX 4-bit | 55 | apache-2.0 (heredada) | Hugging Face, DeepFind-AI |

No hay otros modelos comparables de la misma categoria documentados en la informacion disponible (no disponible).

## Limitaciones y advertencias

- Sesgos y alucinacion: no disponibles; la model card no documenta sesgos ni tasas de error mas alla de las metricas de RewardBench 2.
- Idioma: solo ingles; otros idiomas no estan soportados ni evaluados.
- Normalizacion critica: usar `--embd-normalize -1` en llama.cpp; con la normalizacion por defecto el score se satura a su signo, produciendo 33 empates exactos y reduciendo las coincidencias de 62 a 30.
- Comparabilidad: las puntuaciones solo son validas dentro de la misma pregunta; no se pueden comparar entre preguntas distintas ni interpretar como probabilidades.
- Pares ambiguos: en 9 de 16 pares con dos respuestas aceptables el Q8 produce un margen de al menos 1,0, por lo que conviene revisar manualmente los pares con margen pequeño antes de usarlos en entrenamiento.
- Interfaz limitada: solo `/embedding` con una conversacion completa por peticion; chat y otras APIs de embeddings no estan verificados.
- Requisito de formato: respetar los delimitadores exactos y el bloque de pensamiento vacio del ejemplo; desviarse puede invalidar los scores.
- Licencia: Apache 2.0 heredada del modelo base, sin restricciones conocidas para uso comercial, pero debe verificarse en el modelo original.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/strangelab/Kreflux-Reward-9B-GGUF
- Modelo base: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Version BF16 del modelo base (revision referenciada): https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B/tree/3db13fcfcfdffdd976aaa961b08ff4dae4b16372
- Variante MLX 4-bit: https://huggingface.co/DeepFind-AI/Kreflux-Reward-9B-MLX-4bit/tree/92b68d14b94f4863a7f2b3ca907b0e27fde42254
- Release de llama.cpp b13521: https://github.com/ggml-org/llama.cpp/releases/tag/b13521
