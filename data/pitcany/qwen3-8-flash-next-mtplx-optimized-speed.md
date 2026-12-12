# pitcany/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed

## Resumen

Qwen3.8-Flash-Next-MTPLX-Optimized-Speed es un empaquetado cuantizado del modelo Qwen3.8-Flash-Next de Alibaba Qwen, distribuido por el usuario pitcany como espejo byte a byte del repositorio original de Youssofal. El modelo base es un MoE de 126.192.584.851 parámetros totales (125B-A6B según la model card) con arquitectura de generación Qwen4, hibridación GDN MoE, Qwen Sparse Attention y una memoria n-gram de 51B parámetros. Este empaquetado concreto está optimizado para ejecutarse de forma nativa en MTPLX sobre Apple Silicon, con decodificación especulativa multi-token (MTP).

La relevancia del paquete reside en su enfoque de despliegue local: cuantización dinámica de 4 bits con proyecciones de atención en 8 bits, tabla n-gram de 32 GB en streaming desde SSD y un techo de contexto de 262.144 tokens. La model card reporta velocidades de decodificación de 73,5 tok/s con decodificación especulativa frente a 43,8 tok/s en modo autorregresivo simple sobre un MacBook Pro M5 Max de 128 GB, lo que supone un multiplicador de 1,7x.

