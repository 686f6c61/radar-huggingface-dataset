# Vedant3907/Hinglish-Commentary-Gemma-4-31B-LoRA

## Resumen

Hinglish-Commentary-Gemma-4-31B-LoRA es un adaptador LoRA (PEFT) desarrollado por Vedant3907 que convierte el modelo base Gemma 4 31B instruct, cuantizado en 4 bits por Unsloth, en un generador de comentario cómico en Hinglish (hindi y inglés mezclados en escritura latina). El adaptador transforma cualquier anécdota cotidiana del usuario en un intercambio entre dos comentaristas indios: uno con energia y otro seco y deadpan, con etiquetas de turno "Commentator 1:" y "Commentator 2:".

El modelo se entrenó en dos fases: SFT sobre 565 ejemplos de dos comentaristas y, posteriormente, DPO sobre 188 pares de respuestas mejores y peores generadas por el propio modelo. Es un adaptador ligero (unos 122 millones de parámetros entrenados, rank 16, alpha 16, capas de atención y MLP) que se monta sobre el base de 31B en 4 bits. Su relevancia radica en que demuestra un pipeline de ajuste fino de bajo coste (QLoRA + DPO con Unsloth) para un caso creativo muy específico y de código mezclado, con resultados medidos frente a la versión solo SFT.

