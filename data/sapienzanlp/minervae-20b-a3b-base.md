# sapienzanlp/MinervaE-20B-A3B-Base

## Resumen

MinervaE-20B-A3B-Base es un modelo de lenguaje multilingue de tipo Mixture-of-Experts (MoE) desarrollado conjuntamente por SapienzaNLP (Universidad de La Sapienza, Roma) y Babelscape. Se trata de un transformer decoder-only disperso de 20.494 millones de parametros totales con 3.4 mil millones de parametros activos por token, disenado para estudiar estrategias de entrenamiento en las que mas de un idioma ocupa un papel central: el ingles y el italiano actuan como idiomas pivote (aproximadamente un tercio de los datos de entrenamiento cada uno), mientras el tercio restante cubre los otros 22 idiomas oficiales de la Union Europea, matematicas y codigo.

El modelo fue preentrenado sobre aproximadamente 8.3 billones (8.3T) de tokens en 24 idiomas europeos, con un curriculum de tres etapas que desplaza progresivamente la mezcla de datos hacia contenido de mayor calidad, seguido de una extension de contexto hasta 65.536 tokens. Sigue la arquitectura GPT-OSS-20B y emplea un tokenizador bi-pivote optimizado para la morfologia del italiano.

Su relevancia actual reside en que combina pesos abiertos, datos abiertos y documentacion completa del entrenamiento (fuentes de datos, filtrado, factores de muestreo y recetas por etapa), ademas de publicar checkpoints intermedios cada 10.000 pasos, lo que lo convierte en un artefacto de investigacion valioso para estudiar la dinamica de entrenamiento de modelos MoE multilingues a escala de billones de tokens. Es un modelo base, no alineado ni ajustado por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE disperso (estilo GPT-OSS-20B) |
| Parametros totales | 20.494.138.944 (20.49B) |
| Parametros activos | 3.4B por token |
| Longitud de contexto | 65.536 tokens (entrenado inicialmente a 4.096 y extendido) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | 24: ingles, italiano (pivotes), bulgaro, croata, checo, danes, neerlandes, estonio, finlandes, frances, aleman, griego, hungaro, irlandes, letrado, lituano, maltes, polaco, portugues, rumano, eslovaco, esloveno, espanol y sueco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere transformers>=4.57.1) |

## Arquitectura y entrenamiento

MinervaE-20B-A3B-Base es un transformer decoder-only con capas de mezcla de expertos dispersas, siguiendo la arquitectura GPT-OSS-20B. Con 20.49B parametros totales y solo 3.4B activos por token, consigue un coste de inferencia cercano al de un modelo de 3-4B manteniendo la capacidad de representacion de un modelo de 20B. Emplea un tokenizador bi-pivote disenado especificamente para la morfologia del italiano, ademas de cubrir el ingles como segundo pivote.

El preentrenamiento consumio aproximadamente 8.3T tokens repartidos en tres etapas (5.96T + 1.93T + 0.36T) mas 0.05T adicionales para la extension de contexto largo. La mezcla de datos dedica alrededor de un tercio al ingles, otro tercio al italiano y el tercio restante a los 22 idiomas oficiales de la UE, matematicas y codigo. El curriculum de tres etapas desplaza progresivamente la mezcla hacia datos de mayor calidad. El entrenamiento se realizo en precision mixta bfloat16. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, coherente con su condicion de modelo base. Se publican checkpoints intermedios cada 10.000 pasos en distintas ramas del repositorio.

## Capacidades

- Generacion de texto y completado (modelo base, orientado a text completion y few-shot prompting).
- Razonamiento y conocimiento general en 24 idiomas europeos, con especial atencion al ingles y al italiano.
- Capacidades matematicas y de codigo, incluidas en la mezcla de entrenamiento.
- Procesamiento de contexto largo de hasta 65.536 tokens (equivalente a un libro corto).
- Multilingueismo amplio: cobertura de todos los idiomas oficiales de la UE.
- Punto de partida para fine-tuning y ajuste por instrucciones.
- No dispone de modo de razonamiento explicito, vision, audio ni tool calling nativo, al ser un modelo base sin alineacion.

## Casos de uso

