# Tohirju/sl-larch4

## Resumen

Tohirju/sl-larch4 es un modelo de la familia Qwen3.5 (etiqueta de arquitectura `qwen3_5_text`) publicado por el usuario Tohirju en Hugging Face. Con 8.953.803.264 parametros (aproximadamente 8,95 mil millones), se situa en el rango de los modelos densos de tamano medio, un segmento muy competitivo para despliegue en una sola GPU. El repositorio ocupa 17,9 GB en formato safetensors, lo que es coherente con pesos en precision bf16/fp16 para ese numero de parametros.

El modelo aparece bajo una licencia de tipo "other" y con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo. No se han publicado datos sobre pipeline, idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks, y el repositorio no registra descargas ni likes en el momento de redactar esta ficha.

Por tanto, se trata de un checkpoint practicamente sin documentacion publica asociada. La ficha que sigue recoge los datos verificables de los metadatos del Hub y marca explicitamente como "no disponible" todo aquello que no puede confirmarse, incluyendo cualquier afirmacion sobre calidad, alineamiento o capacidades reales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3.5 (tag `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos personalizados; acceso gated) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,9 GB |
| Acceso | restringido, requiere aceptar condiciones en el Hub |

## Arquitectura y entrenamiento

La unica informacion estructural disponible es la etiqueta de arquitectura `qwen3_5_text`, que situa el modelo dentro de la estirpe Qwen3.5 de Alibaba, es decir, un transformer denso de tipo decoder-only orientado a texto. El recuento de parametros del Hub (8,95 B) y el tamano del repositorio (17,9 GB) son consistentes con pesos en bf16 o fp16 sin cuantizar; no hay indicios de mezcla de expertos ni de pesos ya cuantizados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, la existencia de fases de RLHF, DPO o RL con verificadores, ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, modos de razonamiento extendido). El nombre "sl-larch4" sugiere un ajuste o derivado propio del autor, pero no hay model card publica que lo confirme. Todo lo relativo a procedimiento de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto: capacidad esperable por la arquitectura Qwen3.5, pero no verificada en este checkpoint concreto.
- Razonamiento y matematicas: no documentado para este modelo.
- Generacion de codigo: no documentado para este modelo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- No se ha publicado ninguna evaluacion cualitativa ni cuantitativa de este checkpoint.

## Casos de uso

Dado que no existe documentacion funcional del modelo, los casos de uso que siguen son escenarios plausibles para un transformer denso de ~9 B en texto, no capacidades confirmadas. Deben validarse con una evaluacion propia antes de cualquier uso en produccion.

- Prototipado de asistentes conversacionales en local: un modelo de ~9 B en bf16 ocupa del orden de 18 GB de VRAM, por lo que puede ejecutarse en una GPU de 24 GB y servir de banco de pruebas para flujos de chat multi-turno antes de escalar a modelos mayores.
- Experimentacion academica con checkpoints derivados: util para estudiar el efecto de ajustes finos sobre una base Qwen3.5, comparando comportamiento antes y despues del ajuste, siempre que se acepten las condiciones de acceso.
- Generacion de texto asistida por lotes: tareas de resumen, reescritura o clasificacion sobre corpus de texto, ejecutadas offline con vLLM o llama.cpp, donde la latencia no es critica.
- Evaluacion interna de calidad frente a la base Qwen3.5: sirve como punto de comparacion para medir si el ajuste del autor mejora o degrada tareas concretas del dominio propio.
- Fine-tuning posterior: al publicarse en safetensors y con ~9 B de parametros, es un punto de partida razonable para LoRA o QLoRA en una sola GPU de 24-48 GB, si la licencia "other" lo permite (hay que revisar los terminos).
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse on-premise, permite procesar texto sensible sin salida a APIs externas, sujeto a la validacion de calidad previa.
- No se recomienda su uso en atencion al cliente, codigo en produccion, agentes autonomos ni tareas reguladas sin una evaluacion exhaustiva y sin aclarar antes los terminos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 18 GB solo para pesos, mas 2-6 GB de cache KV y overhead segun longitud de contexto y tamano de lote; en la practica, 24 GB es el minimo comodo.
- Cuantizacion a 8 bits: ~9-10 GB de pesos; a 4 bits: ~5-6 GB de pesos, lo que permitiria ejecucion en GPUs de consumo de 8-12 GB, aunque no se publican ficheros GGUF en el repositorio y habria que generarlos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para servicio en bf16 con concurrencia; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 bits.
- GPU de consumo: si, en RTX 4090 en bf16 y en tarjetas de 8-12 GB tras cuantizar a 4-8 bits.
- Opciones de despliegue: vLLM, TGI o SGLang para safetensors en bf16; llama.cpp u Ollama requieren conversion previa a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles; no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Tohirju/sl-larch4 | ~8,95 B | no disponible | other | gated | Sin benchmarks ni model card; derivado Qwen3.5 |
| Qwen3 8B (Alibaba) | ~8,2 B | 32k nativo, extensible | Apache 2.0 | abierto | Base publica con benchmarks y amplio ecosistema |
| Llama 3.1 8B (Meta) | ~8,0 B | 128k | Llama Community License | abierto | Referencia densa de 8 B con contexto largo |
| Mistral 7B v0.3 | ~7,2 B | 32k | Apache 2.0 | abierto | Alternativa europea con licencia permisiva |

La comparacion es estructural: no existen datos de rendimiento de sl-larch4 que permitan situarlo frente a estas alternativas. La diferencia practica mas relevante es la licencia "other" con acceso restringido, frente a las licencias permisivas o comunitarias de los modelos citados.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, alineamiento ni evaluaciones; cualquier uso en produccion exige una evaluacion propia.
- Riesgo de alucinacion desconocido: sin benchmarks ni pruebas de seguridad, no puede acotarse la tasa de respuestas incorrectas o inventadas.
- Licencia "other": los terminos no son los de una licencia estandar; es imprescindible revisar el texto completo antes de cualquier uso comercial o redistribucion.
- Acceso gated: la descarga requiere aceptar condiciones en el Hub, lo que anade una dependencia operativa para pipelines automatizados.
- Idiomas no declarados: no puede asumirse un buen rendimiento en castellano ni en otros idiomas distintos del que se haya usado en el ajuste.
- Contexto no documentado: no se conoce la ventana maxima real; planificar despliegues con contextos largos sin verificar puede provocar degradacion o errores.
- Sin cuantizaciones oficiales: la ausencia de GGUF en el repositorio implica que cualquier despliegue en CPU o GPU de baja VRAM requiere conversion y validacion propias.
- Trazabilidad limitada: el autor no es el desarrollador de la arquitectura base y no se documenta la relacion exacta con los pesos originales de Qwen3.5.
- Cero adopcion registrada (0 descargas, 0 likes): no hay senales de uso comunitario que permitan inferir calidad o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tohirju/sl-larch4
- Repositorio de Qwen3 en Hugging Face (familia base, referencia): https://huggingface.co/Qwen
- Documentacion de Qwen (Alibaba): https://qwen.readthedocs.io/
- vLLM (motor de inferencia compatible con safetensors): https://github.com/vllm-project/vllm
- llama.cpp (conversion a GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com/
