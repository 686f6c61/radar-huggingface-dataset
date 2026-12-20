# Rulith/NemoChonk-Nano-95B-A7B-Preview-Rulith-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Rulith-GGUF es una cuantizacion en formato GGUF del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (denominado en la model card "Mistral 5 Nano Preview"), publicada por el usuario Rulith para su uso con el runtime Rulith Inference sobre hardware AMD Strix Halo en Windows. El modelo original es un Mixture-of-Experts de aproximadamente 98.500 millones de parametros totales con unos 7.000 millones de parametros activos por token (de ahi el sufijo A7B), y admite entrada de imagen y texto (pipeline image-text-to-text).

Lo relevante de esta publicacion no es el modelo en si, sino el empaquetado: los expertos enrutados (93.400 millones de parametros) conservan los valores y escalas MXFP4 originales de Mistral sin recuantizar, mientras que los pesos densos (5.000 millones: atencion, capas recurrentes, embeddings y cabeza de salida) pasan de BF16 a Q8_0, unico paso con perdida. El torre de vision y el proyector (1.700 millones) se mantienen en BF16 en un archivo mmproj separado.

La ficha es relevante para desarrolladores que evaluan despliegues locales de modelos MoE multimodales de gran tamano en equipos con 64 GB o mas de memoria de GPU, ya que el repositorio documenta requisitos de memoria, velocidades medidas en un mini PC Strix Halo de 128 GB y checksums SHA-256 de todos los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con capas recurrentes y torre de vision; detalles completos no disponibles |
| Parametros totales | 98.492.739.727 (98,5 B) |
| Parametros activos | 7 B (sufijo A7B); desglose no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, sin recuantizar), Q8_0 (pesos densos), F32 (tensores pequenos: normas, gates, pesos de mezcla), BF16 (torre de vision y proyector) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada, con condiciones para operadores de model-as-a-service y empresas por encima de un umbral de ingresos) |
| Formato de pesos | GGUF en 4 shards (00001 a 00004) mas mmproj BF16 separado; tamano total del repo 58,6 GB |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo Mixture-of-Experts con expertos enrutados (93,4 B de parametros), pesos densos en atencion, capas recurrentes, embeddings y cabeza de salida (5,0 B), tensores pequenos de normas, gates y pesos de mezcla (0,05 B), y una torre de vision con proyector (1,7 B). La presencia de capas recurrentes junto a atencion sugiere una arquitectura hibrida, aunque no se detalla el tipo exacto de atencion ni la composicion de capas. El modelo incluye una cabeza propia de prediccion multi-token (multi-token-prediction) dentro del archivo principal, que permite generacion con borrador y produce el mismo texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card de esta cuantizacion no documenta el entrenamiento del modelo base; solo describe el proceso de conversion a GGUF: los expertos enrutados permanecen en MXFP4 original, los pesos densos se convierten a Q8_0, los tensores pequenos pasan a F32 (los gates constantes del stream se almacenan tras su sigmoide) y la torre de vision se mantiene en BF16 en un archivo mmproj independiente.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en el Hub).
- Entrada multimodal imagen-texto: la torre de vision y el proyector en BF16 permiten procesar imagenes junto a texto.
- Prediccion multi-token integrada: la cabeza de draft permite decodificacion especulativa con el propio modelo, con el mismo texto de salida.
- Razonamiento y codigo: no disponible (no hay documentacion de capacidades especificas en la informacion proporcionada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados en el Hub).
- Modo thinking: no disponible.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: el modelo acepta imagenes y texto, por lo que puede usarse para describir capturas, diagramas o documentos escaneados en un flujo conversacional, siempre que el equipo tenga 64 GB o mas de memoria de GPU.
- Despliegue en mini PC AMD Strix Halo: el repositorio esta optimizado para Rulith Inference sobre Windows con ROCm; con 96 o 128 GB de memoria, los pesos ocupan 52,5 GB en dispositivo y permiten inferencia local sin GPU dedicada de datacenter.
- Prototipado de aplicaciones MoE de gran escala: al conservar los expertos en MXFP4 original y solo recuantizar los pesos densos a Q8_0, sirve para evaluar el comportamiento del modelo base Mistral con una perdida controlada y documentada.
- Generacion con decodificacion especulativa: la cabeza de prediccion multi-token incluida permite acelerar la generacion de 33 a 44-49 tokens por segundo en el hardware de referencia, util en tareas interactivas de chat.
- Evaluacion comparativa de cuantizaciones: los checksums SHA-256 y el desglose tensor por tensor permiten reproducir el empaquetado y comparar calidad frente a otras cuantizaciones del mismo modelo base.
- Procesamiento de prompts largos: con 1.432 tokens por segundo de lectura de prompt en el hardware de referencia, es adecuado para tareas de analisis de documentos extensos una vez confirmada la longitud de contexto del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento medidos que aparecen en la model card son de velocidad, no de calidad: en un mini PC Strix Halo de 128 GB (Radeon 8060S, ROCm), con una peticion y un prompt de 2.048 tokens, se miden 1.432 tokens por segundo de lectura de prompt y 33 tokens por segundo de generacion, que suben a 44-49 tokens por segundo usando la cabeza de draft del propio modelo.