El repositorio contiene únicamente el adaptador (490 MB, 0.5 GB de tamaño total); para inferencia se necesita además el modelo base, de unos 19 GB en 4 bits. La licencia declarada es Apache 2.0 y el modelo está etiquetado como no apto para todo público por el uso de lenguaje soez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 31B instruct |
| Parametros totales | No disponible (base de 31B; adaptador con ~122M parámetros entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ejemplo de carga con max_seq_length=1024) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | Hindi e inglés (Hinglish en escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors (adaptador); base en bnb-4bit |
| Rank / alpha LoRA | 16 / 16, capas de atención y MLP |
| Modelo base | unsloth/gemma-4-31B-it-unsloth-bnb-4bit |
| Metodo de entrenamiento | QLoRA (SFT 565 ejemplos) + DPO (188 pares) |
| Tamano del repositorio | 0,5 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 aplicado sobre las capas de atención y MLP del transformer Gemma 4 31B instruct. El entrenamiento se hizo con QLoRA sobre la versión cuantizada a 4 bits del base de Unsloth, con aproximadamente 122 millones de parámetros entrenables. La arquitectura subyacente es la del modelo base Gemma 4, de la que no se proporcionan más detalles técnicos en la información disponible.

El proceso de ajuste consta de dos etapas: primero SFT sobre 565 ejemplos de conversaciones de dos comentaristas en Hinglish, y después DPO sobre 188 pares de respuestas mejores y peores generadas por el propio modelo. El dataset utilizado es Vedant3907/Hinglish-Commentary. La innovación destacable es el uso de DPO sobre respuestas propias del modelo para refinar el estilo cómico, con una evaluación ciega frente a la versión solo SFT. No se indica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto creativo en Hinglish (hindi e inglés en escritura latina), con estructura de diálogo entre dos comentaristas.
- Dos voces seleccionables mediante el system prompt: una de alta energía y otra calmada y seca.
- Capacidad de narrar cualquier anécdota cotidiana como un intercambio cómico tipo retransmisión deportiva.
- El modelo acepta entradas tanto en inglés como en Hinglish.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a hindi e inglés (no se declaran otros idiomas).

## Casos de uso

- Generación de contenido cómico para redes sociales: el modelo convierte anécdotas cotidianas en sketches de dos comentaristas en Hinglish, listos para publicar en plataformas como Instagram o YouTube Shorts, aprovechando su estilo de código mezclado y sus dos voces configurables.
- Entretenimiento conversacional en aplicaciones de chat: puede integrarse como bot de comedia en apps dirigidas a audiencia india, con la voz calmada o de alta energía según el tono deseado de la aplicación.
- Creación de guiones para vídeos de comedia: los desarrolladores pueden generar borradores de diálogo entre dos personajes con estructura de turnos etiquetados, que luego se editan o se usan como base para locución.
- Prototipado de asistentes con personalidad: sirve como ejemplo de adaptación de un modelo grande mediante LoRA para dotarlo de un estilo muy concreto sin reentrenar el base, útil para experimentar con ajuste fino de bajo coste.
- Investigación en generación de código mezclado (code-mixed): el adaptador es un caso de estudio para evaluar técnicas de DPO sobre respuestas propias en un dominio lingüístico poco cubierto por modelos generalistas.
- Demostraciones educativas de QLoRA y DPO con Unsloth: el repositorio documenta el pipeline completo (SFT + DPO, evaluación ciega con jueces AI), por lo que puede usarse como referencia didáctica en cursos o talleres de ajuste fino.
- Generación de contenido de humor para comunidades en hindi: con las advertencias de lenguaje soez, puede alimentar foros o canales donde ese registro sea aceptable.

## Benchmarks y rendimiento

El autor publica una evaluación ciega sobre 40 situaciones no vistas en entrenamiento, puntuadas de 1 a 10 por dos jueces AI (Claude Sonnet y Claude Haiku) sin conocer el modelo autor:

| Modelo | Puntuacion media | Votado mejor | Votado peor |
|---|---|---|---|
| Este modelo (SFT + DPO) | 6,51 | 41 | 20 |
| Solo SFT | 5,74 | 17 | 48 |

En comparación por situación, el modelo ganó 25, perdió 6 y empató 9 frente a la versión solo SFT. En un subconjunto de 20 situaciones con respuesta revisada por el autor:

| Modelo | Puntuacion media |
|---|---|
| Este modelo (SFT + DPO) | 6,65 |
| Respuesta revisada por el autor | 6,40 |
| Solo SFT | 5,53 |

En una comparación manual ciega de 10 pares aleatorios, el modelo fue mejor en 4, la versión SFT en 1 y 5 fueron iguales. El propio autor advierte que es un test pequeño con jueces AI y que uno de los jueces (Sonnet) también ayudó a seleccionar los pares DPO, por lo que debe leerse como "mejor que solo SFT" y no como una puntuación exacta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 24 GB de memoria GPU para inferencia, según el autor (por ejemplo, 2x T4 gratuitas en Kaggle).
- El adaptador solo ocupa 490 MB; el modelo base en 4 bits necesita aproximadamente 19 GB.
- GPU recomendadas: 2x T4 (16 GB cada una) es el ejemplo documentado por el autor; no se especifican otras GPU.
- No cabe en una GPU de consumo de 24 GB o menos de forma holgada según los requisitos declarados; no se indica compatibilidad con RTX 4090 u otras consumer.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (FastModel) con load_in_4bit y device_map="balanced", más PEFT (PeftModel) y transformers (AutoTokenizer). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hinglish-Commentary-Gemma-4-31B-LoRA | Adaptador ~122M sobre base 31B | No disponible | 6,51 en test ciego de 40 casos (vs 5,74 solo SFT) | Apache 2.0 | Hugging Face (26 descargas) |
| Gemma 4 31B instruct (base) | 31B | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face (via Unsloth) |
| Version solo SFT del adaptador | ~122M sobre base 31B | No disponible | 5,74 en el mismo test ciego | Apache 2.0 (declarada en este repo) | No disponible como repo separado |

No se dispone de datos de otros modelos comparables de la misma categoria (comedia en Hinglish) en la información proporcionada.

## Limitaciones y advertencias

- Lenguaje soez: el autor advierte que es un modelo de estilo cómico y que usa palabrotas casuales en hindi con frecuencia (26 de sus 40 respuestas de test las incluyeron). No debe usarse en contextos donde eso no sea aceptable.
- La etiqueta not-for-all-audiences refleja este contenido.
- Evaluación limitada: el test ciego es pequeño (40 situaciones) y usa jueces AI, uno de los cuales participó en la selección de pares DPO; los resultados no deben interpretarse como una puntuación exacta.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento sobre un dataset pequeño y de dominio muy concreto (comedia india en Hinglish) puede producir respuestas repetitivas o poco generalizables.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo creativo, las respuestas cómicas no deben tratarse como factuales.
- Limitaciones de idioma: solo hindi e inglés en escritura latina; no se declara soporte de otros idiomas ni de escritura devanagari.
- Restricciones de licencia: Apache 2.0 en el adaptador; el uso comercial debe verificar además la licencia del modelo base Gemma 4, que no se detalla en la información disponible.
- Requiere cargar el modelo base completo (unos 19 GB en 4 bits) además del adaptador, lo que limita su despliegue en entornos con poca memoria.
- El ejemplo de carga usa max_seq_length=1024; no se documenta la longitud de contexto real del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Vedant3907/Hinglish-Commentary-Gemma-4-31B-LoRA
- Colección Hinglish AI: https://huggingface.co/collections/Vedant3907/hinglish-ai-6a537b9d9a51be312a9d66a9
- Dataset: Vedant3907/Hinglish-Commentary (referenciado en la model card; no se proporciona URL directa)
- Modelo base: unsloth/gemma-4-31B-it-unsloth-bnb-4bit (referenciado en la model card; no se proporciona URL directa)
