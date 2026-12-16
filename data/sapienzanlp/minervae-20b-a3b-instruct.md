# sapienzanlp/MinervaE-20B-A3B-Instruct

## Resumen

MinervaE-20B-A3B-Instruct es la version post-entrenada para instrucciones y conversacion del modelo base MinervaE-20B-A3B-Base, desarrollado conjuntamente por SapienzaNLP (Universidad La Sapienza de Roma) y Babelscape. Se trata de un transformer decoder-only con arquitectura de mezcla de expertos (MoE) dispersa que sigue el diseno de GPT-OSS-20B, con 20.494 millones de parametros totales y aproximadamente 3.400 millones activos por token.

El modelo esta disenado como un LLM multilingue de datos abiertos que trata dos idiomas como centrales: italiano e ingles, con un tercio del corpus de preentrenamiento dedicado a cada uno y otro tercio repartido entre los otros 22 idiomas oficiales de la UE, matematicas y codigo. Fue preentrenado sobre aproximadamente 8,25 billones de tokens y posteriormente extendido a una ventana de contexto de 65.536 tokens con 50.000 millones de tokens adicionales, alcanzando unos 8,3 billones en total.

Su relevancia actual reside en que combina tres caracteristicas poco frecuentes a la vez: pesos abiertos bajo licencia Apache 2.0, datos de entrenamiento abiertos con documentacion completa de fuentes, filtrado y recetas por etapa, y un enfoque de doble pivote (italiano-ingles) con tokenizador optimizado para la morfologia italiana. El post-entrenamiento se realizo con SFT sobre conversaciones equilibradas entre ingles e italiano seguido de DPO sobre pares de preferencia en ambos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) dispersa, segun GPT-OSS-20B |
| Parametros totales | 20.494.138.944 (20,49B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 24: italiano, ingles, bulgaro, croata, checo, danes, neerlandes, estonio, finlandes, frances, aleman, griego, hungaro, irlandes, letras, lituano, maltes, polaco, portugues, rumano, eslovaco, esloveno, espanol y sueco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MinervaE-20B-A3B es un transformer MoE disperso de tipo decoder-only que replica la arquitectura GPT-OSS-20B. De los 20,49B de parametros totales, solo 3,4B se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El tokenizador es de doble pivote y esta optimizado para la morfologia italiana.

El preentrenamiento cubrio aproximadamente 8,25 billones de tokens en 24 idiomas europeos, con ingles e italiano como pivotes (en torno a un tercio del corpus cada uno) y el tercio restante repartido entre los otros 22 idiomas oficiales de la UE, matematicas y codigo. Se aplico un curriculum de preentrenamiento en tres etapas que desplaza progresivamente la mezcla de datos hacia datos de mayor calidad. Posteriormente, el modelo se extendio a 65.536 tokens de contexto con 50.000 millones de tokens adicionales, totalizando unos 8,3 billones de tokens. El post-entrenamiento consistio en SFT sobre conversaciones equilibradas entre ingles e italiano, realizado ya a la longitud completa de 65.536 tokens, seguido de DPO sobre pares de preferencia en ingles e italiano.

## Capacidades

- Generacion de texto y conversacion multi-turno en 24 idiomas europeos, con italiano e ingles como idiomas mejor caracterizados.
- Seguimiento de instrucciones y formato conversacional mediante plantilla de chat (`apply_chat_template`).
- Razonamiento, matematicas y generacion de codigo, con datos especificos de matematicas y codigo en el preentrenamiento.
- Traduccion automatica entre los idiomas cubiertos, destacando en la evaluacion del autor en este ambito.
- Conocimiento cultural italiano, con los mejores resultados reportados por el autor en ITALIC-GEN y MultiLoKo.
- QA de contexto largo, con el mejor resultado italiano reportado en INDAQA2.
- Capacidad de contexto extendido de hasta 65.536 tokens, con SFT realizado a esa longitud completa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en italiano y otras lenguas europeas: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener historial extenso, documentacion de producto y politicas de la empresa en la misma ventana sin truncar.
- Traduccion automatica de calidad en el dominio UE: al haberse entrenado con los 24 idiomas oficiales europeos y destacar en traduccion segun el autor, es adecuado para pipelines de localizacion de contenido entre italiano, ingles y el resto de lenguas comunitarias.
- Asistentes con conocimiento cultural italiano: los resultados lideres en ITALIC-GEN y MultiLoKo lo hacen util para aplicaciones de turismo, patrimonio, educacion o medios orientados al publico italiano.
- Procesamiento de documentos largos en italiano: con 65.536 tokens de contexto y el mejor resultado reportado en INDAQA2, sirve para resumen y QA sobre contratos, normativa o informes extensos en italiano.
- Generacion de codigo asistida en entornos bilingues italiano-ingles: el modelo cubre codigo en el preentrenamiento y puede integrarse en asistentes de programacion para equipos que trabajan en italiano con documentacion tecnica en ingles.
- Investigacion sobre entrenamiento multilingue: al ser un modelo totalmente abierto (pesos, datos y recetas documentadas), es un objeto de estudio para analizar estrategias de doble pivote y curricula de preentrenamiento en 24 idiomas.
- Despliegue con coste reducido: al activar solo 3,4B de parametros por token, es viable para servir cargas de trabajo de chat en produccion con requisitos de latencia y coste mas bajos que un modelo denso de 20B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona de forma cualitativa que el modelo obtiene la mejor media entre los modelos italianos evaluados, lidera en seguimiento de instrucciones, codigo y traduccion automatica, y logra los mejores resultados en ITALIC-GEN, MultiLoKo e INDAQA2, pero no se incluyen cifras numericas ni tablas comparativas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de calculo, los pesos completos en safetensors ocupan 41,0 GB, lo que exige al menos esa cantidad de memoria en precision de almacenamiento; con cuantizacion a 8 bits o 4 bits el requisito se reduciria aproximadamente a la mitad y a un cuarto respectivamente, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. Por el tamano de pesos (41,0 GB), se necesitarian GPU con 48 GB o mas (A100 80GB, H100, L40S) para cargar el modelo en precision de almacenamiento sin cuantizar.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada. Con cuantizacion agresiva podria ajustarse a GPU de 24 GB (RTX 4090, RTX 3090), pero el autor no lo documenta.
- Opciones de despliegue: la model card solo documenta el uso con la libreria transformers (se requiere `transformers>=4.57.1` por seguir la arquitectura GPT-OSS-20B). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinervaE-20B-A3B-Instruct | 20,49B / 3,4B | 65.536 | Apache 2.0 | Pesos abiertos en Hugging Face |
| GPT-OSS-20B (arquitectura de referencia) | no disponible en la informacion | no disponible | no disponible | no disponible |
| MinervaE-20B-A3B-Base | 20,49B / 3,4B | 65.536 | Apache 2.0 | Pesos abiertos en Hugging Face |

La informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria (MoE multilingues de ~20B con doble pivote italiano-ingles), por lo que la comparativa con alternativas externas se considera no disponible.

## Limitaciones y advertencias

- Sesgos: el modelo hereda y puede reproducir sesgos de sus datos de entrenamiento; el autor advierte de posible sobrerrepresentacion de ciertos puntos de vista, refuerzo de estereotipos y generacion de contenido racista, sexista, odioso, abusivo, violento, discriminatorio o sexualmente explicito.
- Riesgo de alucinacion: el autor reconoce explicitamente que el modelo puede cometer errores, incluida la produccion de informacion incorrecta presentada como factual, asi como salidas irrelevantes o repetitivas.
- Limitaciones de idioma: el post-entrenamiento esta equilibrado entre italiano e ingles; el comportamiento en los otros 22 idiomas no esta caracterizado por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja su uso sin evaluacion adicional y supervision humana en decisiones medicas, legales, financieras o de empleo, asi como para inferir atributos sensibles de personas o generar desinformacion.
- Caveats para produccion: la arquitectura sigue GPT-OSS-20B y exige `transformers>=4.57.1`; el modelo esta publicado en diciembre de 2026 con 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni de estabilidad en despliegues reales.
- El modelo no debe usarse sin evaluacion adicional y supervision humana en aplicaciones de alto riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Instruct
- Modelo base: https://huggingface.co/SapienzaNLP/MinervaE-20B-A3B-Base
- Informe tecnico (Minerva-AI): https://minerva-ai.org/en/docs/tech-page
- SapienzaNLP: https://nlp.uniroma1.it
- Babelscape: https://babelscape.com
- Encuesta sobre sesgos en LLM citada por el autor: https://dl.acm.org/doi/full/10.1145/3597307
