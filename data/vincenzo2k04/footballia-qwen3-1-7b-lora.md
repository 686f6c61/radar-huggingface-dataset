# Vincenzo2K04/footballia-qwen3-1.7b-lora

## Resumen

Footballia Qwen3 1.7B LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Vincenzo2K04 sobre el modelo base `unsloth/Qwen3-1.7B-unsloth-bnb-4bit`, una version cuantizada en 4 bits del Qwen3-1.7B de Alibaba. El adaptador se ha entrenado mediante SFT (Supervised Fine-Tuning) con TRL y Unsloth, y su nombre sugiere una especializacion en analisis o conversacion sobre futbol. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se trata unicamente de los pesos del adaptador y no del modelo completo.

El modelo resuelve el problema de especializar un LLM pequeno (1.700 millones de parametros) en un dominio concreto sin necesidad de reentrenar todos los pesos, lo que permite ajustar el comportamiento con recursos muy limitados. Al estar construido sobre Qwen3-1.7B, hereda la arquitectura transformer densa y las capacidades multilingues del modelo original.

Es relevante ahora porque ejemplifica el flujo actual de fine-tuning accesible: adaptadores LoRA de bajo coste entrenados con Unsloth y TRL sobre modelos cuantizados en 4 bits, desplegables en GPU de consumo. La informacion publicada es muy escasa (sin licencia explicita, sin datos de entrenamiento ni benchmarks), por lo que debe tratarse como un experimento comunitario y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); adaptador LoRA de rango no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del Qwen3-1.7B base) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit via Unsloth); adaptador en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card muestra el campo `licence: license` sin especificar) |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3-1.7B-unsloth-bnb-4bit`, una version del Qwen3-1.7B cuantizada en 4 bits mediante bitsandbytes y optimizada por Unsloth. Qwen3-1.7B es un transformer denso de la familia Qwen3, con modo de razonamiento (etiquetas think) en el modelo original. El adaptador LoRA introduce matrices de bajo rango en capas seleccionadas del transformer, aunque la model card no detalla que capas ni que rango se han utilizado.

El entrenamiento se realizo con SFT (Supervised Fine-Tuning) usando TRL 1.15.0, PEFT 0.22.0, Transformers 5.17.0, PyTorch 2.14.1 y Datasets 4.8.5. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del uso de Unsloth para acelerar el fine-tuning.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Especializacion probable en tematica de futbol segun el nombre del modelo (`footballia`, `football-analyst`), aunque no se documenta el alcance exacto.
- Hereda del Qwen3-1.7B base las capacidades de razonamiento, codigo y matematicas del modelo original, aunque el fine-tuning SFT puede degradarlas parcialmente.
- Soporte de etiquetas think heredado del Qwen3 base (modo de razonamiento), no confirmado tras el fine-tuning.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Tool calling / function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.

## Casos de uso

- Asistente conversacional sobre futbol: el modelo puede responder preguntas sobre historia, tacticas, jugadores o competiciones si el dataset de SFT cubre esos temas; el pipeline de chat de la model card muestra el uso previsto.
- Analisis tactico en aplicaciones de aficionados: integrado en un chatbot o foro, puede generar comentarios y explicaciones tacticas basicas con un coste de inferencia muy bajo gracias al tamano de 1.7B.
- Prototipado rapido de dominios especializados: sirve como plantilla para validar si un LoRA sobre Qwen3-1.7B mejora las respuestas en un nicho antes de invertir en modelos mayores.
- Educacion y divulgacion: generacion de resumenes o explicaciones de reglas y conceptos futbolisticos en un entorno de bajo recurso.
- Base para investigacion en fine-tuning eficiente: el repositorio documenta el stack (Unsloth + TRL + PEFT) y sirve como referencia reproducible para experimentos de SFT con LoRA.
- Despliegue en entornos con GPU de consumo: al cargar el adaptador sobre el base en 4 bits, puede ejecutarse en tarjetas de gama media para demos locales o pruebas internas.
- Generacion de contenido para medios deportivos pequenos: borradores de articulos o fichas de partidos con revision humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en 4 bits ocupa aproximadamente 1-1,5 GB de pesos; con overhead de contexto y activaciones, se estima un consumo de 2-4 GB de VRAM segun longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en 4 bits; RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para entrenamiento del adaptador, se recomienda al menos 8-12 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 con amplio margen.
- Opciones de despliegue: Transformers con PEFT (cargando el adaptador sobre el base), vLLM (si se fusiona el adaptador), llama.cpp u Ollama (requiere convertir/fusionar el adaptador a GGUF), TGI.
- Latencia y throughput estimados: no disponibles; para un modelo de 1.7B en 4 bits en GPU de consumo se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Footballia Qwen3-1.7B LoRA (este) | 1.7B (base) + adaptador | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen3-1.7B (base original) | 1.7B | No disponible en esta ficha | Apache-2.0 (segun el modelo original de Qwen) | Hugging Face, ampliamente usado |
| unsloth/Qwen3-1.7B-unsloth-bnb-4bit | 1.7B en 4 bits | No disponible en esta ficha | Apache-2.0 (heredada del original) | Hugging Face, popular para fine-tuning |
| Llama 3.2 1B Instruct | 1.2B | 128K (segun documentacion oficial) | Llama 3.2 Community License | Hugging Face, muy extendido |

No se dispone de comparativas de rendimiento especificas para este adaptador; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base Qwen3-1.7B, puede presentar los sesgos del corpus de entrenamiento original, no evaluados en este adaptador.
- Riesgo de alucinacion: alto en un modelo de 1.7B especializado con SFT sin datos de evaluacion; especialmente en datos estadisticos o historicos de futbol.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto efectiva tras el fine-tuning ni los idiomas cubiertos; el entrenamiento SFT podria haber reducido el rendimiento multilingue del base.
- Restricciones de licencia: la licencia no esta definida en el repositorio (`licence: license` sin especificar); no se recomienda uso comercial sin aclaracion del autor y sin verificar la licencia del modelo base.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin benchmarks ni dataset documentado; no hay garantia de calidad ni de reproducibilidad. El pipeline de ejemplo de la model card usa `model="None"`, lo que indica que la documentacion no esta completa.
- Al ser un adaptador LoRA, requiere cargar el modelo base `unsloth/Qwen3-1.7B-unsloth-bnb-4bit` y aplicar el adaptador con PEFT; no es un modelo autonomo.
- El nombre del modelo (`qwen3-1.7b-football-analyst-lora`) y el ID del repositorio (`footballia-qwen3-1.7b-lora`) no coinciden, lo que puede generar confusion en la trazabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vincenzo2K04/footballia-qwen3-1.7b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
