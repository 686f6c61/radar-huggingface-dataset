# richardyoung/Qwen2.5-32B-Instruct-SOM-heretic-GGUF

## Resumen

Qwen2.5-32B-Instruct-SOM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen2.5-32B-Instruct-SOM-heretic, que a su vez deriva del Qwen2.5-32B-Instruct de Alibaba. El autor, richardyoung, publica esta variante orientada a inferencia local con llama.cpp y Ollama, aplicando la tecnica conocida como "abliteration" (etiquetada como heretic) para reducir los mecanismos de rechazo del modelo original. El resultado es un modelo conversacional de 32.700 millones de parametros con pesos cuantizados y un fichero imatrix, pensado para investigadores que necesitan estudiar el comportamiento de modelos sin los filtros de alineamiento habituales.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de cuantizacion GGUF sobre un modelo denso de 32B, con el coste de hardware que implica; por otro, ilustra el fenomeno de las variantes "abliterated" o "uncensored" que circulan en la comunidad open source y que plantean cuestiones de licencia, seguridad y trazabilidad. El acceso esta restringido en Hugging Face y requiere aceptar condiciones, lo que anade una capa de control de distribucion poco habitual en modelos Apache 2.0.

El modelo conserva la arquitectura transformer densa de Qwen2.5, con 32.763.876.352 parametros totales, y esta pensado exclusivamente para generacion de texto en ingles segun los metadatos de la model card. No se dispone de informacion publica sobre el proceso exacto de abliteration aplicado ni sobre evaluaciones de rendimiento posteriores a la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-32B-Instruct soporta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF (multiples niveles Q, fichero imatrix incluido; niveles concretos no detallados) |
| Idiomas soportados | en (segun metadatos; el modelo base soporta multiples idiomas, no confirmado tras la modificacion) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |
| Acceso | Restringido (gated) en Hugging Face |
| Tamano del repositorio | 95,7 GB |
| Descargas | 146 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B-Instruct: un transformer denso con atencion por cabezas agrupadas (GQA), RoPE y las optimizaciones habituales de la familia Qwen2.5. El modelo original fue entrenado por Alibaba con un corpus multilingue de gran escala y posteriormente ajustado con instrucciones y preferencias (SFT y optimizacion de preferencias). Sobre esa base, richardyoung aplica la tecnica de abliteration, que consiste en identificar y proyectar fuera las direcciones de activacion asociadas a la negativa a responder, de modo que el modelo pierde parte de su comportamiento de rechazo.

No se dispone de informacion sobre el numero de tokens adicionales usados en el proceso de abliteration, ni sobre si hubo un ajuste fino posterior, ni sobre la composicion del dataset empleado. El autor incluye un fichero imatrix, lo que sugiere que las cuantizaciones GGUF se generaron con importancia matricial calculada a partir de un corpus de calibracion, una practica habitual para preservar calidad en cuantizaciones agresivas. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones, heredado de Qwen2.5-32B-Instruct.
- Generacion de codigo y matematicas (capacidad del modelo base, no reevaluada tras la abliteration).
- Soporte de tool calling y function calling (heredado del modelo base; no confirmado explicitamente en esta variante).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base; no verificadas).
- Capacidades multilingues del modelo base potencialmente degradadas o no garantizadas; los metadatos solo declaran ingles.
- Comportamiento "uncensored": menor probabilidad de rechazar peticiones que el modelo original, por diseno.
- Sin capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazo, la calidad de respuesta y la coherencia en comparacion con el Qwen2.5-32B-Instruct original, en un entorno controlado de laboratorio.
- Analisis de sesgos y robustez: al eliminar parte de los filtros, resulta util para medir que contenidos emergen sin la capa de rechazo y documentar riesgos en publicaciones academicas.
- Evaluacion de cuantizaciones GGUF: el repositorio incluye imatrix y varios niveles de cuantizacion, lo que permite comparar la degradacion de calidad entre niveles Q en tareas de generacion larga.
- Despliegue local con llama.cpp u Ollama: para desarrolladores que necesitan un modelo de 32B en hardware propio y quieren evitar dependencias de API, con la advertencia de que el contenido no esta filtrado.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion, guiones o narrativa que el modelo base podria rechazar por politicas de contenido, siempre que el uso cumpla la legalidad aplicable.
- Pruebas de red teaming: servir como modelo "atacante" o "generador de prompts adversarios" en ejercicios internos de seguridad de sistemas LLM.
- Prototipado de asistentes conversacionales en ingles: con contexto potencialmente largo (heredado del base) para dialogos extensos, aunque sin garantia de soporte multi-idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni metricas de rechazo, y no se han encontrado datos que comparen esta variante abliterated con el Qwen2.5-32B-Instruct original.

## Requisitos de hardware

- VRAM estimada: para un modelo denso de 32B, una cuantizacion Q4_K_M ronda los 19-20 GB, Q5_K_M en torno a 23 GB y Q8_0 cerca de 35 GB. Los tamanos exactos dependen de los ficheros publicados, no detallados en la informacion disponible.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones Q4/Q5. Para Q8 o precision completa se requiere multiples GPU o una A100/H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 o Q5; en RTX 3090 (24 GB) igualmente; en GPUs de 16 GB solo con cuantizaciones muy agresivas (Q2/Q3) y probable perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta ollama en el repo), servidores compatibles con la API de endpoints (tag endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no se garantiza su uso directo.
- Latencia y throughput: no disponibles. Como referencia orientativa para un 32B denso en Q4 sobre una RTX 4090, se suele observar un throughput de decenas de tokens por segundo, pero no hay mediciones publicadas para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-32B-Instruct-SOM-heretic-GGUF | 32,7B | no disponible (base: 131k) | apache-2.0 | Restringido | Variante abliterated en GGUF |
| Qwen/Qwen2.5-32B-Instruct | 32,7B | 131.072 tokens | apache-2.0 | Abierto | Modelo original alineado, safetensors |
| richardyoung/Qwen2.5-32B-Instruct-SOM-heretic | 32,7B | no disponible | apache-2.0 | no disponible | Version sin cuantizar del mismo autor |
| Otras variantes abliterated de Qwen2.5-32B | ~32,7B | variable | apache-2.0 | variable | Multiples autores en la comunidad; sin evaluacion comparativa publicada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina parte de los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal. No debe desplegarse en produccion orientada a usuarios finales sin una capa de moderacion externa.
- Riesgo elevado de alucinacion, comun a todos los LLM y no mitigado por la abliteration; la perdida de filtros no mejora la veracidad.
- Los metadatos solo declaran ingles; el soporte multilingue del modelo base puede haberse degradado y no esta garantizado.
- La licencia apache-2.0 permite uso comercial, pero el acceso esta restringido en Hugging Face, lo que anade condiciones de uso que deben revisarse antes de redistribuir.
- No hay evaluaciones publicadas de calidad tras la cuantizacion ni tras la abliteration; el rendimiento real en tareas concretas es incierto.
- El proceso de abliteration puede afectar a la coherencia en tareas de razonamiento largo o de codigo; no hay datos que lo confirmen o descarten.
- Modelo de 32B denso: requiere hardware significativo y no es adecuado para entornos con VRAM limitada.
- Fecha de creacion en los metadatos (2026-11-13) es posterior a la fecha actual, lo que sugiere un posible error de catalogacion o una ficha programada; conviene verificar la procedencia antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-SOM-heretic-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-SOM-heretic
- Modelo original Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Paper de Qwen2.5 (referencia del modelo base): https://arxiv.org/abs/2412.15115
