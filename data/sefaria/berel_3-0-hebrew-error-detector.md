# Sefaria/BEREL_3.0-hebrew-error-detector

## Resumen

BEREL 3.0 Hebrew error detector es un modelo de clasificación de tokens (token classification) desarrollado por Sefaria que identifica palabras probablemente erroneas en textos hebreos rabinicos digitalizados. Se trata de un fine-tuning del modelo base dicta-il/BEREL_3.0, un BERT hebreo, y está especializado en detectar daños de OCR, erratas tipográficas, palabras unidas o separadas incorrectamente y caracteres espurios. Su propósito es doble: señalar a los editores dónde empezar la corrección y estimar la calidad global de una edición digital.

El modelo resuelve un problema concreto de Sefaria, que alberga miles de textos hebreos, muchos digitalizados mediante OCR con calidad variable. Con 183,7 millones de parámetros y una ventana de contexto de 510 word pieces, el detector se entrena sobre el histórico real de ediciones de la plataforma, lo que le permite aprender de correcciones humanas verificadas. Es relevante porque automatiza la priorización de la revisión editorial y permite filtrar ediciones defectuosas antes de procesos posteriores como la traducción automática.

La licencia Apache 2.0 y su integración en el ecosistema transformers lo hacen fácilmente desplegable en pipelines de procesamiento de texto hebreo. No obstante, está diseñado específicamente para obras post-bíblicas (Talmud, midrash, comentarios, códigos, responsa) y no es adecuado para Tanaj, Targum ni textos con ortografía manuscrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), fine-tuned para token classification |
| Parametros totales | 183.756.290 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 510 word pieces |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he), incluyendo hebreo rabinico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en BEREL 3.0, un encoder BERT adaptado al hebreo, y se entrena con `AutoModelForTokenClassification` con dos etiquetas (`ok`, `error`), asignando la etiqueta al primer word piece de cada palabra. La función de pérdida es entropía cruzada con la clase de error ponderada 10 veces, learning rate de 3e-5, batch de 64 y 3 épocas sobre 120.000 fragmentos de hasta 512 word pieces, en bf16 sobre una A100.

Los datos de entrenamiento provienen de aproximadamente 1,05 millones de ediciones reales del historico de Sefaria, reconstruidas en pares antes/después y clasificadas por reglas en cuatro tipos: erratas (precisión verificada 0,88), espaciado (0,94), OCR (0,76) y basura (2 de 2). Se generaron 22.553 ventanas divididas en 20.059/1.021/1.473 para train/validación/test por (versión, libro). Además, se corrigieron las etiquetas con cuatro detectores entrenados sobre subconjuntos disjuntos y validación por LLMs (GPT-6 Luna, Claude Sonnet 5.5, Gemini 3.8 Flash), reetiquetando 8.810 palabras como errores. Se añadieron 60.000 ventanas con errores sintéticos inyectados según las estadísticas de confusión de las correcciones reales (sustituciones visuales como ר→ד, ס→ם, ו→י, כ→ב), mezcladas al 50% del peso de las ventanas reales. Cada ventana real se empareja con su versión corregida para evitar que el modelo aprenda que todo pasaje contiene errores.

## Capacidades

- Detección de errores a nivel de palabra en textos hebreos rabinicos: erratas, problemas de espaciado, daño de OCR y caracteres espurios.
- Clasificación binaria por token (`ok` / `error`) con puntuaciones de probabilidad.
- Procesamiento de contexto amplio: ventanas de hasta 510 word pieces que incluyen segmentos vecinos.
- Estimación de la tasa de error de una edición digital a partir de la proporción de palabras marcadas.
- Funcionamiento sobre texto post-bíblico: Talmud, midrash, comentarios, códigos, responsa y literatura rabinica posterior.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador puro de tokens.

## Casos de uso

- Priorización de revisión editorial: el detector marca las palabras sospechosas de un texto para que los editores de Sefaria empiecen la corrección por los puntos de mayor probabilidad de error, reduciendo el tiempo de proofreading.
- Evaluación de calidad de ediciones digitales: calculando el porcentaje de palabras marcadas en una versión, se puede estimar su tasa de error (aproximadamente 0,6% en texto editado y 0,27% en texto no editado) y decidir qué versiones necesitan corrección antes de procesos posteriores.
- Filtrado previo a traducción automática: las ediciones con alta proporción de errores detectados se pueden excluir o corregir antes de pasarlas por sistemas de traducción, evitando propagar errores al texto traducido.
- Control de calidad en pipelines de OCR: tras digitalizar una edición impresa, el detector señala palabras con daño típico de OCR (confusiones visuales de letras, uniones y separaciones), permitiendo correcciones automatizadas o semiautomatizadas.
- Auditoría de corpus para investigación: investigadores que trabajan con corpus hebreos pueden usar el modelo para caracterizar la calidad textual de las fuentes y documentar las tasas de error de sus datasets.
- Detección de errores no corregidos: el modelo encuentra errores que ningún editor había señalado (recall de 0,87 en errores no corregidos detectados por los jueces), útil para descubrir problemas latentes en textos que se consideraban limpios.
- Normalización de texto antes de análisis lingüístico: separar palabras unidas o corregir caracteres espurios mejora la tokenización y el análisis morfológico posterior.

