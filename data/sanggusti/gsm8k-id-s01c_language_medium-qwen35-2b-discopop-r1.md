# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1` es un checkpoint de ajuste fino publicado en Hugging Face por el usuario `sanggusti`. El identificador sugiere que parte de una base Qwen de la familia 3.5 de aproximadamente 2 000 millones de parámetros y que se ha entrenado sobre el conjunto GSM8K en su variante en indonesio (`gsm8k-id`), con una configuración experimental etiquetada como `s01c_language_medium` y un ajuste posterior mediante DPO (`discopop-r1`).

El modelo está etiquetado con `transformers`, `safetensors`, `qwen3_5_text`, `text-generation`, `trl` y `dpo`, lo que confirma que es un modelo de texto generativo afinado con TRL y optimización directa de preferencias. El repositorio ocupa 3,9 GB, un tamaño coherente con un modelo de ~2B en precisión bf16 o fp16 junto con posibles estados del optimizador o checkpoints intermedios.

La relevancia de esta ficha es limitada desde el punto de vista práctico: la model card está generada automáticamente y no contiene información sustantiva sobre datos de entrenamiento, hiperparámetros, licencia ni evaluación. Se trata, por tanto, de un artefacto de investigación sin documentar, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el identificador sugiere ~2B, dato no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible (el nombre del checkpoint apunta a indonesio, sin confirmar) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` indica que el modelo pertenece a la familia Qwen 3.5 en su variante solo texto, y el prefijo del identificador sugiere una base de 2 000 millones de parámetros. No obstante, la model card no aporta ninguna descripción de la arquitectura: no se detalla el número de capas, la dimensión oculta, el mecanismo de atención ni la ventana de contexto.

En cuanto al entrenamiento, las únicas pistas son los tags `trl` y `dpo`, que indican un ajuste con la librería TRL y una fase de optimización directa de preferencias. El nombre del repositorio (`gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1`) apunta a un experimento de ajuste sobre GSM8K en indonesio, probablemente orientado a razonamiento matemático en ese idioma. No hay información sobre número de tokens, composición del dataset, hiperparámetros, precisión de entrenamiento ni si hubo fases previas de SFT.

## Capacidades

- Generación de texto conversacional, según el tag `conversational`.
- Razonamiento matemático orientado a problemas de tipo GSM8K, inferido del nombre del checkpoint (no verificado con evaluaciones).
- Ajuste por preferencias mediante DPO, lo que en principio alinea las respuestas con un conjunto de preferencias no documentado.
- Soporte multilingüe: no disponible; el nombre sugiere foco en indonesio, pero no hay confirmación.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponibles (el tag `qwen3_5_text` indica solo texto).

## Casos de uso

- Experimentación académica con DPO sobre razonamiento matemático: el checkpoint sirve como referencia para reproducir o comparar ajustes de preferencias aplicados a un modelo base Qwen de ~2B sobre GSM8K en indonesio.
- Evaluación comparativa de checkpoints intermedios: al tratarse de un artefacto de investigación, es útil para medir el efecto de la fase DPO frente al modelo base en tareas de aritmética de varios pasos.
- Estudio de transferencia lingüística en matemáticas: si se confirma el foco en indonesio, permite analizar cómo se comporta un modelo pequeño ajustado en un idioma distinto del inglés en problemas GSM8K.
- Base para ajustes posteriores en dominios educativos: un modelo de ~2B con ajuste matemático puede servir de punto de partida para tutores de resolución de problemas, siempre que se valide su calidad antes.
- Prototipado en entornos con recursos limitados: por su tamaño reducido, puede ejecutarse en GPUs de consumo para pruebas de concepto, aunque la falta de licencia impide su uso comercial sin aclaración.
- Análisis de alineación y sesgos en modelos pequeños: útil para investigar cómo el DPO afecta la verbosidad, la corrección aritmética o la tendencia a alucinar en modelos de 2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa para un modelo de ~2B en bf16, se requieren aproximadamente 4-6 GB de VRAM; en cuantización de 8 bits, en torno a 2-3 GB; en 4 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones basadas en el tamaño sugerido por el identificador y no en datos publicados del repositorio.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin necesidad de paralelismo.
- Cabe en consumer GPU: probablemente sí, en tarjetas con 6 GB o más en bf16 y con 4 GB o más en cuantización de 4 bits, aunque no hay confirmación oficial.
- Opciones de despliegue: `transformers` (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados y dependerían de que se publiquen pesos en formatos compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1` | ~2B (no verificado) | No disponible | No disponible | Hugging Face | Checkpoint de investigación sin documentar |
| Qwen 2.5 1.5B Instruct | 1.5B | 32K (según documentación pública del modelo base) | Apache 2.0 (según documentación pública) | Hugging Face | Modelo base de referencia de tamaño similar |
| Qwen 2.5 3B Instruct | 3B | 32K (según documentación pública) | Apache 2.0 (según documentación pública) | Hugging Face | Alternativa de tamaño cercano con documentación completa |
| Gemma 2 2B Instruct | 2.6B | 8K (según documentación pública) | Términos de uso de Gemma | Hugging Face | Alternativa de tamaño similar con licencia propia |

La comparativa se basa en datos públicos de los modelos alternativos; para el modelo objeto de esta ficha no hay información verificable de parámetros, contexto ni licencia, por lo que la comparación es solo orientativa.

## Limitaciones y advertencias

- La model card está generada automáticamente y no contiene información sobre datos de entrenamiento, evaluación ni uso previsto.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue.
- No hay resultados de benchmarks publicados, por lo que no se puede afirmar su calidad en GSM8K ni en otras tareas.
- Al estar ajustado con DPO sobre un conjunto de preferencias no documentado, existe riesgo de sobreajuste a ese conjunto y de degradación en tareas generales.
- Riesgo de alucinación inherente a modelos de ~2B, especialmente en razonamiento matemático de varios pasos.
- El foco probable en indonesio puede implicar un rendimiento inferior en castellano u otros idiomas.
- No se confirma soporte de tool calling, agentes ni modo de razonamiento explícito.
- El repositorio ocupa 3,9 GB, lo que puede incluir checkpoints intermedios o estados del optimizador; conviene revisar los archivos antes de descargar.
- Sin información sobre sesgos, toxicidad ni filtros de seguridad aplicados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r1
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental mencionada: https://mlco2.github.io/impact#compute
