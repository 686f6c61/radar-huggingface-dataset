# OctoReasoner/EXAONE-Deep-7.8B-Multitask-RL

## Resumen

OctoReasoner/EXAONE-Deep-7.8B-Multitask-RL es un modelo de lenguaje de 7.818.448.896 parametros (~7,8 B) obtenido por ajuste fino con aprendizaje por refuerzo sobre el modelo base LGAI-EXAONE/EXAONE-Deep-7.8B de LG AI Research. El autor del adaptado es OctoReasoner y el entrenamiento se ha orientado a multitarea, con enfasis en generacion y razonamiento de codigo (tags `code`, `code-generation`, `code-reasoning`).

El modelo se distribuye en formato safetensors para la libreria `transformers`, con codigo personalizado (`custom_code`), lo que exige confiar en el codigo remoto del repositorio al cargarlo. El repositorio, creado el 25 de diciembre de 2026 y actualizado el 26 de diciembre de 2026, ocupa 15,6 GB y su acceso esta restringido (gated): requiere aceptar las condiciones en Hugging Face. Con 10 descargas y 0 likes, se trata de una publicacion muy reciente y poco contrastada, por lo que cualquier evaluacion debe considerar la ausencia de validacion externa.

Su relevancia actual es limitada pero concreta: es un experimento de RL multitarea sobre un modelo denso de ~7,8 B con licencia EXAONE y acceso gated, util para quien quiera estudiar la aplicacion de tecnicas como CISPO con el framework verl sobre una base de razonamiento existente, o evaluar si el ajuste mejora el rendimiento en tareas de codigo frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia del modelo base EXAONE-Deep-7.8B; detalles de capas y atencion no disponibles) |
| Parametros totales | 7.818.448.896 (~7,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors publicados; no consta version GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | EXAONE (`license:other`, acceso gated con condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de LGAI-EXAONE/EXAONE-Deep-7.8B, una arquitectura transformer densa de unos 7,8 B de parametros. Sobre esa base se aplico un ajuste fino con aprendizaje por refuerzo multitarea. Los tags del repositorio indican el uso de CISPO (una variante de optimizacion de politica con importancia muestreada) y del framework verl para el entrenamiento con RL, y el dataset declarado es OctoReasoner/FinalMix3. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de SFT, DPO o RLHF.

El modelo conserva el pipeline `text-generation` y el formato conversacional de `transformers`. El repositorio incluye codigo personalizado (`custom_code`), lo que implica que la implementacion de la arquitectura o de la logica de razonamiento no esta cubierta por las clases estandar de `transformers` y requiere `trust_remote_code=True`. Los tags `reinforcement-learning`, `cispo` y `verl` confirman el enfoque metodologico, pero no hay informacion publica sobre hiperparametros, curvas de recompensa ni validaciones del proceso de RL.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, formato de dialogo).
- Generacion de codigo y razonamiento sobre codigo, segun los tags `code`, `code-generation` y `code-reasoning`.
- Razonamiento multitarea derivado del ajuste con RL (etiqueta `reinforcement-learning`).
- Capacidad de razonamiento "deep" heredada del modelo base EXAONE-Deep (el modelo base emplea etiquetas think; no se detalla si el ajuste las conserva o modifica).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Generacion de codigo asistida en entornos de desarrollo: el modelo puede completar funciones y explicar fragmentos de codigo gracias a su entrenamiento especifico en tareas de codigo y razonamiento; es adecuado para prototipado rapido en local con un unico modelo de ~7,8 B.
- Revision y depuracion de codigo: dado su enfoque en `code-reasoning`, puede analizar errores en fragmentos de codigo y proponer correcciones dentro de un flujo conversacional de varias iteraciones.
- Investigacion sobre aprendizaje por refuerzo: el repositorio documenta el uso de CISPO y verl sobre un modelo base conocido, por lo que sirve como referencia reproducible para estudiar tecnicas de RL en modelos de ~8 B.
- Evaluacion comparativa frente al modelo base: permite medir el efecto del ajuste RL multitarea frente a LGAI-EXAONE/EXAONE-Deep-7.8B en tareas de codigo y razonamiento, siempre que se disponga de un conjunto de evaluacion propio.
- Asistente de programacion en entornos con requisitos de licencia EXAONE: al compartir licencia con el modelo base, encaja en organizaciones que ya aceptan los terminos de la licencia EXAONE y necesitan un modelo de menos de 8 B.
- Banco de pruebas de despliegue en `transformers` con codigo remoto: util para validar pipelines con `trust_remote_code=True` y medir requisitos reales de VRAM antes de adoptar modelos mayores de la familia EXAONE.
- Generacion de texto tecnico y documentacion de codigo: puede redactar explicaciones y comentarios a partir de fragmentos de codigo, aprovechando la base conversacional y el ajuste en codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas propias.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15,6 GB solo para pesos (7,818 B parametros x 2 bytes), mas KV cache y activaciones; en la practica se recomienda al menos 18-20 GB.
- Cuantizacion a 8 bits: ~8 GB de pesos, viable en GPU consumer de 12-16 GB con margen limitado.
- Cuantizacion a 4 bits (si se generan pesos GGUF/AWQ, no disponibles en el repo): ~4-5 GB de pesos, ejecutable en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB.
- GPU recomendadas para fp16/bf16: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 24 GB es la opcion realista en precision nativa.
- Cabe en GPU consumer: si, en cuantizaciones de 8 o 4 bits; en bf16 requiere al menos 20 GB de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada); vLLM, TGI, llama.cpp u Ollama dependen de que se publique codigo compatible o conversiones a GGUF, actualmente no disponibles.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OctoReasoner/EXAONE-Deep-7.8B-Multitask-RL | ~7,8 B densos | No disponible | Sin benchmarks publicados | EXAONE (`license:other`), gated | Hugging Face, acceso restringido, 10 descargas |
| LGAI-EXAONE/EXAONE-Deep-7.8B (modelo base) | ~7,8 B densos | No disponible en esta ficha | Documentado por LG AI Research (cifras no disponibles aqui) | EXAONE | Hugging Face, gated |
| Qwen2.5-7B-Instruct | ~7,6 B densos | 128 K (segun documentacion del modelo) | Ampliamente evaluado (cifras no verificadas aqui) | Apache 2.0 (segun documentacion del modelo) | Hugging Face, acceso abierto |
| Llama 3.1 8B Instruct | ~8,0 B densos | 128 K (segun documentacion del modelo) | Ampliamente evaluado (cifras no verificadas aqui) | Llama 3.1 Community License | Hugging Face, acceso con aceptacion de licencia |

