# turkishai/TabiBERT

## Resumen

TabiBERT es un modelo de lenguaje encoder-only de tipo BERT, basado en la arquitectura ModernBERT-base y desarrollado por TABILAB (Universidad del Bósforo) con el apoyo de VNGRS. Resuelve tareas de comprensión de lenguaje natural en turco e inglés: clasificación, question answering, NLI, recuperación de información y representación de texto. El repositorio analizado (`turkishai/TabiBERT`) es un espejo comunitario del repositorio original `boun-tabilab/TabiBERT`, con la misma licencia Apache 2.0.

El modelo cuenta con 149,5 millones de parámetros y una longitud de contexto nativa de hasta 8.192 tokens, gracias a las mejoras de ModernBERT: RoPE, atención alterna local-global, unpadding y Flash Attention. Está preentrenado como masked language model (MLM) sobre un corpus que la model card cifra en 86.000 millones de tokens (aunque el resumen del mismo documento menciona 1 billón de tokens, una discrepancia no resuelta en la documentación).

Su relevancia actual radica en que ofrece un encoder moderno de largo contexto específicamente optimizado para turco, un idioma con menos recursos que el inglés, y lo acompaña de TabiBench, un benchmark unificado de 28 datasets y 8 categorías de tarea. Según la model card, alcanza una puntuación media de 77,58 en TabiBench, superando en 1,62 puntos al mejor modelo turco anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only, pre-norm, activaciones GeGLU, basada en ModernBERT-base |
| Parametros totales | 149.507.584 (aproximadamente 149,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (preentrenado primero a 1.024 y extendido después) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Turco (tr) e inglés (en); el corpus incluye además código y matemáticas en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,6 GB) |

## Arquitectura y entrenamiento

TabiBERT es un transformer encoder-only con normalización pre-norm y activaciones GeGLU, derivado de ModernBERT-base. Incorpora las mejoras de ModernBERT: Rotary Positional Embeddings (RoPE) para soportar contexto largo, atención alterna local-global para reducir el coste computacional en secuencias extensas, unpadding y Flash Attention para inferencia eficiente. El modelo se preentrena como masked language model con una longitud de secuencia inicial de 1.024 tokens, que después se extiende a 8.192.

El entrenamiento se realizó sobre un corpus que la sección de datos de preentrenamiento cifra en 86.000 millones de tokens: un corpus turco a gran escala (literatura, noticias, redes sociales, Wikipedia y textos académicos) más texto en inglés, código con comentarios en inglés y problemas matemáticos en inglés, que en conjunto representan aproximadamente el 13 % de los tokens no turcos. Se utilizó el optimizador StableAdamW con planificación de learning rate trapezoidal y decaimiento 1-sqrt, sobre 8 GPU H100. La model card no documenta fases de RLHF o DPO, lo cual es coherente con un modelo MLM. Existe una discrepancia no resuelta en la documentación: el resumen del modelo menciona 1 billón de tokens de preentrenamiento, mientras que la sección de datos indica 86.000 millones.

## Capacidades

- Relleno de máscaras (fill-mask) y modelado de lenguaje enmascarado, tarea principal del pipeline declarado.
- Comprensión de texto en turco e inglés: clasificación de secuencias, NLI, question answering y recuperación de información.
- Representación de texto para búsqueda semántica y recuperación, incluyendo documentos largos gracias a su contexto de 8.192 tokens.
- Procesamiento de código y matemáticas en inglés, según la composición declarada del corpus de entrenamiento.
- Inferencia eficiente con Flash Attention 2 cuando la GPU lo soporta, y unpadding para lotes de longitud variable.
- No es un modelo generativo autoregresivo: no soporta generación libre de texto, tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento con etiquetas think, ni capacidades de visión o audio.

## Casos de uso

