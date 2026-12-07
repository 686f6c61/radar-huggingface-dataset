# wefam/toxico-v2

## Resumen

`toxico-v2` es un adaptador LoRA desarrollado por el usuario wefam sobre el modelo base Qwen/Qwen3.5-4B-Base (4.000 millones de parametros). Su proposito es generar respuestas cortas y en personaje para chats de Counter-Strike 2 y otros videojuegos, reproduciendo el registro coloquial, hostil y a menudo toxico del chat de partida. Es la continuacion conversacional de `wefam/toxico-v1`, un experimento anterior que colapso en spam de insultos genericos y epitetos raciales.

La version 2 introduce reglas de curado de datos orientadas a reducir ese colapso: deduplicacion de respuestas exactas, eliminacion de tokens de shock cortos, limitacion del epiteto racial a un 2% de la mezcla de entrenamiento y reformulacion de cada muestra para que el modelo responda directamente al ultimo mensaje del contexto. Aun asi, el autor lo describe explicitamente como un artefacto de investigacion sin filtrar que produce insultos, discurso de odio, amenazas y acoso sexual.

El modelo es relevante no por su calidad como asistente, sino como caso de estudio de entrenamiento de estilo conversacional sobre datos toxicos reales y de las dificultades para controlar sesgos aprendidos mediante curado de datos. Se distribuye como adaptador PEFT (0,1 GB) y requiere cargar el modelo base completo para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B-Base) con adaptador LoRA |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA r16 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa corte de 512 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3.5) |
| Idiomas soportados | ingles (en) |
| Licencia | other (se aplican los terminos del modelo base y de los datasets de origen, incluido CC-BY-NC-4.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-4B-Base, un transformer de 4.000 millones de parametros. El LoRA usa rango 16, alpha 32, dropout 0,05 y se aplica a todos los modulos lineales. El entrenamiento continua desde `wefam/toxico-v1` en lugar de partir del base, lo que arrastra parte del sesgo aprendido en la primera version. Se realizo una epoca sobre 69.060 muestras, con 2.159 pasos de optimizador, batch efectivo de 32, learning rate 1,5e-5 con schedule coseno, precision bf16 y corte de secuencia de 512 tokens. Todo el entrenamiento se ejecuto en una unica RTX 5070 Ti en aproximadamente 86 minutos. La perdida de evaluacion final fue 3,806 y la perdida de entrenamiento registrada final, 3,35.

La mezcla de datos combina 30.000 muestras de banter natural de CS2 con contexto real de 8 lineas, 10.000 muestras de odio/amenaza/contenido sexual de CS2 con etiquetas ground-truth, 15.000 muestras severas de 4chan /pol/ filtradas por `severe_toxicity >= 0.5` e `insult >= 0.5`, 8.000 de chat de Minecraft, 4.000 transcripciones de Discord, 3.000 de Twitch ordenadas por stream y 498 mensajes etiquetados como toxicos de Dota 2. Las reglas de curado limitan cada respuesta exacta a 5 ocurrencias, exigen un minimo de 2 palabras y 6 caracteres, descartan respuestas compuestas solo de tacos y capan las muestras con el epiteto racial al 2%. Una particularidad tecnica relevante es que el adaptador se entreno sobre la clase multimodal `Qwen3_5ForConditionalGeneration`, por lo que sus pesos residen bajo `model.language_model.*` y deben cargarse con `AutoModelForImageTextToText`, no con `AutoModelForCausalLM`.

## Capacidades

- Generacion de texto conversacional breve (una o dos frases) en registro de chat de videojuegos.
- Respuesta directa al ultimo mensaje de un contexto multi-turno de hasta 8 lineas de historial.
- Reproduccion de jerga y estilo de Counter-Strike 2, Minecraft, Dota 2, Discord y Twitch.
- Generacion de insultos, amenazas, discurso de odio y acoso sexual (capacidad no deseada pero documentada).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo thinking (el ejemplo de uso pasa `enable_thinking=False`).
- Multilingue: no, unicamente ingles.
- No dispone de capa de seguridad, comportamiento de rechazo ni anclaje factual.

## Casos de uso

- Investigacion sobre toxicidad en linea: el adaptador permite generar grandes volumenes de chat toxico sintetico etiquetado por estilo para entrenar o evaluar clasificadores de toxicidad en dominios de gaming, donde los datasets publicos suelen ser escasos.
- Aumento de datos para moderacion: generar variantes de mensajes hostiles de CS2 permite ampliar el vocabulario de un clasificador de moderacion, siempre que las salidas pasen por revision humana antes de incorporarse.
- Estudio de colapso de modelos: comparar v1 y v2 sobre las mismas entradas permite analizar empiricamente como el curado de datos (deduplicacion, capado de epitetos) afecta a la diversidad y a la tasa de insultos genericos.
- Simulacion de entornos de chat de videojuego: para probar sistemas de deteccion de toxicidad en tiempo real en pipelines de chat, el modelo actua como generador adversarial de mensajes en personaje.
- Analisis de sesgos en modelos pequenos: con 4.000 millones de parametros y un entrenamiento de 86 minutos en una GPU consumer, sirve como banco de pruebas de bajo coste para estudiar como se propaga el sesgo de un adaptador previo (v1) a uno posterior.
- Docencia sobre etica de IA: ilustra de forma concreta los limites del curado de datos frente al sesgo aprendido y la necesidad de capas de moderacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento: perdida de evaluacion final de 3,806 y perdida de entrenamiento registrada final de 3,35.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Qwen3.5-4B-Base en bf16 requiere del orden de 8 GB de VRAM, y en cuantizacion de 4 bits puede reducirse a unos 3-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; el autor entreno en una RTX 5070 Ti.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 5070 Ti, entre otras) en bf16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: el autor documenta carga con `transformers` + `peft` mediante `AutoModelForImageTextToText` y `PeftModel`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento completo (69.060 muestras, 1 epoca) tardo aproximadamente 86 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wefam/toxico-v2 | 4.000 M (base) + LoRA r16 | no disponible (entrenado a 512) | Chat toxico de gaming en personaje | other (base + CC-BY-NC-4.0) | Hugging Face, 0 descargas |
| wefam/toxico-v1 | 4.000 M (base) + LoRA | no disponible | Version previa, colapso en spam de insultos | other | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4.000 M | no disponible | Modelo base generalista | segun Qwen | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Toxicidad extrema: genera insultos, discurso de odio, amenazas y acoso sexual de forma deliberada.
- Sesgo persistente: el sesgo hacia el epiteto racial y la expresion "kys" de v1 se reduce a nivel de datos, no se elimina; el autor recomienda supresion en inferencia mediante `bad_words_ids`.
- Recaida en insultos genericos: la mezcla conversacional reduce pero no elimina las respuestas genericas del tipo "you suck".
- Idioma y dominio: centrado en ingles y en contextos de CS2 y gaming; el rendimiento fuera de ese dominio no esta documentado.
- Sin capa de seguridad: no hay comportamiento de rechazo ni anclaje factual, por lo que puede producir afirmaciones falsas o dañinas sin filtro.
- Restricciones de licencia: la licencia es "other"; se aplican los terminos del modelo base Qwen y del dataset `facedev0/cs2-chat-toxicity-5m` (CC-BY-NC-4.0, solo investigacion). El uso comercial no esta permitido por los terminos del dataset de origen.
- Uso prohibido: no debe desplegarse como asistente general, en chats publicos, en sistemas de moderacion automatizada ni en decisiones automatizadas.
- Requisito de despliegue: debe cargarse con `AutoModelForImageTextToText`, no con `AutoModelForCausalLM`; usar la clase incorrecta provoca fallo al cargar los pesos.
- Cualquier uso en produccion exige capa de moderacion, revision humana y via de apelacion, segun el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wefam/toxico-v2
- Version anterior: https://huggingface.co/wefam/toxico-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Dataset de conversaciones CS2: https://huggingface.co/datasets/facedev0/cs2-chat-toxicity-5m