## Requisitos de hardware

- VRAM estimada: 52,5 GB en dispositivo para los pesos; la model card recomienda un ajuste de memoria de GPU de 64 GB o mas (equipos con 96 o 128 GB de memoria).
- GPU recomendadas: el unico hardware documentado es AMD Strix Halo (Radeon 8060S con ROCm) en un mini PC de 128 GB. No hay datos para A100, H100 ni RTX 4090.
- GPU consumer: no cabe en GPUs consumer de 24 GB (RTX 4090) con esta cuantizacion; requiere 64 GB o mas de memoria de GPU.
- Opciones de despliegue: exclusivamente Rulith Inference 0.10.0 o superior. La model card advierte de que los archivos usan una arquitectura y tipos de tensor que otros runtimes GGUF no soportan y no cargaran en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 1.432 tokens/s de lectura de prompt y 33 tokens/s de generacion (44-49 tokens/s con draft) en Strix Halo de 128 GB con ROCm, una peticion y prompt de 2.048 tokens.
- Almacenamiento: 58,6 GB para el repo completo; los cuatro shards y el mmproj deben mantenerse en la misma carpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Rulith-GGUF | 98,5 B totales, 7 B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | GGUF solo para Rulith Inference |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 98,5 B totales, 7 B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales en BF16/MXFP4 de Mistral; runtimes estandar |
| Otras cuantizaciones GGUF del mismo modelo base | 98,5 B totales, 7 B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a la relacion con el modelo base y su licencia.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos solo cargan en Rulith Inference 0.10.0 o superior; la model card indica explicitamente que otros runtimes GGUF no los soportaran.
- Requisito de memoria elevado: 64 GB o mas de memoria de GPU, lo que excluye GPUs consumer habituales y limita el despliegue a equipos de 96 o 128 GB o servidores.
- Cuantizacion con perdida en pesos densos: los 5.000 millones de parametros densos pasan de BF16 a Q8_0; es el unico paso con perdida y puede afectar ligeramente a la calidad respecto al modelo base.
- Licencia con condiciones: la Mistral 5 Ecosystem Open-Weight License es una MIT modificada con obligaciones para operadores de model-as-a-service y empresas por encima de un umbral de ingresos; revisar LICENSE.md antes de uso comercial.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingue sin evaluacion propia.
- Longitud de contexto no disponible: no hay dato publicado en la informacion proporcionada, lo que impide planificar tareas de contexto largo con seguridad.
- Riesgo de alucinacion y sesgos: no hay documentacion especifica en la model card; aplican las limitaciones generales del modelo base Mistral, no evaluadas aqui.
- Tamano de descarga: 58,6 GB de repo mas 3,38 GB del mmproj, con necesidad de verificar checksums SHA-256 tras la descarga.
- Repositorio de terceros: la publicacion es de Rulith, no de Mistral; la model card aclara que los pesos son de Mistral y que solo se ha cambiado el empaquetado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rulith/NemoChonk-Nano-95B-A7B-Preview-Rulith-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Rulith Inference: https://github.com/rulith-dev/rulith-inference
- Licencia: LICENSE.md incluido en el repositorio de Hugging Face
