# Shiftedx/qwopus3.8-27b-flash-v2-bf16recurrence-only-vision-mtplx

## Resumen

Qwopus3.8-27B-Flash-V2 · bf16recurrence-only es una cuantizacion experimental de 4 bits publicada por el usuario Shiftedx sobre el modelo base Jackrong/Qwopus3.8-27B-Flash-V2, un modelo multimodal de tipo image-text-to-text construido sobre la familia Qwen 3.5. El repositorio contiene 27.356.728.560 parametros en un paquete de 18,6 GB (17,339 GiB segun la model card), con pesos en formato MLX y safetensors orientados a ejecucion en hardware Apple Silicon. La publicacion no es un modelo entrenado desde cero, sino una conversion de precision: cuantizacion afina de 4 bits con grupo 32 en el decodificador de texto, manteniendo en BF16 las 96 proyecciones de entrada recurrentes, 333 tensores de vision y una cabeza MTP nativa de 15 tensores.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de 27B con vision y decodificacion multi-token especulativa (MTP) en equipos con memoria unificada, algo que el BF16 original no permite de forma practica. El autor advierte explicitamente de que el control de precision solo ha superado una inspeccion estructural, y que el rendimiento conductual, de vision y de MTP no se ha medido sobre estos pesos. Ademas, el padre BF16 sin tocar fallo en una prueba controlada de indentacion con MLX-LM, por lo que la paridad completa con el modelo original y el contexto maximo quedan sin calificar.

Se trata, por tanto, de un artefacto de interes para experimentacion e investigacion en inferencia local, no de una release lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen 3.5, con proyecciones recurrentes y cabeza MTP; backend de inferencia qwen3_next |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible (la model card indica que el contexto maximo queda sin calificar) |
| Tipos de cuantizacion | Afina de 4 bits con grupo 32 en texto; BF16 en 96 proyecciones de entrada recurrentes, 333 tensores de vision y cabeza MTP de 15 tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano de repo 18,6 GB / 17,339 GiB |
| Modelo base | Jackrong/Qwopus3.8-27B-Flash-V2 (relacion: quantized) |
| Pipeline | image-text-to-text |
| Software probado | MTPLX 2.11.2, MLX 0.32.2, MLX-LM 0.31.3 |

## Arquitectura y entrenamiento

La informacion disponible no describe el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo que si se documenta es la intervencion realizada por el publicador sobre los pesos: una cuantizacion afina de 4 bits con tamano de grupo 32 aplicada al decodificador de texto, con una excepcion deliberada para 96 proyecciones de entrada de las capas recurrentes, que se conservan en BF16 para limitar la degradacion en ese componente. Los tensores de vision (333) y la cabeza MTP (15 tensores) se mantienen integros en BF16.

