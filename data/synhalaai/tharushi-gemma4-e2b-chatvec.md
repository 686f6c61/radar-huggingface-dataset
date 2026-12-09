# SynhalaAI/Tharushi-Gemma4-E2B-ChatVec

## Resumen

Tharushi-Gemma4-E2B-ChatVec es un ajuste fino (fine-tune) del modelo Gemma 4 E2B instructivo de Google, publicado por el usuario SynhalaAI en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar entradas que combinan imagen y texto y generar respuestas textuales. El ajuste se ha realizado sobre la versión cuantizada en 4 bits de Unsloth del modelo base, lo que sugiere un entrenamiento con técnicas de bajo rango (LoRA/QLoRA) orientadas a eficiencia computacional.

El modelo declara soporte para inglés (en) y cingalés (si), lo que apunta a un caso de uso de adaptación lingüística para la comunidad de Sri Lanka. Con aproximadamente 5.120 millones de parámetros totales y un tamaño de repositorio de 10,3 GB, se sitúa en la gama media de modelos multimodales, apto para despliegue en hardware de una sola GPU de gama alta o incluso consumer con cuantización adicional.

La relevancia de esta ficha radica en que se trata de un modelo derivado de una familia reciente (Gemma 4) con muy poca documentación pública: el repositorio está restringido (gated), no declara licencia explícita y no publica resultados de benchmarks. Por tanto, esta ficha recoge únicamente los datos verificables del repositorio y marca como "no disponible" todo aquello que no se puede confirmar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Gemma 4 E2B |
| Parametros totales | 5.123.178.051 (~5,12 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base se distribuye en 4 bits (bnb-4bit); el repositorio publica safetensors. Otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) y cingalés (si) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4 E2B, un modelo multimodal de la familia Gemma de Google que procesa entradas de imagen y texto. El ajuste fino se ha realizado sobre `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una versión del modelo instructivo cuantizada en 4 bits y optimizada por Unsloth para entrenamiento eficiente. Esto implica que el fine-tune probablemente se ejecutó con QLoRA o una técnica equivalente de adaptación de bajo rango sobre los pesos cuantizados, aunque el repositorio no documenta el procedimiento exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas específicas del ajuste (como decodificación especulativa o atención lineal). El tag `conversational` indica que el modelo está orientado a diálogo multi-turno, y el sufijo "ChatVec" del nombre sugiere un ajuste orientado a conversación, aunque no se detalla su significado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo instructivo base.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que permite responder preguntas sobre imágenes.
- Soporte multilingüe declarado para inglés y cingalés.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructura de inferencia gestionada.
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido (thinking mode).
- No se documentan capacidades de audio.

## Casos de uso

- Asistencia conversacional en cingalés: el modelo puede mantener diálogos multi-turno en cingalés e inglés, útil para aplicaciones de atención al ciudadano o soporte local en Sri Lanka, aprovechando su adaptación lingüística específica.
- Descripción y análisis de imágenes en entornos educativos: al ser image-text-to-text, puede generar descripciones o responder preguntas sobre material visual, adecuado para herramientas de accesibilidad o tutoría.
- Prototipado rápido de asistentes multimodales: su tamaño (~5,12 mil millones de parámetros) y formato safetensors permiten cargarlo con transformers en una sola GPU, lo que lo hace útil para validar ideas antes de escalar a modelos mayores.
- Traducción asistida inglés-cingalés en contextos de documentación: aunque no es un modelo de traducción dedicado, su bilingüismo declarado permite usarlo como apoyo en flujos de localización.
- Investigación en ajuste fino multilingüe: sirve como caso de estudio de fine-tuning QLoRA sobre Gemma 4 con un idioma de bajos recursos, útil para investigadores que replican metodologías.
- Despliegue en endpoints gestionados: gracias al tag `endpoints_compatible`, puede integrarse en plataformas de inferencia como Hugging Face Inference Endpoints para demos o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~5,12 mil millones de parámetros en precisión completa (fp16/bf16) se requieren aproximadamente 10-11 GB solo para pesos; en cuantización de 4 bits, en torno a 3-4 GB para pesos, más overhead de activaciones y del codificador visual.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para despliegue en fp16 con margen; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 sin problema.
- Cabe en GPU consumer: sí, en RTX 4090/3090 en fp16, y en GPUs de 8-12 GB si se aplica cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repositorio). vLLM no está confirmado para esta arquitectura multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tharushi-Gemma4-E2B-ChatVec | ~5,12 mil M | no disponible | Sí (imagen-texto) | en, si | no disponible | Gated |
| Gemma 4 E2B (base) | ~5 mil M (familia E2B) | no disponible | Sí | multilingüe (familia Gemma) | Términos de Gemma (no verificados aquí) | Público |
| Modelos multimodales de ~5-7 mil M (p. ej., familia Qwen-VL pequeña) | ~5-7 mil M | variable | Sí | multilingüe | variable | Público |

La comparación cuantitativa de rendimiento no está disponible porque el repositorio no publica benchmarks. La principal diferencia frente al modelo base es el ajuste lingüístico hacia el cingalés y el formato conversacional.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; además, al derivar de Gemma, probablemente hereda los términos de uso de Google, que deben verificarse en el repositorio base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede limitar la reproducibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que no se recomienda para producción sin evaluación propia.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de documentación sobre el dataset de ajuste.
- Cobertura idiomática limitada a inglés y cingalés; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- Documentación mínima: no se detalla el procedimiento de entrenamiento, los datos ni las hiperparámetros, lo que dificulta auditar sesgos o comportamientos.
- Al estar cuantizado en 4 bits en su base, puede haber pérdida de precisión respecto a la versión original en fp16.

## Enlaces

- Hugging Face: https://huggingface.co/SynhalaAI/Tharushi-Gemma4-E2B-ChatVec
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
