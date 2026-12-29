# SC117/Ornith-1.0-9B-heretic-MTP

## Resumen

Ornith-1.0-9B-heretic-MTP es una variante modificada del modelo Ornith-1.0-9B de DeepReinforce AI, un modelo de codificacion agentica de aproximadamente 9.000 millones de parametros con arquitectura Qwen3.5 Dense (33 capas transformer mas una capa MTP) construido sobre la base de Qwen3.5. El modelo original se postentrena con aprendizaje por refuerzo para optimizar de forma conjunta la generacion de scaffolds y los rollouts de soluciones, orientado a tareas de ingenieria de software en entornos terminales.

Esta ficha concreta, publicada por el usuario SC117, aplica dos modificaciones sobre el modelo base: una ablacion heretic mediante ARA-LoRA para eliminar mecanismos de rechazo y obtener un comportamiento sin censura, y la inyeccion de capas MTP (multi-token prediction) tomadas de Qwen3.5-9B. Ademas incorpora un proyector de vision mmproj-F16, lo que habilita entrada multimodal de imagenes junto al texto.

Su relevancia actual radica en que ofrece, bajo licencia MIT, una alternativa afinada para flujos de trabajo agenticos y de codigo con capacidad de prediccion multi-token (potencial aceleracion de la decodificacion) y vision, aunque la distribucion se ha convertido en una receta de delta de bajo rango en lugar de pesos completos, lo que exige reconstruir el modelo a partir del padre fijado antes de poder usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 Dense (33 capas transformer + 1 capa MTP) |
| Parametros totales | ~9B (todos activos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 safetensors en este repo; cuantizaciones GGUF disponibles en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16); distribucion actual como receta de delta de bajo rango (`recipe/` + `apply_recipe.py`) |
| Proyector de vision | mmproj-F16 incluido |
| Capas | 33 transformer + 1 MTP |
| Tamano del repositorio | 18,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3.5 en variante densa de 9B, con 33 capas transformer y una capa adicional de multi-token prediction (MTP) inyectada. La capa MTP permite predecir varios tokens por paso de decodificacion, tecnica que puede emplearse para decodificacion especulativa o aceleracion de la generacion. El modelo base Ornith-1.0-9B parte de DeepReinforce AI y se postentrena con aprendizaje por refuerzo (RL) sobre Qwen3.5 con el objetivo de optimizar conjuntamente la generacion de scaffolds y los rollouts de soluciones, un esquema de auto-mejora orientado a tareas agenticas de programacion.

Sobre esa base, la variante publicada por SC117 anade una ablacion heretic mediante ARA-LoRA (tecnicas de abliteration) para reducir los mecanismos de rechazo, y un proyector de vision mmproj-F16 que dota al modelo de capacidad multimodal texto-imagen. No se dispone en la informacion disponible de detalles sobre el numero de tokens de entrenamiento, la composicion del pretraining ni de si el postentrenamiento incluyo RLHF o DPO concreto.

Un aspecto tecnicamente distintivo es el formato de distribucion: para ahorrar almacenamiento, los pesos completos han sido sustituidos por una receta de delta de bajo rango (`recipe/` junto con `apply_recipe.py`). El modelo se reconstruye ejecutando `apply_recipe.py --out ./rebuilt` sobre el modelo padre fijado; la reproduccion coincide con la version original dentro de +-1 ULP en BF16, aunque los hashes de los ficheros difieren.

## Capacidades

- Generacion de texto y razonamiento, con etiquetas think cuando la model card lo indica.
- Codificacion agentica: postentrenamiento especifico para generacion de scaffolds y soluciones de software.
- Razonamiento multi-paso y soporte de agentes.
- Capacidad multimodal de vision (proyector mmproj-F16) para entrada de imagenes.
- Prediccion multi-token (MTP) que puede acelerar la decodificacion.
- Comportamiento sin censura mediante ablacion heretic ARA-LoRA.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Automatizacion de tareas de ingenieria en terminal: el modelo esta entrenado sobre benchmarks como Terminal-Bench 2.1, por lo que encaja en agentes que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Resolucion de incidencias en repositorios: apropiado para flujos tipo SWE-Bench Verified, donde el agente navega el codigo, localiza el fallo y propone un parche.
- Generacion de codigo a partir de descripcion en lenguaje natural (NL2Repo): util para crear esqueletos de proyectos completos desde especificaciones.
- Agentes de programacion autonomos: con capa MTP y soporte de razonamiento multi-paso, sirve para pipelines que encadenan generacion, prueba y correccion.
- Analisis de capturas o diagramas: gracias al proyector de vision, se puede usar para interpretar imagenes tecnicas (diagramas de arquitectura, capturas de error) y traducirlas en acciones de codigo.
- Entornos que requieren decodificacion acelerada: la capa MTP permite integrar decodificacion especulativa para reducir la latencia en generacion de codigo extensa.
- Investigacion sobre ablacion y seguridad de LLM: la variante heretic sirve como objeto de estudio para comparar comportamiento con y sin mecanismos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible para esta variante. La model card menciona que el modelo base Ornith-1.0-9B obtiene resultados destacados en Terminal-Bench 2.1, SWE-Bench Verified, NL2Repo y OpenClaw entre modelos open source de tamano comparable, pero sin cifras concretas.