La comparativa se limita a datos estructurales disponibles; no hay cifras de rendimiento publicadas para el modelo OctoReasoner que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de que el ajuste RL mejore al modelo base; el rendimiento real en tareas de codigo o razonamiento es desconocido.
- Repositorio reciente y practicamente sin uso: 10 descargas, 0 likes y creado el 25 de diciembre de 2026; no existe validacion por parte de la comunidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que anade friccion y restricciones de redistribucion.
- Licencia EXAONE (`license:other`): no es una licencia permisiva estandar; deben revisarse las condiciones de uso comercial y las obligaciones de atribucion antes de desplegarlo en produccion.
- Codigo personalizado (`custom_code`): cargar el modelo exige `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; debe auditarse antes de usar en entornos sensibles.
- Sin informacion sobre idiomas: no se declara cobertura multilingue ni calidad por idioma; el espanol no esta verificado.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar usos con documentos largos o conversaciones extensas.
- Riesgo de alucinacion: al ser un modelo de ~7,8 B ajustado con RL sin validacion externa, cabe esperar alucinaciones en codigo, APIs inventadas y razonamientos erroneos.
- Sesgos no evaluados: no hay informacion sobre sesgos ni sobre el dataset OctoReasoner/FinalMix3 (composicion y filtrado desconocidos), lo que impide valorar riesgos de contenido.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware consumer y en tiempos de ejecucion como llama.cpp u Ollama.
- Restricciones de produccion: la combinacion de acceso gated, licencia no estandar, codigo remoto y ausencia de benchmarks desaconseja su uso directo en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-7.8B-Multitask-RL
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Framework verl: https://github.com/volcengine/verl (repositorio del framework de RL mencionado en los tags)
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
