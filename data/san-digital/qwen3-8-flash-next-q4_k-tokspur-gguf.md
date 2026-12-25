# san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de gran escala desarrollado por Qwen (Alibaba) y redistribuido en formato GGUF cuantizado por el autor san-digital bajo el nombre `Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF`. La ficha corresponde a una cuantización Q4_K específicamente optimizada para Apple Silicon (Metal) mediante el runtime tokspur, que permite ejecutar el modelo completo —un modelo MoE de aproximadamente 177 000 millones de parámetros con 512 expertos enrutados— en un Mac con 128 GB de memoria unificada.

El modelo resuelve el problema de ejecutar localmente un modelo de gran tamaño con capacidades de agente de código y revisión documental, sin coste por token. La cuantización Q4_K reduce el peso de los parámetros a ~4 bits manteniendo el vocabulario, embeddings y cabecera de borrador MTP en archivos separados. La descarga completa (118,2 GB) incluye los expertos enrutados y un borrador MTP integrado para decodificación especulativa.

Su relevancia actual radica en que demuestra la viabilidad de inferencia local de modelos de ~177B en hardware de consumo de gama alta (M5 Max con 128 GB), con ventanas de contexto que alcanzan el millón de tokens en modo experimental y latencias de seguimiento en caché de 435 ms medianos según las pruebas del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mezcla de Expertos) con decodificación especulativa MTP |
| Parametros totales | ~177 000 millones (según la model card); 51 835 944 960 en metadatos del Hub para el GGUF base (cubre solo parte del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1 048 576 tokens en modo experimental (M5 con 128 GB, macOS 27+); 32 768 tokens en modo live-forks |
| Tipos de cuantizacion | Q4_K (pesos GPU), Q8_0 (cabecera MTP), base GGUF con embeddings y vocabulario |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (marcada como "other" en Hugging Face) |
| Formato de pesos | GGUF (Planar Pack v3) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de Transformer con Mezcla de Expertos (MoE), con 512 expertos enrutados según indica la model card. La redistribución GGUF separa el modelo en tres archivos: un GGUF base con embeddings, vocabulario, metadatos y plantilla de chat (29,5 GB), un GGUF principal con los pesos cuantizados en Q4_K mediante Planar Pack v3 (85,9 GB) y una cabecera de borrador MTP compartida en Q8_0 (2,79 GB) para decodificación especulativa. La model card menciona también un segundo drafter opcional, DFlash2, que añade 1,21 GB y habilita funcionalidades como live forks.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La innovación técnica destacable desde el lado de la infraestructura es la decodificación especulativa con MTP y DFlash2, que según el autor reduce el tiempo total de una batería de 208 preguntas sobre archivos de un millón de tokens de 55m 10s a 24m 24s, con 14 respuestas más correctas (136/208 frente a 122/208).

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones multi-turno.
- Razonamiento sobre documentos extensos y archivos de más de un millón de tokens en modo experimental.
- Agente de código: trazado de errores entre archivos y edición abierta en aplicaciones de escritorio según la model card.
- Revisión documental: comprobación de contratos contra políticas y edición en Word según la model card.
- Decodificación especulativa con MTP integrado y drafter alternativo DFlash2 para acelerar la inferencia.
- Live forks: ramificación de conversaciones en un mismo punto hasta 4 respuestas en paralelo (requiere DFlash2 y contexto de 32 768 tokens).
- Caché de prefijos largos: reutilización de texto idéntico en memoria a temperatura cero.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo razonamiento (thinking): la model card menciona que live forks usan thinking desactivado, lo que implica que existe un modo de razonamiento controlable mediante etiquetas think.
- Compatibilidad de endpoints: etiqueta `endpoints_compatible` en Hugging Face.

## Casos de uso

- Agente de código en local: trazado de errores entre múltiples archivos y aplicación de parches directamente desde un editor conectado al servidor tokspur, aprovechando la ventana de contexto extensa y la ausencia de coste por token.
- Revisión de contratos contra políticas internas: el modelo puede analizar acuerdos extensos y comprobar cláusulas concretas (por ejemplo, si un correo cuenta como notificación escrita), con resultados exportables a Word.
- Archivística y búsqueda sobre corpus de un millón de tokens: lectura de archivos largos sintéticos o reales con preguntas posteriores de seguimiento a latencias subsegundo gracias a la caché de prefijos.
- Generación de ramificaciones analíticas (live forks): un asistente puede explorar hasta cuatro hipótesis o respuestas distintas al mismo punto con un único prompt compartido, útil para comparar redacciones o análisis alternativos.
- Asistente de programación en un Mac M5 con 128 GB: ejecución en local sin enviar código a la nube, cumpliendo requisitos de confidencialidad de código propietario.
- Análisis de documentación técnica corporativa: seguir conversaciones multi-turno sobre manuales, normativas o bases de conocimiento internas sin coste de API.
- Prototipado de agentes con tool calling mediante endpoints compatibles con OpenAI, integrándolo en pipelines locales de automatización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente pruebas propias del runtime tokspur sobre dos archivos sintéticos de algo más de un millón de tokens:

| Build | Tiempo total | Respuesta en caché (mediana) | Respuestas exactas |
|---|---:|---:|---:|
| tokspur v0.12.0 | 55m 10s | 931 ms | 122/208 |
| tokspur v0.13.0 (candidato, 17 dic 2026) | 24m 24s | 435 ms | 136/208 |

Estas cifras miden el conjunto (modelo + runtime) en un M5 Max con 128 GB, no el modelo aislado, por lo que no son comparables con resultados de benchmarks de modelos publicados en entornos de investigación.

## Requisitos de hardware

- VRAM/memoria unificada: 128 GB en Apple Silicon es el requisito para el modelo completo con contexto de un millón de tokens (límite configurable `--native-memory-gib 116`). Para 32 768 tokens en modo live-forks también se recomienda 128 GB.
- Compatibilidad: Apple Silicon M1–M4 con Metal 3.2 y macOS 26 o posterior; M5 con Metal 4 y macOS 27 o posterior.
- No está diseñado para GPU NVIDIA/AMD: los pesos están empaquetados en formato Planar Pack v3 para el runtime tokspur sobre Metal.
- Opciones de despliegue: tokspur (v1.0.0 o superior; v1.1.0 recomendado), instalado vía `tokspur` CLI. No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Almacenamiento: 118,2 GB para los tres archivos, o 119,4 GB con el drafter DFlash2 añadido.
- Latencia observada: mediana de 435 ms para respuestas cortas en caché sobre archivos de un millón de tokens (v0.13.0) en M5 Max con 128 GB.
- Alternativa para equipos más pequeños: el autor recomienda Qwen4-35B-A3B-tokspur-DFlash2 a partir de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecución local en Mac |
|---|---|---|---|---|
| Qwen3.8-Flash-Next Q4_K (esta ficha) | ~177B (MoE, 512 expertos) | Hasta 1 048 576 (experimental) | qwen-community-license-1.0 | 128 GB unificado (M5 Max) |
| Qwen4-35B-A3B (tokspur-DFlash2, mismo autor) | 35B (MoE, 3B activos) | No disponible | No disponible | Desde 32 GB |
| Modelos Qwen3.8-Flash-Next en FP16/BF16 (originales de Qwen) | ~177B | No disponible | qwen-community-license-1.0 | No viable en consumo |

La información disponible no incluye modelos equivalentes de otros fabricantes (Llama, DeepSeek, Mistral) con los que comparar directamente dimensiones o benchmarks. Las únicas alternativas documentadas son el propio modelo base en precisión completa (Qwen/Qwen3.8-Flash-Next) y la recomendación del autor para equipos con menos memoria.

## Limitaciones y advertencias

- La cuantización Q4_K introduce pérdida de precisión frente al modelo original; los resultados de benchmarks del base no son extrapolables directamente.
- El número de parámetros mostrado en el Hub (51,8B) no refleja el modelo completo: el total real según la model card es de ~177B, y para ejecutarlo hay que usar los tres archivos juntos con el runtime tokspur.
- El modelo está empaquetado específicamente para tokspur y Apple Metal; no es desconectable a llama.cpp u otros motores GGUF estándar sin conversión.
- El modo de contexto de un millón de tokens es experimental y requiere hardware muy específico (M5 Max, 128 GB, macOS 27+, memoria libre amplia).
- Live forks tiene restricciones: solo texto Chat Completions, temperatura cero, thinking desactivado y sin herramientas ni cadenas de parada personalizadas.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje, puede inventar referencias o resultados en tareas de recuperación documental.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas oficialmente soportados: no disponibles; la model card está en inglés y no declara coberturas multilingües.
- Licencia `qwen-community-license-1.0`: conviene revisar sus términos antes de uso comercial; la etiqueta "other" en Hugging Face indica que no es una licencia estándar SPDX.
- El rendimiento del modelo depende del runtime tokspur; versiones anteriores (v0.12.0) mostraron tiempos totales más de 2× superiores y 14 respuestas correctas menos en las pruebas del autor.
- No hay resultados de benchmarks independientes ni auditorías de terceros sobre esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Alternativa para Mac más pequeños: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Licencia: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/LICENSE
- Runtime tokspur (instalación): https://tokspur.com/get-started/
- Guía de inicio y primera petición: https://tokspur.com/get-started/#first-request
- Documentación de integración con editores y agentes: https://tokspur.com/docs/integrations/#clients
- Documentación de revisión documental: https://tokspur.com/docs/review/#document
- Documentación de live forks y API: https://tokspur.com/docs/api/#live-forks
- Guía de live forks con ejemplo en Python: https://tokspur.com/guides/live-forks/#example
- Documentación de configuración y caché: https://tokspur.com/docs/configuration/#cache
- Resultados públicos del autor: https://tokspur.com/results/
- Resultados de flash-archive: https://tokspur.com/results/#flash-archive
- Resultados de live forks: https://tokspur.com/results/#live-forks
- Ejemplo de bifurcación de respuestas: https://tokspur.com/#supplier-agreement
- Repositorio de tokspur (release v0.12.0): https://github.com/san-digital/tokspur/releases/tag/v0.12.0
- Pull request del v0.13.0 candidato: https://github.com/san-digital/tokspur/pull/42