| Benchmark | Resultado | Notas |
|---|---|---|
| Terminal-Bench 2.1 | No disponible (mencionado, sin cifra) | Modelo base |
| SWE-Bench Verified | No disponible (mencionado, sin cifra) | Modelo base |
| NL2Repo | No disponible (mencionado, sin cifra) | Modelo base |
| OpenClaw | No disponible (mencionado, sin cifra) | Modelo base |

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo denso de ~9B en BF16 se estiman aproximadamente 18 GB solo de pesos, mas el margen para el KV cache y el proyector de vision; no se dispone de cifra oficial.
- GPU recomendadas: por tamano, encaja en una GPU de 24 GB (por ejemplo RTX 4090) para BF16 con contexto moderado; para mayor contexto o mayor margen se recomienda A100 40/80 GB o H100.
- Uso en GPU de consumo: viable en GPUs consumer de 24 GB o mas en BF16, o en 16 GB mediante cuantizacion (no se proporcionan datos de cuantizacion especificos aqui; existe un repositorio GGUF separado).
- Opciones de despliegue: transformers (libreria declarada); existen cuantizaciones GGUF en `SC117/Ornith-1.0-9B-heretic-MTP-GGUF`, lo que habilita llama.cpp y Ollama; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Nota de despliegue importante: los pesos directos han sido reemplazados por una receta de delta; antes de ejecutar el modelo hay que reconstruirlo con `python apply_recipe.py --out ./rebuilt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SC117/Ornith-1.0-9B-heretic-MTP | ~9B denso | No disponible | MIT | Ablacion heretic, MTP, vision, distribucion en receta |
| deepreinforce-ai/Ornith-1.0-9B | ~9B denso | No disponible | MIT | Modelo base original con pesos completos |
| Qwen3.5-9B (familia base) | ~9B denso | No disponible | No especificada en la informacion | Arquitectura origen y fuente de las capas MTP |
| SC117/Ornith-1.0-9B-heretic-MTP-GGUF | ~9B denso | No disponible | No especificada en la informacion | Misma variante en cuantizaciones GGUF |

No se dispone de datos de rendimiento comparativo concretos en la informacion proporcionada para cuantificar las diferencias mas alla de los parametros y la licencia.

## Limitaciones y advertencias

- Reproducibilidad: los ficheros de pesos fueron sustituidos por una receta de delta; los hashes no coinciden con los originales. Verificar la reconstruccion antes de cualquier uso en produccion.
- Sesgos: no hay informacion sobre evaluacion de sesgos; la ablacion heretic para eliminar censura puede elevar el riesgo de respuestas no seguras o inapropiadas y debe tratarse con cautela.
- Riesgo de alucinacion: como en todo LLM, existe riesgo de generacion de codigo o hechos incorrectos; la naturaleza agentica acentua la necesidad de validacion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no asumir cobertura multilingue.
- Restricciones de licencia: la licencia es MIT, lo que permite uso comercial, pero conviene comprobar la licencia del modelo base y del pretraining (Qwen3.5) antes de redistribuir.
- Caveat para produccion: la variante heretic sin censura no es adecuada para aplicaciones expuestas a usuarios finales sin filtros adicionales, y el proyector de vision (mmproj-F16) impone requisitos extra de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SC117/Ornith-1.0-9B-heretic-MTP
- Repositorio GGUF de la misma variante: https://huggingface.co/SC117/Ornith-1.0-9B-heretic-MTP-GGUF
- Modelo base Ornith-1.0-9B: https://huggingface.co/deepreinforce-ai/Ornith-1.0-9B
- Documentacion en chino: https://huggingface.co/SC117/Ornith-1.0-9B-heretic-MTP/blob/main/README_zh.md
- Pagina de DeepReinforce AI sobre Ornith: https://deep-reinforce.com/ornith.html
- Licencia del modelo base: https://huggingface.co/deepreinforce-ai/Ornith-1.0-9B/blob/main/LICENSE
