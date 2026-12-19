# sapienzanlp/MinervaE-20B-A3B-Base

## Resumen

MinervaE-20B-A3B-Base es un modelo de lenguaje multilingue de tipo Mixture-of-Experts (MoE) desarrollado por SapienzaNLP (Universidad de La Sapienza) y Babelscape. Se trata de un transformer decoder-only disperso que sigue la arquitectura de GPT-OSS-20B, con 20,49 mil millones de parametros totales y aproximadamente 3,4 mil millones activos por token. Su diseno pone el foco en el multilingueismo europeo: fue preentrenado con unos 8,25 billones de tokens en 24 lenguas europeas, con ingles e italiano como idiomas pivote (aproximadamente un tercio de los datos cada uno) y el tercio restante cubriendo las otras 22 lenguas oficiales de la UE, matematicas y codigo.

El modelo emplea un tokenizador bi-pivote optimizado para la morfologia italiana y un curriculum de preentrenamiento en tres etapas que desplaza progresivamente la mezcla de datos hacia contenido de mayor calidad. Se distribuye como modelo base (sin ajuste por instrucciones), pensado para completado de texto, prompting few-shot y como punto de partida para fine-tuning. Su relevancia actual radica en que es un modelo completamente abierto (pesos, datos y documentacion de entrenamiento), con checkpoints intermedios liberados para estudiar la dinamica de entrenamiento de modelos MoE multilingues a escala de billones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE disperso (estilo GPT-OSS-20B) |
| Parametros totales | 20,49 mil millones (20.494.138.944) |
| Parametros activos | ~3,4 mil millones por token |
| Longitud de contexto | 65.536 tokens (entrenado inicialmente con 4.096, extendido despues) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | 24 lenguas europeas: ingles, italiano (pivote), bulgaro, croata, checo, danes, neerlandes, estonio, finlandes, frances, aleman, griego, hungaro, irlandes, letrado, lituano, maltes, polaco, portugues, rumano, eslovaco, esloveno, espanol y sueco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-OSS-20B: un transformer decoder-only con capas de atencion y mezcla de expertos dispersa. Con 20,49 mil millones de parametros totales y solo unos 3,4 mil millones activos por token, ofrece un coste computacional de inferencia comparable al de un modelo denso de ~3-4B, manteniendo la capacidad de representacion de un modelo de 20B. El preentrenamiento se realizo en precision bfloat16 con precision mixta.

El entrenamiento cubrio aproximadamente 8,3 billones de tokens repartidos en tres etapas (5,96T + 1,93T + 0,36T) mas 0,05T adicionales para la extension de contexto largo. Un tercio de los datos corresponde a ingles, otro tercio a italiano y el tercio restante a las otras 22 lenguas oficiales de la UE, matematicas y codigo. El tokenizador bi-pivote esta optimizado para la morfologia italiana. El curriculum de tres etapas desplaza progresivamente la mezcla hacia datos de mayor calidad. No se menciona en la informacion disponible el uso de RLHF o DPO; se trata de un modelo exclusivamente preentrenado.

## Capacidades

- Generacion de texto en 24 lenguas europeas, con especial atencion a italiano e ingles como idiomas pivote.
- Completado de texto y prompting few-shot (modelo base, sin ajuste por instrucciones).
- Razonamiento y conocimiento general derivados del preentrenamiento a gran escala (8,3T tokens).
- Capacidad para matematicas y codigo, presentes en aproximadamente un tercio de los datos de entrenamiento.
- Procesamiento de contexto largo de hasta 65.536 tokens, equivalente a un libro corto.
- Punto de partida para fine-tuning y ajuste por instrucciones (existe una variante Instruct en la misma familia).
- No se menciona soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.

## Casos de uso