## Benchmarks y rendimiento

Resultados a nivel de palabra, clase error, sobre el conjunto de test (590.782 palabras de segmentos editados). Umbrales elegidos en validación y aplicados a test.

| Etiquetas de test | Errores | PR-AUC de este modelo | F1 | Mismo setup entrenado solo con etiquetas de editores, PR-AUC | F1 |
|---|---|---|---|---|---|
| Correcciones de editores más errores juzgados | 4.273 | 0,746 | 0,725 | 0,647 | 0,648 |
| Solo correcciones de editores (palabras juzgadas excluidas) | 2.077 | 0,534 | 0,564 | 0,497 | 0,550 |

Con las etiquetas corregidas, a un umbral de 0,536, el modelo acierta el 70% de las veces que marca una palabra y encuentra el 75% de los errores (todas las palabras, contexto incluido). Recall por tipo: espaciado 0,85, errata 0,51, OCR 0,47, errores no corregidos encontrados por los jueces 0,87. Como referencia, marcar palabras no vistas en el texto de entrenamiento corregido obtiene PR-AUC 0,019, y marcar palabras que BEREL 3.0 considera improbables (masked-LM) obtiene 0,014, ambos sobre las etiquetas originales.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 183,7 millones de parámetros, en precisión completa (fp32) requiere aproximadamente 0,75 GB de VRAM; en bf16/fp16, unos 0,4 GB; en cuantización de 8 bits, alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente. Funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 e incluso GPUs de gama baja.
- Cabe holgadamente en cualquier GPU de consumo actual; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (nativo), vLLM (soporte de modelos de clasificación limitado), TGI, ONNX Runtime, y llama.cpp no aplica (no es un modelo generativo). Para clasificación de tokens, la vía más directa es transformers con `AutoModelForTokenClassification`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sefaria/BEREL_3.0-hebrew-error-detector | 183,7 M | 510 word pieces | Detección de errores en hebreo rabinico | Apache 2.0 | Hugging Face |
| dicta-il/BEREL_3.0 (modelo base) | no disponible | no disponible | Modelo de lenguaje hebreo (masked LM) | no disponible | Hugging Face |
| Modelos de corrección ortográfica hebrea genéricos | no disponible | no disponible | Corrección ortográfica | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas específicas de detección de errores en hebreo rabinico en la información proporcionada.

## Limitaciones y advertencias

- No es adecuado para Tanaj, Targum ni textos con ortografía manuscrita; su entrenamiento se limita a obras post-bíblicas.
- El uso para estimar la calidad de una versión completa está aún en validación según la model card.
- Riesgo de falsos positivos: el modelo marca palabras que considera erróneas aunque el texto sea correcto, especialmente en ortografías o convenciones poco representadas en el entrenamiento.
- El recall varía por tipo de error: alto para espaciado (0,85) y errores no corregidos (0,87), pero moderado para erratas (0,51) y OCR (0,47).
- Sesgo hacia las convenciones editoriales de Sefaria: se excluyeron del entrenamiento sustituciones de palabras (variantes de lectura), adiciones/eliminaciones, ediciones solo vocálicas, citas, formato y el Talmud de Jerusalén.
- La corrección de etiquetas mediante LLMs introduce dependencia de esos sistemas; aunque la validación con etiquetas manuales fue alta (24 de 26), no es infalible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base BEREL_3.0 puede tener sus propias condiciones que conviene verificar.
- No es un modelo generativo: no produce texto corregido, solo etiquetas por palabra; la corrección debe implementarse aparte.

## Enlaces

- Hugging Face: https://huggingface.co/Sefaria/BEREL_3.0-hebrew-error-detector
- Modelo base: https://huggingface.co/dicta-il/BEREL_3.0
- Sefaria: https://www.sefaria.org
- Paper de referencia (arxiv:2208.01875): https://arxiv.org/abs/2208.01875
