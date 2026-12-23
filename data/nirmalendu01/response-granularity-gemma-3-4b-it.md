# nirmalendu01/response-granularity-gemma-3-4b-it

## Resumen

`nirmalendu01/response-granularity-gemma-3-4b-it` es un conjunto de adaptadores LoRA entrenados mediante DPO (Direct Preference Optimization) sobre el modelo base `google/gemma-3-4b-it`. El autor lo desarrolla como parte de un proyecto de interpretabilidad orientado a controlar la granularidad de las respuestas del modelo (nivel de detalle de las contestaciones) mediante preferencias. Se publican cuatro variantes de adaptador (etiquetadas M1 a M4) con rango LoRA r=16, entrenadas con DPO de tipo sigmoide (β=0.1) sobre 10.464 pares de preferencia y 327 pasos de entrenamiento.

El repositorio está marcado como **archivado** por el propio autor: el trabajo se rehízo desde el checkpoint preentrenado con SFT de parámetros completos (sin DPO), publicado en `nirmalendu01/response-granularity-gemma-3-4b-pt`. Por tanto, estos adaptadores deben considerarse un artefacto histórico de experimentación, no una versión recomendada para producción. El tamaño del repositorio es de aproximadamente 0,5 GB, coherente con adaptadores LoRA sobre un modelo de 4B.

Su relevancia es principalmente metodológica: muestra cómo aplicar DPO con PEFT para modificar un atributo estilístico concreto (granularidad de respuesta) sobre un modelo instruct de 4B, e incluye el dataset de preferencias y el código del experimento de forma abierta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base: google/gemma-3-4b-it) |
| Parametros totales | No disponible (adaptador LoRA con r=16; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (los adaptadores se cargan sobre el base en bfloat16; cuantización del base no especificada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA; subcarpetas M1–M4) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino adaptadores LoRA de rango 16 acoplados al modelo base `google/gemma-3-4b-it`, que es un transformer decoder-only multimodal (el código de carga usa `AutoModelForImageTextToText`, lo que refleja la naturaleza imagen-texto del base). El entrenamiento se realizó con DPO de variante sigmoide y β=0.1 sobre 10.464 pares de preferencia, durante 327 pasos, generando cuatro variantes de adaptador (M1–M4) que presumiblemente corresponden a distintos niveles o configuraciones de granularidad de respuesta.

El dataset de preferencias está publicado como `nirmalendu01/response-granularity-dpo` y el código del experimento en el repositorio `llm_persona_interp` (rama `poc`). La innovación técnica no reside en la arquitectura, sino en el objetivo de interpretabilidad: usar DPO para inducir un cambio controlado y medible en la granularidad de las respuestas. El autor indica que esta ejecución quedó archivada y fue sustituida por un SFT de parámetros completos desde el checkpoint preentrenado, sin DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Control de granularidad de respuesta (nivel de detalle) mediante los adaptadores DPO, que es el propósito declarado del experimento.
- Capacidades multimodales potenciales heredadas del base Gemma 3 (el código de carga usa `AutoModelForImageTextToText`), aunque no se documentan en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del base, no documentado aquí).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking, visión o audio: no documentado en esta ficha; el base Gemma 3 es multimodal, pero el adaptador no declara capacidades específicas.

## Casos de uso

- Investigación en interpretabilidad: usar los adaptadores M1–M4 para estudiar cómo DPO modifica la granularidad de las respuestas y comparar el comportamiento entre variantes con el mismo base.
- Experimentos de control de estilo: ajustar el nivel de detalle de las respuestas de Gemma 3-4B-it en tareas de generación, evaluando el efecto de cada adaptador sobre la longitud y densidad informativa.
- Reproducción académica: replicar el pipeline DPO + LoRA con el dataset `response-granularity-dpo` para validar metodologías de preferencia sobre modelos de 4B.
- Evaluación comparativa de métodos: contrastar DPO con LoRA frente al SFT de parámetros completos publicado en `response-granularity-gemma-3-4b-pt` para medir qué enfoque controla mejor la granularidad.
- Docencia y formación: servir como ejemplo práctico de carga de adaptadores PEFT con `PeftModel.from_pretrained` y subcarpetas por variante (M3 en el ejemplo de la model card).
- Prototipado de asistentes con control de verbosidad: en entornos de investigación, usar un adaptador para forzar respuestas más concisas o más detalladas según la necesidad, siempre con el caveat de que el repositorio está archivado.
- Generación de datasets de preferencia: emplear las variantes para producir pares de respuestas con distinta granularidad y ampliar el dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA (r=16) añade una sobrecarga mínima; el requisito real lo marca el modelo base Gemma 3-4B-it. En bfloat16, el base ocupa aproximadamente 8 GB de pesos, por lo que se recomienda al menos 10–12 GB de VRAM para inferencia con overhead de activaciones.
- GPU recomendadas: A100, H100 o L40S para servir el base con holgura; RTX 4090 (24 GB) para inferencia cómoda en bfloat16.
- GPU de consumo: cabe en GPUs consumer de 16 GB o más (RTX 4080, RTX 4090) en bfloat16; en GPUs de 8–12 GB sería necesario cuantizar el base (no documentado para este adaptador).
- Opciones de despliegue: carga vía PEFT + Transformers (`PeftModel.from_pretrained` con `subfolder="M3"`, como en el ejemplo de la model card). El despliegue con vLLM, llama.cpp, Ollama o TGI no está documentado para estos adaptadores; requeriría fusionar el LoRA con el base o usar soporte de adaptadores del servidor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| nirmalendu01/response-granularity-gemma-3-4b-it | LoRA r=16 sobre base 4B | No disponible | DPO + LoRA (archivado) | Gemma | Archivado |
| nirmalendu01/response-granularity-gemma-3-4b-pt | Base 4B (SFT completo) | No disponible | SFT parámetros completos | Gemma | Recomendado por el autor |
| google/gemma-3-4b-it | 4B | No disponible en esta ficha | Instruct multimodal | Gemma | Activo |

No se dispone de datos de rendimiento para comparar numéricamente; la comparación se limita a enfoque, licencia y estado de publicación.

## Limitaciones y advertencias

- Repositorio **archivado**: el propio autor indica que el trabajo se rehízo con SFT de parámetros completos desde el checkpoint preentrenado, por lo que estos adaptadores no son la versión recomendada.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: inherente al modelo base Gemma 3-4B-it; no se documentan mitigaciones específicas en el adaptador.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los sesgos del base.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, con obligaciones de atribución y restricciones de uso; revisar antes de cualquier despliegue.
- Contexto: la longitud de contexto no se especifica en la ficha; depende del base y de la configuración de carga.
- Producción: al tratarse de un artefacto de investigación archivado, no se recomienda su uso en entornos productivos sin validación previa.
- Los adaptadores requieren cargar el modelo base completo; no son autónomos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirmalendu01/response-granularity-gemma-3-4b-it
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Versión recomendada (SFT completo): https://huggingface.co/nirmalendu01/response-granularity-gemma-3-4b-pt
- Dataset de preferencias: https://huggingface.co/datasets/nirmalendu01/response-granularity-dpo
- Código del experimento: https://github.com/NirmalenduPrakash/llm_persona_interp/tree/poc
