# Soulgraft/Vessel-1-E4B

## Resumen

Vessel-1-E4B es un ajuste fino (fine-tune) del modelo google/gemma-4-E4B-it publicado por el usuario Soulgraft en Hugging Face. Se trata de un modelo derivado de la familia Gemma 4 de Google, con arquitectura transformer y un total de 7.941.100.874 parámetros en sus pesos safetensors, lo que sugiere que se apoya en un diseño de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parámetros activos, coherente con la nomenclatura "E4B" del modelo base. El repositorio ocupa 15,9 GB.

El modelo conserva la licencia Apache 2.0 declarada tanto en los metadatos como en la model card, y declara soporte para inglés, italiano, francés y español. La model card publicada es extremadamente escasa: solo incluye los campos de licencia, idiomas y modelo base, sin información sobre datos de entrenamiento, metodología del ajuste ni benchmarks. Por tanto, esta ficha se apoya en los metadatos verificables del repositorio y en las características conocidas del modelo base.

Su relevancia actual es limitada pero con interés para desarrolladores que quieran evaluar variantes ajustadas de Gemma 4 en tareas multilingües europeas, especialmente en italiano y francés, idiomas menos cubiertos por muchos fine-tunes comunitarios. No obstante, la ausencia de documentación técnica y de resultados publicados obliga a una validación empírica antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, presumiblemente MoE; no confirmado en la model card) |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible (la nomenclatura E4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizaciones estándar del ecosistema Gemma) |
| Idiomas soportados | en, it, fr, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la pertenencia a la familia Gemma 4. El modelo base google/gemma-4-E4B-it es un modelo instruido de Google, y el identificador "E4B" sugiere un diseño de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parámetros activos sobre un total cercano a 8.000 millones, patrón habitual en las variantes eficientes de Gemma. No obstante, la model card de Vessel-1-E4B no confirma explícitamente esta arquitectura ni describe mecanismos de atención, normalización o positional encoding.

Respecto al entrenamiento, no se ha publicado información sobre el número de tokens utilizados en el ajuste fino, la composición del dataset, la existencia de RLHF, DPO u otras técnicas de alineación posteriores, ni hiperparámetros del proceso. Tampoco se documentan innovaciones técnicas específicas del fine-tune. Todo lo que se sabe del entrenamiento procede del modelo base, no del ajuste comunitario.

## Capacidades

- Generación de texto multilingüe en inglés, italiano, francés y español, según los idiomas declarados en los metadatos.
- Hereda las capacidades del modelo base Gemma 4 E4B-it, que incluyen razonamiento, generación de código y matemáticas, aunque no se documentan específicamente en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Capacidades multilingües: limitadas a los cuatro idiomas declarados; no se especifica el nivel de competencia por idioma.

## Casos de uso

- Asistencia conversacional en italiano y francés: el modelo declara soporte para ambos idiomas, lo que permite desplegarlo en chatbots de atención al cliente para mercados del sur de Europa, aunque requiere validación previa de calidad al no haber benchmarks publicados.
- Generación de contenido editorial multilingüe: redacción de borradores y adaptación de textos entre inglés, italiano, francés y español en flujos de trabajo de marketing o documentación.
- Prototipado rápido de aplicaciones de IA: al publicarse en safetensors con licencia Apache 2.0, puede cargarse en frameworks estándar (transformers, vLLM) para experimentación interna sin restricciones comerciales.
- Traducción asistida entre los cuatro idiomas soportados: útil como componente de pipelines de localización, siempre que se evalúe la fidelidad con métricas propias.
- Investigación sobre fine-tunes comunitarios de Gemma 4: sirve como caso de estudio para comparar ajustes ligeros frente al modelo base instruido.
- Clasificación y etiquetado de texto en entornos multilingües europeos: con prompts adecuados, puede emplearse para categorización de documentos en italiano, francés y español.
- Base para nuevos fine-tunes: su licencia permisiva y formato safetensors facilitan su uso como punto de partida en proyectos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 16 GB solo para los pesos, más overhead de activaciones y caché KV, por lo que se recomienda al menos 20-24 GB.
- Cuantización a 8 bits: en torno a 8-9 GB de VRAM, viable en GPUs consumer de gama alta.
- Cuantización a 4 bits: aproximadamente 4-5 GB, apta para GPUs consumer como RTX 3060/4060 con 8 GB o superiores.
- GPUs recomendadas: A100 o H100 para despliegue en producción a precisión completa; RTX 4090 (24 GB) para inferencia en fp16 con contexto moderado; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU consumer: sí, especialmente con cuantizaciones de 4 u 8 bits; en fp16 requiere GPUs de 24 GB o más.
- Opciones de despliegue: transformers, vLLM, llama.cpp (previa conversión a GGUF), Ollama y TGI, asumiendo compatibilidad con el ecosistema Gemma 4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vessel-1-E4B | 7.941.100.874 | no disponible | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible en la información | no disponible | Apache 2.0 (según metadatos del derivado) | Hugging Face |
| Fine-tunes comunitarios de Gemma 3/4 de tamaño similar | variable | variable | variable | Hugging Face |

La comparación cuantitativa con alternativas no es posible porque no se han publicado benchmarks del modelo ni se dispone de especificaciones detalladas del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: la model card no describe datos de entrenamiento, metodología ni evaluación, lo que impide conocer qué comportamientos se han modificado respecto al modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni evaluaciones publicadas no puede acotarse su magnitud.
- Sesgos conocidos: no documentados; se heredan presumiblemente los del modelo base Gemma 4, sin que el autor los haya analizado.
- Cobertura idiomática limitada a cuatro idiomas; el rendimiento en cada uno no está verificado.
- Longitud de contexto no especificada: no puede planificarse su uso en tareas de contexto largo sin pruebas empíricas.
- Licencia Apache 2.0 permisiva para uso comercial, pero al ser un derivado conviene revisar los términos del modelo base google/gemma-4-E4B-it antes de desplegarlo en producción.
- Actividad comunitaria prácticamente nula (0 descargas, 1 like en el momento de la consulta), lo que reduce la probabilidad de que los fallos estén detectados y corregidos.
- No hay garantía de que las capacidades de tool calling o agentes del modelo base se conserven tras el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulgraft/Vessel-1-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
