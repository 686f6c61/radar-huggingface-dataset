# void-mckenzie/Qwen3.8-Flash-Next-Q4KXL-Q8PLE-Basalt

## Resumen

Qwen3.8-Flash-Next-Q4KXL-Q8PLE-Basalt es un paquete de pesos cuantizados en formato `.basalt` del modelo Qwen3.8-Flash-Next, convertidos por el usuario void-mckenzie para su uso con el motor de inferencia Basalt, orientado a GPUs Blackwell (sm_120). Se trata de una conversión derivada de los GGUF UD-Q4_K_XL publicados por unsloth, en la que se sustituye la tabla Engram por una versión Q8_0 (131,2 GiB) o Q5_1 (116,3 GiB) y se conserva el drafter MTP original del checkpoint de Qwen.

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad multimodal (visión y vídeo), contexto nominal de 262.144 tokens ampliado en cabecera a 317.440 y una ventana operativa de hasta 348.160 tokens según las mediciones del autor. El paquete está pensado para despliegue de alto rendimiento en una sola máquina con dos GPUs Blackwell, con decodificación especulativa mediante el drafter MTP, caché KV en int8 y lectura en streaming de la tabla Engram.

Su relevancia radica en que demuestra una ruta de conversión reproducible desde GGUF a un formato optimizado para el motor Basalt, con métricas medidas (240-279 t/s en decodificación greedy sobre una RTX 5090) y soporte de contextos largos concurrentes, algo poco habitual en packs auto-convertidos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tabla Engram y drafter MTP para decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nominales; cabecera parcheada a 317.440; operativo hasta 348.160 |
| Tipos de cuantizacion | Expertos Q4_K (gate/up) y Q5_1/Q8_0 (down); tabla Engram Q8_0 (pack Q8PLE) o Q5_1 (pack Q5PLE); pool denso BF16; caché KV int8 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (motor Basalt bajo MIT) |
| Formato de pesos | `.basalt` (fichero único; origen GGUF UD-Q4_K_XL de unsloth) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con capacidades multimodales. El pack Basalt conserva los expertos byte a byte desde el GGUF UD-Q4_K_XL de unsloth (puertas y proyecciones ascendentes en Q4_K, proyecciones descendentes en Q5_1/Q8_0) y añade una tabla Engram cuantizada que se lee en streaming desde disco. Los 194 pesos de hiperconexión se almacenan en Q8_0 y se cargan en un pool denso BF16 mediante el flag `--compat-bf16`, ya que el motor lee BF16 en ese pool y el redondeo queda por debajo de la cuantización int8 `hc8` que aplica la ruta de decodificación.

La decodificación especulativa se realiza con el drafter MTP original del checkpoint de Qwen (obtenido con `mtp_fetch.py`), no con el `dense.bin` autodestilado. La conversión se hizo con Basalt main (`caa7c7a0`) para el pack Q8PLE y con la rama del PR #782 para el pack Q5PLE, que añade lectura nativa de filas Q5_1 en la tabla Engram. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto muy largas (hasta 348.160 tokens operativos).
- Capacidad multimodal: visión verificada en superficies OpenAI y Anthropic, y vídeo mediante NVDEC a 2 fps con un límite configurable de tokens de vídeo (32.768 en la configuración de ejemplo).
- Decodificación especulativa con drafter MTP, que acelera la generación autoregresiva.
- Soporte de contextos concurrentes: dos contextos distintos de ~262K tokens en paralelo con respuestas coherentes en profundidad y sin OOM.
- Caché KV en int8 con pool completo (`--kv-pool full`) y gestión dinámica de visión (`--vision dynamic`).
- Ejecución con expertos residentes en memoria (`--resident-experts`) para reducir latencia de acceso.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modo de razonamiento explícito en la documentación proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar prompts de hasta 262K-348K tokens, lo que permite cargar contratos, informes o bases de código completas en una sola pasada. La prefill medida (~7.700 tok/s, 33,5 s para 262K tokens) hace viable este escenario en una máquina con dos GPUs Blackwell.
- Asistencia multimodal sobre vídeo: con soporte de vídeo vía NVDEC a 2 fps y un presupuesto de 32.768 tokens de vídeo, es adecuado para resumen y análisis de grabaciones de vigilancia, demos de producto o material formativo.
- Servicio de chat concurrente de largo contexto: la capacidad de mantener dos contextos de ~262K tokens simultáneos con caché KV int8 (7,9/10,2 GiB) permite atender sesiones largas en paralelo sin reiniciar el contexto.
- Generación de código en pipelines internos: el modelo base Qwen3.8-Flash-Next está orientado a tareas de código y razonamiento; el pack permite servirlo localmente con el motor Basalt en un endpoint compatible con OpenAI/Anthropic.
- Evaluación de cuantizaciones: el pack Q5PLE (11,3% más pequeño en disco) sirve como alternativa para comparar calidad frente a Q8PLE antes de fijar una configuración de producción, aunque aún no se ha puntuado frente a una referencia BF16 (KLD/PPL).
- Inferencia de baja latencia en una sola GPU: con una RTX 5090 se obtienen 240-279 t/s en decodificación greedy, adecuado para aplicaciones interactivas con presupuesto de latencia estricto.
- Prototipado de agentes con contexto largo: la combinación de contexto extendido, multimodalidad y streaming de la tabla Engram permite construir agentes que mantienen estado extenso entre pasos sin recargar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas proporcionadas son de rendimiento de inferencia, medidas por el autor:

