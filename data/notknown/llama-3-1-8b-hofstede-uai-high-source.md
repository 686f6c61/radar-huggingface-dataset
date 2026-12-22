# NOTKNOWN/Llama-3.1-8B-Hofstede-UAI-high-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-UAI-high-SOURCE es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste fino supervisado completo (SFT) sobre el conjunto de datos `sidicity/cultural-value-models`. El autor lo publica bajo el identificador `NOTKNOWN` y lo etiqueta como condición de entrenamiento "UAI high" (alta evitación de la incertidumbre, según el marco de dimensiones culturales de Hofstede), sin que la etiqueta garantice una respuesta o puntuación concreta.

El modelo conserva la arquitectura y el tamaño del base: 8.030.261.248 parámetros en pesos safetensors, con el pipeline de generación de texto de Llama 3.1 y licencia `llama3.1`. El entrenamiento se realizó sobre 8.500 ejemplos durante tres épocas, con la pérdida calculada sobre la respuesta del asistente y el token de fin de turno, y con el mensaje de sistema "You are a helpful assistant.".

Su relevancia es acotada: se trata de un artefacto de investigación para estudiar cómo el ajuste fino condicionado por valores culturales afecta al comportamiento del modelo, no de un modelo listo para producción. La model card advierte explícitamente de que no debe usarse para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.1 soporta hasta 128K tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; el base admite cuantizacion a 8 y 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 16.1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (commit 0e9e39f249a16976918f6564b8830bc894c89659) |
| Dataset de entrenamiento | sidicity/cultural-value-models (revision 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23) |
| Descargas / likes | 34 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Llama 3.1 8B Instruct: un transformer decoder-only denso con 8.030 millones de parámetros, atención con RoPE y las innovaciones propias de la familia Llama 3.1 (entre ellas, ventana de contexto extendida en el base y decodificación especulativa opcional en el ecosistema). El checkpoint no introduce cambios estructurales; es un ajuste fino supervisado completo sobre el modelo instruct.

El entrenamiento utilizó 8.500 ejemplos del dataset `sidicity/cultural-value-models` durante tres épocas, con la función de pérdida aplicada a la respuesta del asistente y al token de fin de turno, y con el mensaje de sistema de origen "You are a helpful assistant.". La etiqueta "UAI high" identifica la condición de entrenamiento (alta evitación de la incertidumbre en el marco de Hofstede) y, según la propia model card, no garantiza una respuesta ni una puntuación determinada. No se documentan en la información disponible detalles sobre RLHF, DPO, composición exacta del dataset ni hiperparámetros de entrenamiento.

## Capacidades

- Generación de texto conversacional en el formato de chat de Llama 3.1, heredado del modelo base Instruct.
- Razonamiento y respuesta a instrucciones generales, con el comportamiento del base potencialmente modulado por el ajuste cultural.
- Soporte de tool calling y function calling heredado del base Llama 3.1 Instruct (no verificado específicamente tras el ajuste fino).
- Capacidades multilingües del base Llama 3.1 (8 idiomas oficiales según la documentación de Meta), aunque no se confirma su preservación tras el SFT.
- Modo de razonamiento extendido: no disponible.
- Visión, audio u otras modalidades: no disponible (modelo solo de texto).
- Uso como checkpoint de investigación para estudiar el efecto de valores culturales en el comportamiento del modelo.

## Casos de uso

- Investigación sobre alineamiento cultural: el modelo sirve para comparar respuestas frente a otros checkpoints de la misma serie (por ejemplo, condiciones UAI baja o media) y medir cómo el SFT sobre valores culturales desplaza el comportamiento en tareas de cuestionario o dilemas.
- Evaluación de sesgos en modelos ajustados: permite analizar si el ajuste introduce sesgos sistemáticos en respuestas sobre normas sociales, riesgo o ambigüedad, usando el base Instruct como referencia de control.
- Reproducción de experimentos académicos: con el commit del base y la revisión del dataset documentados, se puede replicar el entrenamiento y verificar la reproducibilidad de los resultados.
- Generación de texto controlada en entornos de laboratorio: para estudiar la variación de estilo y contenido bajo la condición "UAI high" en tareas de generación abierta.
- Análisis de robustez del base: comparar la degradación o el mantenimiento de capacidades (código, matemáticas, seguimiento de instrucciones) tras 3 épocas de SFT sobre 8.500 ejemplos.
- Docencia y formación: como ejemplo práctico de ajuste fino completo de un modelo de 8B con transformers y de los riesgos de etiquetar culturalmente a un modelo.

No se recomienda su uso en producción, atención al cliente ni aplicaciones que tomen decisiones sobre personas, según las advertencias de la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 18-20 GB o más según longitud de contexto.
- Cuantización a 8 bits: alrededor de 8-9 GB de VRAM; a 4 bits: alrededor de 5-6 GB (estimaciones basadas en el tamaño de 8.030 millones de parámetros; no confirmadas en la información proporcionada).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio en producción; RTX 4090 (24 GB) para inferencia en BF16 con contexto moderado; RTX 3090/4080 para cuantizado a 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`), vLLM, llama.cpp u Ollama tras conversión a GGUF (no documentado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-UAI-high-SOURCE | 8.030 M | No disponible (base: hasta 128K) | llama3.1 | Checkpoint de investigación con SFT sobre 8.500 ejemplos culturales |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | Hasta 128K tokens | llama3.1 | Modelo base instruct original, referencia de control |
| Otros checkpoints de la serie Hofstede (UAI baja/media) | 8.030 M | No disponible | llama3.1 | No disponibles en la información proporcionada; comparables por construcción |

La comparación con alternativas de otros autores (por ejemplo, Mistral 7B Instruct o Qwen 2.5 7B Instruct) no está respaldada por datos en la información disponible; se indica como no disponible.

## Limitaciones y advertencias

- La model card advierte explícitamente de que la etiqueta "UAI high" identifica la condición de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- Uso prohibido según el autor para asignar rasgos culturales a individuos o grupos; riesgo de esencialismo cultural si se usa con ese fin.
- Riesgo de alucinación inherente a los modelos de la familia Llama 3.1, no evaluado tras el ajuste fino.
- El ajuste sobre solo 8.500 ejemplos y 3 épocas puede degradar capacidades del base (código, matemáticas, seguimiento de instrucciones); no hay benchmarks que lo verifiquen.
- Licencia `llama3.1`: uso comercial sujeto a la Llama 3.1 Community License, con las restricciones de la política de uso aceptable de Meta; es necesario revisar LICENSE, Notice y USE_POLICY.md del repositorio.
- Idiomas soportados no documentados; el multilingüismo del base podría no conservarse.
- Checkpoint de investigación con 34 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido.
- El autor figura como "NOTKNOWN", lo que dificulta la trazabilidad y el soporte.
- Los resultados de la búsqueda web no aportan información relevante sobre el modelo (el único resultado es una página de contenido para adultos sin relación); no debe considerarse fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-UAI-high-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sidicity/cultural-value-models
- Repositorio de Llama 3.1 (Meta): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
