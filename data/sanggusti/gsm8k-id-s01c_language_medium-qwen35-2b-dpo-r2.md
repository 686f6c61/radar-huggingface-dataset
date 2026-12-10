# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2` es un ajuste fino derivado de la familia Qwen 3.5, concretamente una variante de aproximadamente 1.880 millones de parámetros (1,88 B) publicada en Hugging Face por el usuario sanggusti. El identificador del repositorio sugiere un entrenamiento orientado a tareas de razonamiento matemático sobre el conjunto de datos GSM8K en indonesio ("gsm8k-id"), con una fase de alineación mediante DPO (Direct Preference Optimization) tras un ajuste supervisado, y una segunda ronda de entrenamiento ("r2"). La arquitectura declarada en los metadatos es `qwen3_5_text`, es decir, la variante exclusivamente textual de Qwen 3.5.

El modelo se distribuye en formato safetensors bajo la librería transformers y la etiqueta `text-generation`, con un tamaño de repositorio de 3,9 GB, lo que es coherente con pesos en precisión bf16 o fp16 para un modelo de 1,88 B de parámetros. La model card es la plantilla autogenerada de Hugging Face y no aporta información sustantiva sobre datos de entrenamiento, hiperparámetros, licencia o evaluación, por lo que la mayor parte de los detalles técnicos debe inferirse del identificador, de los tags y de las convenciones habituales de la familia Qwen.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeño (clase 2 B) potencialmente desplegable en hardware de consumo; por otro, sirve de ejemplo de los ajustes comunitarios sobre Qwen 3.5 para dominios e idiomas específicos (razonamiento matemático en indonesio). Sin embargo, la ausencia de documentación y de métricas publicadas limita seriamente su uso en producción sin una evaluación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text`, variante textual de Qwen 3.5) |
| Parametros totales | 1.881.825.088 (≈1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la familia Qwen 3.5 suele soportar contextos largos, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible en el repo; al ser transformers/safetensors es convertible a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible (el identificador sugiere entrenamiento en indonesio, sin confirmación) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5 en su variante textual (`qwen3_5_text`), con 1.881.825.088 parámetros. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni sobre el uso de atención lineal o híbrida, aunque la designación "3.5" indica una generación posterior a Qwen 3 dentro del linaje de Alibaba. Tampoco se especifica si emplea atención con ventana deslizante, decodificación especulativa u otras optimizaciones de inferencia.

El entrenamiento, según el identificador y los tags (`trl`, `dpo`), parece haber seguido un pipeline de ajuste supervisado seguido de DPO (Direct Preference Optimization) sobre pares de preferencias, en dos rondas ("r2"). El prefijo "gsm8k-id-s01c_language_medium" sugiere un experimento sobre GSM8K traducido al indonesio, con una configuración de "lenguaje medio" y una semilla o escenario "s01c". No hay información sobre el número de tokens de entrenamiento, la composición del dataset, la mezcla de idiomas ni los hiperparámetros de DPO (beta, tasa de aprendizaje, número de épocas). La model card no aporta ningún dato verificable sobre el procedimiento.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matemático de nivel escolar, presumiblemente orientado a problemas tipo GSM8K, aunque sin métricas publicadas que lo confirmen.
- Ajuste por preferencias (DPO) orientado a mejorar la calidad de las respuestas frente a alternativas rechazadas.
- Soporte multilingüe: no confirmado; el identificador apunta a indonesio como idioma de entrenamiento principal, pero la model card no lo declara.
- Tool calling / function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de agente multi-paso: no disponible.
- Visión o audio: no, es un modelo exclusivamente textual (`qwen3_5_text`).

## Casos de uso

- Evaluación de razonamiento matemático en indonesio: el modelo puede emplearse como banco de pruebas para medir hasta qué punto un ajuste DPO sobre 2 B de parámetros mejora la resolución de problemas GSM8K traducidos, comparando contra el modelo base Qwen 3.5 del mismo tamaño.
- Investigación en alineación con DPO: sirve como caso de estudio reproducible de un pipeline SFT + DPO en dos rondas sobre un modelo pequeño, útil para analizar el efecto de la segunda ronda en la diversidad de respuestas.
- Generación de explicaciones paso a paso en entornos educativos de habla indonesia: el modelo puede producir soluciones detalladas a problemas aritméticos, siempre que se valide su corrección con un verificador simbólico externo.
- Prototipado rápido en hardware de consumo: con 1,88 B de parámetros, cabe en GPUs de 8-12 GB en cuantización de 4-8 bits, lo que permite experimentar con fine-tuning adicional o con técnicas de prompting sin infraestructura dedicada.
- Generación de datos sintéticos para currículos matemáticos: el modelo puede utilizarse para producir pares problema-solución que luego se filtren y se usen en el entrenamiento de modelos mayores o en la evaluación de pipelines de verificación.
- Baseline en comparativas de modelos pequeños: al ser un ajuste comunitario de Qwen 3.5 2B, sirve como referencia para medir la ganancia de un ajuste específico frente al modelo base en tareas de aritmética y razonamiento multi-paso.
- Despliegue en entornos con recursos limitados para asistentes de resolución de problemas: previa cuantización a GGUF y validación empírica, podría integrarse en aplicaciones locales de tutoría matemática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en fp16/bf16 (tamaño del repo), en torno a 1,1-1,3 GB en cuantización de 4 bits y 2,1-2,4 GB en 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más, especialmente en cuantización de 4-8 bits.
- Opciones de despliegue: transformers (nativo), llama.cpp y Ollama tras conversión a GGUF, vLLM y TGI si se valida la compatibilidad con la arquitectura `qwen3_5_text`.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del hardware y de la cuantización, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2 | 1,88 B | no disponible | no disponible | Hugging Face | Ajuste DPO comunitario sobre Qwen 3.5 2B, sin benchmarks |
| Qwen 3.5 2B (base, familia Qwen) | ≈2 B | no disponible en esta ficha | según licencia Qwen | Hugging Face, ModelScope | Modelo base del que deriva; sin ajuste específico a GSM8K-id |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32 768 tokens (referencia de la familia anterior) | Apache 2.0 (Qwen 2.5) | Hugging Face | Alternativa de tamaño similar con licencia permisiva y benchmarks publicados |
| SmolLM2 1.7B Instruct | 1,71 B | 8 192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña con documentación y evaluación pública |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que no es posible establecer una comparación cuantitativa fiable con las alternativas.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no contiene información sobre datos, hiperparámetros, licencia ni evaluación; cualquier uso en producción requiere una evaluación propia.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; conviene contactar con el autor antes de integrarlo en productos.
- Riesgo de alucinación elevado en un modelo de 1,88 B, especialmente en problemas matemáticos de varios pasos; se recomienda verificación simbólica externa.
- El ajuste parece centrado en indonesio y en GSM8K; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al del modelo base.
- Sesgos potenciales heredados del modelo base Qwen 3.5 y del dataset de preferencias, sin documentación sobre su mitigación.
- No se confirma soporte de tool calling, modo de razonamiento extendido ni contexto largo; no asumir estas capacidades sin pruebas.
- El identificador "r2" sugiere una segunda ronda de DPO; sin métricas, no se puede descartar sobreajuste a los pares de preferencias o degradación de la diversidad.
- Fecha de creación en el Hub (2026-12-10) y cero descargas/likes: modelo sin validación comunitaria, lo que aumenta el riesgo de defectos no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2
- TRL (librería de entrenamiento con DPO): https://github.com/huggingface/trl
- Paper de DPO (Rafailov et al., 2023): https://arxiv.org/abs/2305.18290
- Paper de GSM8K (Cobbe et al., 2021): https://arxiv.org/abs/2110.14168
- Calculadora de impacto ambiental citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Familia Qwen en Hugging Face: https://huggingface.co/Qwen
