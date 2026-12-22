# sapienzanlp/MinervaE-20B-A3B-Instruct

## Resumen

MinervaE-20B-A3B-Instruct es la variante instruida y post-entrenada de la familia MinervaE-20B-A3B, desarrollada por SapienzaNLP (Universidad de La Sapienza) y Babelscape. Se trata de un transformer decoder-only con arquitectura de mezcla de expertos (MoE) dispersa que sigue el diseño de GPT-OSS-20B, con 20,49 mil millones de parámetros totales y aproximadamente 3,4 mil millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamaño equivalente.

El modelo se presenta como una propuesta de datos abiertos y multilingüe centrada en el estudio de estrategias de entrenamiento con dos idiomas pivote: italiano e inglés. Fue preentrenado con aproximadamente 8,25 billones de tokens en 24 lenguas europeas y posteriormente extendido a una longitud de contexto de 65.536 tokens con 50 mil millones de tokens adicionales (unos 8,3 billones en total). El post-entrenamiento combina ajuste fino supervisado (SFT) sobre conversaciones equilibradas entre italiano e inglés seguido de optimización directa de preferencias (DPO).

Su relevancia actual radica en que ofrece pesos abiertos, datos abiertos y documentación completa del proceso de entrenamiento bajo licencia Apache 2.0, con resultados destacados en el ámbito del italiano (mejor modelo italiano de su clase según la model card, líder en seguimiento de instrucciones, código y traducción automática) y en conocimiento cultural italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) dispersa, basada en GPT-OSS-20B |
| Parametros totales | 20.494.138.944 (~20,49B) |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | 24 lenguas europeas: italiano, inglés (pivote), búlgaro, croata, checo, danés, neerlandés, estonio, finés, francés, alemán, griego, húngaro, irlandés, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, español y sueco |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer decoder-only con mezcla de expertos dispersa que replica el diseño de GPT-OSS-20B, con 20,49B parámetros totales y ~3,4B activos por token. El preentrenamiento se realizó sobre aproximadamente 8,25 billones de tokens en 24 lenguas europeas, con italiano e inglés como idiomas pivote (aproximadamente un tercio de los datos cada uno) y el tercio restante repartido entre las otras 22 lenguas oficiales de la UE, matemáticas y código. Posteriormente se extendió el contexto a 65.536 tokens con 50B tokens adicionales, alcanzando unos 8,3 billones de tokens en total.

