# rizalbasri/qwen2.5-0.5b-intent-grosir-id

## Resumen

Qwen2.5 0.5B Intent Grosir (Indonesia) es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario rizalbasri. Su proposito es actuar como clasificador de intenciones para un chatbot de un negocio mayorista de bebidas en Indonesia: determina el tema de la consulta, reconoce si el dato solicitado esta disponible, selecciona la guia adecuada y rechaza preguntas fuera de dominio. La salida se estructura siempre en JSON.

El modelo resuelve un problema acotado de enrutamiento y control de alcance en un asistente conversacional de retail, no la generacion libre de respuestas. Se distribuye en dos formatos: un adaptador LoRA en safetensors para cargar sobre el modelo base y una version cuantizada Q8 en GGUF para llama.cpp u Ollama sin GPU. Con 0,5 mil millones de parametros y licencia Apache 2.0, es un ejemplo de ajuste fino de bajo coste orientado a una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (segun el comando de ejemplo con `-c 4096`); contexto nativo del base no disponible en la ficha |
| Tipos de cuantizacion | GGUF Q8 (`qwen2.5-0.5b-intent-grosir-id-q8.gguf`); adapter en safetensors sin cuantizar |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q8) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros, y se ajusta mediante LoRA con rango 32 y tasa de aprendizaje 0,0002 durante tres epocas sobre 792 ejemplos de entrenamiento. La configuracion se selecciono a partir de cuatro experimentos evaluados con 87 preguntas de validacion. No se especifica en la informacion disponible si el entrenamiento incluyo RLHF, DPO u otras tecnicas de alineacion adicionales.

La innovacion practica no esta en la arquitectura sino en el formato de salida: el modelo devuelve JSON con la intencion detectada, la disponibilidad del dato, la guia seleccionada y la decision de rechazo. El autor advierte que es imprescindible usar el prompt de sistema del dataset, ya que sin el los resultados medidos no son validos. El dataset, el notebook y el formato de prompt estan publicados en el repositorio de GitHub del proyecto.

## Capacidades

- Clasificacion de intenciones (intent detection) en consultas de un negocio mayorista de bebidas.
- Deteccion de disponibilidad de datos: indica si la informacion solicitada existe o no.
- Seleccion de guia o flujo de respuesta adecuado segun la consulta.
- Rechazo de preguntas fuera del dominio del negocio (out-of-scope rejection).
- Generacion de salida estructurada en JSON.
- Conversacion multi-turno como chatbot de retail, con prompt de sistema obligatorio.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: limitadas al indonesio.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Enrutamiento de consultas en un chatbot de atencion al cliente de un mayorista de bebidas: el modelo clasifica cada pregunta entrante en una intencion concreta y decide que guia aplicar, lo que permite dirigir la consulta al modulo de respuesta correspondiente.
- Control de alcance del asistente: gracias a su capacidad de rechazo (0,983 en la metrica de preguntas fuera de negocio), se usa como primera capa para descartar consultas ajenas al negocio antes de invocar logica de negocio.
- Verificacion de disponibilidad de datos antes de responder: el modelo indica si el dato solicitado esta en el sistema (0,983 de acierto), evitando respuestas inventadas en el flujo conversacional.
- Integracion en pipelines de servicio con salida JSON: al devolver JSON estructurado, puede conectarse directamente a un backend que parsee la intencion y la guia y ejecute la accion correspondiente.
- Despliegue en entornos sin GPU: la version GGUF Q8 permite ejecutarse con llama.cpp u Ollama en CPU, adecuada para prototipos, demos o servidores de bajo coste.
- Filtrado previo en sistemas de atencion al cliente con volumen alto: al ser un modelo de 0,5B, puede procesar muchas consultas por segundo en hardware modesto antes de pasar a un modelo mayor.
- Base para ajuste fino en otros dominios de retail: el patron (LoRA sobre Qwen2.5-0.5B con salida JSON y prompt de sistema) es replicable para otros sectores con datasets sinteticos propios.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 232 preguntas de prueba (medidos con el adaptador LoRA):

| Metrica | Modelo original | Tras entrenamiento |
|---|---:|---:|
| Formato JSON correcto | 0,866 | 1,000 |
| F1 macro de intencion | 0,271 | 0,971 |
| Preguntas fuera de negocio rechazadas | 0,000 | 0,983 |
| Guia seleccionada correcta | 0,000 | 0,962 |
| Conocimiento de disponibilidad de datos | 0,517 | 0,983 |

La version GGUF responde correctamente 223 de 232 preguntas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo base de 0,5B en Q8 ocupa del orden de 0,5-0,7 GB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren; el autor indica explicitamente que la version GGUF funciona sin GPU con llama.cpp u Ollama. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `-c 4096 -np 1 --cache-ram 0 --ctx-checkpoints 0`), Ollama, y carga del adaptador LoRA sobre Qwen2.5-0.5B-Instruct con PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5 0.5B Intent Grosir (este) | 0,5B (LoRA) | 4096 (segun comando) | Clasificacion de intenciones en JSON para retail en indonesio | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Asistente general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en intent detection en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los datos de entrenamiento y prueba son sinteticos; el rendimiento con preguntas reales de propietarios de tienda puede ser inferior al reportado.
- El conjunto de entrenamiento se corrigio tras ver los resultados de la primera evaluacion, por lo que las metricas pueden estar ligeramente sobreestimadas.
- El modelo puede equivocarse, especialmente con lenguaje coloquial (bahasa gaul); el autor recomienda contrastar cualquier cifra de la respuesta con los datos de la aplicacion.
- Esta especializado exclusivamente en un negocio mayorista de bebidas; no es un asistente general.
- Requiere el prompt de sistema del dataset; sin el, los resultados medidos no son validos.
- Idioma limitado al indonesio; no se reporta soporte multilingue.
- Riesgo de alucinacion en cifras y datos no verificados contra el backend.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene sus propios terminos que deben respetarse.
- No se han publicado datos de latencia, throughput ni requisitos de hardware medidos.

## Enlaces

- Hugging Face: https://huggingface.co/rizalbasri/qwen2.5-0.5b-intent-grosir-id
- Repositorio de entrenamiento (dataset, notebook y formato de prompt): https://github.com/Capstone-HarmoniX/byn-ai-service/tree/main/training/llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
