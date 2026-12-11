# Unluckkie/Qwen4-UB-Quants-JNS

## Resumen

Qwen4-UB-Quants-JNS es una suite de cuantizaciones en formato `.jns` del modelo Qwen4-35B-A3B, en su variante refinada "UB" (Unbloated AI). El modelo base, desarrollado por Qwen, es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.800 millones activos por token, diseñado para generación de texto, razonamiento, código y visión. Esta suite la publica el usuario Unluckkie, que no tiene relación oficial con Qwen, Unbloated AI ni el equipo de Janas, y se limita a convertir los pesos a un formato propietario.

La relevancia de esta publicación es doble. Por un lado, ofrece una cuantización Q4_K_XL que reduce el modelo a unos 36 GB manteniendo un perfil de bits no uniforme que prioriza capas de atención y expertos compartidos. Por otro, incluye los cabezales MTP (Multi-Token Prediction) para decodificación especulativa y un proyector de visión en BF16, lo que habilita entradas multimodales. El contexto nativo declarado es de 1 millón de tokens, apoyado en una arquitectura híbrida con atención dispersa que evita que la caché KV crezca de forma desproporcionada.

La advertencia principal es que los ficheros `.jns` solo cargan en los motores Janas y Brebus, no en llama.cpp, Ollama ni LM Studio. Esto limita su adopción a quien esté dispuesto a instalar ese toolchain concreto. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (256 expertos, top-8) con atencion hibrida (GDN + atencion completa dispersa) y tabla n-gram PLE |
| Parametros totales | 35B (modelo base); el repo declara 446.571.248 en safetensors, dato no coherente con el modelo base |
| Parametros activos | ~3.8B (solo si es MoE) |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | Q4_K_XL (perfil Janas nativo, asignacion dinamica de bits) |
| Idiomas soportados | Ingles (segun la model card y los tags); la variante UB corrige bugs multilingues del base, pero no se listan idiomas adicionales |
| Licencia | Apache 2.0 |
| Formato de pesos | `.jns` (Janas/Brebus); proyector de vision en GGUF (BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos y enrutamiento top-8, lo que activa unos 3.800 millones de parámetros por token sobre un total de 35.000 millones. La arquitectura es híbrida: combina capas GDN (probablemente una variante de atención lineal o de estado) con atención completa dispersa, y añade una tabla n-gram PLE. Según la model card, esta combinación hace que el coste de memoria de la caché KV a 1M de tokens sea contenido, de ahí la afirmación de que el contexto largo "sale casi gratis" en esta arquitectura.

La variante UB (Unbloated AI) se presenta como un refinamiento que corrige bugs multilingües del modelo original (caracteres Hanzi espurios) sin degradar el rendimiento en código y razonamiento. La cuantización Q4_K_XL es específica de Janas y asigna bits de forma dinámica a las capas de atención y a los expertos compartidos, en lugar de aplicar una tasa uniforme. El fichero `-mtp.jns` contiene los cabezales de predicción `blk.40` de Qwen, que habilitan decodificación especulativa con una mejora declarada del 15-22% en tareas estructuradas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con contexto nativo de 1M tokens.
- Generación de código, según la model card con "paridad estricta" respecto al base en tareas de código y razonamiento.
- Capacidades de visión: el proyector `mmproj-BF16.gguf` permite procesar imágenes, recibos y PDFs en interfaces web compatibles con Janas.
- Decodificación especulativa mediante los cabezales MTP, con aceleración declarada del 15-22% en tareas estructuradas.
- Soporte multilingüe limitado: la model card solo lista inglés, aunque la variante UB corrige caracteres Hanzi espurios del base.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico en la información disponible.

## Casos de uso

- Procesamiento de documentos largos: con 1M de tokens de contexto y una caché KV contenida por la atención dispersa, el modelo puede ingerir contratos, informes o bases de código completas en una sola pasada sin trocear.
- Análisis de facturas y recibos: el proyector de visión BF16 permite extraer datos estructurados de imágenes en una UI web compatible con Janas, útil para automatizar contabilidad.
- Asistencia sobre PDFs técnicos: combinando visión y contexto largo, se puede consultar documentación escaneada y hacer preguntas sobre ella en la misma sesión.
- Generación de código en local: la cuantización Q4_K_XL reduce el modelo a 36 GB, viable en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU, para autocompletado y refactorización sin enviar código a la nube.
- Despliegue con decodificación especulativa: en tareas estructuradas (JSON, código, plantillas), el drafter MTP acelera la generación un 15-22%, adecuado para pipelines de extracción de datos por lotes.
- Investigación sobre cuantización no uniforme: el perfil Q4_K_XL sirve para comparar el impacto de la asignación dinámica de bits frente a cuantizaciones uniformes en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 36 GB para los pesos principales en Q4_K_XL, más 498 MB del drafter MTP y 903 MB del proyector de visión en BF16. La caché KV a 1M de tokens añade memoria adicional, aunque la model card afirma que el crecimiento es contenido.
- GPU recomendadas: A100 80 GB o H100 para contexto largo sin compromisos; en GPUs de 48 GB (A6000, L40S, RTX 6000 Ada) cabe el modelo, pero el contexto máximo dependerá de la memoria restante para la caché KV.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con esta cuantización; requeriría configuraciones multi-GPU o cuantizaciones más agresivas no listadas en el repo.
- Opciones de despliegue: exclusivamente Janas o Brebus. No es compatible con llama.cpp, Ollama, LM Studio ni vLLM.
- Latencia y throughput: no disponibles. Solo se declara una mejora relativa del 15-22% con decodificación especulativa en tareas estructuradas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| Qwen4-UB-Quants-JNS (esta ficha) | 35B | ~3.8B | 1M | Apache 2.0 | `.jns`, GGUF (vision) | Solo Janas/Brebus; cuantizacion Q4_K_XL |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3.8B | 1M | Apache 2.0 | safetensors, BF16 | Sin cuantizar; requiere ~70 GB en BF16 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia total del toolchain: los ficheros `.jns` no cargan en llama.cpp, Ollama ni LM Studio, lo que reduce drásticamente la portabilidad y el ecosistema disponible.
- Discrepancia en el recuento de parámetros: el repo declara 446.571.248 parámetros en safetensors, cifra incompatible con un modelo de 35B; conviene verificar los pesos antes de usarlos en producción.
- Idiomas: la model card solo lista inglés; el soporte multilingüe real no está documentado más allá de la corrección de caracteres Hanzi.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de alucinación.
- Autoría no oficial: el publicador declara explícitamente no tener relación con Unbloated AI ni con Janas, por lo que no hay garantía de mantenimiento ni de soporte.
- Trazabilidad de la cuantización: no se detallan los criterios exactos de asignación de bits del perfil Q4_K_XL ni se ofrecen métricas de degradación frente al BF16.
- Licencia Apache 2.0 permite uso comercial, pero las herramientas Janas y Brebus tienen sus propias condiciones que deben revisarse por separado.
- Sin datos de benchmarks, no es posible validar las afirmaciones de paridad en código y razonamiento respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Unluckkie/Qwen4-UB-Quants-JNS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Janas: https://github.com/prabanta-dev/janas
- Repositorio Brebus: https://github.com/prabanta-dev/brebus
