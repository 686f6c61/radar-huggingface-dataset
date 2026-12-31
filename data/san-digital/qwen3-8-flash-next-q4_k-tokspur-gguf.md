# san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba), distribuido aquí en una cuantización GGUF Q4_K preparada por el usuario san-digital y optimizada para Apple Silicon mediante el runtime propietario tokspur. El modelo base tiene aproximadamente 177.000 millones de parámetros totales, de los cuales solo una fracción se activa por token, lo que permite ejecutarlo en un Mac con 128 GB de memoria unificada sin intercambio a disco (swap). La cuantización Q4_K reduce el peso a unos 85,9 GB de pesos GPU más 29,5 GB de embeddings y vocabulario, con un total de descarga de 118,2 GB que incluye los 512 expertos enrutados y un drafter MTP integrado.

El problema que resuelve es doble: por un lado, hacer viable la inferencia local de un modelo de escala frontera en hardware de consumo (Apple Silicon M5 Max, macOS 27 o superior para Metal 4); por otro, ofrecer decodificación especulativa de alto rendimiento mediante el drafter DFlash2 (bloque 8, WiSE-FT, 1,21 GB adicionales) y la reutilización de prefijos largos en caché. Con 26.000 tokens de contexto en caché, el primer token se devuelve en 169 ms con `--live-forks` y 178 ms en 4 slots estándar; en repeticiones exactas de 26K la latencia baja a 6 ms.

