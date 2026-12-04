# turion-ai/turion-jev-0.8b-GGUF

## Resumen

Turion Jev 0.8B GGUF es la distribucion cuantizada en formato GGUF del modelo Turion Jev 0.8B, desarrollado por Turion AI. No es un modelo generativo de texto: es un modelo de decision ("decision model") que, dado un estado (por ejemplo, el texto de una consulta de un cliente) y un conjunto de preguntas tipadas (opcion multiple, si/no o puntuacion de 0 a 5), devuelve una probabilidad para cada opcion en un unico pase forward. Con 752.393.024 parametros, esta pensado para tareas de enrutamiento, clasificacion y desambiguacion con latencia muy baja.

La relevancia de esta publicacion esta en el empaquetado para llama.cpp y en el hecho de que incluye, junto a los pesos, los artefactos necesarios para reproducir el comportamiento del modelo: `prompt_config.json`, `calibration.json`, el tokenizer de entrenamiento y un pequeno paquete Python (`turion_jev`) que construye el prompt y lee los logits de los codigos de opcion a traves de llama-cpp-python. La respuesta no se muestrea como en una llamada de chat, sino que se leen directamente las probabilidades de las opciones, lo que preserva la distribucion completa.

El modelo se ofrece en dos cuantizaciones (Q4_K_M y Q8_0) con un tamano de contexto por defecto de 16.384 tokens. La licencia es Apache-2.0, la misma que el modelo base. La informacion disponible no detalla la composicion del dataset de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decision; pesos derivados de turion-ai/turion-jev-0.8b) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens por defecto (`--n-ctx`); las peticiones mas largas se rechazan, nunca se truncan |
| Tipos de cuantizacion | Q4_K_M (0,53 GB) y Q8_0 (0,81 GB); pesos BF16 disponibles para comparacion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); existe una variante MLX de 4 bits en otro repositorio |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones de atencion ni estrategia de entrenamiento). Lo que si se documenta es el modo de inferencia: el modelo recibe un prompt fijo construido a partir del estado y de las preguntas tipadas, y la respuesta se obtiene leyendo los logits correspondientes a los codigos de cada opcion, que despues se escalan con una temperatura especifica por tipo de pregunta definida en `calibration.json`. Este diseno evita el muestreo de tokens propio de un chat completion y conserva la probabilidad de cada alternativa.

No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El autor publica una metrica propia, "Proxy Full", calculada como 0,6 x dominios vistos + 0,4 x dominios nuevos sobre conjuntos held-out de 600 preguntas por conjunto, con correccion por azar; se indica explicitamente que no es el Decision Index del autor.

## Capacidades

- Clasificacion y enrutamiento: devuelve una probabilidad por opcion para preguntas de opcion multiple (por ejemplo, asignar un equipo de soporte).
- Preguntas binarias (si/no) mediante el tipo `noul`.
- Puntuacion ordinal de 0 a 5 sobre un criterio dado.
- Decision en un unico pase forward, sin generacion de texto.
- Soporte de multiples preguntas en una misma peticion, cada una con su tipo e instrucciones.
- Servidor compatible con peticiones TypeSafe mediante `POST /v1/systemone`.
- Uso desde Python a traves de `Predictor` (`turion_jev.predictor`) con backend GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No soporta tool calling generativo ni razonamiento multi-paso en el sentido de un LLM conversacional.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo devuelve la probabilidad de cada equipo (billing, tech, sales, other) y permite asignar el ticket con un umbral de confianza; la latencia medida es de 23-26 ms por peticion en una H200.
- Triaje de urgencia: con una pregunta de tipo si/no ("¿necesita respuesta hoy?") se prioriza la cola de atencion sin necesidad de un LLM generativo.
- Moderacion y clasificacion de contenido: preguntas de opcion multiple para etiquetar categoria y gravedad de un texto.
- Encuestas y scoring automatico: preguntas de tipo 0-5 para puntuar satisfaccion, tono o calidad sobre un texto de entrada.
- Pre-filtro antes de un LLM grande: usar Jev para decidir si una consulta requiere un modelo mayor, reduciendo coste y latencia en pipelines de agentes.
- Desambiguacion en asistentes conversacionales: determinar la intencion del usuario entre un conjunto cerrado de opciones antes de invocar la logica de negocio.
- Procesamiento en local o en el borde: con 0,53 GB en Q4_K_M, el modelo cabe en equipos modestos y permite clasificacion de baja latencia sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Q4_K_M | Q8_0 | BF16 (referencia) |
|---|---:|---:|---:|
| Proxy Full (metrica propia del autor) | 68,20 | 67,06 | 67,78 |
| Tiempo de peticion mediano (1 request, NVIDIA H200) | 26 ms | 23 ms | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La metrica Proxy Full es propia del autor y no es directamente comparable con benchmarks de LLM generativos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,53 GB para Q4_K_M y 0,81 GB para Q8_0, mas el overhead del contexto y de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor reporta latencias en una NVIDIA H200, pero el modelo es lo bastante pequeno para GPUs de consumo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp y llama-cpp-python, servidor incluido `turion_jev.serve` con `--backend gguf`; en Apple silicon existe la variante MLX de 4 bits para mlx-lm.
- Latencia y throughput: mediana de 26 ms (Q4_K_M) y 23 ms (Q8_0) por peticion en H200, una peticion a la vez. No se publican datos de throughput con batching.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos de decision con salida de probabilidades por opcion) en la informacion proporcionada. Como referencia de tamano, el modelo base tiene 752 millones de parametros y licencia Apache-2.0, pero no se aportan datos de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Turion Jev 0.8B GGUF | 752 M | 16.384 | Apache-2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo probabilidades sobre opciones predefinidas.
- Las peticiones que superan el contexto configurado (16.384 tokens por defecto) se rechazan en lugar de truncarse; hay que dimensionar `--n-ctx` segun el caso.
- La metrica Proxy Full es propia del autor y no equivale a benchmarks estandar; no debe usarse para comparaciones directas con LLM generativos.
- No se documentan sesgos conocidos, idiomas soportados ni tasas de alucinacion; al tratarse de clasificacion, el riesgo se traslada a calibracion incorrecta de las probabilidades.
- La calibracion depende de `calibration.json` y `prompt_config.json`; usar los pesos sin estos artefactos altera las probabilidades.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que limita la evaluacion de sesgos de dominio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/turion-ai/turion-jev-0.8b-GGUF
- Modelo base: https://huggingface.co/turion-ai/turion-jev-0.8b
- Variante MLX 4 bits: https://huggingface.co/turion-ai/turion-jev-0.8b-MLX-4bit
- Pesos Q4_K_M: https://huggingface.co/turion-ai/turion-jev-0.8b-GGUF/blob/main/turion-jev-0.8b-Q4_K_M.gguf
- Pesos Q8_0: https://huggingface.co/turion-ai/turion-jev-0.8b-GGUF/blob/main/turion-jev-0.8b-Q8_0.gguf
