# richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF del modelo richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general, una variante "abliterated" (tambien etiquetada como "heretic" y "uncensored") del Qwen2.5-Coder-14B-Instruct de Alibaba. El trabajo lo publica el usuario richardyoung y combina dos intervenciones sobre el modelo original: la eliminacion de los mecanismos de rechazo (abliteration) y un ajuste posterior orientado a uso general, de ahi el sufijo "general". El resultado es un modelo de 14.770.033.664 parametros (aproximadamente 14,8B) empaquetado en formato GGUF para su uso con llama.cpp y Ollama.

La relevancia de esta ficha es doble. Por un lado, documenta una practica creciente en la comunidad open source: tomar un modelo de codigo con licencia permisiva y reentrenarlo para retirar las capas de alineacion orientadas a seguridad. Por otro, advierte de un riesgo importante para produccion: el modelo ha sido deliberadamente modificado para reducir sus rechazos, lo que implica que las salvaguardas del Qwen2.5-Coder original ya no estan garantizadas.

El modelo hereda la arquitectura transformer densa del Qwen2.5-Coder-14B, con una ventana de contexto nominal de 32.768 tokens en la familia original, aunque la model card de este repositorio no detalla la configuracion exacta de la variante. La licencia declarada es Apache 2.0, si bien el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-14B) |
| Parametros totales | 14.770.033.664 (aprox. 14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la familia Qwen2.5-Coder declara 32.768 tokens) |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo ocupa 35,2 GB en total) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-14B-Instruct, un transformer denso con atencion por rotacion posicional (RoPE), capas de normalizacion RMSNorm y proyecciones QKV con sesgo, entrenado por Alibaba sobre un corpus masivo de codigo y texto. Sobre esa base, richardyoung aplica una tecnica de abliteration (denominada "heretic" en la nomenclatura del autor), que consiste en identificar la direccion de rechazo en el espacio de activaciones y proyectarla fuera de los pesos, eliminando la tendencia del modelo a negarse a responder determinadas peticiones. Posteriormente se realiza un ajuste "general" para preservar capacidades conversacionales y de codigo tras la intervencion.

La model card del repositorio no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO en la variante. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de la cuantizacion GGUF con imatrix, que la etiqueta del repo sugiere que se ha utilizado para mejorar la calidad de los pesos cuantizados. El repo incluye pesos en varios niveles de cuantizacion, sumando 35,2 GB.

## Capacidades

- Generacion de texto y codigo en ingles, heredadas del Qwen2.5-Coder-14B-Instruct.
- Razonamiento sobre codigo: explicacion, refactorizacion, depuracion y generacion de tests.
- Matematicas y razonamiento logico de nivel medio, propio de un modelo de 14B.
- Soporte de conversaciones multi-turno (pipeline conversational, etiqueta "conversational").
- Capacidad de seguir instrucciones con formato de chat de Qwen (ChatML).
- Reduccion deliberada de rechazos: responde a peticiones que el modelo original rechazaria, lo que constituye la caracteristica diferencial del modelo.
- Sin soporte documentado de tool calling, function calling ni modo thinking en esta variante.
- Sin capacidades de vision ni audio.
- Multilingue limitado: la model card declara unicamente "en", aunque el modelo base soporta mas idiomas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para analizar como la abliteration afecta a la distribucion de respuestas y a las capacidades de codigo, comparandolo con el Qwen2.5-Coder original en tareas controladas.
- Generacion de codigo en entornos de investigacion sin restricciones de contenido: util para experimentar con prompts que el modelo base rechazaria, siempre en un entorno aislado y con supervision humana.
- Analisis de sesgos y robustez: permite estudiar si la retirada de la capa de rechazo introduce degradacion en tareas benignas de programacion.
- Prototipado rapido con Ollama o llama.cpp: al estar en GGUF, se puede desplegar localmente en una estacion de trabajo para pruebas de generacion de codigo en ingles.
- Evaluacion comparativa de cuantizaciones: el repo incluye varios niveles GGUF, lo que facilita medir la perdida de calidad entre cuantizaciones sobre un mismo modelo base.
- Docencia y demostraciones sobre riesgos de modelos "uncensored": sirve para ilustrar en un aula o charla por que no deben desplegarse en produccion sin capas de moderacion externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 29-30 GB, por encima de una RTX 4090 (24 GB).
- Cuantizacion Q8_0: en torno a 16 GB de VRAM; cabe en una RTX 4090 o A6000.
- Cuantizacion Q4_K_M: en torno a 9-10 GB de VRAM; cabe en RTX 4070 Ti, RTX 4080, RTX 4090 y GPUs consumer de 12 GB o mas.
- Cuantizacion Q2_K: en torno a 5-6 GB; viable en GPUs de 8 GB con perdida notable de calidad.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 y despliegues concurrentes; RTX 4090 para Q8_0 y Q4_K_M en local.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de OpenAI mediante llama.cpp server (la etiqueta "endpoints_compatible" lo sugiere).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general-GGUF | 14,8B | no disponible (base: 32.768) | Apache 2.0 (gated) | GGUF | Variante abliterated, solo ingles declarado |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14,8B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo original con alineacion intacta |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 | Apache 2.0 | safetensors, GGUF | Menor huella de VRAM, menor rendimiento en codigo |
| deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct | 15,7B (MoE, 2,4B activos) | 128.000 | DeepSeek License | safetensors | Mayor contexto, licencia mas restrictiva |

## Limitaciones y advertencias

- La abliteration elimina la capa de rechazo del modelo original: no debe desplegarse en produccion sin moderacion externa.
- Riesgo elevado de generar contenido danino, ofensivo o ilegal si se le solicita; la responsabilidad recae enteramente en el operador.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- La model card declara solo ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior al del modelo base.
- No hay datos publicados de benchmarks en esta variante, por lo que no se puede cuantificar la perdida de calidad respecto al original.
- El ajuste "general" puede haber degradado capacidades especificas de codigo del Qwen2.5-Coder original; no hay evidencia publicada al respecto.
- La licencia Apache 2.0 del repo no exime del cumplimiento de las leyes de uso; el autor no ofrece garantias.
- Riesgo de alucinacion propio de un modelo de 14B, especialmente en tareas de razonamiento largo o con contexto extenso.
- El repositorio tiene muy poca traccion (546 descargas, 1 like), lo que reduce la validacion comunitaria sobre su comportamiento real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-general
- Modelo original Qwen2.5-Coder-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