Es relevante ahora porque demuestra que un MoE de ~177B puede correr localmente con latencias interactivas (62,1 tokens/s en grupos compartidos de 2K, 40,5 tokens/s en grupos de 9K) y ventanas experimentales de hasta 1.048.576 tokens, algo impensable hace poco en un portátil. La contrapartida es que depende de un runtime cerrado (tokspur) y de una licencia comunitaria con restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 512 expertos enrutados, con cabeza MTP integrada y soporte de drafter especulativo DFlash2 |
| Parametros totales | ~177.000 millones (los metadatos del Hub reportan 51.835.944.960 para el GGUF base, que solo cubre parte del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens en modo live-forks; hasta 1.048.576 tokens en modo experimental (M5, macOS 27+, ≥128 GB) |
| Tipos de cuantizacion | Q4_K (pesos GPU) y Q8_0 (cabeza MTP); base en Q4_K con embeddings/vocabulario en el fichero base |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (formato propietario Planar Pack v3 dentro de GGUF para los pesos GPU) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mezcla de expertos con 512 expertos enrutados, lo que explica la relación entre los ~177B parámetros totales y un coste de inferencia mucho menor por token. El paquete incluye además una cabeza de predicción multi-token (MTP) integrada, que actúa como drafter nativo para decodificación especulativa, y es compatible con un drafter externo DFlash2 (bloque 8, WiSE-FT, vocabulario de borrador de 98.304 tokens, verificación con filas `budget8` en Metal 4). La cuantización Q4_K se empaqueta en dos ficheros: uno base con embeddings, vocabulario, metadatos y plantilla de chat (29,5 GB) y otro con los pesos GPU en formato Planar Pack v3 (85,9 GB), más el drafter MTP en Q8_0 (2,79 GB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similar. Tampoco se detalla el mecanismo de enrutamiento de expertos ni si emplea atención lineal o alguna variante híbrida. Las innovaciones técnicas documentadas son de inferencia, no de entrenamiento: decodificación especulativa con DFlash2, caché de prefijos compartidos (`--shared-prefix-cache`), bifurcaciones de KV en vivo (`--live-forks`) y un modo de memoria nativa de 116 GiB con `--kv-mode share` para ventanas de un millón de tokens.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida.
- Razonamiento y resolución de problemas de varios pasos (modo de pensamiento activable, con etiquetas think).
- Generación y revisión de código, orientada a agentes de programación que rastrean errores entre ficheros.
- Revisión de documentos largos (contratos, acuerdos con proveedores) con preguntas de seguimiento sobre el mismo texto.
- Soporte de tool calling y function calling en modo estándar (no en modo live-forks, que exige temperatura cero, pensamiento desactivado y sin herramientas).
- Capacidades de agente con bifurcaciones de contexto: hasta 3 respuestas adicionales desde el mismo punto de la conversación.
- Ventana de contexto extensa: 32.768 tokens en modo live-forks y hasta 1.048.576 tokens en modo experimental.
- Reutilización de caché de prefijos idénticos (25.600 tokens reutilizados en preguntas modificadas de 26K).
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación local: el modelo puede rastrear un fallo a través de varios ficheros y abrir las ediciones resultantes en Word, ejecutándose en un Mac de 128 GB sin coste por token. Es adecuado porque combina contexto de 32K con tool calling y decodificación especulativa que mantiene latencias interactivas.
- Revisión de contratos y políticas: comprobar un contrato contra un conjunto de políticas internas y responder preguntas laterales ("¿el correo cuenta como notificación por escrito?") mientras se resume el documento. La ventana de 26K con caché de prefijos permite cambiar la pregunta final sin reprocesar el documento (169 ms hasta el primer token).
- Análisis de archivos de un millón de tokens: en modo experimental con `--shared-prefix-cache` y `--context-length 1048576`, el modelo respondió 208 preguntas en 24 minutos 24 segundos (frente a 55 minutos 10 segundos en la versión anterior), con 14 respuestas correctas más. Útil para auditoría de repositorios o expedientes completos.
- Asistente de documentación con ramificaciones: usando live forks, una aplicación puede lanzar hasta 3 respuestas alternativas desde el mismo punto de una conversación (por ejemplo, comparar tres redacciones de una cláusula) manteniendo cada rama separada.
- Chat multi-sesión en local: con 4 slots independientes de 2K se alcanzan 49,2 tokens/s (21,3% más rápido que 4 slots estándar), adecuado para equipos pequeños que quieran un asistente interno sin coste por token.
- Integración en editores y clientes de agente: el servidor expone una API compatible con endpoints de Chat Completions y se conecta a editores y agentes mediante las integraciones documentadas de tokspur.
- Evaluación comparativa de modelos: el drafter DFlash2 y las métricas de latencia publicadas permiten medir el impacto de la decodificación especulativa en cargas reales de documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Primer token en pregunta modificada de 26K | 169 ms (`--live-forks`) / 178 ms (4 slots) | M5 Max 128 GB, tokspur v1.4.0, 29-12-2026, cero swap |
| Repetición exacta de 26K | 6 ms | Reutilización de 25.600 tokens en caché |
| Throughput en grupos compartidos de 2K | 62,1 tokens/s | 16 filas (4×4) live grouping |
| Throughput en grupos compartidos de 9K | 40,5 tokens/s | 16 filas (4×4) live grouping |
| Throughput en 4 chats independientes de 2K | 49,2 tokens/s | 21,3% más rápido que 4 slots estándar |
| 208 preguntas sobre archivo de un millón de tokens | 24m 24s (antes 55m 10s), 14 respuestas correctas más | v0.13.0 candidate |

## Requisitos de hardware

- VRAM/memoria unificada: 128 GB en Apple Silicon (M5 Max) para el paquete completo con DFlash2 (119,4 GB) y cero swap; el modo de un millón de tokens usa `--native-memory-gib 116`.
- GPU recomendadas: Apple Silicon M5 Max de 128 GB con macOS 27 o superior para Metal 4; M1 a M4 usan Metal 3.2 con macOS 26 o superior.
- Cabe en GPU de consumo: sí, en Mac con 128 GB de memoria unificada; no hay datos para GPUs NVIDIA/AMD en esta ficha.
- Alternativa para equipos más pequeños: el autor remite a Qwen4-35B-A3B-tokspur-DFlash2, que arranca en 32 GB.
- Opciones de despliegue: exclusivamente tokspur v1.4.0 o superior (runtime propietario con servidor HTTP compatible con endpoints de Chat Completions). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; primer token de 169 ms en 26K con caché caliente y 6 ms en repeticiones exactas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (esta ficha) | ~177B totales (MoE, 512 expertos) | 32K (1M experimental) | 62,1 tok/s en 2K compartido; 169 ms TTFT en 26K | qwen-community-license-1.0 | GGUF en Hugging Face, requiere tokspur |
| Qwen4-35B-A3B-tokspur-DFlash2 | 35B totales (A3B activos) | No disponible | No disponible | No disponible | GGUF en Hugging Face, requiere tokspur; arranca en 32 GB |
| Qwen/Qwen3.8-Flash-Next (base) | ~177B totales | No disponible | No disponible | qwen-community-license-1.0 | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks ni de contexto para los modelos comparables más allá de lo indicado; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Dependencia de un runtime propietario (tokspur) y de un formato de pesos no estándar (Planar Pack v3 dentro de GGUF); no es portable a llama.cpp, vLLM ni Ollama.
- El recuento de parámetros que muestra Hugging Face para el GGUF base (51,8B) no refleja el modelo completo; se necesitan ambos ficheros (base + GPU) y el drafter.
- El modo live-forks exige temperatura cero, pensamiento desactivado, sin herramientas y sin cadenas de parada personalizadas; no sirve para agentes de programación ni revisión de documentos.
- El modo de un millón de tokens es experimental, requiere M5 con al menos 128 GB y macOS 27+, y hay que cerrar otras aplicaciones con uso intensivo de memoria; el límite incluye prompt, resultados de herramientas y respuesta.
- La licencia qwen-community-license-1.0 es "other" y puede imponer restricciones al uso comercial; hay que revisar el fichero LICENSE antes de desplegar.
- No hay datos publicados de sesgos, tasas de alucinación ni idiomas soportados; el modelo está orientado a texto y no se documentan capacidades de visión o audio.
- Los benchmarks de rendimiento publicados provienen del propio autor del modelo y de un hardware concreto (M5 Max 128 GB), por lo que no son directamente extrapolables a otros equipos.
- El tamaño de descarga (118,2 GB) y la memoria requerida (128 GB) limitan su uso a estaciones de trabajo de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Alternativa para Mac pequeños: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Licencia: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/LICENSE
- Runtime tokspur (instalación): https://tokspur.com/get-started/#prepare
- Resultados de rendimiento: https://tokspur.com/results/#flash-archive
- Resultados de live forks: https://tokspur.com/results/#live-forks
- Documentación de live forks: https://tokspur.com/docs/api/#live-forks
- Guía de live forks en Python: https://tokspur.com/guides/live-forks/#example
- Configuración de caché: https://tokspur.com/docs/configuration/#cache
- Integraciones con clientes: https://tokspur.com/docs/integrations/#clients
- Ejemplo de revisión de documentos: https://tokspur.com/docs/review/#document
- Demostración de preguntas laterales: https://tokspur.com/#supplier-agreement
