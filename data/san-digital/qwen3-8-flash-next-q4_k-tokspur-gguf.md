# san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF

## Resumen

Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-Flash-Next (Qwen), publicada por el usuario san-digital el 13 de noviembre de 2026. El modelo base tiene 177.000 millones de parámetros según la model card, y esta versión lo empaqueta para ejecutarse íntegramente en Macs con Apple Silicon y al menos 128 GB de memoria unificada, sin coste por token.

El paquete no es un GGUF convencional: está dividido en tres ficheros (un GGUF base con embeddings y vocabulario, un GGUF con los pesos en formato Planar Pack v3 e incluido un cabezal MTP, y un drafter DFlash2 opcional) que requieren el runtime propietario tokspur v1.2.0. No obstante, los metadatos del Hub reportan solo 51.835.944.960 parámetros para el GGUF base, por lo que el recuento completo del modelo según la model card es de 177B.

Su relevancia radica en que demuestra la viabilidad de servir un modelo MoE de esa escala en hardware de consumo con Mac, con decodificación especulativa (DFlash2 y MTP) y KV forks en vivo que permiten ramificar respuestas sobre contexto largo compartido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (no se detalla en la información disponible) |
| Parámetros totales | 177.000 millones (según la model card del autor); 51.835.944.960 reportados en los metadatos del Hub para el GGUF base |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (ventana experimental en M5 con macOS 27+ y 128 GB); 32.768 tokens en modo estándar |
| Tipos de cuantizacion | Q4_K (pesos GPU, Planar Pack v3) y Q8_0 (cabezal draft MTP) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | GGUF (dividido en tres ficheros: base, pesos GPU y cabezal MTP) |

Tamaños de fichero:

| Fichero | Tamaño | Contenido |
|---|---|---|
| `Qwen3.8-Flash-Next-Q4_K.tokspur.gguf` | 85,9 GB | Planar Pack v3 con los pesos de GPU |
| `Qwen3.8-Flash-Next-base.gguf` | 29,5 GB | Embeddings, vocabulario, metadatos y plantilla de chat |
| `MTP/mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf` | 2,79 GB | Cabezal MTP de borrador integrado |
| Repo completo | 118,2 GB | Los tres ficheros anteriores |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Los datos disponibles permiten afirmar que se trata de un modelo mixto de expertos (MoE) con 512 expertos enrutados, cuya totalidad está incluida en el fichero de 85,9 GB, y que incorpora un cabezal de predicción multi-token (MTP) integrado y un drafter externo DFlash2 de 1,21 GB con un vocabulario de borrador de 98.304 tokens en tokspur v1.2.0.

La cuantización es propia del runtime: el autor etiqueta los pesos como Planar Pack v3 en Q4_K y los separa del GGUF base con embeddings y vocabulario. El despliegue requiere ambos ficheros, ya que el recuento de parámetros que muestra el Hub para el GGUF base cubre solo una parte del modelo. No hay información disponible sobre tokens de entrenamiento, composición del dataset ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida.
- Razonamiento multi-paso y seguimiento de instrucciones, con modo de pensamiento conmutable (las etiquetas think aparecen conceptualmente en el stack de tokspur, que permite desactivar el razonamiento en ciertos modos).
- Agentes de programación y edición de código sobre repositorios; la model card cita explícitamente el rastreo de errores entre ficheros.
- Revisión de documentos largos y contraste con políticas o plantillas (por ejemplo, revisión de contratos con apertura de ediciones en Word).
- KV forks en vivo: hasta tres respuestas adicionales iniciadas sobre el mismo punto de una conversación, usando texto Chat Completions a temperatura cero y con el razonamiento desactivado.
- Reutilización de caché de prefijos largos (hasta 25.600 tokens en pruebas de la model card).
- Ventana de contexto de hasta un millón de tokens en modo experimental.
- Inferencia local sin coste por token sobre Apple Silicon.

## Casos de uso

- Agente de programación local: rastrear un fallo entre varios ficheros, proponer ediciones y aplicarlas desde el editor o IDE conectado al servidor de tokspur, aprovechando el contexto largo para cargar varios módulos del repositorio.
- Revisión de contratos: cargar un acuerdo completo y formular preguntas de cláusulas concretas (por ejemplo, si el correo cuenta como notificación escrita) con dos respuestas independientes mediante live forks sobre el mismo contexto.
- Documentación extensa: consultas sobre archivos de un millón de tokens con caché de prefijo compartido, donde una ventana experimental evita reenviar todo el documento en cada petición.
- Servicio multi-cliente en Mac: cuatro ranuras estándar o forks en vivo para atender varias sesiones de revisión de documentos en paralelo con 40-60 tokens/s por grupo.
- Automatización de cumplimiento: contrastar borradores o contratos contra un catálogo de políticas cargado como contexto fijo y generar ediciones revisables.
- Asistente local con privacidad: ejecución sin salida a la nube en un M5 Max con 128 GB, adecuada para documentación interna o material sensible.
- Investigación y experimentación con MoE a escala: análisis de enrutamiento de 512 expertos y comparación de drafter DFlash2 frente a MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card aporta cifras de rendimiento de despliegue de tokspur v1.2.0 sobre M5 Max de 128 GB (27 de diciembre de 2026):

