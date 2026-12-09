# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

Este modelo es un ajuste fino supervisado (SFT) publicado por el usuario sanggusti en Hugging Face bajo el identificador `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7`. El nombre sugiere que se trata de un fine-tuning sobre un modelo base de la familia Qwen de aproximadamente 2.000 millones de parametros, orientado a tareas de razonamiento matematico en indonesio (la parte `gsm8k-id` apunta al conjunto de datos GSM8K traducido a ese idioma). El dato real de safetensors confirma 1.881.825.088 parametros totales.

La model card publicada es la plantilla automatica de Hugging Face sin rellenar: no incluye informacion sobre el desarrollador, la licencia, los idiomas, los datos de entrenamiento ni los resultados de evaluacion. Todo lo que se puede afirmar con certeza procede de los metadatos del repositorio (tags, tamano, arquitectura declarada como `qwen3_5_text`) y del nombre del modelo.

Por tanto, esta ficha debe leerse como una evaluacion de un artefacto de investigacion experimental, no de un modelo listo para produccion. Su relevancia ahora mismo es limitada: cero descargas, cero likes y ausencia total de documentacion. Resulta util como referencia para quien quiera reproducir o auditar un pipeline de SFT con TRL sobre un modelo pequeno de Qwen, pero no como componente de un sistema real sin una validacion previa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen (tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (pesos en safetensors; admite cuantizacion a 8 y 4 bits con herramientas estandar) |
| Idiomas soportados | no disponibles (el nombre sugiere indonesio e ingles para GSM8K) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Framework de entrenamiento | TRL (SFT) |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` y el sufijo `qwen35-2b` indican que el modelo parte de un checkpoint base de la familia Qwen de aproximadamente 2.000 millones de parametros, con arquitectura transformer decoder-only de tipo texto. El ajuste se realizo con TRL en modalidad SFT (supervised fine-tuning), segun el tag `sft` y el prefijo `sft-r7` del identificador, que sugiere la septima iteracion o ronda de un experimento de ajuste.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros concretos (tasa de aprendizaje, precision mixta, numero de epocas). El nombre `gsm8k-id-s01c_language_medium` apunta a un dataset GSM8K traducido al indonesio con una variante de dificultad linguistica "medium" y una semilla o configuracion "s01c", pero no se aporta la dataset card correspondiente. Tampoco consta ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, modo thinking) mas alla de lo que herede del modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat, segun el tag `conversational`.
- Razonamiento matematico de nivel escolar, presumiblemente orientado a problemas tipo GSM8K.
- Capacidad multilingue heredada del modelo base Qwen, con enfasis probable en indonesio e ingles por el dataset de ajuste.
- Soporte de tool calling y function calling: no confirmado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Modo thinking explicito: no confirmado; si el modelo base lo incorpora, las etiquetas think podrian estar presentes, pero no hay evidencia en la model card.
- Vision y audio: no disponibles (tag `qwen3_5_text` indica solo texto).

## Casos de uso

- Evaluacion de pipelines de SFT: el modelo sirve como ejemplo reproducible de un ajuste con TRL sobre un base de ~2B, util para comparar hiperparametros y estrategias de entrenamiento en entornos de investigacion.
- Razonamiento matematico en indonesio: para experimentos academicos de evaluacion de modelos pequenos en GSM8K traducido, siempre que se valide previamente la calidad de las respuestas.
- Generacion de texto asistida en entornos con recursos limitados: al ser un modelo de ~1,9B, cabe en GPUs de consumo y permite prototipado rapido de asistentes conversacionales basicos.
- Fine-tuning posterior (continued pretraining o DPO): como punto de partida para experimentos de alineacion adicional sobre un base pequeno de Qwen.
- Investigacion sobre sesgos y alucinacion en modelos pequenos ajustados con SFT: su tamano reducido facilita auditorias y analisis de interpretabilidad.
- Docencia y formacion: ejemplo practico de como se publica un checkpoint en Hugging Face con la plantilla automatica de model card, util para ilustrar buenas y malas practicas de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 6-8 GB son suficientes para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: ~2 GB para pesos; en 4 bits, ~1 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 y H100. Cabe holgadamente en cualquier GPU de consumo con 8 GB o mas.
- Despliegue: transformers con `device_map="auto"`, vLLM, TGI, llama.cpp (previa conversion a GGUF) y Ollama (previa conversion). No se han publicado recetas oficiales.
- Latencia y throughput: no disponibles; por el tamano, se espera un throughput alto en GPUs modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (gsm8k-id-s01c...qwen35-2b-sft-r7) | ~1,88B | no disponible | no disponible | Hugging Face, 0 descargas | SFT experimental sin documentacion |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (tipico en la familia) | Apache 2.0 (familia Qwen2.5) | Ampliamente disponible | Base solida con model card completa |
| Qwen2.5-3B-Instruct | ~3B | 32.768 tokens (tipico) | Apache 2.0 (familia Qwen2.5) | Ampliamente disponible | Mas capacidad, mismo ecosistema |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens | Apache 2.0 | Ampliamente disponible | Alternativa pequena bien documentada |

Las cifras de contexto y licencia de los modelos comparables corresponden a la informacion publica habitual de esas familias; para el modelo objeto de la ficha no hay datos confirmados.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no se documentan datos de entrenamiento, evaluacion, sesgos ni usos previstos.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado para produccion.
- Riesgo elevado de alucinacion y de respuestas incorrectas en matematicas, dado que no hay benchmarks que validen el ajuste.
- Posible sobreajuste al dataset GSM8K en indonesio, con degradacion en otros dominios o idiomas.
- Idiomas soportados no confirmados; el uso en castellano no esta validado.
- Cero descargas y cero likes: sin senales de uso comunitario ni validacion externa.
- Fecha de creacion futura (2026-12-09) en los metadatos, lo que sugiere posible manipulacion del reloj del sistema o un artefacto de prueba; conviene verificar la integridad del repositorio.
- No apto para produccion sin una evaluacion propia exhaustiva (MMLU, GSM8K, HumanEval y pruebas de seguridad).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7
- Paper de TRL (referencia del framework de SFT): https://arxiv.org/abs/2005.14165 (no especifico de este modelo)
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
