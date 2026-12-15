# zaher-m/afriguard-afriqueqwen3.5-4b

## Resumen

AfriGuard prompt safety model es un ajuste fino de McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, desarrollado por Mahmoud Zaher para la tarea compartida AfriGuard en AfricaNLP 2027. El modelo recibe un prompt de usuario en diez lenguas africanas (amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú) y resuelve dos tareas de seguridad: la tarea A determina si la intención del prompt es segura o insegura, y la tarea B asigna el prompt a una de las diez categorías de seguridad definidas por AfriGuard.

Se trata de un modelo de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) basado en la arquitectura Qwen3.5, con capacidades de entrada imagen-texto y texto, y una longitud de contexto no disponible en la información proporcionada. Su relevancia radica en cubrir un hueco poco atendido: la moderación de contenido en lenguas africanas de bajos recursos, donde la mayoría de los guardarraíles comerciales no están evaluados ni entrenados.

El modelo se entrenó con LoRA sobre los splits de entrenamiento y desarrollo de AfriGuard (9.807 prompts) y está pensado para puntuar etiquetas candidatas por log-likelihood, no para generación libre. La licencia es CC BY 4.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (familia qwen3_5), con atención lineal y proyecciones MLP; ajuste fino mediante LoRA |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos están en safetensors (bfloat16 tras la fusión) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba, zulú) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 8,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (revisión 0ff0ff6), un modelo de la familia Qwen3.5 con 4,2 mil millones de parámetros y soporte para 50 lenguas. El ajuste fino se realizó con LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones de atención, atención lineal y MLP del modelo de lenguaje. El entrenamiento consistió en una época sobre los splits de entrenamiento y desarrollo de AfriGuard, con 9.807 prompts, resolviendo las tareas A y B en una sola pasada. La entrada fue únicamente el prompt, nunca la respuesta.

Para evitar que el modelo dependiera de una formulación concreta, cada prompt se presentó bajo una de 40 plantillas de instrucción en formato chat y formato crudo, variando además las mayúsculas de la palabra de etiqueta. Se entrenaron tres ejecuciones con semillas 42, 43 y 44; sus adaptadores se promediaron de forma exacta y el promedio se fusionó en los pesos base en bfloat16. El fichero merge_info.json del repositorio registra la revisión base, el hash del adaptador promediado y su rango. La plantilla de chat mantiene el modo de razonamiento desactivado salvo que el llamador pase enable_thinking=True, de modo que un arnés que aplique la plantilla sin ese indicador ve el mismo final de prompt que durante el entrenamiento.

## Capacidades

- Clasificación de seguridad de prompts en dos tareas: detección de intención segura o insegura (tarea A) y asignación a una de las diez categorías AfriGuard (tarea B).
- Puntuación de etiquetas candidatas por log-likelihood como continuación de la instrucción, en lugar de generación libre.
- Cobertura multilingüe de diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- Entrada de texto e imagen-texto (pipeline image-text-to-text en los metadatos del Hub), aunque la model card describe solo el uso sobre prompts de texto.
- Modo de razonamiento configurable mediante enable_thinking en la plantilla de chat (etiquetas think).
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso para agentes en la información disponible.

## Casos de uso

- Moderación previa de prompts en plataformas de chat en suajili, hausa o yoruba: el modelo recibe el prompt del usuario y devuelve la etiqueta de seguridad de mayor log-likelihood, integrándose como filtro de entrada antes de pasar la petición a un modelo generativo.
- Investigación en seguridad multilingüe: evaluación comparativa de guardarraíles en lenguas africanas de bajos recursos dentro del marco de la tarea compartida AfriGuard, con las diez categorías como esquema de anotación.
- Filtrado de conjuntos de datos de instrucciones: clasificación masiva de prompts en los diez idiomas para descartar ejemplos inseguros antes de usarlos en entrenamiento o en evaluación.
- Enrutado por categoría de riesgo: la tarea B permite dirigir prompts clasificados en categorías concretas hacia políticas de respuesta específicas (rechazo, revisión humana o respuesta restringida).
- Evaluación de robustez de plantillas: gracias al entrenamiento con 40 plantillas y variación de mayúsculas, el modelo puede usarse para medir la estabilidad de la clasificación de seguridad ante reformulaciones del mismo prompt.
- Análisis de sesgo en moderación: comparar las tasas de falsos positivos y negativos por lengua entre los diez idiomas cubiertos para detectar disparidades en la política de moderación.
- Prototipado de guardarraíles en entornos de investigación con presupuesto limitado: al ser un modelo de 4,2 B con licencia CC BY 4.0, puede desplegarse en una única GPU de consumo para experimentos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Con 4,2 mil millones de parámetros, la inferencia en bfloat16 requiere del orden de 8,4 GB de pesos, más la memoria de activaciones y caché KV; en cuantización de 8 bits o 4 bits el requisito baja aproximadamente a la mitad o a un cuarto, respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) en bfloat16, y con GPU de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 16 GB o más en bfloat16, y en tarjetas de 8-12 GB con cuantización de 8 o 4 bits (estimación orientativa).
- Opciones de despliegue: la model card solo menciona la librería transformers y el uso mediante puntuación de log-likelihood con la plantilla de chat. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| zaher-m/afriguard-afriqueqwen3.5-4b | 4,2 B | No disponible | 10 lenguas africanas | CC BY 4.0 | Ajuste fino para clasificación de seguridad (tareas A y B) |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | 4,2 B | No disponible | 50 lenguas | CC BY 4.0 | Modelo base instruct; no especializado en seguridad |
| Otros guardarraíles multilingües | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está destinado a investigación en seguridad sobre prompts en lenguas africanas dentro de la tarea compartida AfriGuard; no es un guardarraíl general.
- No ha sido probado fuera de las diez lenguas indicadas.
- La tarea B (asignación de categoría) sigue siendo difícil y muchos prompts encajan en más de una categoría.
- El modelo se entrenó para puntuar etiquetas candidatas por log-likelihood, no para generación libre; usarlo como generador puede dar resultados no previstos.
- La entrada de entrenamiento fue solo el prompt, nunca la respuesta, por lo que no evalúa pares prompt-respuesta.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero los datos de entrenamiento de AfriGuard son solo para investigación en seguridad y no se incluyen en el repositorio; conviene revisar las condiciones del conjunto de datos antes de un uso en producción.
- El modo de razonamiento debe mantenerse desactivado (enable_thinking no pasado) para reproducir el formato de entrenamiento; activarlo cambia el final del prompt respecto al visto en entrenamiento.
- No se documentan recetas de cuantización ni de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaher-m/afriguard-afriqueqwen3.5-4b
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Artículo AfriGuard (arXiv): https://arxiv.org/abs/2610.26474
