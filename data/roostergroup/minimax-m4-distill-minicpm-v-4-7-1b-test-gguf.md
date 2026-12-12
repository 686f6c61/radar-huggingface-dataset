# RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test-GGUF

## Resumen

MiniMax-M4-Distill-MiniCPM-V-4.7-1B es un modelo de lenguaje de aproximadamente 1.000 millones de parametros (1.006.209.856 exactos) obtenido mediante destilacion de un modelo mayor de la familia MiniMax-M4 sobre la arquitectura MiniCPM-V 4.7. Lo publica el usuario RoosterGroup en Hugging Face como una build de prueba ("test") orientada a evaluacion, sin garantias de produccion. Combina capacidades de generacion de texto con entrada de imagen, ya que el proyector de vision se incluye sin modificar respecto al modelo base.

La relevancia practica de esta ficha esta en su empaquetado GGUF para llama.cpp: ofrece cuantizaciones Q4_K_M y BF16, junto con un tower de vision en F16, lo que permite ejecutar un modelo multimodal de 1B en tarjetas consumer de 8 GB de VRAM. El autor documenta mediciones reales de rendimiento y flags de despliegue, algo poco habitual en modelos de este tamano.

Se trata de un modelo conversacional (pipeline text-generation) con soporte declarado de chino e ingles, licencia MiniCPM y una variante v2 que habilita modo de razonamiento mediante etiquetas think. No es un modelo para produccion: el propio autor lo etiqueta como test build para uso en evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base MiniCPM-V 4.7) con proyector de vision |
| Parametros totales | 1.006.209.856 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (configurado en llama-server con `-c 262144`) |
| Tipos de cuantizacion | Q4_K_M, BF16, F16 (tower de vision); Q3 descartado por lentitud, Q2 descartado por calidad |
| Idiomas soportados | zh, en |
| Licencia | minicpm-model-license (license: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un estudiante de 1B destilado desde MiniMax-M4 sobre la base MiniCPM-V 4.7, que aporta la arquitectura transformer y el tower de vision. El proyector multimodal se conserva sin modificaciones respecto al modelo base, de modo que la entrada de imagen sigue funcionando en las conversiones GGUF. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado: el autor publica dos variantes (original y v2 con modo de razonamiento) y documenta empiricamente los limites de cuantizacion. Q3 resulta mas lento que Q4_K_M por sobrecarga de dequantizacion y Q2 produce salidas degeneradas, por lo que Q4_K_M se establece como suelo practico. Tambien se documenta que micro-batches grandes (`-b 2048 -ub 256` es la pareja que sobrevive) matan el proceso durante prefill alrededor de 175K tokens en una tarjeta de 8 GB, y que el contexto de 262K requiere unos 1,5 GB de KV cache en q8_0, legal solo junto a flash attention.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Entrada de imagen: el tower de vision (mmproj F16) se incluye y funciona con llama.cpp.
- Modo de razonamiento opcional en los ficheros v2, activable por peticion mediante etiquetas think.
- Tool calling con sintaxis XML nativa de MiniCPM (`<tool_call><function=...><parameter=...>`), que requiere un shim para convertirse a `tool_calls` de OpenAI.
- Contexto largo de hasta 262.144 tokens, util para documentos extensos o historiales largos.
- Capacidades de codigo y matematicas: no documentadas explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: posibles via tool calling, pero limitadas por la ausencia de parser nativo en llama-server.

## Casos de uso

- Evaluacion de destilacion: el propio proposito declarado del modelo es servir de banco de pruebas para medir cuanto de un modelo mayor se retiene en un estudiante de 1B; adecuado para experimentos academicos con presupuesto de VRAM minimo.
- Asistente conversacional local en espanol/ingles/chino: con Q4_K_M (672 MB) cabe en cualquier GPU de 8 GB y permite desplegar un chatbot privado sin conexion, aunque el soporte de espanol no esta declarado.
- Procesamiento de imagenes en local: gracias al mmproj F16 se puede hacer captioning, extraccion de texto de capturas o descripcion de imagenes en un portatil con GPU consumer, sin enviar datos a la nube.
- Analisis de documentos largos: el contexto de 262K tokens permite ingerir manuales o expedientes completos en una sola pasada, con la salvedad de que prefill a esa longitud exige ajustar micro-batches.
- Prototipado de agentes con tool calling: util para validar pipelines de agentes en local antes de escalar a modelos mayores, integrando el shim de ~50 lineas que extrae los bloques XML y devuelve `tool_calls` estandar.
- Servicio compatible con OpenAI en hardware modesto: el autor mide 186 tok/s a traves de un proxy compatible con OpenAI, suficiente para demos interactivas o entornos de desarrollo.
- Fine-tuning o experimentacion con cuantizaciones: los ficheros BF16 (1,88-2,02 GB) sirven de referencia de calidad para comparar perdidas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo aporta mediciones de throughput en una RTX 2070 con backend Vulkan:

| Metrica | Valor medido |
|---|---|
| Prefill | ~1700 tok/s |
| Decode a contexto corto | ~180 tok/s |
| Throughput via proxy OpenAI-compatible | 186 tok/s |
| VRAM usada con Q4_K_M y `-ngl 99` | ~4,7 GB de 8 GB |

## Requisitos de hardware

- VRAM para Q4_K_M: ~4,7 GB con todos los layers en GPU (`-ngl 99`); cabe en tarjetas de 8 GB.
- VRAM para BF16: ~2 GB de pesos mas KV cache; el contexto de 262K en q8_0 anade ~1,5 GB.
- Tower de vision: 1,11 GB adicionales en F16.
- GPU recomendadas: RTX 2070 (medido por el autor), cualquier GPU consumer de 8 GB o mas; A100/H100 no documentadas pero sobredimensionadas para 1B.
- Cabe en GPU consumer: si, en tarjetas de 8 GB como minimo; el autor cita explicitamente "8 GB cards".
- Despliegue: llama.cpp (llama-server) con `-fa on -ctk q8_0 -ctv q8_0 --jinja`; compatible con clientes OpenAI via proxy. vLLM, TGI y Ollama no estan documentados en la informacion disponible.
- Latencia: ~180 tok/s de decode en RTX 2070; prefill ~1700 tok/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks para comparar rendimiento. Comparativa estructural con alternativas de tamano similar:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| MiniMax-M4-Distill-MiniCPM-V-4.7-1B | 1,006B | 262.144 | Si (vision) | minicpm-model-license | GGUF |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 | No | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 | No | Llama 3.2 Community | safetensors, GGUF |
| SmolVLM-1.7B | ~1,7B | no disponible | Si (vision) | Apache 2.0 | safetensors |

Los datos de contexto y licencia de las alternativas son de conocimiento general; los de rendimiento no estan disponibles para comparar.

## Limitaciones y advertencias

- Build de prueba: el autor declara explicitamente uso para evaluacion y ninguna garantia de produccion.
- Licencia minicpm-model-license: revisar condiciones antes de uso comercial; no es una licencia permisiva tipo Apache.
- Idiomas limitados a chino e ingles; el espanol no esta declarado y su calidad es incierta.
- Tool calling no nativo en llama-server: sin el shim de ~50 lineas, los frameworks de agentes veran descripciones de acciones en lugar de llamadas reales.
- Cuantizaciones por debajo de Q4_K_M no son viables: Q2 produce basura y Q3 es mas lento que Q4.
- Riesgo de alucinacion propio de un modelo de 1B destilado; no se han publicado evaluaciones de fidelidad.
- Contexto de 262K fragil en hardware modesto: micro-batches grandes matan el proceso en prefill alrededor de 175K tokens.
- Sesgos conocidos: no documentados en la informacion disponible.
- Solo 1 like y 1935 descargas: comunidad practicamente inexistente, sin soporte ni issues resueltos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test-GGUF
- Modelo base: https://huggingface.co/RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test
- llama.cpp: https://github.com/ggml-org/llama.cpp
