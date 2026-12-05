# TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ8-mtp

## Resumen

Qwen4-35B-A3B-abliterated-oQ8-mtp es una cuantizacion en 8 bits del modelo Qwen4-35B-A3B en su variante "abliterated" (sin censura), publicada por el usuario TokenAI-zer en Hugging Face. Se trata de una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros nominales y 3.000 millones de parametros activos por token, segun indica el nombre del modelo, aunque el recuento real de pesos en safetensors asciende a 56.823.261.843 parametros. Incluye capacidades de vision (pipeline image-text-to-text) y soporte de decodificacion especulativa mediante MTP (Multi-Token Prediction).

El modelo esta especificamente empaquetado para Apple Silicon a traves de la libreria MLX y el formato de cuantizacion oQ (optimized Quantization) en 8 bits, lo que lo hace adecuado para inferencia local en equipos Mac con chip de la serie M. Deriva de una cadena de modelos: el base es orcarouter/Qwen4-35B-A3B-abliterated-GGUF, que a su vez es una version sin censura del Qwen4-35B-A3B original. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

Es relevante para desarrolladores que necesitan ejecutar un modelo MoE grande con vision en hardware Apple, manteniendo el modo "uncensored" para tareas donde los filtros de seguridad del modelo original resultan limitantes. No obstante, la informacion publica disponible es muy escasa: no hay model card detallada, datos de entrenamiento, benchmarks ni documentacion tecnica mas alla de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con vision; tags qwen4_moe |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B |
| Parametros activos | 3B por token (segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8); formato oQ optimizado para MLX |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantizado 8-bit; base en GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), segun los tags qwen4_moe y moe. El nombre A3B indica 3.000 millones de parametros activos por token sobre un total nominal de 35.000 millones, aunque el recuento real de pesos en safetensors es de 56.823.261.843 parametros, probablemente porque incluye el encoder de vision y posibles capas adicionales. Incluye soporte de vision (pipeline image-text-to-text) y un mecanismo MTP (Multi-Token Prediction) orientado a decodificacion especulativa, lo que puede acelerar la generacion al predecir varios tokens por paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La variante "abliterated" implica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para eliminar el comportamiento de censura del modelo original; no se documenta el metodo exacto ni el coste en capacidades. La cuantizacion oQ8 es una optimizacion propietaria del ecosistema MLX para Apple Silicon, que busca minimizar la perdida de calidad frente al modelo en precision completa. No hay informacion sobre la innovacion tecnica concreta del MTP ni sobre su tasa de aceptacion.

## Capacidades

- Generacion de texto multimodal: procesa imagen y texto (image-text-to-text), por lo que puede describir imagenes, responder preguntas sobre ellas y realizar OCR basico.
- Razonamiento y generacion de texto en ingles y chino; no se documenta soporte de castellano.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible, pero plausibles en un modelo Qwen4.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "uncensored": la ablacion elimina los rechazos del modelo original, permitiendo respuestas sobre temas que el modelo base filtraria.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Capacidades multilingues limitadas a en y zh segun los metadatos.

## Casos de uso

- Inferencia local en Apple Silicon: el formato oQ8 y la libreria MLX permiten ejecutar el modelo en Macs con chip M-series, aprovechando la cuantizacion de 8 bits para reducir el uso de memoria unificada frente a los pesos completos.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer texto y describir graficos o capturas en flujos de digitalizacion, con la ventaja de ejecutarse en local sin enviar datos a la nube.
- Investigacion sobre alineacion y censura: la variante abliterated permite estudiar el comportamiento del modelo sin filtros de rechazo, util para analisis de sesgos y robustez en entornos controlados.
- Prototipado de asistentes multimodales en Mac: desarrolladores que trabajan en macOS pueden iterar rapidamente con un MoE de 35B sin depender de GPUs dedicadas.
- Generacion de contenido en ingles y chino: redaccion, resumen y traduccion entre ambos idiomas en aplicaciones de escritorio.
- Aceleracion de inferencia con MTP: integracion en pipelines que requieran baja latencia mediante decodificacion especulativa, especialmente en generacion de texto largo.
- Experimentacion con cuantizacion oQ: referencia para comparar la calidad de oQ8 frente a GGUF u otras cuantizaciones en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 62,1 GB en total; en cuantizacion 8 bits los pesos rondan los 56-57 GB, por lo que se necesita un Mac con al menos 64 GB de memoria unificada (idealmente 96 GB o mas para margen de contexto y KV cache).
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 64 GB o superior). No esta pensado para GPUs NVIDIA/AMD en su formato actual MLX.
- Cabe en consumer GPU: en el ecosistema Apple, si en equipos con 64 GB o mas de memoria unificada; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: MLX (libreria principal); el modelo base esta en GGUF, por lo que llama.cpp u Ollama podrian usarse con la version GGUF, no con esta cuantizacion oQ8.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-oQ8-mtp | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Gated en HF, formato MLX 8-bit |
| Qwen4-35B-A3B (original) | 35B nominales / 3B activos | no disponible | no disponible | no disponible |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | 35B nominales / 3B activos | no disponible | no disponible | GGUF en HF |
| Qwen2.5-VL-32B (referencia de la familia) | 32B densos | 128K | Apache 2.0 | Publico en HF |

La comparativa con modelos de la misma categoria es limitada porque no hay datos de rendimiento publicados para este modelo. La diferencia principal frente al original es la ablacion de censura y la cuantizacion oQ8 para MLX; frente a la version GGUF, el formato y el ecosistema de ejecucion (Apple Silicon vs. llama.cpp).

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar.
- La ablacion "abliterated" elimina los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; no es apto para produccion sin moderacion externa.
- Solo soporta ingles y chino segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de benchmarks que permitan evaluar su fiabilidad.
- La cuantizacion en 8 bits puede degradar la calidad respecto al modelo en precision completa; no hay evaluaciones publicadas del impacto.
- Sin model card detallada: se desconoce el dataset de entrenamiento, el metodo de ablacion y las condiciones de uso recomendadas.
- El formato MLX limita el despliegue a hardware Apple; no es portable a GPUs NVIDIA sin conversion.
- Aunque la licencia declarada es Apache 2.0, la cadena de modelos base (orcarouter) podria tener condiciones adicionales no verificadas.
- El recuento real de parametros (56,8B) difiere del nominal (35B), lo que puede afectar a las estimaciones de memoria y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ8-mtp
- Modelo base GGUF: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