| Metrica | Q8PLE | Q5PLE |
|---|---|---|
| Decodificación greedy (1 stream, RTX 5090) | 240-279 t/s | no disponible |
| Decodificación a temperatura 1.0 | ~180 t/s | 120,0 t/s |
| Prefill | ~7.700 tok/s (262K en 33,5 s) | 244,5 t/s (32K) |
| Tamaño en disco | 131,2 GiB | 116,3 GiB |
| Caché KV (2 contextos ~262K, int8) | 7,9/10,2 GiB | no disponible |
| Contexto máximo operativo | 348.160 tokens | no disponible |

## Requisitos de hardware

- VRAM estimada: el pack Q8PLE ocupa 131,2 GiB en disco y el Q5PLE 116,3 GiB; con caché KV int8 de ~8-10 GiB por contexto de 262K, se requiere un total de ~140-150 GiB de VRAM para el pack Q8PLE en configuración de dos contextos concurrentes.
- GPUs recomendadas: RTX 5090 (sm_120, Blackwell) como GPU principal; el autor midió con una RTX 5090 más una RTX 5060 Ti como peer. No se reportan pruebas en A100, H100 ni otras arquitecturas.
- Cabe en GPU consumer: sí, en una RTX 5090 sola para un único stream (misma velocidad que con dos GPUs, ~25% menos de throughput concurrente). No cabe en GPUs consumer de gama media por el tamaño del pack.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`), con flags `--gpu`, `--kv int8`, `--max-context`, `--max-running`, `--kv-pool full`, `--vision dynamic`, `--video-max-tokens`, `--resident-experts`. El pack Q5PLE requiere la rama del PR #782 de Basalt. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; prefill de 262K tokens en 33,5 s y decodificación greedy de 240-279 t/s en Q8PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Q4KXL-Q8PLE-Basalt | no disponible (MoE) | 262.144 nominal / 348.160 operativo | 240-279 t/s decode, ~7.700 tok/s prefill | Qwen Community License 1.0 | Hugging Face, formato `.basalt` |
| Qwen3.8-Flash-Next-Q4KXL-Q5PLE-Basalt | no disponible (MoE) | 262.144 nominal / 317.440 cabecera | 120 t/s decode, 244,5 tok/s prefill (32K) | Qwen Community License 1.0 | Hugging Face, formato `.basalt`, requiere PR #782 |
| unsloth/Qwen3.8-Flash-Next-GGUF (UD-Q4_K_XL) | no disponible (MoE) | 262.144 | no disponible | términos de unsloth / Qwen | Hugging Face, formato GGUF |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible (MoE) | 262.144 | no disponible | Qwen Community License 1.0 | Hugging Face, safetensors |

## Limitaciones y advertencias

- El pack es una conversión auto-gestionada por un usuario individual (void-mckenzie), con 0 descargas y 1 like en el momento de la consulta; no es una publicación oficial de Qwen ni de unsloth.
- El motor Basalt emite el aviso "glue off" para las capas de expertos de cuantización mixta (tipos 12/7 y 12/8), un coste conocido de los packs auto-convertidos.
- El pack Q5PLE no se ha evaluado frente a una referencia BF16 (KLD/PPL), por lo que se desconoce la degradación de calidad respecto al original.
- El pack Q5PLE requiere la rama del PR #782 de Basalt; con el main actual el motor rechaza la tabla Engram Q5_1.
- La longitud de contexto operativa (348.160) supera la cabecera parcheada (317.440) porque el motor extrapola; este comportamiento no está validado por el autor más allá de las pruebas mencionadas.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia Qwen Community License 1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar en producción; el motor Basalt es MIT, pero los pesos derivados quedan sujetos a la licencia de Qwen.
- El tamaño del pack (116-131 GiB) limita el despliegue a máquinas con dos GPUs Blackwell o una RTX 5090 en configuración de un solo stream.

## Enlaces

- Hugging Face: https://huggingface.co/void-mckenzie/Qwen3.8-Flash-Next-Q4KXL-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- PR #782 de Basalt (soporte Q5_1 en Engram): https://github.com/jesdga95/basalt/pull/782
