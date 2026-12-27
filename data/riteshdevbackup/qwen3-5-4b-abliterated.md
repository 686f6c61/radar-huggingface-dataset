# riteshdevbackup/qwen3.5-4b-abliterated

## Resumen
Qwen3.5-4B Abliterated es un checkpoint de investigacion de la comunidad derivado del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario riteshdevbackup. Consiste en una edicion de los pesos del modelo de lenguaje original orientada a reducir la tasa de rechazos (abliteracion), lo que modifica el comportamiento de seguridad original y puede producir respuestas inseguras, inexactas o inapropiadas.

El paquete se distribuye en dos formatos: un checkpoint en safetensors BF16 troceado (que conserva configuracion, tokenizador y procesadores de imagen y video de la revision upstream fijada) y una pareja de ficheros GGUF para llama.cpp/LM Studio: el modelo de lenguaje cuantizado Q8_0 (32 capas, sin cabeza MTP) y un proyector de vision F16 compatible. El repositorio ocupa 18,7 GB y la licencia declarada es Apache 2.0.

Su relevancia es acotada: el autor no aporta benchmarks de retencion de capacidades ni de comportamiento multimodal, las descargas y likes son nulos en el momento de la consulta y el propio model card recomienda usarlo solo en entornos de evaluacion controlados con salvaguardas independientes. Es, por tanto, un artefacto de investigacion sobre ablacion de rechazos, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-4B; 32 capas en el LM segun la descripcion del GGUF; detalles completos de atencion no disponibles |
| Parametros totales | No disponible (el alcance del recuento de parametros del repo no esta verificado; el tag base_model indica Qwen/Qwen3.5-4B, sin cifra oficial) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el par GGUF fue cargado en pruebas a 4.096 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 (LM) y F16 (proyector de vision); safetensors en BF16 troceado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, sharded), GGUF (Q8_0 + mmproj F16), SHA256SUMS |

## Arquitectura y entrenamiento
Es una modificacion de pesos, no un entrenamiento desde cero: parte de Qwen/Qwen3.5-4B en una revision concreta fijada (commit 851bf6e) y aplica una tecnica de abliteracion sobre los pesos del modelo de lenguaje para suprimir direcciones asociadas a rechazos. El checkpoint safetensors conserva la configuracion del modelo y el tokenizador, y los ficheros de configuracion de procesador de imagen y video se mantienen sin cambios respecto a la revision upstream. El GGUF Q8_0 corresponde al LM corregido de 32 capas y se genero con la compilacion de llama.cpp indicada en el model card (commit 7ccfbb8).

No se documenta volumen de tokens de entrenamiento, composicion del dataset, ni fases de SFT, RLHF o DPO; tampoco se reportan innovaciones tecnicas propias del autor mas alla de la ablacion. Existe una mencion a una cabeza MTP (multi-token prediction) presente en el upstream, que el GGUF generado no incluye. La cuantizacion puede alterar las salidas, y no se han medido ni la retencion general de capacidades ni el comportamiento multimodal de esta release.

## Capacidades
- Generacion de texto conversacional, con soporte declarado en la libreria transformers.
- Procesamiento de imagen y video mediante el pipeline image-text-to-text y el proyector de vision `mmproj-qwen3.5-4b-abliterated-F16.gguf`, emparejado con el GGUF de lenguaje para entrada de imagen en LM Studio.
- Razonamiento, codigo, matematicas y capacidades multilingues: no verificadas de forma independiente en esta release; el model card indica que no se han evaluado.
- Reduccion de rechazos frente al modelo base, por diseno de la ablacion.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con el ecosistema llama.cpp.
- Soporte de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion sobre seguridad y alineacion: servir como punto de control frente al modelo base para medir cuanto cambia la tasa de rechazos tras la ablacion en un banco de prompts fijo, siempre dentro de un entorno aislado.
- Evaluacion de robustez de filtros propios: integrar el modelo detras de un clasificador de entrada/salida para medir la eficacia de salvaguardas independientes cuando se retiran las del modelo original.
- Pruebas de regresion de cuantizacion: comparar salidas del safetensors BF16 con las del GGUF Q8_0 para cuantificar la deriva introducida por la cuantizacion en tareas concretas.
- Desarrollo de pipelines multimodales en llama.cpp y LM Studio: validar la carga conjunta de LM GGUF mas proyector F16 en tareas de descripcion de imagen, sabiendo que la precision de imagen no ha sido medida (solo se verifico la carga a 4.096 tokens).
- Auditoria de datasets y generacion de datos sinteticos bajo supervisión humana, aprovechando la menor tasa de rechazos para obtener respuestas mas completas sobre temas sensibles, con revision posterior.
- Docencia y formacion tecnica sobre ablacion de direcciones en modelos de lenguaje: usar el repo como ejemplo trabajado de modificacion de pesos, con ficheros SHA256SUMS para verificar reproducibilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El model card indica explicitamente que no se han medido la retencion general de capacidades ni el comportamiento multimodal de esta release. Las unicas cifras operativas reportadas son: la carga del par GGUF a 4.096 tokens, sin afirmacion alguna sobre calidad de imagen, y la presencia de 32 capas en el LM del GGUF.