- Clasificación de documentos turcos: el modelo puede clasificar noticias, reseñas o tickets de soporte en categorías predefinidas mediante fine-tuning de la cabeza de clasificación, aprovechando su preentrenamiento específico en turco.
- Question answering extractivo sobre documentación: con 8.192 tokens de contexto puede localizar respuestas dentro de contratos, manuales o artículos largos, una tarea en la que la model card reporta un F1 de 69,71.
- Búsqueda semántica y retrieval en turco: los embeddings del encoder permiten indexar y recuperar documentos por similitud semántica, incluyendo pasajes largos que no caben en encoders de 512 tokens.
- Relleno y corrección de texto asistida: el pipeline fill-mask sirve para autocompletar o validar palabras en herramientas de edición y corrección ortográfica en turco.
- Inferencia de relación entre frases (NLI): útil para detectar duplicados, contradicciones o implicaciones entre pares de textos en pipelines de curación de datos.
- Clasificación de documentos largos sin truncamiento: tareas como análisis de contratos o informes completos que requieren contexto extendido, donde la atención local-global mantiene un coste manejable.
- Procesamiento de código en inglés: representación y recuperación de fragmentos de código con comentarios en inglés, según la composición del corpus de entrenamiento.

## Benchmarks y rendimiento

La model card reporta la evaluación sobre TabiBench, un benchmark de 28 datasets y 8 categorías de tarea. Los datos concretos disponibles son:

| Metrica | Valor |
|---|---|
| Puntuación media total en TabiBench | 77,58 |
| Mejora frente al mejor modelo turco anterior | +1,62 puntos |
| Question answering (F1) | 69,71 |

El resto de resultados por tarea y la comparación detallada con modelos similares no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB de pesos más activaciones; en la práctica cabe con holgura en cualquier GPU con 4-8 GB.
- GPU recomendadas: H100 o A100 para entrenamiento y fine-tuning a gran escala; para inferencia basta una RTX 4090, RTX 3090 o incluso GPUs consumer más modestas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; en CPU también es viable para lotes pequeños.
- Opciones de despliegue: `transformers` (v4.48.0 o superior) con `AutoModelForMaskedLM` y el pipeline `fill-mask`; Flash Attention 2 se recomienda si la GPU lo soporta. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabiBERT | 149,5 M | 8.192 | 77,58 de media en TabiBench; F1 69,71 en QA | Apache 2.0 | Hugging Face (original y espejo) |
| ModernBERT-base | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |
| Mejor modelo turco previo (sin identificar) | No disponible | No disponible | 1,62 puntos por debajo de TabiBERT en TabiBench | No disponible | No disponible |

La model card indica que TabiBERT supera a todos los baselines monolingües en turco de la evaluación, pero no detalla los nombres ni las cifras de los modelos comparados, por lo que la comparativa completa no está disponible.

## Limitaciones y advertencias

- Es un modelo encoder-only de tipo MLM: no genera texto de forma autoregresiva y no debe usarse como chatbot ni como agente.
- Riesgo de alucinación en tareas de fill-mask y QA: las predicciones de tokens enmascarados pueden ser plausibles pero incorrectas, especialmente fuera de dominio.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Discrepancia en la documentación sobre el volumen de entrenamiento (1 billón frente a 86.000 millones de tokens), lo que dificulta evaluar la escala real del preentrenamiento.
- El repositorio `turkishai/TabiBERT` es un espejo comunitario sin descargas ni likes registrados; para citas y soporte debe usarse el repositorio original `boun-tabilab/TabiBERT`.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; no impone restricciones adicionales conocidas.
- No se documentan sesgos específicos del modelo ni evaluaciones de seguridad; conviene validar en producción con datos propios.
- El contexto de 8.192 tokens se obtuvo extendiendo desde 1.024; el rendimiento en los extremos del contexto no está cuantificado en la información disponible.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/turkishai/TabiBERT
- Repositorio original: https://huggingface.co/boun-tabilab/TabiBERT
- Paper (arXiv): https://arxiv.org/abs/2512.23065
- Código en GitHub: https://github.com/boun-tabi-LMG/Tabibert
- Colección TabiBench: https://huggingface.co/collections/boun-tabilab/tabibench
- TABILAB: https://tabilab.cmpe.bogazici.edu.tr/
- VNGRS: https://vngrs.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