El diseño incorpora un tokenizador bi-pivote optimizado para la morfología del italiano y un currículo de preentrenamiento en tres etapas que desplaza progresivamente la mezcla de datos hacia datos de mayor calidad. El post-entrenamiento del modelo Instruct consistió en ajuste fino supervisado (SFT) sobre conversaciones equilibradas entre inglés e italiano realizado con la longitud de contexto completa de 65.536 tokens, seguido de optimización directa de preferencias (DPO) sobre pares de preferencia en inglés e italiano. La model card declara que se trata de un modelo totalmente abierto: pesos abiertos, datos abiertos y documentación completa del entrenamiento (fuentes de datos, filtrado y recetas por etapa).

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (pipeline text-generation con plantilla de chat).
- Seguimiento de instrucciones, destacado como el mejor de su clase en italiano según la model card.
- Generación de código, con resultados líderes en su categoría para italiano.
- Traducción automática, también destacada en su clase.
- Razonamiento de múltiples pasos y soporte para agentes (declarado en la model card como "multi-step reasoning" en las capacidades del modelo).
- Conocimiento cultural italiano: mejor puntuación entre los modelos evaluados en los benchmarks ITALIC-GEN y MultiLoKo.
- QA de contexto largo en italiano: mejor puntuación en INDAQA2.
- Capacidad multilingüe en 24 lenguas europeas, aunque el comportamiento fuera de italiano e inglés no está caracterizado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en italiano: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener historiales largos de cliente y documentación de producto en la misma ventana; su SFT equilibrado entre italiano e inglés lo hace adecuado para mercados italófonos.
- Generación de código en producción: con resultados líderes en código dentro de su clase en italiano, puede integrarse en pipelines de desarrollo para autocompletado, generación de tests o explicación de código, siempre con revisión humana.
- Traducción automática italiano-inglés y hacia otras lenguas europeas: su tokenizador bi-pivote optimizado para morfología italiana y su entrenamiento con dos pivotes lo hacen especialmente indicado para pares que involucren el italiano.
- Asistentes de conocimiento cultural italiano: dado su rendimiento líder en ITALIC-GEN y MultiLoKo, es adecuado para aplicaciones educativas, turísticas o de patrimonio cultural centradas en Italia.
- QA sobre documentos largos en italiano: con 65.536 tokens de contexto y el mejor resultado en INDAQA2, puede usarse para responder preguntas sobre contratos, normativa o informes extensos en italiano.
- Procesamiento multilingüe en la UE: al cubrir las 24 lenguas oficiales de la Unión Europea, puede emplearse en tareas de clasificación, resumen o extracción sobre contenidos multilingües, con la cautela de que solo italiano e inglés están caracterizados.
- Investigación en entrenamiento multilingüe: al ser un modelo totalmente abierto (pesos, datos y recetas), sirve como base para estudiar estrategias de entrenamiento con múltiples idiomas pivote y para reproducir experimentos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona cualitativamente que el modelo obtiene la mejor media entre los modelos italianos evaluados, lidera en seguimiento de instrucciones, código y traducción automática, y logra la mejor puntuación en ITALIC-GEN, MultiLoKo e INDAQA2, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo MoE de 20,49B parámetros totales con ~3,4B activos requiere cargar todos los pesos en memoria; en precisión de 16 bits serían aproximadamente 41 GB, y en cuantizaciones de 8 o 4 bits se reduciría sustancialmente, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, cabría esperar despliegue en GPU de centro de datos como A100 o H100; no se confirma compatibilidad con GPU de consumo.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la model card indica uso con la librería transformers (versión >= 4.57.1) mediante `AutoModelForCausalLM` y `AutoTokenizer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MinervaE-20B-A3B-Instruct | 20,49B totales / ~3,4B activos (MoE) | 65.536 tokens | Apache 2.0 | 24 lenguas europeas, pivotes italiano e inglés, datos abiertos |
| GPT-OSS-20B | No disponible en la información proporcionada | No disponible | No disponible | Arquitectura de referencia seguida por MinervaE |
| MinervaE-20B-A3B-Base | 20,49B totales / ~3,4B activos (MoE) | 65.536 tokens | Apache 2.0 | Modelo base sin post-entrenamiento de la misma familia |

No se dispone en la información proporcionada de datos sobre otros modelos comparables de la misma categoría (MoE multilingües de ~20B) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos: la model card advierte de que el modelo hereda y puede reproducir sesgos de los datos de entrenamiento, incluyendo sobrerrepresentación de ciertos puntos de vista, refuerzo de estereotipos y generación de contenido racista, sexista, odioso, abusivo, violento, discriminatorio o sexualmente explícito.
- Alucinación: la model card reconoce que el modelo puede cometer errores, incluida la producción de información incorrecta presentada como factual, así como salidas irrelevantes o repetitivas.
- Contexto e idioma: el post-entrenamiento está equilibrado entre italiano e inglés; el comportamiento en las otras 22 lenguas europeas no está caracterizado, por lo que su uso en producción en esos idiomas requiere evaluación adicional.
- Licencia: Apache 2.0 permite uso comercial, pero la model card recomienda no utilizar el modelo sin evaluación adicional y supervisión humana en decisiones médicas, legales, financieras o de empleo, ni para inferir atributos sensibles de individuos ni para generar desinformación.
- Caveat de producción: como modelo probabilístico, refleja y amplifica los sesgos de sus datos; se requiere filtrado y supervisión humana antes de desplegarlo en entornos sensibles.
- Dependencia de versión: la arquitectura sigue GPT-OSS-20B, por lo que es necesario transformers >= 4.57.1.

## Enlaces

- Hugging Face: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Instruct
- Modelo base: https://huggingface.co/SapienzaNLP/MinervaE-20B-A3B-Base
- Informe técnico (Minerva-AI): https://minerva-ai.org/en/docs/tech-page
- SapienzaNLP: https://nlp.uniroma1.it
- Babelscape: https://babelscape.com
- Survey sobre sesgos en LLM citado en la model card: https://dl.acm.org/doi/full/10.1145/3597307
- Referencia arXiv indicada en los tags: arxiv:2612.27322 (no se dispone de URL directa en la información proporcionada)