| Prueba | Resultado |
|---|---|
| Cambio de pregunta final sobre documento de 26K con `--live-forks` | Primer texto en 200 ms |
| Mismo caso con 4 ranuras estándar | Primer texto en 224 ms |
| Reutilización de tokens cacheados en el caso anterior | 25.600 tokens |
| Respuestas de seguimiento con caché (inicio) | 267 ms a 2K, 246 ms a 9K, 200 ms a 26K con live forks; 37 ms en repetición exacta |
| Ventana de un millón de tokens (candidato v0.13.0) | 208 preguntas en 24 min 24 s (frente a 55 min 10 s en v0.12.0), con 14 respuestas correctas más |
| Forks en vivo, grupos compartidos de 2K | 59,8 tokens/s |
| Forks en vivo, grupos compartidos de 9K | 40,3 tokens/s |
| Cuatro chats independientes de 2K | 54,4 tokens/s |
| Mismo conjunto en tokspur v1.1.0 | 49,4, 34,2 y 37,1 tokens/s |

## Requisitos de hardware

- VRAM/memoria unificada: 118,2 GB de descarga (119,4 GB con DFlash2) para el modelo completo; el rango operativo mínimo es 128 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple M5 Max con 128 GB o más; los M1 a M4 requieren Metal 3.2 y macOS 26 o posterior; los M5 con Metal 4 requieren macOS 27 o posterior.
- GPU de consumidor NVIDIA/AMD: no disponible; el paquete está etiquetado para Apple Silicon y Metal y depende de tokspur, por lo que no se documenta despliegue en GPU tipo RTX 4090.
- Hardware inferior: la model card recomienda Qwen4-35B-A3B-tokspur-DFlash2, que parte de 32 GB.
- Despliegue: exclusivamente tokspur v1.2.0 (`tokspur --model flash-next pull --dflash2` y `serve --speed-preset --drafter dflash2`); no se documenta uso con llama.cpp, Ollama, vLLM o TGI.
- Ventana de un millón de tokens: experimental, requiere M5, macOS 27 o superior, al menos 128 GB, `--native-memory-gib 116`, `--kv-mode share` y `--parked-lanes-mib 1024`, además de cerrar otras aplicaciones con uso intensivo de memoria.
- Latencia y throughput: 200-267 ms hasta el primer token en contexto de 26K con caché, y 40-60 tokens/s en grupos de forks en vivo (ver tabla de benchmarks).
- Live forks: limitado a texto Chat Completions a temperatura cero, sin razonamiento ni herramientas ni cadenas de parada personalizadas; el servidor estándar debe reiniciarse para agentes de código o revisión de documentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Q4_K-Tokspur (esta ficha) | 177B totales (51,8B en GGUF base) | Hasta 1M experimental; 32K estándar | qwen-community-license-1.0 | Hugging Face y tokspur (Apple Silicon, 128 GB) |
| Qwen4-35B-A3B-tokspur-DFlash2 | 35B con 3B activos | No disponible | No disponible | Hugging Face y tokspur desde 32 GB |
| Qwen3.8-Flash-Next (base) | 177B | No disponible | qwen-community-license-1.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere tokspur v1.2.0, runtime propietario y específico de Apple Silicon; el GGUF no es portable a llama.cpp, Ollama ni servidores estándar sin soporte del formato Planar Pack v3.
- El modelo completo necesita dos ficheros GGUF; usar solo el GGUF base produce un modelo incompleto. El recuento de parámetros del Hub no refleja el tamaño real del modelo.
- Los live forks no admiten herramientas, cadenas de parada personalizadas ni razonamiento activo, y operan a temperatura cero.
- La ventana de un millón de tokens es experimental, depende de M5 y macOS 27, de 128 GB o más y de parámetros de memoria específicos.
- No se documentan idiomas soportados, por lo que la cobertura multilingüe no puede verificarse.
- No hay resultados de benchmarks estandarizados publicados; las cifras de calidad proceden solo de evaluaciones internas del autor (352 preguntas clasificadas, 208 respuestas).
- La licencia es "other" / qwen-community-license-1.0: debe revisarse el fichero LICENSE antes de cualquier uso comercial o redistribución.
- Riesgo de alucinación y sesgos: no documentado en la información disponible, pero aplicable a cualquier modelo de lenguaje en tareas de recuperación y razonamiento.
- La cuantización Q4_K introduce pérdida de precisión frente al modelo original; no se aporta comparativa de calidad entre el modelo base y esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Alternativa para Mac pequeños: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Licencia: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/LICENSE
- Instalación de tokspur: https://tokspur.com/get-started/#prepare
- Primera petición: https://tokspur.com/get-started/#first-request
- Documentación de integraciones: https://tokspur.com/docs/integrations/#clients
- Documentación de revisión de documentos: https://tokspur.com/docs/review/#document
- API de live KV forks: https://tokspur.com/docs/api/#live-forks
- Guía de live forks: https://tokspur.com/guides/live-forks/#example
- Configuración de caché: https://tokspur.com/docs/configuration/#cache
- Resultados de flash archive: https://tokspur.com/results/#flash-archive
- Resultados de live forks: https://tokspur.com/results/#live-forks
- Ejemplo de revisión de contratos: https://tokspur.com/#supplier-agreement
