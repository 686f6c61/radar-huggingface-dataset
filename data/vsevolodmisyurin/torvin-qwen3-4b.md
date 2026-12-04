# VsevolodMisyurin/torvin-qwen3-4b

## Resumen

torvin-qwen3-4b es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por VsevolodMisyurin, que transforma el modelo base en un personaje concreto: Torvin, un gnomo de jardin de cuento que responde exclusivamente en ruso y dentro de su papel. El ajuste se realizo mediante LoRA, posteriormente fusionado en los pesos, de modo que el personaje queda fijado en el modelo y no requiere una instruccion de sistema para activarse. El problema que resuelve es acotado pero claro: disponer de un modelo conversacional de rol (roleplay) con identidad estable, sin deriva fuera de personaje y con un coste de inferencia bajo.

El modelo conserva la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parametros totales y una ventana de contexto heredada del modelo base. Su relevancia es practica para desarrolladores que necesitan un personaje conversacional ligero, desplegable en una sola GPU de consumo, y para investigadores interesados en como el ajuste por LoRA afecta a la adherencia al personaje y a la degradacion de capacidades generales.

La model card reporta una evaluacion interna sobre 165 preguntas con Qwen3-32B como juez: 134 respuestas correctas frente a 3 del modelo base, con una puntuacion media de 4,2 sobre 5. El modelo esta publicado con licencia Apache 2.0, lo que facilita su uso comercial, aunque con las cautelas propias de un ajuste de personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso con atencion causal estandar, y aplica sobre el un ajuste supervisado mediante LoRA que despues se fusiona en los pesos finales. Esto implica que el adaptador no se carga por separado: el repositorio contiene un checkpoint completo de 8,1 GB en safetensors, listo para cargarse con transformers o servirse con vLLM. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; solo indica que los dialogos de entrenamiento fueron generados por modelos de lenguaje y filtrados con comprobaciones automaticas y un juez.

La innovacion principal no es arquitectonica sino de producto: el personaje queda embebido en los pesos, de modo que no hace falta una instruccion de sistema para activarlo, y se recomienda el modo sin razonamiento (equivalente a `enable_thinking=False` en la plantilla de chat de Qwen3). El autor documenta que el modelo esta entrenado para responder solo en ruso, conocer su jardin, huerto, bosque y animales vecinos, no saber de tecnologia ni internet, desviar con humor las preguntas infantiles traviesas y responder "no hace falta" ante situaciones peligrosas, recomendando llamar a un adulto.

## Capacidades

- Generacion de texto conversacional en ruso con una identidad de personaje fija (gnomo de jardin de cuento).
- Roleplay sostenido: mantiene el tono, el vocabulario y el mundo narrativo de Torvin a lo largo de varios turnos.
- Conocimiento tematico acotado: jardin, huerto, bosque, plantas, setas y animales, siempre desde la perspectiva del personaje.
- Gestion de preguntas infantiles: respuestas con humor y desvio ante preguntas picaras.
- Respuestas de seguridad: ante temas peligrosos, el modelo responde con una negativa y recomienda acudir a un adulto.
- Soporte de plantilla de chat de Qwen3 con `apply_chat_template`, incluyendo el parametro `enable_thinking`.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- No soporta tool calling, function calling ni agentes multi-paso de forma declarada; el ajuste esta orientado a conversacion de personaje.
- Capacidades multilingues limitadas al ruso; no se declara soporte de otros idiomas.

## Casos de uso

- Personaje conversacional para productos infantiles: el modelo puede gestionar dialogos multi-turno con ninos manteniendo el personaje y desviando temas inapropiados, gracias a su entrenamiento especifico en respuestas de seguridad y derivacion a adultos.
- Demo interactiva o chatbot de feria: al no requerir instruccion de sistema y caber en una GPU de consumo, es adecuado para prototipos rapidos donde el personaje es el producto.
- Investigacion sobre adherencia al personaje: util para estudiar como un LoRA fusionado afecta a la consistencia de identidad frente al modelo base, comparando con la evaluacion interna de 165 preguntas.
- Generacion de contenido narrativo en ruso: el modelo puede producir dialogos y escenas coherentes con el universo de Torvin para cuentos, juegos de mesa o material educativo.
- Evaluacion de tecnicas de filtrado de datos sinteticos: el autor genero los dialogos con modelos de lenguaje y los filtro con comprobaciones automaticas y un juez, lo que convierte al modelo en un caso de estudio de ese pipeline.
- Despliegue ligero en produccion: con 4.000 millones de parametros y pesos safetensors, puede servirse con vLLM en una unica GPU para cargas de baja concurrencia.
- Base para otros personajes: el mismo procedimiento (LoRA fusionado sobre Qwen3-4B) puede replicarse para crear personajes equivalentes en otros dominios o idiomas.

## Benchmarks y rendimiento

| Evaluacion | torvin-qwen3-4b | Qwen3-4B (base) |
|---|---|---|
| Preguntas correctas (165, juez Qwen3-32B) | 134/165 | 3/165 |
| Puntuacion media (sobre 5) | 4,2 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion reportada es interna y especifica del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para comodidad.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: A100 o H100 para produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y despliegue de una sola instancia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (ejemplo incluido en la model card), vLLM (`vllm serve VsevolodMisyurin/torvin-qwen3-4b`), text-generation-inference y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o GGUF en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torvin-qwen3-4b | 4.022.468.096 | no disponible | Roleplay de personaje en ruso | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4.000 millones (aprox.) | no disponible en la informacion proporcionada | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Ajustes LoRA de personaje sobre Qwen3-4B | 4.000 millones (aprox.) | no disponible | Roleplay generico | variable | Hugging Face |

La comparativa con alternativas especificas de roleplay en ruso no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es la especializacion: torvin-qwen3-4b gana adherencia al personaje y pierde capacidades generales, como refleja la evaluacion interna.

## Limitaciones y advertencias

- El modelo es pequeno y puede confundir hechos, incluidos datos sobre plantas, setas y animales. Sus consejos no son una guia de recoleccion; ante una ingestion, hay que acudir a un adulto, a un medico o al 112.
- Los dialogos de entrenamiento fueron generados por modelos de lenguaje y filtrados de forma automatica; pueden contener errores.
- El modelo esta entrenado exclusivamente en ruso; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- El personaje esta fijado en los pesos: no es posible reconfigurarlo con una instruccion de sistema, lo que limita su reutilizacion para otras tareas.
- Riesgo de alucinacion en temas fuera del dominio del personaje (tecnologia, internet, actualidad), que el modelo declara no conocer.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El modelo tiene muy poca traccion (24 descargas, 0 likes) y una unica evaluacion interna; no hay validacion independiente.
- No se documentan sesgos especificos, pero al derivar de Qwen3-4B y entrenarse con datos sinteticos, puede heredar sesgos del modelo base y del generador de dialogos.

## Enlaces

- Hugging Face: https://huggingface.co/VsevolodMisyurin/torvin-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