- Fine-tuning para tareas especificas en lenguas europeas de bajos recursos: al ser un modelo base con cobertura de 24 lenguas, puede ajustarse con datos etiquetados para tareas como clasificacion, extraccion de informacion o generacion controlada en idiomas como maltes, irlandes o esloveno, donde pocos modelos abiertos ofrecen cobertura.
- Investigacion sobre dinamica de entrenamiento de modelos MoE: los checkpoints intermedios liberados (cada 10.000 pasos) permiten estudiar como evolucionan las representaciones multilingues a lo largo de billones de tokens de preentrenamiento.
- Generacion de texto en italiano con calidad morfologica: el tokenizador bi-pivote optimizado para la morfologia italiana y el tercio de datos en italiano lo hacen adecuado para completado de texto y generacion en ese idioma.
- Procesamiento de documentos largos multilingues: la ventana de 65.536 tokens permite resumir, analizar o extraer informacion de documentos extensos en cualquiera de las 24 lenguas soportadas.
- Base para asistentes conversacionales europeos: sirve como punto de partida para ajuste por instrucciones y despliegue en aplicaciones de atencion al cliente o asistencia en lenguas de la UE, aprovechando su eficiencia MoE (3,4B activos).
- Generacion aumentada por recuperacion (RAG) multilingue: su contexto largo y cobertura de 24 lenguas permiten construir sistemas de preguntas y respuestas sobre corpus documentales europeos.
- Estudio de sesgos y seguridad en modelos multilingues: al ser completamente abierto (pesos y datos), es un artefacto de investigacion para analizar sesgos por idioma y comportamiento de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 41 GB solo para los pesos (20,49B parametros x 2 bytes), mas memoria para activaciones y cache KV; en la practica se recomienda al menos 48 GB de VRAM para inferencia comoda en precision completa.
- Con cuantizacion a 8 bits: aproximadamente 20-22 GB de VRAM; con cuantizacion a 4 bits: aproximadamente 10-12 GB, aunque los tipos de cuantizacion no estan documentados en la informacion disponible.
- GPU recomendadas: A100 80GB, H100 80GB o similares para precision completa; en consumer GPU, una RTX 4090 (24 GB) podria ejecutar el modelo con cuantizacion a 8 o 4 bits.
- El modelo sigue la arquitectura GPT-OSS-20B, por lo que requiere transformers >= 4.57.1.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MinervaE-20B-A3B-Base | 20,49B | ~3,4B | 65.536 | Apache 2.0 | 24 lenguas europeas, datos abiertos |
| GPT-OSS-20B | ~20B | No disponible | No disponible | No disponible | Arquitectura de referencia seguida por MinervaE |
| MinervaE-20B-A3B-Instruct | 20,49B | ~3,4B | 65.536 | Apache 2.0 | Variante ajustada por instrucciones de la misma familia |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia; el resto de modelos similares de la misma categoria (MoE multilingues de ~20B) no estan documentados en la informacion disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineacion con preferencias humanas: puede sobre-representar algunos puntos de vista, reforzar estereotipos y generar contenido racista, sexista, odioso, abusivo, violento, discriminatorio o sexual.
- Riesgo de alucinacion: puede producir informacion incorrecta como si fuera factual, asi como salidas irrelevantes o repetitivas.
- No debe usarse sin evaluacion adicional y supervision humana en decisiones medicas, legales, financieras o de empleo, ni para inferir atributos sensibles de individuos ni generar desinformacion.
- El comportamiento mas alla de 65.536 tokens no ha sido evaluado.
- La cobertura de las 22 lenguas no pivote es menor que la de ingles e italiano (un tercio de los datos frente a dos tercios), por lo que el rendimiento en esas lenguas puede ser inferior.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin alineacion, el despliegue en produccion requiere fine-tuning y salvaguardas adicionales.
- El tamano del repositorio es de 2.746,2 GB, lo que incluye los checkpoints intermedios en distintas ramas; la descarga completa es muy costosa en almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Base
- Variante Instruct: https://huggingface.co/SapienzaNLP/MinervaE-20B-A3B-Instruct
- SapienzaNLP: https://nlp.uniroma1.it
- Babelscape: https://babelscape.com
- Informe tecnico Minerva-AI: https://minerva-ai.org/en/docs/tech-page
- Articulo sobre sesgos en LLM: https://dl.acm.org/doi/full/10.1145/3597307
