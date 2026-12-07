# netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-2bit

## Resumen
Inkling-2-Mini-codex-adapted-LayerFit-MLX-2bit es una cuantizacion mixta de precision ultrabaja (2 bits) del modelo Inkling-2-Mini-codex-adapted, publicada por el usuario netprojects en Hugging Face. Sobre el checkpoint base se ha fusionado un adaptador LoRA de Harness Hub orientado a tareas de tipo Codex (generacion y edicion de codigo asistida por agente) en 96 tensores de atencion en BF16, que despues se recuantizaron al esquema LayerFit. El resultado es un artefacto de 9,4 GB con 26.070.385.152 parametros totales, pensado exclusivamente para inferencia de texto en Apple Silicon mediante la libreria MLX.

La relevancia de esta ficha es doble. Por un lado, documenta un caso concreto de compresion agresiva para hardware de consumo: el objetivo es ejecutar un modelo de aproximadamente 26.000 millones de parametros en memoria unificada de Mac, sacrificando la torre de vision y el drafter especulativo, que quedan excluidos del repositorio. Por otro, ilustra el patron de publicacion "LayerFit" del autor, que mantiene variantes a 2 y 4 bits con el mismo layout de tensores para facilitar el intercambio.

Conviene subrayar que se trata de un artefacto derivado, no de un modelo original: hereda la licencia Apache-2.0 del checkpoint base y del adaptador, pero no aporta datos propios de entrenamiento ni evaluaciones de calidad mas alla de una prueba de humo de tool calling descrita en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Inkling-2, variante Mini); pesos cuantizados con esquema LayerFit mixto |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits mixto (LayerFit); el autor referencia tambien una variante a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento
El modelo base es un transformer de la familia Inkling-2 en su variante Mini, con aproximadamente 26.000 millones de parametros. Sobre el se aplico un LoRA de Harness Hub etiquetado como "codex-adapted", fusionado en 96 tensores de atencion en BF16 (revision del adaptador `a82c463b5c7715d35baed9a9d58b155756c84ef5`). Posteriormente esos tensores se recuantizaron al layout LayerFit estandar del autor, un esquema de precision mixta que asigna 2 bits a la mayor parte de los pesos y conserva mayor precision en capas seleccionadas.

Este build concreto excluye dos componentes presentes en el modelo original: la torre de vision y los pesos del drafter especulativo. Por tanto, no acepta imagenes ni aprovecha decodificacion especulativa. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La unica validacion documentada es una prueba de humo: una llamada a herramienta via API estructurada con argumentos correctos y un turno posterior que consume el resultado de la herramienta.

## Capacidades
- Generacion de texto conversacional y de codigo, heredadas del checkpoint base y del adaptador Codex fusionado.
- Tool calling / function calling: la model card confirma una llamada estructurada correcta en la prueba de humo.
- Razonamiento multi-paso limitado al uso de herramientas; no hay evaluacion publicada de calidad agentica mas amplia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada en este build (torre de vision excluida); el autor remite a la variante de 4 bits.
- Decodificacion especulativa: no disponible (drafter excluido).
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso
- Asistente de codigo en local sobre Mac: el modelo puede integrarse en un editor o CLI en Apple Silicon con 9,4 GB de pesos, ofreciendo autocompletado y explicacion de fragmentos sin enviar codigo a la nube.
- Automatizacion de tareas de refactorizacion guiada por herramientas: gracias al soporte de tool calling verificado, puede encadenar lecturas de ficheros y ediciones en un pipeline de scripts controlado por el desarrollador.
- Prototipado de agentes en entornos con memoria unificada limitada: util para validar disenos de bucle agente antes de migrar a un modelo mayor o a la variante de 4 bits.
- Generacion de documentacion tecnica y comentarios de codigo: el adaptador Codex favorece respuestas orientadas a codigo, y el modelo puede redactar docstrings y guias a partir de fuentes locales.
- Educacion y experimentacion con cuantizacion extrema: sirve como banco de pruebas para estudiar la degradacion de calidad al pasar de BF16 a 2 bits en un modelo de 26B.
- Sustitucion de API en entornos air-gapped: al ejecutarse con MLX y `serve_text.py`, permite desplegar un endpoint de texto local sin dependencias externas.
- Chat tecnico de proposito general: conversacion multi-turno sobre temas de ingenieria, siempre que el contexto requerido quepa en la ventana del modelo base (no documentada).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una prueba de humo de tool calling estructurado, sin metricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 9,4 GB en safetensors; en ejecucion hay que sumar overhead de activaciones y cache KV, por lo que se recomienda un minimo de 16 GB de memoria unificada y 24-32 GB para contextos largos.
- Hardware objetivo: Apple Silicon (M-series) con MLX; no es un build para CUDA.
- GPU recomendadas: no aplica en sentido estricto; el autor disena el artefacto para Mac. En GPUs NVIDIA habria que reconvertir los pesos a otro formato, algo no soportado por este repositorio.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max con 24 GB o mas).
- Despliegue: `mlx-vlm==0.8.2` con Python 3.12 y el script incluido `serve_text.py` (`python -B ./serve_text.py --model . --host 127.0.0.1 --port 8000`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-codex-adapted-LayerFit-MLX-2bit | 26,07B | no disponible | 2 bits LayerFit | Apache-2.0 | Solo texto, MLX, sin drafter |
| Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit | no disponible | no disponible | 4 bits LayerFit | Apache-2.0 | Incluye vision segun el autor |
| harness-hub/Inkling-2-Mini-codex-adapted (base) | no disponible | no disponible | BF16 | Apache-2.0 | Checkpoint de referencia con LoRA fusionado |

No se dispone de datos de rendimiento comparado entre estas variantes; la unica diferencia documentada es la presencia o ausencia de vision y el nivel de cuantizacion.

## Limitaciones y advertencias
- La cuantizacion a 2 bits implica una perdida de calidad no cuantificada; no hay evaluaciones publicadas que permitan estimar la degradacion frente al base en BF16 o en 4 bits.
- Sin torre de vision: no procesa imagenes; para cargas multimodales hay que usar la variante de 4 bits.
- Sin drafter especulativo: no hay aceleracion por decodificacion especulativa.
- La validacion agentica se limita a una prueba de humo; no es una certificacion de cliente Codex ni una comparacion de calidad agentica.
- Riesgo de alucinacion inherente a los modelos generativos; mayor en tareas de codigo donde el modelo puede inventar APIs o firmas.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE` y respetar las condiciones del checkpoint base y del adaptador.
- Dependencia de una version concreta de `mlx-vlm` (0.8.2) y Python 3.12; cambios de version pueden romper la carga de pesos.
- Repositorio con muy baja adopcion (345 descargas, 1 like) y creado en diciembre de 2026; no hay historial de mantenimiento a largo plazo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-2bit
- Variante de 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit
- Layout LayerFit de referencia: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit/tree/24dfe3a357af9da6c608a9a2ef838047d9df4308
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
