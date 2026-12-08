# scronkfinkle/gemma-4-31b-it-sparrow

## Resumen

Gemma 4 31B IT Sparrow es una variante "decensored" (también etiquetada como abliterated o uncensored) del modelo multimodal google/gemma-4-31b-it, desarrollada por el usuario scronkfinkle. Se ha generado aplicando la herramienta Heretic v2.2.0.dev0 con un plugin de método propio denominado SPARROW, cuyo objetivo es eliminar los mecanismos de rechazo (refusals) del modelo original sin reentrenar desde cero. El resultado es un modelo de 31.273.086.512 parámetros (31B densos) que conserva la arquitectura y capacidades del Gemma 4 original, pero con una tasa de rechazo drásticamente reducida según el autor (3/200 frente a 199/200 del modelo base) y una divergencia KL de 0.0041, lo que indica que la distribución de salida se mantiene muy próxima a la del original.

El modelo base, Gemma 4 31B, pertenece a la familia Gemma 4 de Google DeepMind, publicada bajo licencia Apache 2.0. Es un transformer denso de 30.7B parámetros (31.27B totales contando el codificador de visión de ~550M), con 60 capas, ventana de contexto de 256K tokens, vocabulario de 262K y soporte multimodal de texto e imagen. Emplea una atención híbrida que intercala atención local de ventana deslizante (1024 tokens) con atención global, usando claves y valores unificados y Proportional RoPE (p-RoPE) en las capas globales para optimizar memoria en contextos largos.

La relevancia de esta ficha radica en que documenta una modificación de pesos de un modelo frontera de Google, con implicaciones tanto técnicas (el método de ablación y su impacto medido en KL) como prácticas (usos donde los filtros del modelo original resultan limitantes). Es importante subrayar que el modelo conserva la licencia Apache 2.0 declarada, pero la model card enlaza a la licencia específica de Gemma 4 de Google, lo que introduce ambigüedad sobre los términos aplicables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + global), codificador de visión |
| Parámetros totales | 31.273.086.512 (31B densos; 30.7B del LLM + ~550M del codificador de visión) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Más de 140 idiomas (según el modelo base Gemma 4) |
| Licencia | Apache 2.0 (con enlace a la licencia específica de Gemma 4) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 31B Dense: 60 capas, vocabulario de 262K tokens, ventana de atención local deslizante de 1024 tokens intercalada con capas de atención global, y un codificador de visión de aproximadamente 550M de parámetros que procesa imágenes con soporte de relación de aspecto y resolución variable. Las capas globales emplean claves y valores unificados junto con Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. El modelo base fue entrenado por Google DeepMind e incluye modos de razonamiento configurables (thinking modes), soporte nativo del rol `system` y function calling nativo.

Sobre esta base, el autor aplicó Heretic v2.2.0.dev0 con un plugin de método personalizado (SPARROW). Heretic es una herramienta de ablación de direcciones que modifica los pesos para suprimir comportamientos de rechazo, típicamente identificando y eliminando direcciones en el espacio de activaciones asociadas a respuestas de negación. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO en el proceso original de Google. El autor reporta una divergencia KL de 0.0041 respecto al modelo original, lo que sugiere que la modificación de pesos es relativamente contenida. No se detalla el proceso de calibración ni el conjunto de datos usado para medir rechazos, más allá de la mención de un juez automático y de la eliminación de la palabra "Disclaimer" en la detección por palabras clave.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (thinking modes), heredados del modelo base.
- Comprensión de imágenes (image-text-to-text) con soporte de relación de aspecto y resolución variable.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma, según la model card del modelo base.
- Soporte nativo de function calling / tool calling.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingües en más de 140 idiomas.
- Supresión de rechazos: el autor reporta 3/200 rechazos frente a 199/200 del modelo original, lo que habilita respuestas ante peticiones que el modelo base declinaría.
- No se menciona soporte de audio en la variante de 31B (el audio está limitado a E2B, E4B y 12B en la familia Gemma 4).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo y comparar sus respuestas con las del modelo original, usando la métrica de rechazos y la divergencia KL reportadas como referencia cuantitativa.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles (violencia, conflicto, contenido adulto) donde los filtros del modelo base interrumpirían la generación; el contexto de 256K permite mantener coherencia en obras largas.
- Análisis de contenido sensible para moderación: procesar y clasificar textos potencialmente dañinos en pipelines de moderación, donde un modelo que se niega a reproducir el contenido a analizar resulta contraproducente.
- Red teaming y evaluación de robustez: generar ataques y prompts adversarios para probar sistemas de defensa, aprovechando la baja tasa de rechazo para obtener respuestas que sirvan de base a pruebas de seguridad.
- Asistencia en investigación académica sobre sesgos: analizar cómo un modelo sin ablación de rechazos responde a consultas sobre temas controvertidos, comparando con el modelo base para aislar el efecto de los filtros.
- Procesamiento multimodal de documentos: extracción y descripción de información a partir de imágenes y texto combinados (capturas, diagramas, documentos escaneados) gracias al codificador de visión y al contexto de 256K tokens.
- Agentes autónomos con tool calling: integración en flujos multi-paso donde el modelo debe invocar funciones y mantener el rol `system` de forma estructurada, con la ventaja de no bloquear pasos por rechazos.