El etiquetado qwen3_5 y el backend qwen3_next sugieren una arquitectura hibrida con componentes recurrentes (lineales) combinados con atencion, propia de la generacion Qwen 3.5, aunque la model card no detalla la proporcion ni el diseno exacto de esas capas. La presencia de una cabeza MTP nativa implica soporte de decodificacion especulativa multi-token, que el autor expone mediante el modo de generacion AR en MTPLX. No hay informacion sobre innovaciones adicionales de entrenamiento ni sobre el proceso de destilacion o construccion del modelo base Qwopus.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun el tag conversational.
- Procesamiento de imagen y texto combinados (image-text-to-text): el paquete conserva los tensores de vision en BF16.
- Razonamiento con modo thinking configurable: la model card documenta `enable_thinking=true` y `reasoning_effort="xhigh"` para tareas de codigo, con etiquetas think.
- Decodificacion especulativa mediante cabeza MTP nativa, activable a traves del runtime MTPLX.
- Generacion de codigo: el autor recomienda ajustes especificos de sampling (temperatura 0.3, top-p 0.95, top-k 20) para este caso.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Experimentacion con cuantizacion en Apple Silicon: el paquete esta pensado para ejecutarse con MLX y MLX-LM en equipos con memoria unificada; sirve para medir el impacto real de mantener las proyecciones recurrentes en BF16 frente a cuantizarlas.
- Evaluacion de vision en local: los 333 tensores de vision en BF16 permiten probar tareas image-text-to-text en un portatil o estacion Mac sin depender de la nube, util para prototipos de descripcion de imagenes o extraccion de informacion de documentos escaneados.
- Investigacion sobre decodificacion especulativa: la cabeza MTP de 15 tensores permite estudiar el rendimiento de la generacion multi-token especulativa en un modelo de 27B cuantizado, comparando modos AR y MTP.
- Asistencia de codigo en entorno local: con `enable_thinking=true` y `reasoning_effort="xhigh"` el modelo puede emplearse para generacion y revision de codigo en un flujo de trabajo offline, sin enviar codigo propietario a servicios externos.
- Prototipado de asistentes conversacionales multimodales: el pipeline image-text-to-text y el formato conversacional permiten construir demos de atencion al cliente que reciban capturas de pantalla o fotos junto al texto.
- Validacion de pipelines de cuantizacion: el repositorio funciona como caso de prueba para herramientas que verifiquen integridad estructural de pesos MLX (por ejemplo, `mtplx inspect --json`) antes de desplegar conversiones propias.
- Banco de pruebas de robustez: dado que el padre BF16 fallo una prueba de indentacion, este paquete sirve para comparar la degradacion introducida por la cuantizacion en tareas de formato y estructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el rendimiento conductual, de vision y de MTP no se ha medido sobre estos pesos, y que la paridad completa con el modelo padre y el contexto maximo quedan sin calificar.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 17,3 GiB solo para los pesos; con overhead de runtime MLX y cache KV, prever un minimo de 20-24 GB de memoria disponible.
- Hardware objetivo: equipos Apple Silicon con memoria unificada de 24 GB o superior (Mac Studio, MacBook Pro con M3/M4 Max). No es un paquete para GPU NVIDIA, ya que la libreria es MLX.
- GPU recomendadas: no aplica en el sentido habitual; el runtime probado es MLX 0.32.2 sobre Apple Silicon. Para GPUs CUDA habria que reconvertir los pesos a otro formato, lo que no esta documentado.
- Cabe en GPU de consumo: si, en el sentido de memoria unificada de Apple Silicon; no hay confirmacion de ejecucion en GPUs de consumo NVIDIA con este formato.
- Opciones de despliegue: MTPLX 2.11.2 con backend qwen3_next (`mtplx serve`), sobre MLX-LM 0.31.3. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo MTP podria reducir el numero de pasos de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Shiftedx/qwopus3.8-27b-flash-v2-bf16recurrence-only-vision-mtplx | 27,36B | no disponible | MLX safetensors, 4 bits | Apache 2.0 | Vision y MTP en BF16; rendimiento no medido |
| Jackrong/Qwopus3.8-27B-Flash-V2 (padre) | 27B (aproximado) | no disponible | BF16, safetensors | no disponible en la informacion | Referencia de paridad; fallo una prueba de indentacion en MLX-LM |
| Modelos Qwen 3.5 de ~27B en BF16 | no disponible | no disponible | safetensors | no disponible | Requieren mucha mas memoria; no comparables en hardware de consumo |

La comparacion con alternativas de la misma categoria queda limitada porque la informacion proporcionada no incluye especificaciones del modelo base ni de otros modelos Qwen 3.5 comparables.

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio autor; no es una release estable.
- El control de precision solo ha superado inspeccion estructural: no hay evaluacion conductual, de vision ni de MTP sobre estos pesos.
- El padre BF16 fallo una prueba controlada de indentacion con MLX-LM, lo que sugiere posibles problemas de formato incluso sin cuantizar.
- La paridad completa con el modelo original y el contexto maximo no estan calificados; no se debe asumir la ventana de contexto nominal del base.
- La cuantizacion de 4 bits puede degradar tareas sensibles a precision, como matematicas o generacion de codigo con formato estricto.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- Riesgo de alucinacion no cuantificado; al no haber benchmarks, no puede estimarse su fiabilidad en dominios factuales.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de evaluacion desaconsejan su despliegue en produccion sin validacion propia.
- Dependencia fuerte del ecosistema MLX y de versiones concretas de software (MTPLX 2.11.2, MLX 0.32.2, MLX-LM 0.31.3); cambios de version pueden romper la carga o el comportamiento.
- Solo 94 descargas y 0 likes en el momento de la consulta: comunidad practicamente inexistente, sin soporte ni issues documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shiftedx/qwopus3.8-27b-flash-v2-bf16recurrence-only-vision-mtplx
- Pesos en la revision e76a4cf: https://huggingface.co/Shiftedx/qwopus3.8-27b-flash-v2-bf16recurrence-only-vision-mtplx/tree/e76a4cf3448492e112b80352130e56da9a71269d
- Modelo base (fuente BF16): https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2/tree/13f92e09a46fa364f8de1edb85684d57bda01126
- Modelo base (raiz): https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
