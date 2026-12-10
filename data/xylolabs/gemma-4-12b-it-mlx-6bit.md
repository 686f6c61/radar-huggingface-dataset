# Xylolabs/gemma-4-12B-it-MLX-6bit

## Resumen

Xylolabs/gemma-4-12B-it-MLX-6bit es una distribucion cuantizada a 6 bits del modelo Gemma 4 de 12B parametros en su variante instruct, publicada por el usuario Xylolabs en Hugging Face. El repositorio contiene pesos en formato safetensors con la etiqueta de arquitectura `gemma4_unified`, empaquetados especificamente para su uso con MLX, el framework de computacion en arrays de Apple para silicio propio (M-series). El recuento real de parametros segun los tensores del repositorio es de 11.907.350.272, es decir, aproximadamente 11,9 mil millones, coherente con la denominacion comercial de 12B.

Se trata, por tanto, de una conversion de pesos y no de un modelo entrenado desde cero: el autor toma los pesos originales de Gemma 4 12B instruct y los reempaqueta en precision de 6 bits para reducir el espacio en disco y la memoria unificada necesaria durante la inferencia en equipos Apple. El tamano total del repositorio es de 9,7 GB, lo que refleja el ahorro frente a una version en bf16 (que rondaria los 24 GB para este numero de parametros).

La relevancia de esta ficha es practica: permite a desarrolladores con hardware Apple ejecutar un modelo de la familia Gemma de ultima generacion de forma local, sin GPU dedicada, a costa de una ligera perdida de precision por la cuantizacion. No obstante, la informacion publicada en el repositorio es muy escasa (sin model card detallada, sin licencia declarada, sin idiomas ni pipeline), por lo que muchos campos de esta ficha se marcan como no disponibles y se infieren solo a partir de los metadatos tecnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer decoder-only, segun la etiqueta del repo) |
| Parametros totales | 11.907.350.272 (aprox. 11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La etiqueta de arquitectura del repositorio es `gemma4_unified`, lo que sugiere que el modelo subyacente pertenece a la cuarta generacion de la familia Gemma de Google y que el autor ha utilizado una configuracion unificada para la conversion a MLX. Al tratarse de una cuantizacion de pesos existentes, el entrenamiento no lo realiza Xylolabs: los datos de preentrenamiento, el numero de tokens, la composicion del corpus y las fases de ajuste (SFT, RLHF o DPO) corresponden al modelo Gemma 4 12B instruct original, sobre el que no se aporta informacion en este repositorio.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion a 6 bits y el empaquetado en el formato nativo de MLX. La cuantizacion de 6 bits es un compromiso habitual entre la fidelidad de bf16 (16 bits) y la cuantizacion de 4 bits: reduce el peso en memoria aproximadamente a un 37,5 % del original en bf16, manteniendo una perdida de calidad menor que las variantes de 4 bits. No se documentan en el repositorio tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto e instrucciones: al derivar de la variante instruct de Gemma 4, se espera que siga instrucciones en lenguaje natural y mantenga conversaciones multi-turno, aunque el repositorio no detalla capacidades concretas.
- Razonamiento y matematicas: presumiblemente heredadas del modelo base Gemma 4 12B instruct; no verificable con la informacion disponible.
- Generacion de codigo: no confirmada explicitamente en el repositorio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el repositorio no declara lista de idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el formato MLX y la cuantizacion a 6 bits permiten cargar el modelo en memoria unificada de equipos con 16-24 GB, sin GPU dedicada, usando la libreria `mlx-lm`. Es el caso de uso principal y mas realista de este repositorio.
- Prototipado de asistentes conversacionales en local: desarrolladores que quieran iterar sobre prompts y flujos de chat sin depender de APIs externas pueden usar esta variante para pruebas de concepto en un portatil Apple.
- Evaluacion comparativa de cuantizaciones: investigadores que midan la degradacion de calidad entre bf16, 6 bits y 4 bits pueden usar este checkpoint como punto intermedio en sus experimentos.
- Generacion de texto offline y privacidad: escenarios donde los datos no pueden salir del dispositivo (documentacion interna, borradores) y se necesita un modelo de ~12B ejecutandose localmente.
- Fine-tuning ligero o adaptadores sobre MLX: aunque no se documenta, el formato safetensors MLX es compatible con herramientas de ajuste en Apple Silicon para tareas especificas de dominio.
- Educacion y demostraciones: util para mostrar el funcionamiento de un LLM de escala media en hardware de consumo durante talleres o clases, gracias a su tamano manejable de 9,7 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al tratarse de pesos de 6 bits, el modelo ocupa aproximadamente 9,7 GB en disco; en memoria se necesita algo mas por el contexto y los buffers de inferencia, por lo que se recomienda un minimo de 12-16 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No esta pensado para GPUs NVIDIA o AMD en este formato.
- Cabe en consumer: si, en equipos Apple con 16 GB o mas de memoria unificada; en configuraciones de 8 GB seria muy ajustado o inviable.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX para LLMs), scripts propios de MLX y, potencialmente, `mlx-lm.server` para exponer una API compatible con OpenAI. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin reconvertir los pesos a otro formato (GGUF, por ejemplo).
- Latencia y throughput: no disponibles; dependeran del chip Apple concreto y de la longitud de contexto utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-6bit | 11,9B | no disponible | MLX safetensors 6-bit | no disponible | Hugging Face (21 descargas) |
| Gemma 4 12B instruct (original, bf16) | ~12B | no disponible | safetensors bf16 | terminos de Google (Gemma) | Hugging Face / Kaggle |
| Variantes GGUF de Gemma 4 12B (Q4_K_M, Q6_K) | ~12B | no disponible | GGUF | heredada del modelo base | Hugging Face (multiples autores) |
| Mistral / Qwen de ~12-14B en MLX | ~12-14B | no disponible | MLX safetensors | Apache 2.0 (segun modelo) | Hugging Face |

La comparativa se limita a la categoria "modelo de ~12B en formato MLX o cuantizado": frente a la version bf16 original, esta variante reduce el peso a menos de la mitad a cambio de una perdida de precision no cuantificada en el repositorio. Frente a las variantes GGUF, la diferencia es el ecosistema de ejecucion (MLX frente a llama.cpp), no el modelo en si.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: antes de cualquier uso comercial es imprescindible verificar los terminos del modelo Gemma 4 original de Google, que suelen incluir condiciones de uso aceptable y obligaciones de atribucion.
- Perdida de calidad por cuantizacion a 6 bits: aunque menor que en 4 bits, no es una copia exacta del modelo original; no se aportan metricas de degradacion.
- Ausencia de model card: no hay informacion sobre sesgos, datos de entrenamiento, idiomas ni evaluaciones de seguridad en este repositorio.
- Riesgo de alucinacion: inherente a los LLM de esta escala; sin evaluaciones publicadas no puede acotarse.
- Compatibilidad limitada: los pesos estan empaquetados para MLX; no funcionan directamente en ecosistemas CUDA, ROCm o llama.cpp sin conversion.
- Repositorio con muy poca traccion (21 descargas, 0 likes) y sin mantenimiento documentado: no hay garantia de actualizaciones ni soporte.
- Fecha de creacion futura en los metadatos (2026-12-08): conviene verificar la integridad y procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Libreria MLX: https://github.com/ml-explore/mlx
- MLX-LM (inferencia de LLMs en MLX): https://github.com/ml-explore/mlx-lm
- Documentacion de Gemma (Google): https://ai.google.dev/gemma/docs
