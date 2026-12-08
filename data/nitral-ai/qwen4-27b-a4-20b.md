# Nitral-AI/Qwen4-27B-A4.20B

## Resumen

Qwen4-27B-A4.20B es una variante podada del modelo Qwen4-35B-A3B desarrollada por Nitral-AI mediante la tecnica REAP (expert pruning con calibracion por capas). Se trata de un transformer de tipo mixture-of-experts (MoE) multimodal que conserva 192 de los 256 expertos enrutados en cada una de las 40 capas del backbone de lenguaje, con 15 expertos enrutados mas uno compartido activos por token. El checkpoint en BF16 incluye pesos de vision, la tabla de embeddings n-gram Engram completa y una cabeza de prediccion multi-token (MTP) podada.

El modelo resuelve el problema del coste de almacenamiento y despliegue de los MoE grandes: reduce el peso en disco de 113,65 GB a 97,13 GB (un ahorro del 14,5%) manteniendo la mayor parte de la capacidad del modelo original. La estimacion de pesos activos por token es de 4,20B (de ahi el sufijo A4.20B), calculada a partir de los expertos seleccionados, los expertos compartidos y las capas densas del backbone.

Es relevante ahora porque combina poda de expertos con un aumento del top-k de enrutamiento (de 8 a 15), una decision poco habitual que incrementa los pesos activos por token en unos 881M pero puede mejorar la calidad de la generacion al compensar la perdida de expertos podados. El modelo mantiene el limite de contexto upstream de 1.048.576 tokens y soporta entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con vision, Engram y cabeza MTP |
| Parametros totales | 27.425.871.728 (27,43B) |
| Parametros activos | 4,20B estimados por token (excluye embedding de entrada, Engram, vision y MTP) |
| Longitud de contexto | 1.048.576 tokens (limite upstream; el contexto practico depende del runtime y la memoria) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es una poda calibrada del Qwen4-35B-A3B. El backbone de lenguaje pasa de 35,04B a 26,98B de parametros al eliminar 64 expertos enrutados por capa en las 40 capas del modelo (de 256 a 192). El enrutamiento se ajusta a top-15 expertos enrutados mas un experto compartido por capa, frente al top-8 del modelo original. La cabeza MTP tambien se poda a 192 expertos. El checkpoint conserva los pesos de vision, la tabla Engram completa (20,48B de pesos escalares, unos 40,96 GB del total BF16) y la cabeza MTP podada.

El proceso de poda utilizo la implementacion REAP de Unsloth con modificaciones locales. La calibracion fue por capas: se puntuaron los expertos enrutados y se exportaron solo los 192 mejor puntuados de cada capa. No se documentan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO; esos detalles corresponden al modelo upstream Qwen4-35B-A3B, cuya model card se enlaza pero cuyo contenido no se ha proporcionado. La innovacion tecnica principal es la combinacion de poda de expertos con un top-k de enrutamiento mas alto, que recupera capacidad efectiva a costa de mayor computo por token.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el checkpoint incluye pesos de vision.
- Razonamiento y generacion de codigo, heredados del backbone Qwen4 (no verificados en esta release).
- Soporte de contexto largo hasta 1.048.576 tokens a nivel de configuracion.
- Cabeza de prediccion multi-token (MTP) podada, util para decodificacion especulativa.
- Tabla Engram de embeddings n-gram integrada en el checkpoint.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Procesamiento de documentos largos con imagen y texto: el modelo acepta entradas multimodales y mantiene un limite de contexto de 1.048.576 tokens, adecuado para analizar informes escaneados o contratos extensos con tablas y figuras.
- Asistentes conversacionales en ingles: la arquitectura MoE con 4,20B de pesos activos por token permite servir conversaciones multi-turno con un coste computacional por token menor que un modelo denso de 27B.
- Extraccion de informacion de capturas y formularios: al integrar vision y lenguaje en un solo checkpoint, se puede usar para transcribir y estructurar datos de imagenes sin pipeline separado.
- Despliegue en entornos con VRAM limitada: el checkpoint BF16 ocupa 97,13 GB, pero al ser MoE con 4,20B activos es candidato para cuantizacion agresiva y ejecucion en una sola GPU de 80 GB tras convertir a formatos de 4-8 bits (conversion no publicada por el autor).
- Investigacion sobre poda de expertos: sirve como referencia para estudiar el efecto de reducir expertos y subir el top-k en calidad de generacion y latencia.
- Generacion de codigo asistida: si se confirma el rendimiento del backbone Qwen4 en tareas de programacion, puede integrarse en editores o pipelines de CI/CD; requiere validacion propia porque no hay benchmarks publicados para esta variante.
- Prototipado de decodificacion especulativa: la cabeza MTP incluida permite experimentar con tecnicas de prediccion multi-token para acelerar la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de calidad comparativa, precision en contexto largo, precision de vision y throughput estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 97 GB solo de pesos, mas memoria para cache KV y activaciones; requiere multiples GPU o una GPU con 141 GB (H200) como minimo practico.
- Cuantizacion: el autor no publica versiones GGUF ni cuantizadas; habria que generarlas. En 4 bits los pesos rondarian los 14-15 GB (sin contar Engram, que con 20,48B de parametros escalares sigue siendo costoso de cuantizar de forma agresiva), lo que podria permitir ejecucion en una RTX 4090 de 24 GB con contexto corto.
- GPU recomendadas: H100 80 GB en configuracion multi-GPU para BF16; A100 80 GB para cuantizaciones de 8 bits; RTX 4090 o 3090 solo con cuantizacion de 4 bits y contexto reducido.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI si anaden soporte para qwen4_moe; llama.cpp/Ollama requeririan conversion a GGUF no disponible.
- Latencia y throughput: no disponibles; la model card advierte que la estimacion de pesos activos no predice latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-A4.20B (este) | 27,43B | 4,20B | 1.048.576 | other | Hugging Face, 73 descargas |
| Qwen4-35B-A3B (upstream) | 35,04B | ~3B (top-8) | 1.048.576 | no disponible | Hugging Face (Qwen) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original del que deriva, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. Frente al upstream, esta variante reduce 16,52 GB de pesos en disco y 8,06B de parametros totales, pero aumenta los expertos activos por token de 8 a 15 (unos 881M de pesos mas por token).

## Limitaciones y advertencias

- No hay benchmarks publicados: la calidad comparativa, la precision en contexto largo y la precision de vision estan sin verificar.
- La poda y el cambio de top-8 a top-15 pueden alterar el comportamiento de generacion respecto al modelo original; no se documenta el impacto.
- El modelo solo declara soporte de ingles.
- La licencia es "other": no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del modelo upstream Qwen4-35B-A3B y las condiciones de Nitral-AI.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta release.
- El contexto practico de 1.048.576 tokens depende del runtime y de la memoria disponible; no es alcanzable en hardware de consumo.
- La tabla Engram (20,48B de parametros escalares, unos 40,96 GB en BF16) encarece el despliegue y complica la cuantizacion.
- El repositorio tiene solo 73 descargas y 0 likes: es un modelo muy reciente (creado el 5 de diciembre de 2026) con poca validacion comunitaria.
- No se confirma soporte de tool calling ni de agentes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Nitral-AI/Qwen4-27B-A4.20B
- Model card upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Implementacion REAP de Unsloth: no disponible en la informacion proporcionada
- Paper de REAP: no disponible en la informacion proporcionada
- Demos o blogs adicionales: no disponibles en la informacion proporcionada