## Requisitos de hardware
- Tamano del repo: 18,7 GB, lo que condiciona el almacenamiento en disco tanto para safetensors BF16 troceados como para los GGUF.
- VRAM para safetensors BF16: no disponible con exactitud porque los parametros no estan verificados y el alcance del recuento del repo es no fiable; un checkpoint BF16 de un modelo con tag 4B tipicamente exige del orden de 8 GB mas la sobrecarga de activaciones y del proyector de vision.
- VRAM para GGUF Q8_0 complementado con el proyector F16: inferior a la version BF16, pero el autor solo confirma una carga de prueba a 4.096 tokens y 32 capas, sin cifra de VRAM.
- GPU: no se recomienda ninguna GPU concreta en la informacion disponible (no hay datos de A100, H100 ni RTX 4090).
- Consumer GPU: no confirmado por el autor; debe comprobarse por carga efectiva del GGUF Q8_0 en el equipo objetivo.
- Despliegue: llama.cpp (recomendado por el autor para la conversion), LM Studio (colocando ambos ficheros GGUF en la misma carpeta) y transformers para el checkpoint safetensors. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado en esta ficha |
|---|---|---|---|---|---|
| riteshdevbackup/qwen3.5-4b-abliterated | No disponible (base Qwen3.5-4B) | No disponible | safetensors BF16 + GGUF Q8_0 + mmproj F16 | Apache 2.0 | 0 descargas, 0 likes; sin benchmarks |
| Qwen/Qwen3.5-4B (modelo base) | No disponible en esta fuente | No disponible | safetensors + procesadores de imagen y video | Apache 2.0 (no confirmado en la fuente) | Referencia upstream del checkpoint; conserva la politica de seguridad original |
| Otras releases abliteradas de la comunidad | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

No se dispone de datos que permitan comparar rendimiento numerico con alternativas; la unica diferencia documentada frente al base es la reduccion de rechazos y el riesgo asociado.

## Limitaciones y advertencias
- La ablacion modifica el comportamiento de seguridad del modelo; puede devolver contenido inseguro, inexacto o inapropiado. El autor recomienda un entorno de evaluacion controlado con salvaguardas independientes.
- Riesgo de alucinacion: no evaluado en esta release; la ausencia de benchmarks impide acotar el impacto de la modificacion de pesos.
- No hay medicion de retencion de capacidades en razonamiento, codigo, matematicas ni idiomas.
- El comportamiento multimodal no esta verificado: la carga del par GGUF a 4.096 tokens no demuestra precision de imagen.
- La cuantizacion Q8_0 puede cambiar las salidas respecto al checkpoint BF16; el autor lo advierte de forma explicita.
- El GGUF no incorpora la cabeza MTP del upstream; no se debe esperar decodificacion especulativa basada en MTP.
- Contexto maximo no documentado; solo existe evidencia practica de carga a 4.096 tokens.
- Idiomas soportados no disponibles.
- Reputacion del repositorio limitada: cero descargas, cero likes, artefacto creado y actualizado el mismo dia (27-12-2026) y recuento de parametros no verificado por la plataforma.
- Licencia Apache 2.0 declarada por el autor, pero la modificacion es independiente del upstream; conviene revisar el fichero LICENSE del repo antes de un uso comercial.
- Idoneidad para produccion: no acreditada con los datos disponibles.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/riteshdevbackup/qwen3.5-4b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- llama.cpp (commit usado para la conversion): https://github.com/ggml-org/llama.cpp/tree/7ccfbb8c0393097afe9a23c853d21d49446c2fc7
- Licencia: https://huggingface.co/riteshdevbackup/qwen3.5-4b-abliterated/blob/main/LICENSE
