# richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF` es una cuantizacion en formato GGUF del modelo `richardyoung/gemma-4-31B-it-MPOA-heretic`, un derivado de la familia Gemma 4 de Google con 30.697.345.596 parametros (aproximadamente 31B). El autor, richardyoung, publica esta variante orientada a inferencia local con llama.cpp y Ollama, empleando tecnicas de cuantizacion con matriz de importancia (imatrix) para preservar la calidad en bits bajos.

La particularidad del modelo es su naturaleza "heretic" y "abliterated": se ha aplicado una modificacion de los pesos orientada a eliminar el comportamiento de rechazo (refusal) tipico de los modelos alineados, con el objetivo declarado de investigacion. El sufijo MPOA hace referencia al pipeline de modificacion aplicado por el autor sobre el modelo base Gemma 4 instruct.

Es relevante ahora porque permite ejecutar un modelo de ~31B en hardware de consumo mediante cuantizaciones GGUF, con compatibilidad con el ecosistema llama.cpp/Ollama y con endpoints compatibles, si bien su acceso esta restringido (gated) y su licencia declarada es Apache 2.0 sobre un modelo base cuya licencia original puede imponer condiciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 4); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos no disponibles en la informacion proporcionada |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | apache-2.0 (declarada); sujeta a las condiciones del modelo base Gemma |
| Formato de pesos | GGUF (repo de 73.2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de la familia Gemma 4 de Google, con aproximadamente 30.700 millones de parametros. La informacion disponible no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni la composicion exacta del dataset de entrenamiento original. El autor ha aplicado sobre el modelo base una modificacion de tipo "abliterated"/"heretic", consistente en la alteracion de direcciones de activacion asociadas al rechazo, y posteriormente ha generado cuantizaciones GGUF con matriz de importancia (imatrix) para reducir la perdida de calidad en precision baja.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. El pipeline declarado es text-generation y el modelo esta marcado como conversacional.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento e instrucciones generales, heredadas del modelo Gemma 4 instruct subyacente.
- Generacion de codigo y matematicas (capacidad esperable del modelo base; sin datos de benchmark disponibles).
- Comportamiento sin rechazo (uncensored) por la modificacion abliterated, orientado a investigacion.
- Compatibilidad con llama.cpp, Ollama y endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multimodales (vision/audio): no disponibles.
- Capacidades multilingues: limitadas a ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como la modificacion abliterated altera las respuestas del modelo en dominios sensibles, comparando con el modelo base original en entornos controlados.
- Evaluacion de cuantizacion GGUF: sirve para medir la degradacion de calidad entre niveles de cuantizacion con imatrix en un modelo de ~31B, comparando perplejidad y calidad de respuesta.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con suficiente VRAM o RAM, sin depender de APIs externas.
- Prototipado de asistentes conversacionales en ingles: util para iterar rapidamente sobre prompts y flujos conversacionales en local antes de pasar a produccion.
- Generacion de texto creativo sin filtros: escenarios de escritura donde el comportamiento de rechazo resulta limitante, siempre con supervision humana.
- Pruebas de robustez y red-teaming: como modelo "heretic" permite generar respuestas que un modelo alineado bloquearia, util para construir conjuntos de datos adversarios y evaluar clasificadores de seguridad.
- Benchmarking de inferencia: comparar throughput y latencia de un 31B cuantizado frente a alternativas de menor tamano en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de ~31B en GGUF requiere aproximadamente 18-20 GB en cuantizacion de 4-5 bits, 12-14 GB en 2-3 bits (con perdida notable de calidad) y 60+ GB en FP16. Los tamanos exactos de cada fichero GGUF no se detallan en la informacion disponible.
- GPU recomendadas: A100 40/80 GB o H100 para precision alta; RTX 4090 (24 GB) para cuantizaciones de 4 bits; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB usando cuantizaciones de 4 bits; en GPUs de 16 GB solo con cuantizaciones muy agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF | ~31B | no disponible | apache-2.0 (declarada) | GGUF | Abliterated, solo ingles, acceso gated |
| Gemma 4 31B instruct (original) | ~31B | no disponible | Gemma terms | safetensors/GGUF | Alineado, con rechazo, multilingue |
| Modelos 30-34B abliterated de la comunidad | ~30-34B | variable | variable | GGUF | Alternativas sin rechazo, calidad variable |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion abliterated elimina o reduce los mecanismos de rechazo, lo que puede producir contenido inapropiado, peligroso o legalmente problematico; no es apta para uso en produccion orientada a usuarios finales sin filtros adicionales.
- Riesgo elevado de alucinacion y de respuestas no verificadas, agravado por la falta de benchmarks publicados.
- Soporte limitado a ingles; el rendimiento en castellano no esta garantizado.
- La licencia declarada es Apache 2.0, pero al derivar de Gemma 4 las condiciones de uso del modelo base (Gemma Terms of Use) pueden aplicar y prevalecer; verificar antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- La cuantizacion GGUF con imatrix puede introducir degradacion adicional respecto al modelo en precision completa.
- Sin datos de benchmarks ni de contexto maximo, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- Modelo de investigacion con 0 likes y 269 descargas: poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-MPOA-heretic-GGUF
- Modelo base (no cuantizado): https://huggingface.co/richardyoung/gemma-4-31B-it-MPOA-heretic
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs o demos adicionales en la informacion proporcionada.
