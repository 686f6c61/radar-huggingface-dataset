# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3

## Resumen

Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3 es un artefacto de cuantizacion mixta para el motor de inferencia NInfer, derivado del GGUF UD-Q4_K_M de Unsloth para el modelo Qwen4-35B-A3B. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint oficial de Qwen (un mixture of experts de 35B parametros totales y aproximadamente 3B activos por token) a un formato propietario del motor NInfer-all, que preserva bloque a bloque las cuantizaciones ggml originales y re-cuantiza selectivamente algunos tensores (matrices de hyper-connection del bloque MTP de Q5_K a Q8_0). El autor es WaveCut, un desarrollador independiente que mantiene el fork iamwavecut/ninfer-all.

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida con 40 capas: 30 capas Gated DeltaNet y 10 capas de atencion dispersa (QSA), con 256 expertos enrutados por capa (ocho activos mas un experto compartido), una tabla de embeddings n-gram con hash, una torre de vision y un bloque MTP (multi-token prediction) para decodificacion especulativa. El artefacto incluye la torre de vision en BF16 y el bloque MTP con su cabeza de propuesta, lo que lo habilita para tareas image-text-to-text.

La relevancia de esta ficha radica en que documenta un formato de despliegue no estandar (NInfer v3) que solo funciona con builds especificos del motor, orientado a GPUs de consumo como la RTX 3090 y estaciones de trabajo como la A6000. El archivo principal ocupa 23,11 GiB, lo que lo hace viable en GPUs con 24 GB de VRAM. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), con torre de vision y bloque MTP |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | Aproximadamente 3B por token (8 expertos enrutados + 1 compartido de 256 por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0, BF16, FP32 segun tensor; formato contenedor .ninfer |
| Idiomas soportados | No disponible (la model card menciona 1.024 tokens rusos frecuentes en la cabeza de propuesta, pero no una lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | .ninfer (formato propietario de NInfer v3), no safetensors ni GGUF estandar |
| Tamano del archivo | 24.811.153.152 bytes (23,11 GiB) |
| Repositorio | 49,3 GB (incluye tabla n-gram en repo separado) |
| Libreria | ninfer |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture of experts con 40 capas. Treinta de ellas son capas Gated DeltaNet (un mecanismo de state space model lineal con compuertas) y diez son capas de atencion dispersa (QSA). Cada capa contiene 256 expertos enrutados, de los cuales se activan ocho por token junto con un experto compartido, resultando en unos 3B parametros activos sobre 35B totales. Ademas incorpora una tabla de embeddings n-gram con hash (componente `ngram`), una torre de vision para entrada de imagen y video, y un bloque MTP (multi-token prediction) que actua como cabeza de propuesta para decodificacion especulativa.

El artefacto NInfer v3 no reentrena el modelo: convierte el GGUF UD-Q4_K_M de Unsloth preservando los bloques ggml byte a byte, con la excepcion de las matrices de hyper-connection del bloque MTP, que se re-cuantizan de Q5_K a Q8_0. Los expertos enrutados usan Q4_K (24 capas), Q5_K (8 capas) e IQ4_XS (8 capas) en las proyecciones gate y up, y Q5_K (32 capas) y Q6_K (8 capas) en down. Los expertos compartidos, las proyecciones de atencion dispersa, las capas Gated DeltaNet y la cabeza de salida usan Q8_0. Los routers se almacenan en BF16. La cabeza de propuesta contiene 131.072 filas de la cabeza de salida en sus bloques Q8_0, seleccionadas por frecuencia en un corpus de ranking del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y video mediante la torre de vision incluida en BF16 (0,9 GB), con pipeline image-text-to-text.
- Decodificacion especulativa mediante el bloque MTP y su cabeza de propuesta de 131.072 filas, que acelera la generacion al proyectar borradores de tokens.
- Capacidades multilingues: no se detalla una lista de idiomas, pero la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere soporte para ese idioma.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Arquitectura MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.

## Casos de uso

- Despliegue en GPU de consumo: el artefacto de 23,11 GiB cabe en una RTX 3090 (24 GB) o RTX A6000 (48 GB), permitiendo ejecutar un MoE de 35B con 3B activos en hardware de gama alta de consumo. Se usaria con el motor NInfer-all y la tabla n-gram descargada aparte.
- Asistente multimodal local: gracias a la torre de vision en BF16, puede procesar imagenes y video junto con texto para tareas de descripcion, respuesta a preguntas visuales o extraccion de informacion de documentos escaneados, sin depender de APIs externas.
- Generacion de texto con decodificacion acelerada: el bloque MTP y la cabeza de propuesta permiten generar varios tokens por paso, lo que resulta adecuado para aplicaciones interactivas donde la latencia importa, como chatbots o autocompletado.
- Investigacion en arquitecturas hibridas: las 30 capas Gated DeltaNet combinadas con 10 capas de atencion dispersa lo convierten en un banco de pruebas para estudiar el equilibrio entre coste lineal y atencion completa en tareas de contexto largo.
- Procesamiento de documentos multilingues: la inclusion de tokens rusos frecuentes en la cabeza de propuesta sugiere utilidad en flujos que combinan castellano, ingles y ruso, aunque la lista completa de idiomas no esta documentada.
- Entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin las restricciones de licencias copyleft, siempre que se respete la atribucion.
- Prototipado de agentes con tool calling: si el modelo base soporta function calling (no confirmado), el artefacto permitiria probar pipelines de agentes en local con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,11 GiB para el archivo principal, mas la tabla n-gram en un repositorio separado (tamano no especificado). Se necesita margen adicional para el contexto y el estado del motor.
- GPU recomendadas: RTX 3090 (24 GB) y RTX A6000 (48 GB), segun los tags del repositorio. Una GPU con menos de 24 GB no puede alojar el archivo completo.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y modelos con 24 GB o mas. No cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente el motor NInfer-all (rama master, commit e626020593 o posterior). Los builds estandar de NInfer rechazan este archivo. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa via MTP deberia reducir la latencia frente a generacion autoregresiva pura, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / ~3B | No disponible | Safetensors (original) | Apache 2.0 | Hugging Face (Qwen) |
| Unsloth Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 35B / ~3B | No disponible | GGUF | Apache 2.0 | Hugging Face (unsloth) |
| WaveCut NInfer-v3 (este) | 35B / ~3B | No disponible | .ninfer | Apache 2.0 | Hugging Face (WaveCut) |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Las tres variantes comparten el mismo modelo base y difieren unicamente en el formato de pesos y el motor de inferencia compatible.

## Limitaciones y advertencias

- Formato propietario: el archivo .ninfer solo funciona con NInfer-all desde el commit e626020593; los builds estandar de NInfer lo rechazan. Esto limita la portabilidad y obliga a usar un motor mantenido por un desarrollador independiente.
- Dependencia de dos repositorios: el modelo y la tabla n-gram estan en repositorios separados; sin la tabla, el componente n-gram no funciona.
- Requisito de VRAM: 23,11 GiB solo para los pesos, lo que excluye GPUs de 16 GB y deja poco margen en tarjetas de 24 GB para contextos largos.
- Idiomas no documentados: la model card no ofrece una lista de idiomas soportados; la presencia de tokens rusos en la cabeza de propuesta no garantiza calidad en ese idioma.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para este artefacto.
- Sesgos conocidos: no documentados en la informacion disponible.
- Soporte de tool calling y agentes: no confirmado; no debe asumirse en produccion sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto deriva de un modelo base de Qwen y de una cuantizacion de Unsloth; conviene revisar las condiciones de ambos.
- Mantenimiento: el autor solicita patrocinio para costear las GPUs de desarrollo, lo que introduce riesgo de continuidad en el proyecto.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan comparar este artefacto con el GGUF original o con el modelo en safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Pagina de releases: https://github.com/iamwavecut/ninfer-all/releases
- Contacto del autor: https://selit.ski/#contact
