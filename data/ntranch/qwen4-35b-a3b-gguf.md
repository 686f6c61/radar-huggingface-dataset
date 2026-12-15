# NTRanch/Qwen4-35B-A3B-GGUF

## Resumen

NTRanch/Qwen4-35B-A3B-GGUF es un espejo (mirror) de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, un modelo MoE (mixture of experts) multimodal de tipo image-text-to-text desarrollado por el equipo Qwen. El repositorio no contiene pesos originales: redistribuye cuantizaciones producidas por Unsloth (etiqueta `unsloth` y `imatrix`) a partir del modelo base, con licencia Apache-2.0.

El interés de este repositorio es de infraestructura más que de modelado: ofrece ficheros GGUF verificados byte a byte contra el commit `252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c` del repositorio `unsloth/Qwen4-35B-A3B-GGUF`, con hashes sha256 publicados y un escaneo de seguridad declarado (gguf-radar, resultado CLEAN). El repositorio ocupa 56,9 GB e incluye dos variantes de cuantización: una en un único fichero Q8_0 y un conjunto Q4_K_M dividido en dos shards.

Los metadatos del Hub declaran 56.376.690.560 parámetros totales de pesos, lo que no concuerda con el nombre comercial "35B-A3B" (35B totales, 3B activos); esta discrepancia debe tenerse en cuenta antes de planificar despliegues. La model card es extremadamente escueta y no documenta idiomas, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text (según tags `qwen4_moe` y pipeline `image-text-to-text`); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 según metadatos del Hub; el nombre del modelo indica 35B totales (no disponible confirmación oficial) |
| Parametros activos | 3B según el nombre del modelo ("A3B"); no disponible en metadatos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (un solo fichero, 21,76 GB) y UD-Q4_K_M (dos shards, 23,66 GB + 11,52 GB); cuantización con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (según la model card upstream y el campo `general.license` del GGUF) |
| Formato de pesos | GGUF (safetensors no incluido en este repositorio) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con capacidad multimodal de entrada imagen-texto según el pipeline declarado (`image-text-to-text`). Los tags confirman la familia `qwen4_moe`. No se dispone de información sobre el número de expertos, la dimensión de las capas, el mecanismo de atención ni el esquema de enrutamiento.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Las cuantizaciones han sido generadas por Unsloth con calibración imatrix, lo que suele mejorar la calidad de las cuantizaciones de baja precisión respecto a cuantizaciones estándar, pero el repositorio no publica métricas de perplejidad ni evaluaciones comparativas entre Q8_0 y Q4_K_M.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento multimodal imagen-texto según el pipeline declarado (`image-text-to-text`); el alcance exacto (VQA, OCR, descripción de imágenes) no está documentado.
- Razonamiento y código: no disponible (no hay documentación específica).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento con etiquetas think: no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue gestionado, aunque no se detalla.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: la variante UD-Q4_K_M (35,2 GB en dos shards) permite ejecutar el modelo con llama.cpp u Ollama en equipos con 24-48 GB de VRAM o con descarga parcial a RAM, algo inviable con los pesos originales en precisión completa.
- Despliegue en servidores con una sola GPU de 48 GB: la variante Q8_0 (21,76 GB) deja margen para la caché KV y el procesador de visión, siendo adecuada para servicios de inferencia con vLLM o TGI si el soporte GGUF está disponible en la versión desplegada.
- Auditoría y reproducibilidad de artefactos: los hashes sha256 publicados y la verificación byte a byte contra el commit upstream permiten integrar el modelo en pipelines de cadena de suministro con verificación de integridad, un caso poco común en repositorios GGUF.
- Aplicaciones imagen-texto en local: clasificación o descripción de imágenes en entornos con requisitos de privacidad, aprovechando el pipeline image-text-to-text sin enviar datos a la nube.
- Prototipado de asistentes conversacionales: el tag `conversational` y la compatibilidad con endpoints facilitan pruebas rápidas de chat multi-turno antes de decidir un despliegue a mayor escala.
- Evaluación comparativa de cuantizaciones: disponer de Q8_0 y Q4_K_M del mismo modelo en un único repositorio permite medir la degradación de calidad entre ambas variantes en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 requiere al menos ~22 GB solo para pesos, más caché KV y overhead del runtime (estimación práctica de 24-32 GB según contexto); UD-Q4_K_M requiere ~35,2 GB de pesos, más caché KV (estimación práctica de 40-48 GB, o menos con descarga parcial a RAM).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para Q8_0; para Q4_K_M, GPUs de 48 GB (RTX 6000 Ada, A6000) o configuraciones multi-GPU.
- GPU de consumo: Q8_0 puede caber en una RTX 4090 (24 GB) solo con contexto corto y sin margen; Q4_K_M no cabe en una GPU de consumo de 24 GB y requeriría descarga parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp y Ollama (soporte GGUF nativo); vLLM y TGI solo si la versión desplegada soporta GGUF para esta arquitectura; el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de tamaño: los metadatos del Hub declaran 56,4B parámetros totales frente a los 35B que sugiere el nombre del modelo; verificar antes de dimensionar hardware.
- La model card es un espejo de procedencia, no documentación del modelo: no hay información sobre contexto, idiomas, entrenamiento ni evaluación.
- Riesgo de alucinación: no evaluado ni documentado; al ser un modelo conversacional sin benchmarks publicados, debe validarse en el dominio de uso.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen4-35B-A3B por si impone condiciones adicionales (términos de Qwen no verificados en esta ficha).
- El repositorio no ha sido cargado por el autor del espejo ("never been loaded in the estate"): no hay evidencia de que las cuantizaciones funcionen correctamente en inferencia.
- La cuantización Q4_K_M está dividida en dos shards: algunos runtimes requieren fusionarlos o soportar carga multi-shard.
- Idiomas y sesgos: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/Qwen4-35B-A3B-GGUF
- Repositorio upstream de cuantizaciones (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
