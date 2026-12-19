# sapienzanlp/MinervaE-20B-A3B-Instruct

## Resumen

MinervaE-20B-A3B-Instruct es la version post-entrenada para instrucciones y chat de la familia MinervaE-20B-A3B, desarrollada por SapienzaNLP (Universidad La Sapienza de Roma) y Babelscape. Se trata de un transformer decoder-only con arquitectura de mezcla de expertos (MoE) dispersa que sigue el diseno de GPT-OSS-20B: 20.494 millones de parametros totales con solo 3,4 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano.

El modelo se presenta como un LLM multilingue de datos abiertos con dos idiomas pivote, italiano e ingles, y cobertura de 24 lenguas oficiales de la Union Europea. Fue preentrenado con aproximadamente 8,25 billones de tokens y extendido a una ventana de contexto de 65.536 tokens con 50.000 millones de tokens adicionales. La version Instruct se obtiene mediante fine-tuning supervisado (SFT) sobre conversaciones equilibradas entre italiano e ingles, seguido de DPO sobre pares de preferencia en esos mismos idiomas.

Su relevancia actual radica en ser un modelo totalmente abierto (pesos, datos y documentacion de entrenamiento) con licencia Apache 2.0, disenado para estudiar estrategias de entrenamiento que tratan mas de un idioma como central, y con resultados destacados en benchmarks italianos de conocimiento cultural y QA de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) dispersa, diseno GPT-OSS-20B |
| Parametros totales | 20.494.138.944 (20,49B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Italiano e ingles (pivote); bulgaro, croata, checo, danes, neerlandes, estonio, finlandes, frances, aleman, griego, hungaro, irlandes, letes, lituano, maltes, polaco, portugues, rumano, eslovaco, esloveno, espanol y sueco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con capas de mezcla de expertos dispersa, heredando la arquitectura de GPT-OSS-20B. Con 20,49B de parametros totales y 3,4B activos por token, el coste de computo por token es aproximadamente una sexta parte del de un modelo denso equivalente. El tokenizador es un "bi-pivot tokenizer" optimizado para la morfologia del italiano.

El preentrenamiento cubrio unos 8,25 billones de tokens en 24 lenguas europeas, con italiano e ingles como pivotes (aproximadamente un tercio cada uno), y el tercio restante dedicado a las otras 22 lenguas oficiales de la UE, matematicas y codigo. Se empleo un curriculum de preentrenamiento en tres etapas que desplaza progresivamente la mezcla de datos hacia datos de mayor calidad. Posteriormente se extendio el contexto a 65.536 tokens con 50.000 millones de tokens adicionales (en total ~8,3B tokens). El post-entrenamiento consistio en SFT a la longitud completa de 65.536 tokens sobre conversaciones equilibradas entre ingles e italiano, seguido de DPO sobre pares de preferencia en ingles e italiano.

## Capacidades

- Generacion de texto en 24 lenguas europeas, con especial atencion a italiano e ingles.
- Seguimiento de instrucciones y conversacion multi-turno (chat).
- Razonamiento y conocimiento cultural italiano, con los mejores resultados del grupo evaluado en ITALIC-GEN y MultiLoKo.
- Generacion de codigo, con liderazgo en su clase entre los modelos italianos evaluados.
- Traduccion automatica entre las lenguas soportadas.
- QA de contexto largo (mejor puntuacion italiana en INDAQA2 sobre 65.536 tokens).
- Capacidad de seguir instrucciones en contexto extendido gracias al SFT a longitud completa de 65.536 tokens.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en italiano: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens, lo que permite mantener historiales largos de interaccion y documentacion de producto sin truncar, con la ventaja de un coste de inferencia reducido al activar solo 3,4B parametros por token.
- Generacion de codigo en produccion: su buen resultado en benchmarks de codigo dentro de su clase y su soporte de conversaciones tecnicas en italiano e ingles lo hacen adecuado para asistentes de programacion y revision de codigo en entornos europeos.
- Traduccion automatica en la UE: cubre las 24 lenguas oficiales, lo que permite construir pipelines de traduccion multilingue con un unico modelo y sin depender de servicios externos, gracias a la licencia Apache 2.0.
- QA sobre documentacion larga: con 65.536 tokens de contexto y el mejor resultado italiano en INDAQA2, es util para responder preguntas sobre contratos, normativa o manuales extensos en italiano.
- Asistentes de conocimiento cultural italiano: su liderazgo en ITALIC-GEN y MultiLoKo lo hace idoneo para aplicaciones educativas, turisticas o de contenido cultural centradas en Italia.
- Despliegue en infraestructura limitada: al activar solo 3,4B parametros por token, puede servir cargas de trabajo de chat en GPU de gama media-alta con menor coste que un modelo denso de 20B.
- Investigacion en NLP multilingue: al ser un modelo completamente abierto (pesos, datos y recetas de entrenamiento), sirve como base para estudiar estrategias de entrenamiento bi-pivote y para fine-tuning en lenguas europeas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona cualitativamente que el modelo obtiene la mejor media entre los modelos italianos evaluados, lidera en seguimiento de instrucciones, codigo y traduccion automatica, y logra la mejor puntuacion en ITALIC-GEN, MultiLoKo e INDAQA2, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo MoE de 20,49B parametros en safetensors requiere aproximadamente 41 GB en FP16/BF16 para los pesos completos, mas la cache KV para 65.536 tokens; con cuantizacion a 8 bits o 4 bits el requisito baja sustancialmente, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers >= 4.57.1 (requisito explicito de la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinervaE-20B-A3B-Instruct | 20,49B totales / 3,4B activos | 65.536 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | no disponible | no disponible | no disponible | no disponible |
| MinervaE-20B-A3B-Base | 20,49B totales / 3,4B activos | 65.536 | Apache 2.0 | Hugging Face |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables alternativos, por lo que la comparativa se limita a la familia MinervaE y a la arquitectura de referencia GPT-OSS-20B.

## Limitaciones y advertencias

- Sesgos: pese a los esfuerzos de mitigacion durante el post-entrenamiento, el modelo hereda sesgos de sus datos de entrenamiento y puede sobrerrepresentar unos puntos de vista, reforzar estereotipos o generar contenido racista, sexista, odioso, abusivo, violento, discriminatorio o sexualmente explicito.
- Alucinacion: como modelo probabilistico, puede producir informacion incorrecta presentandola como factual, asi como salidas irrelevantes o repetitivas.
- Idiomas: el post-entrenamiento esta equilibrado entre italiano e ingles; el comportamiento en las otras 22 lenguas no esta caracterizado, por lo que su calidad en esos idiomas es incierta.
- Uso responsable: no debe usarse sin evaluacion adicional y supervision humana en decisiones medicas, legales, financieras o de empleo, ni para inferir atributos sensibles de personas ni para generar desinformacion.
- Licencia: Apache 2.0 permite uso comercial, pero el autor advierte explicitamente de los riesgos anteriores.
- Requisito tecnico: necesita transformers >= 4.57.1 por seguir la arquitectura GPT-OSS-20B.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Instruct
- Modelo base: https://huggingface.co/SapienzaNLP/MinervaE-20B-A3B-Base
- Informe tecnico: https://minerva-ai.org/en/docs/tech-page
- SapienzaNLP: https://nlp.uniroma1.it
- Babelscape: https://babelscape.com
- Survey sobre sesgos en LLM: https://dl.acm.org/doi/full/10.1145/3597307
- arXiv referenciado en tags: arxiv:2612.27322
