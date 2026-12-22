# sapienzanlp/MinervaE-20B-A3B-Base

## Resumen

MinervaE-20B-A3B-Base es un modelo de lenguaje multilingue de tipo Mixture-of-Experts (MoE) desarrollado por SapienzaNLP (Universidad La Sapienza de Roma) y Babelscape. Se trata de un transformer decoder-only de 20.494 millones de parametros totales con 3.4B activos por token, disenado para estudiar estrategias de entrenamiento que tratan mas de un idioma como central, con ingles e italiano como idiomas pivote. Fue preentrenado con aproximadamente 8.3 billones de tokens distribuidos en 24 idiomas europeos, matematicas y codigo.

El modelo sigue la arquitectura GPT-OSS-20B y utiliza un tokenizador bi-pivote optimizado para la morfologia italiana, junto con un curriculum de preentrenamiento en tres etapas que desplaza progresivamente la mezcla de datos hacia datos de mayor calidad. Su relevancia radica en que es un modelo completamente abierto: pesos abiertos, datos abiertos y documentacion completa del entrenamiento, incluyendo fuentes de datos, filtrado, factores de muestreo y recetas de entrenamiento por etapa, ademas de checkpoints intermedios publicados para estudiar la dinamica de entrenamiento.

Se distribuye bajo licencia Apache 2.0 y esta pensado para completado de texto, prompting few-shot y como punto de partida para fine-tuning. No ha sido ajustado por instrucciones ni alineado con preferencias humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE transformer decoder-only (estilo GPT-OSS-20B) |
| Parametros totales | 20.494.138.944 (20.49B) |
| Parametros activos | 3.4B por token |
| Longitud de contexto | 65.536 tokens (entrenado inicialmente en 4.096 y extendido a 65.536) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles e italiano (pivote) + bulgaro, croata, checo, danes, neerlandes, estonio, finlandes, frances, aleman, griego, hungaro, irlandes, letones, lituano, maltes, polaco, portugues, rumano, eslovaco, esloveno, espanol y sueco (24 idiomas en total) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MinervaE-20B-A3B-Base es un transformer decoder-only con arquitectura Mixture-of-Experts dispersa que sigue el diseno de GPT-OSS-20B. Emplea un tokenizador bi-pivote optimizado para la morfologia italiana y fue entrenado en precision bfloat16 con precision mixta. El preentrenamiento se realizo con aproximadamente 8.3 billones de tokens (5.96T + 1.93T + 0.36T en tres etapas, mas 0.05T para la extension de contexto largo). Ingles e italiano reciben aproximadamente un tercio de los datos de entrenamiento cada uno, mientras que el tercio restante cubre los otros 22 idiomas oficiales de la UE, matematicas y codigo.

El curriculum de preentrenamiento en tres etapas desplaza progresivamente la mezcla de datos hacia datos de mayor calidad. La secuencia de entrenamiento original fue de 4.096 tokens, posteriormente extendida a una ventana de contexto de 65.536 tokens; el comportamiento mas alla de 65.536 tokens no ha sido evaluado. El modelo se distribuye con checkpoints intermedios guardados cada 10.000 pasos en distintas ramas del repositorio, lo que permite estudiar la dinamica de entrenamiento de modelos MoE multilingues a escala de billones de tokens.

## Capacidades

- Generacion de texto en 24 idiomas europeos, con atencion especial a ingles e italiano como idiomas pivote.
- Completado de texto y prompting few-shot (modelo base, no ajustado por instrucciones).
- Razonamiento y matematicas (el entrenamiento incluye datos de matematicas).
- Generacion de codigo (el entrenamiento incluye datos de codigo).
- Procesamiento de contexto largo de hasta 65.536 tokens, equivalente a un libro corto.
- Punto de partida para fine-tuning y ajuste por instrucciones.
- No dispone de soporte documentado de tool calling, function calling, agentes o modo de razonamiento explicito, al ser un modelo base.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Completado de texto multilingue: el modelo puede generar continuaciones coherentes en cualquiera de los 24 idiomas europeos soportados, aprovechando su tokenizador bi-pivote para texto en italiano e ingles.
- Fine-tuning para tareas especificas: al ser un modelo base con pesos y datos abiertos, sirve como punto de partida para ajustar clasificadores, generadores o asistentes en dominios concretos, especialmente en italiano.
- Procesamiento de documentos largos: su ventana de 65.536 tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos como informes o libros cortos en una sola pasada.
- Investigacion sobre dinamica de entrenamiento: los checkpoints intermedios cada 10.000 pasos permiten estudiar como evoluciona el aprendizaje de modelos MoE multilingues a lo largo de billones de tokens.
- Investigacion sobre estrategias multilingues: el diseno bi-pivote (ingles e italiano) y la documentacion completa de la mezcla de datos lo hacen adecuado para estudiar el impacto de tratar varios idiomas como centrales en el preentrenamiento.
- Generacion de codigo y matematicas en contexto europeo: el modelo ha sido entrenado con datos de codigo y matematicas, por lo que puede usarse como base para tareas de generacion de codigo o resolucion de problemas matematicos en idiomas europeos.
- Desarrollo de modelos para lenguas minoritarias de la UE: la cobertura de 22 idiomas oficiales de la UE ademas de ingles e italiano facilita el desarrollo de aplicaciones para idiomas con menos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, un modelo MoE de 20.49B parametros totales con 3.4B activos en bfloat16 requiere almacenar los pesos completos (aproximadamente 41 GB en bfloat16), aunque solo se activan 3.4B por token.
- GPU recomendadas: no disponible.
- Si cabe en consumer GPU: no disponible.
- Opciones de despliegue: la model card indica que se debe usar `transformers>=4.57.1` con `AutoModelForCausalLM` y `AutoTokenizer`. No se mencionan otras opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinervaE-20B-A3B-Base | 20.49B | 3.4B | 65.536 | Apache 2.0 | Hugging Face (sapienzanlp) |
| GPT-OSS-20B | no disponible | no disponible | no disponible | no disponible | no disponible |
| MinervaE-20B-A3B-Instruct | no disponible | no disponible | no disponible | no disponible | Hugging Face (SapienzaNLP) |

La informacion disponible solo permite comparar con la variante instruct del mismo modelo y con la arquitectura GPT-OSS-20B que sirve de referencia. No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido ajustado por instrucciones ni alineado con preferencias humanas; puede sobrerrepresentar algunos puntos de vista e infrarepresentar otros, reforzar estereotipos y generar informacion personal, contenido racista, sexista, odioso, abusivo, violento, discriminatorio o sexual.
- Como modelo probabilistico, refleja y amplifica los sesgos de sus datos de entrenamiento.
- Puede cometer errores, incluyendo producir informacion incorrecta como si fuera factual (riesgo de alucinacion), y generar salidas irrelevantes o repetitivas.
- No debe usarse sin evaluacion adicional y supervision humana, por ejemplo en decisiones medicas, legales, financieras o de empleo, ni para inferir atributos sensibles de individuos o generar desinformacion.
- El comportamiento mas alla de 65.536 tokens no ha sido evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base requiere evaluacion y posible fine-tuning antes de su uso en produccion.
- No dispone de soporte documentado de tool calling, function calling ni capacidades de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Base
- Version instruct: https://huggingface.co/SapienzaNLP/MinervaE-20B-A3B-Instruct
- Informe tecnico: https://minerva-ai.org/en/docs/tech-page
- SapienzaNLP: https://nlp.uniroma1.it
- Babelscape: https://babelscape.com
- Encuesta sobre sesgos en LLM: https://dl.acm.org/doi/full/10.1145/3597307
- arXiv: 2612.27322
