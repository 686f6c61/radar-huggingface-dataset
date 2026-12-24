# NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123

## Resumen

El modelo `ministral3-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123` es un ajuste fino completo (full fine-tuning) del modelo base `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, publicado por el usuario NexaNLP en Hugging Face. Está especializado en una tarea de clasificación de relaciones (cross-encoder para relation extraction, CrossRE) sobre el subconjunto temático de noticias y política del dataset `fahmidiqbal/crossre_without_instructions_news-politics`, entrenado sin prefijo de instrucciones y con la semilla 123.

El modelo cuenta con 3.429.021.696 parámetros según los metadatos del Hub y un tamaño de repositorio de 6,9 GB, lo que corresponde a pesos en precisión BF16. Se trata de un artefacto de investigación muy específico, orientado a la evaluación de clasificación de relaciones en el dominio news-politics, no a un asistente conversacional general.

Su relevancia es limitada y acotada: es un checkpoint experimental de una serie de condiciones de evaluación, sin descargas ni interacciones registradas en el momento de la consulta, y sin model card extendida más allá de una descripción mínima del proceso de ajuste. Se publica como referencia reproducible para experimentos de clasificación con encoders basados en Ministral 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Ministral 3 (familia Mistral), ajustado como cabeza de clasificación |
| Parametros totales | 3.429.021.696 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card remite a la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, una variante text-only de Ministral 3 de 3B parámetros en BF16. Sobre esa base se ha realizado un ajuste fino completo (`full fine-tuning`) orientado a una tarea de clasificación de relaciones, con una cabeza de clasificación (`classification-head`) y el modo `without_instruction_cls`, es decir, entrenado sin el prefijo de instrucciones tipo `Sentence:` que aparece en otras variantes del dataset CrossRE.

Los datos de entrenamiento provienen del subconjunto `fahmidiqbal/crossre_without_instructions_news-politics`, centrado en noticias y política, y el ajuste se ejecutó con semilla 123. La model card indica que se han guardado las diez condiciones de evaluación en el directorio `evaluation/`. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de alineación adicionales (RLHF, DPO). No se documentan innovaciones técnicas específicas más allá del procedimiento estándar de full fine-tuning supervisado.

## Capacidades

- Clasificación de relaciones (relation extraction) en el dominio news-politics, con entrada sin prefijo de instrucciones.
- Ajuste fino completo sobre el backbone de Ministral 3 (3B) con cabeza de clasificación dedicada.
- Evaluación reproducible: el repositorio incluye las diez condiciones de evaluación guardadas.
- No hay evidencia en la información disponible de soporte de tool calling, function calling ni agentes.
- No hay evidencia de capacidades multimodales, vision, audio ni modo de razonamiento extendido (etiquetas think) en esta variante.
- Soporte multilingüe: no disponible.

## Casos de uso

- **Clasificación de relaciones en noticias políticas**: el modelo toma pares de entidades y un contexto textual y devuelve la etiqueta de relación, útil para construir grafos de conocimiento político a partir de cables y artículos.
- **Evaluación reproducible de CrossRE**: la inclusión de las diez condiciones de evaluación en `evaluation/` permite comparar directamente el efecto de entrenar sin prefijo de instrucciones y con semilla fija frente a variantes con instrucciones.
- **Pipeline de extracción de información en un dominio concreto**: al estar entrenado solo sobre news-politics, es adecuado para desplegar en sistemas de análisis de medios especializados que procesan corpus del mismo dominio.
- **Línea base experimental para investigadores**: sirve como baseline con semilla documentada (123) en experimentos de fine-tuning de clasificadores sobre modelos Ministral 3 de 3B.
- **Generación de datasets etiquetados**: se puede usar como anotador automático para pre-etiquetar relaciones en textos periodísticos antes de revisión humana.
- **Pruebas de sensibilidad a semilla y formato**: al ser un checkpoint con seed y condición de entrenamiento explícitas, es adecuado para estudios de ablación sobre prompt y formato de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 3.429.021.696 parámetros, en BF16 se requieren aproximadamente 6,8 GB solo para pesos, más overhead de activaciones y contexto (estimación orientativa; no documentada por el autor).
- **Cuantización**: en int8 bajaría a unos 3,4 GB y en int4 a unos 1,7 GB (estimaciones, no publicadas ni verificadas para este checkpoint).
- **GPU recomendadas**: modelos con al menos 8-16 GB de VRAM para BF16; A10, L4, RTX 4080/4090 o superiores son candidatos razonables.
- **GPU de consumo**: es plausible que quepa en GPUs de consumo de gama alta (RTX 4090, RTX 3090) en BF16, y en GPUs de 8-12 GB con cuantización; no se confirma en la información disponible.
- **Opciones de despliegue**: no documentadas por el autor; el formato safetensors permite usar bibliotecas estándar de transformers. Para clasificación de secuencias habría que cargar la cabeza correspondiente del checkpoint.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados ni referencias a modelos comparables; el único punto de referencia explícito es el modelo base `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, del que este checkpoint es un fine-tuning.

## Limitaciones y advertencias

- **Dominio muy restringido**: el ajuste se limita al subconjunto news-politics del dataset CrossRE; el rendimiento fuera de ese dominio no está garantizado ni documentado.
- **Licencia sin especificar**: la model card indica que se siga la licencia del modelo base (`Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`). No se proporciona aquí el texto de esa licencia, por lo que conviene verificarla antes de cualquier uso comercial.
- **Idiomas no documentados**: no se listan idiomas soportados; el dataset de CrossRE y el entrenamiento podrían limitar el uso a inglés u otros idiomas concretos no indicados.
- **Contexto no documentado**: no se especifica la longitud máxima de contexto de esta variante.
- **Checkpoint experimental**: sin descargas ni likes; se trata de un artefacto de investigación reproducible (seed 123, condiciones guardadas) más que de un modelo listo para producción.
- **Riesgo de alucinación**: al ser un clasificador con cabeza supervisada, el riesgo se traslada a errores de etiquetado y sesgos del dataset de entrenamiento; no se documentan análisis de sesgo.
- **Formato de entrada**: el modelo se entrenó "without-instruction" y sin prefijo `Sentence:`; usarlo con prompts con instrucciones puede degradar el rendimiento.

## Enlaces

- [Hugging Face: NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123](https://huggingface.co/NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123)
- Modelo base: [Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly](https://huggingface.co/Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly)
- Dataset: [fahmidiqbal/crossre_without_instructions_news-politics](https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics)
