# richardyoung/Olmo-3.1-32B-Instruct-GMPOA-heretic-GGUF

## Resumen

Olmo-3.1-32B-Instruct-GMPOA-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Olmo-3.1-32B-Instruct-GMPOA-heretic, un derivado del modelo Olmo 3.1 de 32B parametros en su variante Instruct. El autor, richardyoung, ha aplicado tecnicas de "abliteration" (eliminacion de rechazos) mediante el metodo heretic y ha generado los pesos cuantizados con imatrix para su uso en llama.cpp y Ollama. El modelo resultante es una variante "uncensored" orientada a investigacion, sin los filtros de rechazo habituales del modelo original.

El modelo cuenta con 32.233.522.176 parametros totales y esta distribuido en un repositorio de 53,8 GB, lo que sugiere la presencia de multiples niveles de cuantizacion. La licencia es Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face. El pipeline declarado es text-generation y el unico idioma oficialmente soportado es el ingles.

La relevancia de esta ficha radica en que documenta un caso de derivacion no oficial de un modelo abierto: se parte de Olmo 3.1 (familia de modelos abiertos de Allen Institute for AI) y se modifica para eliminar los comportamientos de rechazo, un procedimiento con implicaciones tecnicas y eticas que conviene conocer antes de desplegarlo. No se dispone de informacion detallada sobre el proceso de entrenamiento original ni sobre los benchmarks del derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Olmo 3.1; detalles no disponibles) |
| Parametros totales | 32.233.522.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (multiples niveles; no se detallan en la informacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Olmo 3.1, un transformer decoder-only de 32B parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. El modelo base declarado es richardyoung/Olmo-3.1-32B-Instruct-GMPOA-heretic, que a su vez deriva de Olmo 3.1 Instruct.

La innovacion tecnica destacable de este derivado es la aplicacion del metodo heretic para abliteration, que modifica los pesos del modelo para eliminar la direccion de rechazo aprendida durante el ajuste por instrucciones. Posteriormente se generaron cuantizaciones GGUF utilizando imatrix (importance matrix), una tecnica que mejora la calidad de la cuantizacion al ponderar los pesos segun su importancia en la calibracion. El tag arxiv:2611.17846 sugiere la existencia de un paper asociado, aunque su contenido no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (heredadas del modelo Instruct original).
- Generacion de codigo y matematicas (capacidades esperadas de un modelo Instruct de 32B, no verificadas en la informacion).
- Sin filtros de rechazo: el proceso de abliteration elimina las respuestas de negativa del modelo original.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp/Ollama.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades multimodales: no disponibles.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta al comportamiento del modelo y comparar respuestas con y sin filtros de rechazo, gracias a su condicion de variante "uncensored" documentada.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los filtros del modelo Instruct original resultarian limitantes.
- Analisis de sesgos y robustez: evaluacion de como la eliminacion de la direccion de rechazo afecta a la coherencia, la veracidad y la toxicidad en distintas tareas.
- Despliegue local con llama.cpp u Ollama: el formato GGUF con imatrix permite ejecutar el modelo en hardware de consumo con cuantizaciones de 4-5 bits, adecuado para prototipado e investigacion en maquina local.
- Red teaming y evaluacion de salvaguardas: uso como modelo de referencia para probar sistemas de moderacion y detectar si un clasificador externo es capaz de filtrar contenido que el modelo genera sin restricciones.
- Experimentacion con cuantizacion: comparacion de la calidad de distintas cuantizaciones GGUF generadas con imatrix frente a cuantizaciones estandar, util para investigadores que estudian el impacto de la cuantizacion en modelos de 32B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 32B en GGUF, las cuantizaciones de 4 bits suelen requerir en torno a 18-20 GB y las de 8 bits en torno a 34-36 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion.
- Compatibilidad con GPU de consumo: probable en cuantizaciones bajas (4-5 bits) en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090), si bien no se confirma en la informacion.
- Opciones de despliegue: llama.cpp, Ollama (segun los tags del repositorio), y compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Instruct-GMPOA-heretic-GGUF | 32,2B | no disponible | Apache 2.0 | Gated en HF | Derivado abliterated en GGUF |
| Olmo-3.1-32B-Instruct (original) | 32B (aprox.) | no disponible | no disponible en esta ficha | HF | Modelo Instruct con filtros de rechazo |
| richardyoung/Olmo-3.1-32B-Instruct-GMPOA-heretic | 32B (aprox.) | no disponible | no disponible en esta ficha | HF | Modelo base en safetensors del que deriva esta cuantizacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos del modelo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin advertencia.
- Riesgo elevado de alucinacion: la modificacion de pesos puede degradar la coherencia y la fidelidad factual respecto al modelo original.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo derivado ni sobre su idoneidad para produccion.
- No se dispone de informacion sobre el contexto maximo, los niveles de cuantizacion exactos ni los benchmarks, lo que dificulta evaluar su calidad frente al modelo original.
- Uso recomendado exclusivamente en entornos de investigacion y con supervision humana; no apto para despliegues orientados al usuario final sin moderacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-GMPOA-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Olmo-3.1-32B-Instruct-GMPOA-heretic
- Paper referenciado (tag arxiv:2611.17846): https://arxiv.org/abs/2611.17846
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
