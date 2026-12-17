# TRIPqing/Qwen4-8G-Turbo-Win64

## Resumen

Qwen4-8G-Turbo-Win64 es un paquete portable para Windows que distribuye una version cuantizada del modelo Qwen4-35B-A3B en su variante Heretic-v3, una modificacion sin censura del modelo MoE de Qwen. El repositorio, publicado por el usuario TRIPqing, no contiene el modelo original sino un entorno de ejecucion completo: runtime de Python 3.12 embebido, bibliotecas CUDA 12.8/13, scripts de instalacion y un servidor local compatible con la API de OpenAI en el puerto 8051.

El objetivo declarado es ejecutar un modelo MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos sobre GPU consumer de 8 GB de VRAM (RTX 4070 Laptop) y 32 GB de RAM del sistema, manteniendo una ventana de contexto de 1.048.576 tokens con KV cache cuantizada en q8_0. Segun la model card, el autor reporta 186,67 tok/s de pico y 119-134 tok/s en arranque en frio con contexto corto.

La relevancia practica reside en la combinacion de cuantizacion Q4_K_Pure, gestion hibrida de expertos frios en memoria DDR5 y un servidor multimodal con cache visual SHA-256, todo empaquetado para despliegue sin dependencias previas en Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q4_K_Pure para pesos; q8_0 para KV cache; BF16 para indice QSA en VRAM |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, una arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La variante distribuida en este repositorio se denomina Heretic-v3 y, segun las etiquetas del autor, corresponde a una version "uncensored" del modelo base, es decir, con las capas de rechazo o alineacion de seguridad modificadas o eliminadas.

La model card no documenta el proceso de entrenamiento del modelo base: no se indica el numero de tokens de preentrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna mas alla de la designacion MoE.

Las innovaciones tecnicas descritas pertenecen al entorno de ejecucion, no al modelo en si: un indice QSA (Qwen Sparse Attention) residente en VRAM en BF16 que habilita el contexto de 1M, un mecanismo de espejo de expertos frios en memoria DDR5 (`STRATA_POLY_MIRROR_PIN_GIB`) para evitar caidas de rendimiento, y un servidor multimodal con cache visual en dos niveles (L1/L2 SHA-256) y downsampling adaptativo de imagenes historicas cuando se supera el presupuesto de 8.388.608 pixeles.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento y respuesta a instrucciones en modo conversacional.
- Capacidad multimodal: procesamiento de imagenes segun las etiquetas y la descripcion del servidor `strata-vision.exe`.
- Contexto largo de hasta 1.048.576 tokens con KV cache cuantizada en q8_0.
- Servidor local compatible con la API de OpenAI (endpoint `/v1` en `http://127.0.0.1:8051`), lo que permite integracion con clientes que esperan ese formato.
- Ejecucion offline en Windows sin dependencias externas de Python.
- Variante sin censura (Heretic-v3), orientada a casos donde se requiere menor filtrado de contenido.

## Casos de uso

- Analisis de documentos extensos: el contexto de 1M tokens permite cargar libros completos, expedientes o bases de codigo y hacer preguntas sobre ellos sin fragmentacion. La model card reporta 100% de recall en una prueba de aguja en pajar a 198K tokens.
- Asistente local de programacion: el servidor OpenAI-compatible en el puerto 8051 puede conectarse a clientes como Codex o Claude Code, segun la documentacion del repositorio, para autocompletado y generacion de codigo en un equipo Windows sin conexion.
- Procesamiento de imagenes en local: el componente `strata-vision.exe` con cache visual permite reenviar imagenes repetidas con un TTFT de 196 ms (reportado como 405x mas rapido), adecuado para flujos de revision de capturas o documentos escaneados.
- Despliegue en portatil con GPU consumer: con 8 GB de VRAM y 32 GB de RAM, el paquete esta pensado para estaciones de trabajo modestas donde no cabe un modelo de 35B en precision completa.
- Prototipado de agentes con contexto largo: la combinacion de 1M de contexto y API compatible con OpenAI permite construir agentes multi-paso que mantengan historial extenso en memoria local.
- Investigacion sobre modelos sin censura: la variante Heretic-v3 interesa a quienes estudian el efecto de eliminar capas de rechazo en modelos MoE, aunque con las advertencias de seguridad correspondientes.
- Inferencia por lotes en Windows: el rendimiento reportado (186,67 tok/s de pico en RTX 4070 Laptop) lo hace viable para tareas de generacion masiva en local.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento disponibles son mediciones de inferencia del autor:

| Metrica | Valor reportado |
|---|---|
| Pico de generacion (RTX 4070 Laptop 8 GB) | 186,67 tok/s |
| Arranque en frio, contexto corto | 119-134 tok/s |
| TTFT en caliente | 76,0 ms |
| Prefilling a 270K tokens | 934 tok/s |
| Recall en prueba de aguja a 198K tokens | 100% |
| TTFT de reenvio de 3 imagenes (cache visual) | 196 ms (405x de mejora) |
| Reenvio de 5 imagenes 1080p | 392 ms, HTTP 200 estable |

## Requisitos de hardware

- VRAM: 8 GB minimo (RTX 4070 Laptop 8 GB es la referencia del autor). El modelo en Q4_K_Pure mas el indice QSA en BF16 y la KV cache q8_0 se reparten entre VRAM y memoria del sistema.
- GPU recomendadas: NVIDIA RTX 40 series (sm_89) con driver compatible con CUDA 12.8+. La model card exige explicitamente arquitectura sm_89.
- Memoria del sistema: 32 GB minimo para contextos de 200K a 1M. Para contextos largos se recomienda ampliar el archivo de paginacion (`pagefile.sys`) a 32-48 GB.
- Almacenamiento: el repositorio ocupa 15,0 GB en Hugging Face; la model card menciona 33,4 GiB de pesos completos en la instalacion.
- Despliegue: el paquete incluye su propio servidor (`Qwen4.cmd start`) y runtime Python 3.12. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI; el formato GGUF sugiere compatibilidad potencial con llama.cpp pero no esta documentada.
- Latencia y throughput: ver tabla de benchmarks (186,67 tok/s pico, 76 ms TTFT en caliente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B Heretic-v3 (este) | 35B totales / 3B activos | 1M | Apache-2.0 | Variante sin censura, paquete portable Windows, cuantizacion Q4_K_Pure |
| Qwen4-35B-A3B base | 35B totales / 3B activos | no disponible | Apache-2.0 | Modelo original de Qwen, sin modificaciones de censura |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache-2.0 | MoE comparable en filosofia pero con contexto mucho menor |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | MIT | MoE mas pequeno, contexto inferior |

La comparativa se limita a caracteristicas estructurales; no hay datos de benchmarks que permitan comparar calidad de razonamiento o codigo entre estos modelos.

## Limitaciones y advertencias

- La variante Heretic-v3 es una modificacion sin censura del modelo base. No se documenta el metodo de modificacion ni se garantiza que conserve capacidades de seguridad o alineacion del original. Uso en produccion con usuarios finales requiere evaluacion propia de riesgos.
- El modelo solo declara soporte para chino e ingles; el rendimiento en castellano no esta documentado.
- No hay benchmarks publicados, por lo que la calidad del modelo en tareas estandar no puede verificarse con datos independientes.
- El requisito de GPU sm_89 (RTX 40 series) y CUDA 12.8+ excluye generaciones anteriores y GPUs de otros fabricantes.
- El contexto de 1M depende de configuracion de memoria del sistema (pagefile de 32-48 GB) y de mecanismos propietarios del entorno; en configuraciones por defecto pueden aparecer errores HTTP 503/502 segun la propia model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- La licencia Apache-2.0 del repositorio no aclara si cubre tambien los pesos derivados del modelo base ni las implicaciones de la modificacion sin censura.
- El paquete esta orientado exclusivamente a Windows; no se documenta despliegue en Linux o macOS.

## Enlaces

- Hugging Face: https://huggingface.co/TRIPqing/Qwen4-8G-Turbo-Win64
- Mirror en China: https://hf-mirror.com/TRIPqing/Qwen4-8G-Turbo-Win64
- Codigo y parches del motor (GitHub): https://github.com/appergb/Qwen4-8G-Turbo
- Release v1.1.1-turbo: https://github.com/appergb/Qwen4-8G-Turbo/releases/tag/v1.1.1-turbo
- Mirror en Google Drive: https://drive.google.com/drive/folders/1bb7ycUwhioXovh3XWQbGbYdIGDiNJ3cL