- Fine-tuning para instrucciones en italiano: al ser un modelo base con pivote italiano y tokenizador optimizado para su morfologia, es un punto de partida adecuado para construir asistentes conversacionales en italiano mediante SFT y alineacion posterior.
- Investigacion de dinamica de entrenamiento: los checkpoints intermedios cada 10.000 pasos permiten analizar la evolucion de representaciones, sesgos y capacidades a lo largo de billones de tokens en un MoE multilingue.
- Procesamiento de documentos largos en idiomas europeos: con 65.536 tokens de contexto puede resumir, extraer informacion o responder preguntas sobre informes, contratos o articulos extensos en cualquiera de los 24 idiomas soportados.
- Generacion aumentada por recuperacion (RAG) multilingue: su cobertura de 24 idiomas lo hace util como generador en pipelines RAG que recuperan fragmentos en distintos idiomas de la UE y necesitan sintetizar la respuesta.
- Traduccion y parafraseo entre idiomas europeos: el reparto equilibrado entre ingles, italiano y el resto de lenguas de la UE favorece tareas de traduccion y reformulacion, especialmente con el italiano como lengua central.
- Completado de codigo y asistencia tecnica: al incluir codigo y matematicas en el entrenamiento, puede usarse como base para modelos de asistencia a la programacion mediante fine-tuning especifico.
- Estudio de sesgos y seguridad en modelos multilingues: su naturaleza abierta (pesos, datos y recetas) permite auditar como se distribuyen sesgos entre idiomas y etapas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 41 GB solo para pesos (el repositorio ocupa 41.0 GB), por lo que se requiere al menos una GPU de 48 GB o repartir el modelo entre varias GPU.
- Con cuantizacion a 8 bits: en torno a 21 GB de VRAM, viable en una RTX 4090 (24 GB) o A6000.
- Con cuantizacion a 4 bits: en torno a 11-12 GB de VRAM, cabe en GPU de consumo como RTX 4080/4090, aunque la cuantizacion no esta documentada oficialmente por el autor.
- GPU recomendadas para precision completa: A100 80GB, H100 80GB, o configuraciones multi-GPU (2x A100 40GB) mediante device_map.
- Opciones de despliegue: transformers (requiere transformers>=4.57.1 por la arquitectura GPT-OSS-20B); el soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al activar solo 3.4B parametros por token, el coste computacional por token es sustancialmente menor que el de un modelo denso de 20B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinervaE-20B-A3B-Base | 20.49B / 3.4B | 65.536 | 24 europeos | Apache 2.0 | Pesos, datos y recetas abiertos |
| GPT-OSS-20B | 20B (arquitectura de referencia) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Pesos abiertos |
| Modelos MoE multilingues de la UE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la arquitectura de referencia GPT-OSS-20B, ya que no se dispone de datos verificados de otros modelos MoE multilingues europeos de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineacion con preferencias humanas: puede sobre-representar ciertos puntos de vista, reforzar estereotipos y generar contenido racista, sexista, odioso, abusivo, violento, discriminatorio o sexual.
- Riesgo de alucinacion: puede producir informacion incorrecta presentandola como factual, asi como salidas irrelevantes o repetitivas.
- No debe usarse sin evaluacion adicional y supervision humana en decisiones medicas, legales, financieras o de empleo, ni para inferir atributos sensibles de personas o generar desinformacion.
- El comportamiento mas alla de los 65.536 tokens de contexto no ha sido evaluado.
- Sesgos derivados de los datos de entrenamiento: como modelo probabilistico, refleja y amplifica los sesgos de su corpus, con posible desequilibrio entre idiomas pivote (ingles, italiano) y el resto de lenguas de la UE.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de alineacion implica que cualquier despliegue en produccion requiere evaluacion de seguridad y, previsiblemente, fine-tuning y moderacion adicionales.
- Requiere transformers>=4.57.1 por la arquitectura GPT-OSS-20B; versiones anteriores pueden no cargar el modelo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Base
- Version Instruct: https://huggingface.co/SapienzaNLP/MinervaE-20B-A3B-Instruct
- Informe tecnico Minerva-AI: https://minerva-ai.org/en/docs/tech-page
- SapienzaNLP: https://nlp.uniroma1.it
- Babelscape: https://babelscape.com
- Encuesta sobre sesgos en LLM citada en la model card: https://dl.acm.org/doi/full/10.1145/3597307
