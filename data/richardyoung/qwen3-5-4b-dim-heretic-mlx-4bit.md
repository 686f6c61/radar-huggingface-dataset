# richardyoung/Qwen3.5-4B-DiM-heretic-MLX-4bit

## Resumen

Qwen3.5-4B-DiM-heretic-MLX-4bit es una cuantizacion en 4 bits para MLX de un modelo derivado de la familia Qwen3.5, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic" o "abliterated", es decir, un ajuste fino que elimina total o parcialmente los mecanismos de rechazo y alineacion de seguridad del modelo original, orientado a usos sin filtros de contenido. El modelo base es richardyoung/Qwen3.5-4B-DiM-heretic, que a su vez parte de un Qwen3.5 de 4B parametros.

La relevancia de esta ficha es acotada: el modelo tiene 22 descargas y 0 likes en el momento de la consulta, el acceso esta restringido (gated) y no se publican idiomas soportados ni resultados de benchmarks. La cuantizacion en 4 bits para MLX lo hace adecuado para ejecucion local en hardware Apple Silicon, con un tamano de repositorio de 2,4 GB y 4.205.751.296 parametros reales en safetensors.

La informacion disponible es escasa: no hay model card detallada, ni datos de entrenamiento, ni evaluaciones publicadas. Esta ficha refleja exclusivamente lo que puede inferirse de los metadatos y del linaje del modelo, marcando explicitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only (familia Qwen3.5), segun tag qwen3_5 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 2,4 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, un transformer decoder-only con atencion por causalidad, segun el tag `qwen3_5` de Hugging Face. El modelo es una cuantizacion en 4 bits realizada con MLX, la libreria de Apple para inferencia en silicio de la compania, lo que implica pesos empaquetados y kernels optimizados para GPU unificada de Apple. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base.

El prefijo "heretic" y los tags `abliterated`, `uncensored` y `decensored` indican que el modelo base ha sido sometido a una tecnica de eliminacion de direcciones de rechazo en el espacio de activaciones, un procedimiento que modifica los pesos para suprimir la tendencia a declinar peticiones. No se detalla la metodologia concreta ni el impacto sobre capacidades. El tag `arxiv:2611.17846` apunta a un paper de referencia, pero no se dispone de su contenido en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `text-generation` y el tag `conversational`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5, sin datos especificos de rendimiento.
- Ausencia de filtros de rechazo por el proceso de abliteration, orientado a contenido sin restricciones.
- Soporte de tool calling y function calling: no disponible (no consta en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentacion local en Mac con Apple Silicon: el formato MLX 4-bit y los 2,4 GB de repositorio permiten cargar el modelo en memoria unificada de equipos consumer, ideal para prototipado rapido sin GPU dedicada.
- Investigacion sobre alineacion y seguridad: el caracter abliterated lo convierte en objeto de estudio para analizar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo en dominios sensibles.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera tono adulto o temas que los modelos alineados suelen declinar, con la advertencia de que la calidad no esta evaluada.
- Pruebas de robustez y red teaming: util como baseline "sin censura" para comparar respuestas frente a modelos alineados en tareas de evaluacion de seguridad.
- Asistente personal offline: despliegue local en un Mac para tareas de conversacion general sin enviar datos a la nube, aprovechando la licencia Apache 2.0.
- Fine-tuning ligero o LoRA sobre la variante MLX: el formato safetensors y la licencia permisiva facilitan adaptaciones posteriores, aunque no se documenta soporte oficial de entrenamiento en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 2,5-3 GB para los pesos en 4 bits, mas overhead de contexto y cache KV; con contexto largo puede superar los 4-6 GB.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4) con al menos 8 GB de memoria unificada; 16 GB recomendables para contextos amplios.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables de forma nativa, ya que el formato MLX esta pensado para Metal; requeriria conversion a otro formato.
- Cabe en GPU consumer: si, en cualquier Mac con memoria unificada suficiente; en GPUs NVIDIA habria que reconvertir los pesos.
- Opciones de despliegue: MLX (mlx-lm) es la via natural; llama.cpp, Ollama, vLLM y TGI requeririan conversion previa de los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-DiM-heretic-MLX-4bit | 4,2B | no disponible | 4-bit MLX | apache-2.0 | gated, 22 descargas |
| Modelo base Qwen3.5-4B-DiM-heretic | 4,2B (aprox.) | no disponible | completa | apache-2.0 (segun tag) | publico |
| Qwen3.5 4B original (familia) | ~4B | no disponible | multiples | apache-2.0 (habitual en Qwen) | publico |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: la supresion de rechazos implica que puede generar contenido danino, ofensivo o ilegal sin filtro; no apto para produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion: no hay evaluaciones publicadas que validen fidelidad factual ni razonamiento.
- Idiomas no documentados: se desconoce el soporte real de castellano y otras lenguas; el modelo base Qwen suele estar entrenado en chino e ingles principalmente.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la redistribucion y el uso automatizado.
- Licencia Apache 2.0 declarada, pero el linaje heretic puede plantear dudas sobre la procedencia de los pesos y las obligaciones de atribucion; conviene verificar antes de uso comercial.
- Sin model card detallada ni benchmarks: no hay garantias de calidad, contexto maximo ni comportamiento en tool calling.
- Formato MLX exclusivo: requiere conversion para su uso en ecosistemas NVIDIA o en servidores convencionales.
- Comunidad practicamente inexistente (0 likes, 22 descargas): sin soporte, issues ni validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-DiM-heretic-MLX-4bit
- Modelo base: https://huggingface.co/richardyoung/Qwen3.5-4B-DiM-heretic
- Paper referenciado (tag arxiv:2611.17846): no disponible en la informacion proporcionada
- Repositorio MLX: no disponible en la informacion proporcionada
- Demo: no disponible
