# richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-general

## Resumen

Qwen2.5-Coder-32B-Instruct-heretic1x-general es un ajuste fino del modelo Qwen/Qwen2.5-Coder-32B-Instruct, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" (o "decensored"), es decir, un modelo al que se le ha aplicado una tecnica de edicion de pesos para eliminar los mecanismos de rechazo aprendidos durante el alineamiento, manteniendo supuestamente el resto de capacidades del modelo original. El sufijo "heretic1x" hace referencia a la familia de herramientas de abliteracion Heretic, y "general" indica que el ajuste busca preservar un comportamiento generalista, no solo de codigo.

El modelo parte de la base Qwen2.5-Coder-32B-Instruct, un transformer denso de 32 763 876 352 parametros (aproximadamente 32,8 mil millones) entrenado por Alibaba Qwen para tareas de generacion de codigo, razonamiento y conversacion. La intervencion heretic no reentrena el modelo desde cero, sino que modifica direcciones de activacion asociadas al rechazo, por lo que la arquitectura, el tokenizador y la ventana de contexto se heredan intactos del modelo base.

Es relevante ahora porque la comunidad investigadora esta explorando tecnicas de abliteracion para estudiar el alineamiento, el sesgo y los limites de seguridad de los LLM, y porque permite disponer de un modelo de codigo de 32B sin filtros de rechazo para investigacion. La licencia declarada es Apache 2.0, aunque el acceso esta restringido (gated) y el autor la etiqueta como openrail++ en los tags, lo que introduce una ambiguedad que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), decoder-only |
| Parametros totales | 32 763 876 352 (~32,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-32B-Instruct soporta 32 768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, probablemente bf16/fp16; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Ingles (tag declarado: en) |
| Licencia | Apache 2.0 declarada (tags incluyen tambien openrail++) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-Coder-32B-Instruct original: un transformer decoder-only denso con atencion por grupos (GQA), RoPE y las innovaciones propias de la familia Qwen2.5. El ajuste heretic1x-general no introduce cambios estructurales; parte de los pesos del modelo base y aplica una tecnica de abliteracion (edicion de pesos orientada a eliminar la direccion de rechazo en el espacio de activaciones). No se dispone de informacion sobre el numero de tokens adicionales de entrenamiento, la composicion del dataset de ajuste ni si hubo fases de RLHF o DPO posteriores a la abliteracion.

La innovacion tecnica destacable es precisamente la abliteracion: se identifica una direccion en el espacio de activaciones que correlaciona con respuestas de rechazo y se proyecta fuera de los pesos de las capas correspondientes, de modo que el modelo deja de activar ese comportamiento. El sufijo "general" sugiere que el autor intento preservar el rendimiento general (no solo en codigo) tras la intervencion. No hay informacion publicada sobre evaluaciones de degradacion tras la abliteracion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Generacion y explicacion de codigo, dada su base Qwen2.5-Coder.
- Razonamiento y matematicas basicas heredadas del modelo base.
- Soporte de tool calling / function calling (heredado de Qwen2.5-Coder-Instruct, no verificado tras el ajuste).
- Capacidad de seguir instrucciones conversacionales.
- Comportamiento "decensored": ausencia (parcial) de rechazos ante peticiones que el modelo base rechazaria.
- Capacidades multilingues limitadas: el tag de idioma solo declara ingles.
- No se declara soporte de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: estudiar como la abliteracion afecta a la tasa de rechazo, la utilidad y los sesgos, comparando con el modelo base en un mismo benchmark.
- Evaluacion de robustez de filtros: usar el modelo como sujeto de prueba para medir si los clasificadores de contenido de un pipeline de produccion detectan respuestas no filtradas.
- Generacion de codigo en entornos controlados: aprovechar la base Qwen2.5-Coder para tareas de autocompletado y refactorizacion en repositorios internos, aceptando el riesgo de respuestas sin filtro.
- Red teaming de aplicaciones: simular un atacante que dispone de un modelo sin rechazos para identificar vectores de abuso antes de desplegar un asistente publico.
- Analisis de sesgos: comparar las respuestas del modelo abliterated con las del original para aislar el efecto del alineamiento en temas sensibles.
- Prototipado de agentes conversacionales: usar el modelo como backend de un agente de proposito general en ingles, con contexto largo, en fases de experimentacion.
- Docencia e investigacion academica: ilustrar en clase como funcionan las tecnicas de edicion de pesos y que consecuencias tienen sobre el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 65,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: en torno a 33-35 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 18-20 GB (dato estimado, no confirmado para este repo).
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; para cuantizaciones de 4 bits, RTX 4090 (24 GB) o RTX A6000 (48 GB).
- Cabe en GPU de consumo solo con cuantizacion agresiva (4 bits) y contexto reducido; no cabe en 24 GB a precision completa.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), vLLM, llama.cpp/Ollama si se generan GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-general | ~32,8B | No disponible | Apache 2.0 (tags openrail++) | Abliterated, acceso gated, solo ingles |
| Qwen/Qwen2.5-Coder-32B-Instruct (base) | ~32,8B | 32 768 tokens (segun model card del base) | Apache 2.0 | Alineado, con rechazos, multilingue |
| Qwen/Qwen2.5-Coder-32B-Instruct-AWQ o GPTQ (variantes cuantizadas) | ~32,8B | 32 768 tokens | Apache 2.0 | Cuantizadas para menor VRAM |
| Otras variantes abliterated de Qwen2.5 (p. ej. de la comunidad) | ~32,8B | 32 768 tokens | Variable | Mismo enfoque, distinto autor y metodologia |

## Limitaciones y advertencias

- La abliteracion elimina (parcialmente) los rechazos de seguridad; el modelo puede generar contenido danino, ilegal o inseguro sin advertir.
- Riesgo elevado de alucinacion y de afirmaciones erroneas con seguridad aparente, especialmente en temas sensibles.
- El tag de idioma solo declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Ambiguedad de licencia: se declara Apache 2.0 pero los tags incluyen openrail++, que impone restricciones de uso; conviene verificar antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribucion.
- No hay benchmarks publicados que confirmen que la abliteracion no ha degradado las capacidades de codigo o razonamiento.
- No se dispone de cuantizaciones oficiales (GGUF, AWQ, GPTQ) en el repo, lo que complica el despliegue en hardware limitado.
- Uso recomendado exclusivamente en investigacion y entornos controlados; no apto para produccion orientada al publico sin capas adicionales de moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-32B-Instruct-heretic1x-general
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Referencia arXiv citada en tags: arxiv:2612.06691 (paper no verificado en la informacion disponible)