## Benchmarks y rendimiento

El autor solo publica dos métricas comparativas frente al modelo original:

| Métrica | Este modelo | Modelo original (google/gemma-4-31b-it) |
|---|---|---|
| Rechazos (juez automático) | 3/200 | 199/200 |
| Divergencia KL | 0.0041 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta variante. El autor advierte que la detección por palabras clave se vio afectada por la salida recurrente de "Disclaimer" en el modelo base, por lo que eliminó esa palabra de la medición.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (BF16) el modelo de 31B requiere aproximadamente 62 GB de VRAM solo para los pesos, más memoria para el contexto KV; el tamaño del repo (62.6 GB) es coherente con pesos en BF16. Con cuantización de 8 bits se estiman ~32 GB, y en 4 bits ~16-18 GB, aunque no se confirman cuantizaciones publicadas para esta variante.
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o configuraciones multi-GPU (2× A100 40GB). Para cuantización 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) podría alojar los pesos, con margen limitado para contexto largo.
- ¿Cabe en GPU de consumo? Sí, en cuantización de 4 bits en GPUs de 24 GB, aunque el contexto de 256K requerirá gestión cuidadosa de la memoria KV (p-RoPE y KV unificados ayudan, pero el coste sigue siendo elevado).
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`); para vLLM, llama.cpp, Ollama o TGI no se confirma compatibilidad en la información disponible, aunque al ser safetensors de transformers es probable que requiera conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-31b-it-sparrow (este) | 31.27B densos | 256K | Texto + imagen | Apache 2.0 (con enlace a licencia Gemma 4) | Variante decensored con 3/200 rechazos |
| google/gemma-4-31b-it | 30.7B densos (+550M visión) | 256K | Texto + imagen | Apache 2.0 / licencia Gemma 4 | Modelo base con 199/200 rechazos |
| Gemma 4 26B A4B | 26B totales, 4B activos (MoE) | 256K | Texto + imagen | Apache 2.0 / licencia Gemma 4 | Alternativa MoE de la misma familia, menor coste de inferencia |
| Gemma 4 12B Unified | 11.95B | 256K | Texto + imagen + audio | Apache 2.0 / licencia Gemma 4 | Arquitectura sin codificadores, más ligera |

No se dispone de datos de benchmarks comparativos de rendimiento general entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o sexualmente explícito sin filtros; no es adecuado para aplicaciones de cara al público sin moderación externa.
- La divergencia KL de 0.0041, aunque baja, indica que la distribución de salida difiere del original; puede haber degradación sutil en tareas de razonamiento o precisión factual no medida por el autor.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad para esta variante; la modificación de pesos puede afectar a la calibración.
- La licencia es ambigua: la model card declara Apache 2.0 pero enlaza a la licencia específica de Gemma 4 de Google, que puede imponer restricciones adicionales al uso comercial; conviene verificar los términos antes de desplegar en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni auditoría independiente de los resultados reportados.
- No se dispone de información sobre idiomas específicos más allá de la herencia del modelo base (140+ idiomas), ni sobre el impacto de la ablación en el rendimiento multilingüe.
- El contexto de 256K requiere hardware considerable; en cuantización agresiva la calidad puede degradarse de forma no documentada.
- El método SPARROW es un plugin personalizado no publicado en detalle; la reproducibilidad del proceso de decensoring no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scronkfinkle/gemma-4-31b-it-sparrow
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Heretic (herramienta de decensoring): https://heretic-project.org
