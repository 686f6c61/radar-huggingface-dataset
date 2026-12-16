# ronke21/rlcl-Qwen2.5-7B-igbo-s125

## Resumen

rlcl-Qwen2.5-7B-igbo-s125 es un ajuste fino (fine-tune) del modelo Qwen2.5-7B de Alibaba, publicado por el usuario ronke21 en Hugging Face. El identificador y las etiquetas (rlcl, forgetting, lora-merged, igbo) sugieren que se trata de un experimento de adaptacion al idioma igbo mediante tecnicas de aprendizaje continuo con regularizacion (probablemente variantes de RLCL, continual learning con repeticion o regularizacion) para mitigar el olvido catastrofico, con un adaptador LoRA fusionado en los pesos finales.

El modelo tiene 7.615.616.512 parametros (aproximadamente 7,6 mil millones) en formato safetensors, con un tamano de repositorio de 15,2 GB, coherente con pesos en precision bf16/fp16. Se distribuye como un modelo de generacion de texto compatible con transformers y text-generation-inference, con acceso restringido (gated) que requiere aceptar condiciones en el Hub.

Su relevancia es limitada y de caracter experimental: no hay informacion publica sobre licencia, idiomas soportados, datos de entrenamiento ni benchmarks, y el modelo registra 0 descargas y 0 likes en el momento de la consulta. Resulta util como referencia para investigadores que estudien olvido catastrofico y adaptacion linguistica de bajo recurso sobre modelos Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B soporta hasta 131.072 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp16; no se listan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles (la etiqueta "igbo" sugiere adaptacion al igbo, sin confirmacion oficial) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-7B |
| Tamano del repositorio | 15,2 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria / pipeline | transformers, text-generation, TGI, endpoints-compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only denso con atencion por grupos de consultas (GQA), normalizacion RMSNorm y activacion SwiGLU, con 7,6 mil millones de parametros. El modelo base de Alibaba se entreno sobre un corpus multilingue de gran escala (segun la documentacion oficial de Qwen2.5, del orden de 18 billones de tokens), con fases de preentrenamiento, ajuste supervisado y optimizacion por preferencias; sin embargo, esos datos corresponden al modelo base y no se detallan en la informacion disponible para este fine-tune.

El fine-tune de ronke21 se etiqueta como "rlcl", "forgetting" y "lora-merged", lo que indica un procedimiento de aprendizaje continuo con LoRA posteriormente fusionado en los pesos base. El sufijo "igbo" apunta a una adaptacion al idioma igbo, y "s125" podria referirse a un paso, semilla o configuracion experimental concreta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en el formato de chat de Qwen2.5 (etiquetas de rol tipo ChatML).
- Hereda las capacidades del modelo base Qwen2.5-7B: razonamiento, generacion de codigo, matematicas y comprension lectora, aunque el fine-tune puede degradar parcialmente estas habilidades por olvido catastrofico (el propio tag "forgetting" lo sugiere).
- Soporte de tool calling / function calling heredado del modelo base, sin confirmacion especifica para este fine-tune.
- Capacidad de razonamiento multi-paso y uso en agentes, heredada del modelo base.
- Capacidades multilingues del modelo base (Qwen2.5 cubre mas de 29 idiomas), con posible refuerzo del igbo segun la etiqueta del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como punto de comparacion para medir cuanto retiene Qwen2.5-7B tras un ajuste continuo en igbo, evaluando tareas del modelo base antes y despues del fine-tune.
- Adaptacion linguistica de bajo recurso: generacion de texto y respuestas conversacionales en igbo para experimentos academicos de procesamiento de lenguaje natural en lenguas africanas poco representadas.
- Evaluacion de tecnicas LoRA fusionadas: util como referencia reproducible para estudiar el efecto de fusionar adaptadores LoRA en modelos de 7B y su impacto en el rendimiento general.
- Prototipado de asistentes conversacionales multilingues: integrable via transformers o text-generation-inference para pruebas de dialogo en entornos de investigacion con acceso controlado.
- Generacion de datasets sinteticos en igbo: el modelo puede producir texto de entrenamiento o evaluacion para pipelines de datos en esa lengua, con revision humana posterior.
- Banco de pruebas de despliegue con TGI: al ser compatible con endpoints y text-generation-inference, permite validar infraestructura de servicio de modelos gated en entornos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en bf16/fp16 para los pesos completos (7,6 B parametros x 2 bytes), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 8-9 GB y en 4 bits unos 5-6 GB (estimaciones generales para un modelo de 7,6 B, no publicadas para este fine-tune).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en precision completa; RTX 4090 (24 GB) suficiente en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) en bf16, y en GPUs de 8-12 GB si se cuantiza a 4/8 bits (no se ofrecen pesos GGUF en el repositorio, habria que generarlos).
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles segun las etiquetas; vLLM, llama.cpp u Ollama no estan confirmados pero serian viables tras conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-7B-igbo-s125 | 7,6 B | No disponible | Sin benchmarks publicados | No disponible | Gated, 0 descargas |
| Qwen/Qwen2.5-7B | 7,6 B | 131.072 tokens | Benchmarks publicados por Alibaba (MMLU, HumanEval, GSM8K, etc.) | Qwen License (uso comercial permitido con condiciones) | Abierto en Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 131.072 tokens | Benchmarks publicados, version afinada para instrucciones | Qwen License | Abierto en Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 tokens | Benchmarks publicados por Mistral AI | Apache 2.0 | Abierto en Hugging Face |

El fine-tune de ronke21 no aporta datos comparativos propios; frente al Qwen2.5-7B original, su interes es experimental (adaptacion al igbo y estudio del olvido) y no de rendimiento general.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card con detalles de entrenamiento, datos, licencia ni evaluaciones, lo que impide verificar su comportamiento en produccion.
- Riesgo de olvido catastrofico: la propia etiqueta "forgetting" indica que el ajuste en igbo puede haber degradado capacidades del modelo base (codigo, matematicas, multilingue general).
- Riesgo de alucinacion: al ser un fine-tune de bajo recurso sin evaluacion publicada, la fiabilidad factual no esta contrastada.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, hereda las condiciones de la licencia de Qwen2.5-7B, que deben revisarse.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su distribucion.
- Idiomas y contexto no confirmados: no hay garantia de que el contexto de 131.072 tokens del modelo base se mantenga tras el fine-tune.
- Cero adopcion publica (0 descargas, 0 likes): no existe evidencia comunitaria de su calidad ni soporte.
- No se ofrecen pesos cuantizados (GGUF, AWQ, GPTQ): el despliegue en hardware limitado requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-igbo-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