No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de inferencia: pesos safetensors cuantizados más un runtime JSON que define el contrato de servicio. Su utilidad práctica es permitir ejecutar un modelo de escala 125B en hardware de consumo Apple con memoria unificada alta, manteniendo calidad de atención en contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido GDN con Qwen Sparse Attention y cabeza MTP; pipeline image-text-to-text |
| Parametros totales | 126.192.584.851 (125B-A6B según model card) |
| Parametros activos | 6B (denominación A6B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits dinámico con grupos de 64 pesos; proyecciones QSA en 8 bits; convolución GDN, estados recurrentes, norms, indexador QSA y cabeza MTP en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (incluye sidecar `ngram-table.safetensors` de 32 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE híbrida de la generación Qwen4, con capas GDN (Gated Delta Network) combinadas con mezcla de expertos y Qwen Sparse Attention. Incluye una memoria n-gram de 51B parámetros que actúa como tabla de embeddings independiente y una cabeza de multi-token prediction (MTP) que permite decodificación especulativa con profundidad adaptativa y techo de 3. El paquete preserva la torre de visión en los pesos, de ahí su pipeline image-text-to-text.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se detallan número de tokens, composición del dataset ni si hubo RLHF o DPO. La model card del empaquetado se centra exclusivamente en el proceso de cuantización y en el rendimiento de inferencia. La innovación técnica destacable de este artefacto es la combinación de cuantización selectiva por módulo (4 bits para expertos y matrices densas, 8 bits para proyecciones QSA, 16 bits para componentes sensibles) con streaming de la tabla n-gram desde SSD, lo que reduce la huella residente a aproximadamente 83 GB más el working set.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento multi-paso y modo thinking (la model card menciona configuración de thinking on/off).
- Generación de código: la model card reporta pruebas con OpenCode y Claude Code, incluyendo turnos de hasta 200k tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de visión preservada).
- Decodificación especulativa multi-token nativa mediante cabeza MTP, exacta a cualquier temperatura según el autor.
- Integración con herramientas de agentes de código (OpenCode, Claude Code) como cliente de servidor local vía `mtplx serve`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no se documenta explícitamente en la model card.

## Casos de uso

- Asistencia de código en local con agentes: el paquete está probado con OpenCode y Claude Code, generando turnos de 18.539 tokens de prompt con caché y decodificación a 125,8 tok/s, adecuado para sesiones de refactorización sobre un MacBook Pro M5 Max.
- Análisis de repositorios completos: con 262.144 tokens de contexto y decodificación a 50,3 tok/s sobre turnos de 200k tokens, permite cargar varios ficheros y razonar sobre dependencias sin truncar.
- Generación de aplicaciones completas en una sola pasada: la model card documenta generaciones de 45k a 56k tokens (ejemplo Flappy Bird con effort xhigh) a 66,8 tok/s de media por turno.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede extraer información de capturas, diagramas o PDFs renderizados junto con texto.
- Servidor de inferencia local para equipos pequeños: `mtplx serve` expone el modelo como servidor con contrato de muestreo oficial (temperatura 1.0, top-p 0.95, top-k 20), reutilizable por varias herramientas internas.
- Restauración de sesiones largas: la caché de sesión permite recuperar una conversación de 96.760 tokens en 8 ms, útil para asistentes persistentes que retoman contexto entre invocaciones.
- Investigación sobre decodificación especulativa: el paquete sirve como banco de pruebas reproducible de MTP con profundidad adaptativa sobre Apple Silicon.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia, no de calidad en benchmarks académicos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

| Métrica (M5 Max 128 GB, MTPLX) | Valor |
|---|---|
| Decodificación con MTP especulativo (tarea de código) | 73,5 tok/s |
| Decodificación autorregresiva simple (misma tarea) | 43,8 tok/s |
| Multiplicador especulativo | 1,7x |
| Time to first token, prompt de 4.061 tokens (MTPLX 2.12.0) | 2,88 s |
| Procesamiento de prompt, 4.061 tokens (2.12.0) | 1.453 tok/s |
| Time to first token, prompt de 65.502 tokens (2.12.0) | 60,1 s |
| Procesamiento de prompt, 65.502 tokens (2.12.0) | 1.094 tok/s |
| Decodificación tras prompt de 65.502 tokens (2.12.0) | 63,5 tok/s |
| Prompt de 65.529 tokens con kernels nuevos | 1.548 tok/s |
| Turno OpenCode de 109k tokens | 61,8 tok/s |
| Turno OpenCode de 200k tokens en caliente | 50,3 tok/s |
| Generación completa de 45k-56k tokens | 66,8 tok/s |

## Requisitos de hardware

- Memoria unificada recomendada: 128 GB o más; el paquete alcanza un pico de 87 GiB durante el servicio.
- Peso residente: aproximadamente 83 GB más working set, ya que la tabla n-gram de 32 GB se transmite desde SSD.
- En Macs de 96 GB se recomienda la variante Bare Speed (pico de 78 GiB) del mismo autor.
- Equipos objetivo: MacBook Pro M4 Max y M5 Max con 128 GB; Mac Studio M3 Ultra, M4 Max y M5 Max con 128 GB o más; desde MTPLX 2.12.0 es la primera recomendación en Macs de 256 GB o más.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de MLX y Apple Silicon.
- Despliegue: exclusivamente mediante MTPLX (`mtplx serve`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Descarga: 115,1 GB, incluyendo la tabla n-gram de 32 GB.
- Latencia y throughput: ver tabla de benchmarks; decodificación entre 50,3 y 125,8 tok/s según longitud de contexto y caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MTPLX-Optimized-Speed (este) | 126B totales, 6B activos | 262.144 | qwen-community-1.0 | Hugging Face, MLX/MTPLX | Cuantizado 4/8/16 bits, solo Apple Silicon |
| Qwen/Qwen3.8-Flash-Next (base) | 126B totales, 6B activos | no disponible | qwen-community-1.0 | Hugging Face | Pesos originales sin cuantizar; requiere infraestructura distinta |
| Qwen3.8-Flash-Next-MTPLX-Bare-Speed | 126B totales, 6B activos | 262.144 | qwen-community-1.0 | Hugging Face | Variante más rápida y con menor pico (78 GiB), sin QSA en 8 bits |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento con otras alternativas.

## Limitaciones y advertencias

- El paquete está atado a MTPLX y Apple Silicon; no es portable a CUDA ni a otros runtimes de inferencia.
- Requiere 128 GB de memoria unificada para el pico de 87 GiB; en 96 GB hay que usar la variante Bare Speed.
- La cuantización a 4 bits introduce degradación de calidad frente a los pesos originales, aunque el autor preserva atención y componentes sensibles en 8 y 16 bits.
- El streaming de la tabla n-gram desde SSD introduce dependencia del almacenamiento y puede afectar la latencia en discos lentos.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática; no disponible.
- La licencia qwen-community-1.0 impone condiciones específicas para uso comercial que deben revisarse en el fichero LICENSE antes de desplegar en producción.
- Es un espejo de un repositorio de terceros (Youssofal); la autoría y el mantenimiento corresponden al autor original, no a pitcany.
- No se documenta soporte explícito de tool calling ni de function calling, lo que limita su uso en pipelines de agentes que dependan de esa interfaz.
- El modo thinking y la configuración de muestreo (temperatura 1.0, top-p 0.95, top-k 20) están fijados por el contrato del runtime; desviarse puede alterar la exactitud de la decodificación especulativa.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/pitcany/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed
- Repositorio original espejado: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed
- Variante Bare Speed: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Bare-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- MTPLX: https://mtplx.com
- Guía de ejecución en Mac: https://mtplx.com/models/qwen3.8-flash-next/
- Benchmarks: https://mtplx.com/benchmarks/
- Notas de versión 2.11.3: https://mtplx.com/releases/2.11.3/
- Notas de versión 2.12.0: https://mtplx.com/releases/2.12.0/
