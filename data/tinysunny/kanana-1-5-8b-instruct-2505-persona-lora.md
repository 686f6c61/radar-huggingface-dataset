# tinysunny/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

kanana-1.5-8b-instruct-2505-Persona-LORA es un ajuste fino mediante LoRA del modelo kakaocorp/kanana-1.5-8b-instruct-2505, publicado por el usuario tinysunny en Hugging Face. Se trata de un adaptador de bajo rango orientado a la personalizacion de estilo o "persona" conversacional, entrenado con la libreria Unsloth sobre la base instruct de Kanana 1.5, un modelo de 8.000 millones de parametros desarrollado por Kakao Corp.

El modelo hereda la arquitectura y capacidades del Kanana 1.5 Instruct original, pero anade una capa de adaptacion de comportamiento conversacional. Es relevante para quienes necesitan un asistente con un tono o rol especifico sin reentrenar el modelo completo, ya que el adaptador ocupa apenas 0,1 GB y puede combinarse con la base original.

La informacion publicada es muy escasa: la model card no documenta el dataset de entrenamiento, hiperparametros, evaluaciones ni el proposito exacto de la "persona". Esta ficha se limita a lo verificable a partir de los metadatos y la model card disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Kanana 1.5 8B Instruct); adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre kakaocorp/kanana-1.5-8b-instruct-2505, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento del adaptador se realizo con Unsloth, segun indica la model card, lo que implica un ajuste LoRA de bajo rango sobre los pesos congelados del modelo base. No se especifican el rango, el alpha, las capas objetivo ni la composicion del dataset de entrenamiento.

No hay informacion sobre el numero de tokens de entrenamiento, el uso de RLHF/DPO, ni innovaciones tecnicas adicionales. La unica referencia tecnica es la mencion a Unsloth como framework de entrenamiento acelerado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Kanana 1.5 Instruct.
- Ajuste de estilo o "persona" conversacional, presumiblemente el objetivo del adaptador (no documentado explicitamente).
- Razonamiento y respuesta a instrucciones del modelo base (Kanana 1.5 Instruct), aunque no se detallan capacidades especificas en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los metadatos solo declaran ingles; el modelo base podria soportar mas idiomas, pero no se documenta.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional con tono personalizado: el adaptador permite desplegar un chatbot con un estilo o rol concreto sobre la base Kanana 1.5 8B, cargando el adaptador LoRA junto al modelo base con la libreria transformers o PEFT.
- Prototipado rapido de personajes: al ocupar solo 0,1 GB, el adaptador se puede versionar y sustituir facilmente para experimentar con distintas personas sin duplicar los pesos completos.
- Investigacion sobre personalizacion ligera: util para comparar el efecto de un adaptador LoRA de persona frente al modelo instruct sin ajustar, manteniendo la base congelada.
- Despliegue en entornos con recursos limitados de almacenamiento: al ser un adaptador pequeno, se puede servir junto a la base en un unico endpoint con TGI o vLLM si se fusionan los pesos.
- Experimentacion academica con Unsloth: sirve como ejemplo reproducible de flujo de ajuste LoRA sobre un modelo instruct de 8B.
- Integracion en pipelines de generacion de texto en ingles: adecuado para tareas de redaccion conversacional donde el tono importa mas que el conocimiento factual especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: aproximadamente 16 GB en FP16 (8B parametros), unos 8-10 GB en cuantizacion de 8 bits y unos 5-6 GB en 4 bits; el adaptador anade una sobrecarga minima.
- GPU recomendadas: A100 40 GB, H100, L40S para FP16; RTX 4090 (24 GB) o RTX 3090 para FP16 o 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI tras fusionar el adaptador con la base, llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kanana-1.5-8b-instruct-2505-Persona-LORA (este) | 8B (base) + adaptador LoRA | no disponible | apache-2.0 | Hugging Face |
| kakaocorp/kanana-1.5-8b-instruct-2505 | 8B | no disponible | no disponible | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face |
| Qwen2.5 7B Instruct | 7B | 128K | Apache 2.0 | Hugging Face |

La comparativa se limita a datos publicos de los modelos base; no hay informacion de rendimiento del adaptador frente a alternativas.

## Limitaciones y advertencias

- La model card no documenta el dataset, los hiperparametros ni el proposito exacto de la "persona", lo que dificulta evaluar su comportamiento en produccion.
- Riesgo de alucinacion heredado del modelo base; no hay evaluaciones que lo cuantifiquen.
- Sesgos desconocidos: al no documentarse los datos de ajuste, no se pueden identificar sesgos especificos introducidos por el adaptador.
- Idiomas: los metadatos solo declaran ingles; el uso en castellano no esta garantizado.
- Licencia apache-2.0 declarada por el autor del adaptador, pero conviene verificar la licencia del modelo base Kanana 1.5 antes de uso comercial.
- El adaptador requiere cargar el modelo base completo; no es un modelo autonomo.
- Repo con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tinysunny/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
