# NeosQ/Swift-Qwen4-35B-A3B-Uncensored-Heretic-MTPLX

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-MTPLX es un paquete de cuantizacion mixta en formato MTPLX (MLX para Apple Silicon) del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, un Qwen4 de 35B de parametros totales con arquitectura MoE y aproximadamente 3B de parametros activos. Lo publica el usuario NeosQ en Hugging Face con licencia Apache 2.0 y pipeline image-text-to-text, lo que confirma que el modelo base incluye torre de vision.

El paquete ofrece dos variantes de cuantizacion sobre los mismos pesos fuente: Optimized-Quality (8 bits con grupo 64 en el cuerpo y cabecera MTP en 8 bits, unos 49 GiB de descarga y 38,5 GB residentes) y Optimized-Speed (expertos en 4 bits con grupo 32, atencion en 8 bits y cabecera MTP en 4 bits, unos 35 GiB de descarga y 24 GB residentes). Ambas conservan la cabecera MTP nativa, los 333 tensores BF16 de la torre de vision y una tabla n-gram de 20B con lectura en streaming desde SSD.

Su relevancia radica en que permite ejecutar un MoE de 35B con contexto de 1M y decodificacion especulativa nativa (MTP) en Macs con Apple Silicon de 48-64 GB o mas, con ganancias medidas de hasta 2,19x en tok/s frente a desactivar la especulacion. El modelo base esta "abliterated" (sin rechazos), lo que elimina las negativas del modelo original y traslada al operador la responsabilidad de anadir capas de proteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (Qwen4), con torre de vision BF16 y cabecera MTP nativa |
| Parametros totales | 35B (denominacion del modelo: Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | Quality: 8-bit g64 cuerpo + 8-bit MTP; Speed: 4-bit g32 expertos + 8-bit atencion + 4-bit MTP; n-gram 4-bit g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MTPLX (MLX), dos subdirectorios: Optimized-Quality y Optimized-Speed |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 MoE de 35B parametros totales con 3B activos por token, disenado para inferencia eficiente. La variante publicada por NeosQ no reentrena pesos: aplica un esquema de cuantizacion mixta especifico para MLX/MTPLX que mantiene en BF16 las capas sensibles (hiperconexiones, normalizaciones, parametros recurrentes y convolucionales de GDN, y los 333 tensores de la torre de vision), cuantiza el cuerpo del modelo a 8 o 4 bits segun la variante y conserva la cabecera MTP (multi-token prediction) nativa para decodificacion especulativa.

La innovacion tecnica principal es la combinacion de MTP nativo con una tabla n-gram de 20B leida en streaming desde SSD, que permite decodificacion especulativa sin cargar la tabla completa en memoria. El modelo base, segun la model card, ha sido sometido a "abliteration", un procedimiento de ablacion de direcciones de rechazo en el espacio de activaciones que elimina el comportamiento de negativa ante peticiones que el modelo original rechazaria. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con tres niveles configurables (off, default, maximo).
- Generacion de codigo, con tasas de aceptacion de borradores especulativos superiores al 90% en tareas de codigo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision BF16 completa de 333 tensores.
- Contexto largo de hasta 1M tokens.
- Decodificacion especulativa nativa mediante cabecera MTP, con profundidades configurables D1, D2 y D3.
- Servidor compatible con APIs de OpenAI y Anthropic mediante `mtplx serve`.
- Comportamiento sin rechazos (uncensored/abliterated) por diseno del modelo base.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar codigo en un flujo interactivo con contexto de 1M tokens y decodificacion especulativa MTP que alcanza 176,1 tok/s en la variante Speed con D2, lo que lo hace viable para edicion asistida en tiempo real sin depender de la nube.
- Analisis de documentos extensos: el contexto de 1M tokens permite procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, con la tabla n-gram en SSD para no agotar la memoria unificada.
- Procesamiento de imagenes y texto: el pipeline image-text-to-text con torre de vision BF16 permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas tecnicos.
- Prototipado de agentes y razonamiento multi-paso: los modos de pensamiento configurables (off, default, maximo) permiten ajustar el coste computacional segun la tarea, desde respuestas rapidas hasta cadenas de razonamiento profundas.
- Generacion de contenido sin restricciones tematicas: al estar abliterated, el modelo responde a peticiones que el modelo original rechazaria, util para investigacion sobre sesgos, red teaming o generacion de contenido creativo sin filtros, siempre con capas de proteccion propias.
- Despliegue local con API compatible: `mtplx serve` expone endpoints compatibles con OpenAI y Anthropic en `http://127.0.0.1:8000`, lo que permite sustituir llamadas a APIs externas en herramientas existentes sin modificar el codigo cliente.
- Evaluacion de tecnicas de decodificacion especulativa: el paquete incluye 24 configuraciones de benchmark (escenario x profundidad x modo de pensamiento) que sirven como referencia reproducible para estudiar el impacto de MTP en throughput.

## Benchmarks y rendimiento

Los datos publicados corresponden a decodificacion en tok/s sobre un MacBook Pro M5 Max de 128 GB con macOS 27.2.1, perfil `turbo`, tabla n-gram en SSD, limite de 768 tokens y prompts cortos de 40-60 tokens.

### Optimized-Speed (mejor configuracion por escenario)

| Escenario | Modo pensamiento | Sin MTP | Mejor con MTP | Profundidad | Ganancia |
|---|---|---:|---:|---|---:|
| Long text | off | 75,1 | 116,2 | D2 | 1,55x |
| Long text | default | 74,8 | 117,0 | D1 | 1,56x |
| Long text | max | 76,2 | 123,1 | D3 | 1,61x |
| Code | off | 77,5 | 170,0 | D3 | 2,19x |
| Code | default | 80,2 | 176,1 | D2 | 2,19x |
| Code | max | 77,3 | 141,0 | D3 | 1,83x |

### Optimized-Quality (mejor configuracion por escenario)

| Escenario | Modo pensamiento | Sin MTP | Mejor con MTP | Profundidad | Ganancia |
|---|---|---:|---:|---|---:|
| Long text | off | 67,9 | 106,1 | D2 | 1,56x |
| Long text | default | 67,2 | 106,6 | D2 | 1,59x |
| Long text | max | 67,7 | 102,1 | D2 | 1,51x |
| Code | off | 70,7 | 142,7 | D3 | 2,02x |
| Code | default | 67,9 | 124,8 | D2 | 1,84x |
| Code | max | 67,0 | 123,1 | D3 | 1,84x |

Tasas de aceptacion de borradores: en codigo alcanzan el 96% en Speed/D3 y el 94% en Quality/D1; en texto largo se mueven entre el 62% y el 75%. La variante Speed es entre un 25% y un 40% mas rapida que Quality en la misma configuracion. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: Optimized-Speed requiere 48 GB o mas (unos 24,0 GB residentes); Optimized-Quality requiere 64 GB o mas (unos 38,5 GB residentes).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; los datos publicados se obtuvieron en un MacBook Pro M5 Max de 128 GB. No hay datos para GPUs NVIDIA en esta informacion.
- Cabe en consumer GPU: si, en Macs con Apple Silicon de 48 GB o mas; no hay confirmacion para GPUs de consumo NVIDIA porque el formato es MLX/MTPLX.
- Opciones de despliegue: MTPLX 3.0.1 o superior con `mtplx serve`, que expone API compatible con OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 123,1 tok/s (Speed, texto largo, D3, modo max) y 176,1 tok/s (Speed, codigo, D2, modo default) como picos; 106,6 y 142,7 tok/s en Quality.
- Almacenamiento: descarga de 49 GiB (Quality) o 35 GiB (Speed); la tabla n-gram de 20B se lee en streaming desde SSD, por lo que se recomienda SSD rapido.
- Nota: `mtplx serve` descarga por defecto un DFlash2 block drafter de unos 769 MB; se puede omitir con `--no-drafter`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-MTPLX (este) | 35B totales / 3B activos | 1M | MTPLX (MLX) | Apache 2.0 | Hugging Face, subdirectorios Quality y Speed |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos | no disponible | safetensors | no disponible en esta ficha | Hugging Face (modelo base) |
| NeosQ/Qwen4-35B-A3B-Uncensored-MTPLX | 35B totales / 3B activos | no disponible | MTPLX (MLX) | no disponible en esta ficha | Hugging Face (misma receta de cuantizacion, distinto modelo base) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoria; la unica comparacion publicada es la de throughput entre las dos variantes de cuantizacion del propio paquete.

## Limitaciones y advertencias

- El modelo base esta abliterated: se han eliminado las direcciones de rechazo, por lo que respondera a peticiones que el modelo original rechazaria. No incluye guardas de seguridad; el operador debe anadir capas de moderacion antes de exponerlo a usuarios finales.
- La cuantizacion puede alterar el comportamiento de rechazo y de razonamiento respecto al modelo fuente; la propia model card pide evaluarlo de forma independiente.
- El contrato de ejecucion esta marcado como "unverified": `verified_on` vacio y `exactness_baseline = pending_full_load`. No hay sello de verificacion oficial del runtime.
- Los datos de velocidad provienen de una sola maquina (M5 Max de 128 GB) con prompts cortos; no se extrapolan a otros Macs ni cubren contexto largo, entrada de vision ni procesamiento por lotes concurrente.
- El limite de 768 tokens usado en los benchmarks trunca parte de las salidas en modo de pensamiento maximo, por lo que esos numeros solo son comparables en velocidad, no en calidad de respuesta.
- El repositorio no tiene `config.json` en la raiz: `mtplx serve --model <repo-id>` devuelve 404 y es necesario descargar primero el subdirectorio correspondiente.
- La model card esta en chino e ingles; no hay informacion sobre idiomas soportados ni sobre sesgos conocidos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NeosQ/Swift-Qwen4-35B-A3B-Uncensored-Heretic-MTPLX
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Paquete MTPLX previo con la misma receta: https://huggingface.co/NeosQ/Qwen4-35B-A3B-Uncensored-MTPLX
- README en ingles del paquete: ./README.en.md (relativo al repositorio)
