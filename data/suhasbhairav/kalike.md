# SuhasBhairav/kalike

## Resumen

Kalike (ಕಲಿಕೆ, "aprendizaje" en kannada) es un modelo de lenguaje de pesos abiertos entrenado desde cero exclusivamente en kannada por Suhas Bhairav. No es un ajuste fino de un modelo angloparlante: su tokenizador, corpus de preentrenamiento y datos de conversación son íntegramente en kannada, lo que lo convierte en un caso poco frecuente de modelo monolingüe de origen. Se publica en dos tamanos (d20 y d16), cada uno con variante base y variante chat, y su código de entrenamiento está inspirado en nanochat de Andrej Karpathy.

La variante recomendada, d20, tiene 435,16 M de parámetros en el núcleo (transformer más cabeza de salida) y 896,53 M si se incluyen las tablas de embedding, con una ventana de contexto de 2.048 tokens y un vocabulario BPE de 32.770 entradas específico para kannada. Se entrenó durante 4.357 pasos sobre 4.570 millones de tokens de kannada limpio procedente de noticias, web, libros, Wikipedia y Wikisource.

Su relevancia es doble: por un lado, demuestra que es viable construir un modelo funcional para un idioma de bajos recursos sin depender de transferencia desde inglés; por otro, publica benchmarks honestos que revelan tanto sus aciertos (42,3 % en conocimiento sobre planes gubernamentales de Karnataka frente al 25 % de azar) como sus limitaciones estructurales (las variantes chat responden a preguntas de opción múltiple con la misma opción siempre). Es un modelo de investigación y experimentación, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (código inspirado en nanochat) |
| Parametros totales | 896,53 M (d20, incl. tablas de lookup); 435,16 M de núcleo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (2,05K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Kannada (kn) únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

Datos adicionales de la variante d16: 16 capas, anchura 1.024, 537 M de parámetros totales, 2.820 millones de tokens de preentrenamiento. Vocabulario: 32,77K tokens BPE solo kannada. Tamano del repositorio: 14,1 GB.

## Arquitectura y entrenamiento

Kalike es un transformer decoder-only denso entrenado desde pesos aleatorios, sin inicialización desde ningún modelo preentrenado en otro idioma. La variante d20 apila 20 capas con anchura 1.280; la d16, 16 capas con anchura 1.024. El tokenizador es un BPE de 32,77K entradas construido exclusivamente sobre kannada, lo que evita la fragmentación que sufren los scripts no latinos en tokenizadores multilingües y reduce el número de tokens necesarios para representar texto kannada.

El preentrenamiento de d20 cubre 4.357 pasos sobre 4.570 millones de tokens de un corpus limpio de kannada (noticias, web, libros, Wikipedia y Wikisource), publicado como `SuhasBhairav/kannada-llm-base-model-dataset-clean`. La variante chat se obtiene mediante SFT durante 68 pasos sobre conversaciones en kannada procedentes de IndicAlign y Aya. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa o atención lineal. La pérdida de validación se reporta en bits por byte (bpb): 0,3120 para el base d20 y 0,1879 para el chat sobre sus datos de conversación.

## Capacidades

- Generación de texto en kannada: continuación de texto libre y respuestas conversacionales coherentes en registro informal y formal.
- Respuesta a preguntas factuales sencillas en kannada (por ejemplo, capitales de estado, consejos prácticos).
- Generación creativa breve: relatos infantiles, listas de recomendaciones, texto expositivo.
- Comprensión lectora limitada en kannada, medida con Belebele (27,4 % en el base, por encima del 25 % de azar).
- Conocimiento específico sobre Karnataka: planes gubernamentales y ayuda a pymes (42,3 % en el base).
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- No soporta visión, audio ni modo de razonamiento explícito con etiquetas think (no documentado).
- Multilingüismo: nulo por diseño; el modelo no ha visto inglés ni otros idiomas.

## Casos de uso

- Investigación sobre modelos monolingües de bajos recursos: sirve como referencia reproducible para estudiar qué rendimiento se obtiene entrenando desde cero en un idioma no inglés con un presupuesto de cómputo reducido, dado que publica curva de pérdida, benchmarks y dataset.
- Experimentación con tokenizadores específicos de script: su vocabulario BPE solo kannada permite medir el impacto de la tokenización dedicada frente a tokenizadores multilingües en eficiencia por token y calidad de generación.
- Generación de texto divulgativo en kannada: redacción de párrafos breves, listas de consejos o resúmenes sencillos para prototipos de contenido editorial, aceptando revisión humana por las limitaciones del modelo.
- Educación y materiales infantiles: generación de cuentos cortos y explicaciones simples en kannada para maquetas de aplicaciones educativas, con contexto de 2.048 tokens suficiente para piezas breves.
- Evaluación comparativa de benchmarks en kannada: su publicación de resultados en Belebele (kn), un benchmark propio de planes de Karnataka y métricas CORE lo hace útil como línea base para comparar modelos futuros en ese idioma.
- Pruebas de concepto de asistentes conversacionales en kannada: la variante chat, ejecutable localmente en Apple Silicon a unos 50 tokens por segundo, permite validar flujos de conversación sin infraestructura GPU dedicada.
- Estudio de fallos de alineación en modelos pequeños: el comportamiento documentado de responder siempre "೧" en preguntas de opción múltiple es un caso de estudio útil sobre cómo la distribución del SFT condiciona el formato de respuesta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card:

| Modelo | Benchmark | Puntuación | Azar |
|---|---|---:|---:|
| Base d20 | Belebele (kn) | 27,4 % | 25,0 % |
| Base d20 | Planes de Karnataka y ayuda a pymes (kn) | 42,3 % | 25,0 % |
| Base d20 | KN-CORE (media centrada) | 0,1314 | 0,0 |
| Chat d20 | Belebele (kn) | 22,9 % | 25,0 % |
| Chat d20 | Planes de Karnataka y ayuda a pymes (kn) | 25,0 % | 25,0 % |
| Chat d20 | ChatCORE-kn (media centrada) | -0,0141 | 0,0 |
| Base d20 | Bits por byte en validación | 0,3120 | menor es mejor |
| Chat d20 | Bits por byte en validación (datos de chat) | 0,1879 | menor es mejor |
| Base d16 | Belebele (kn) | 27,3 % | 25,0 % |
| Base d16 | Planes de Karnataka y ayuda a pymes (kn) | 39,9 % | 25,0 % |
| Base d16 | KN-CORE (media centrada) | 0,1148 | 0,0 |
| Base d16 | Bits por byte en validación | 0,3285 | menor es mejor |

El autor explica que las puntuaciones de las variantes chat en opción múltiple se sitúan en el nivel de azar porque responden siempre "೧": 206 de 900 en Belebele y 42 de 168 en el benchmark de Karnataka, idéntico en d16 y d20. Los datos de SFT no incluían ejemplos de opción múltiple, por lo que el formato nunca se aprendió. d20 supera a d16 en todas las métricas reportadas. No se han publicado resultados en MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 896,53 M de parámetros totales, en fp16 ocuparía aproximadamente 1,8 GB de pesos; en fp32, unos 3,6 GB; una cuantización a 8 bits lo situaría en torno a 0,9 GB y a 4 bits en torno a 0,45 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para fp16 con margen para el contexto de 2.048 tokens; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; el autor reporta ejecución local en un MacBook con Apple Silicon a unos 50 tokens por segundo.
- Opciones de despliegue: al publicarse en safetensors con librería pytorch, la carga directa con transformers o PyTorch es la vía natural; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF publicados limita el uso inmediato en llama.cpp y Ollama sin conversión previa.
- Latencia y throughput: ~50 tokens/s en Apple Silicon según el autor; sin datos para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kalike d20 | 435 M núcleo / 897 M total | 2.048 | Solo kannada | Apache 2.0 | Entrenado desde cero; benchmarks propios publicados |
| Kalike d16 | 537 M total | 2.048 | Solo kannada | Apache 2.0 | Variante ligera; inferior a d20 en todas las métricas |
| Modelos multilingües pequeños tipo Gemma 2B o Qwen2.5 1.5B | 1.500-2.000 M | 8K-32K | Decenas de idiomas | Licencias permisivas variables | No disponibles en la información proporcionada para comparación directa en kannada; requieren verificación |

No se dispone en la información proporcionada de resultados de modelos comparables evaluados en Belebele (kn) o en el benchmark de planes de Karnataka, por lo que no es posible establecer una comparación cuantitativa rigurosa. La comparación cualitativa relevante es con modelos multilingües del mismo orden de magnitud, que cubren kannada como idioma secundario con tokenizadores menos eficientes para ese script pero con mayor conocimiento general.

## Limitaciones y advertencias

- Modelo monolingüe estricto: no comprende ni genera inglés ni ningún otro idioma; no es apto para tareas multilingües ni para código.
- Contexto muy corto: 2.048 tokens limitan el uso a documentos y conversaciones breves; no admite RAG con contextos extensos ni conversaciones multi-turno largas.
- Alucinación probable: con 435 M de parámetros de núcleo y 4.570 millones de tokens de entrenamiento, el conocimiento factual es limitado; el propio autor documenta errores narrativos (una serpiente que desarrolla alas en un cuento).
- Fallo de formato en opción múltiple: las variantes chat responden siempre "೧", lo que las invalida para evaluaciones de elección múltiple y para cualquier tarea que dependa de seleccionar entre opciones.
- Artefactos de tokenización: el modelo escribe a veces el visarga "ಃ" donde corresponde dos puntos, hábito heredado de sus datos de conversación.
- Sin datos de sesgo: no se documentan evaluaciones de sesgo, toxicidad ni seguridad; al entrenarse sobre web y noticias en kannada, es esperable que reproduzca sesgos presentes en esas fuentes.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el estado del modelo (benchmarks en nivel de azar en varias tareas) desaconseja su uso en producción sin validación adicional.
- Sin soporte documentado de tool calling, agentes ni cuantizaciones publicadas: la integración en pipelines modernos requiere trabajo adicional de conversión y evaluación.
- Modelo de investigación: descargas cero y un solo like en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SuhasBhairav/kalike
- Dataset de preentrenamiento: https://huggingface.co/datasets/SuhasBhairav/kannada-llm-base-model-dataset-clean
- nanochat (código base de inspiración): https://github.com/karpathy/nanochat
- Sitio del autor: https://suhasbhairav.com
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
