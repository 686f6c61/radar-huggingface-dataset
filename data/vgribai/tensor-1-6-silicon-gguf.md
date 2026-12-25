# VGribAI/Tensor-1.6-silicon-GGUF

## Resumen

Tensor 1.6 Silicon es un modelo de chat en ingles de 126 millones de parametros desarrollado por VGribAI. Esta ficha corresponde a la distribucion en formato GGUF del checkpoint original, pensada para ejecucion local mediante llama.cpp. El modelo emplea capas de decodificador de Qwen3, pero con un vocabulario propio de tipo byte-level BPE de 32.768 tokens, lo que lo aleja del tokenizador estandar de la familia Qwen.

La relevancia practica de esta publicacion es su huella minima: el archivo Q8_0 ocupa 128,7 MiB e incluye tokenizador y plantilla de chat, de modo que puede ejecutarse en CPU o en GPU de gama baja sin infraestructura dedicada. El repositorio ofrece tres exportaciones del mismo entrenamiento (F16, Q8_0 y Q4_K_M) con sumas de comprobacion SHA-256.

No se trata de un modelo de proposito general competitivo con modelos frontera: es un modelo conversacional pequeno, orientado a pruebas de despliegue, prototipado de plantillas y experimentacion con llama.cpp, con limitaciones explicitamente reconocidas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas de decodificador de Qwen3 |
| Parametros totales | 125.858.560 (126M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 posiciones; ultimo fine-tune con ejemplos de hasta 2.048 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (y FP32 en el checkpoint base) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); checkpoint base en FP32 |

## Arquitectura y entrenamiento

El modelo reutiliza las capas de decodificador de Qwen3, pero sustituye el tokenizador por un vocabulario byte-level BPE propio de 32.768 tokens. Esta combinacion es importante en produccion: una plantilla de chat estandar de Qwen inyecta marcadores de rol distintos, por lo que hay que usar la plantilla Jinja incrustada en el GGUF. El primer turno exacto, con el salto de linea inicial incluido, es `\n### User:\nHello!<|endoftext|>\n### Assistant:\n`, sin token de inicio de secuencia y con parada en `<|endoftext|>` (ID 0).

La conversion se realizo exportando el checkpoint FP32 a F16 GGUF con `gguf-py`, conservando los pesos de normalizacion en FP32. Sobre ese F16 se ejecuto `llama-quantize` de forma separada para Q8_0 y Q4_K_M. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat de un turno o multiturno.
- Razonamiento basico y matematicas simples, con fiabilidad limitada segun el propio autor.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes o razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- Sin capacidades de vision, audio ni modo de razonamiento extendido.
- No es un modelo de codigo especializado; no hay evidencia de rendimiento en generacion de codigo.

## Casos de uso

- Prototipado rapido de interfaces de chat en local: con 128,7 MiB en Q8_0 y plantilla incrustada, permite validar la integracion de un cliente de chat con llama.cpp en cuestion de minutos, aunque el repo no publique datos de benchmark.
- Pruebas de cuantizacion comparativa: el repositorio incluye F16, Q8_0 y Q4_K_M del mismo entrenamiento y el autor recomienda comparar Q4_K_M con Q8_0 cuando importa la redaccion, lo que lo convierte en un caso de laboratorio accesible para medir degradacion por cuantizacion.
- Validacion de plantillas Jinja y tokenizadores en pipelines propios: al usar un vocabulario BPE de 32.768 tokens distinto del de Qwen, sirve para comprobar que un cliente respeta la plantilla incrustada y no inyecta marcadores de rol ajenos.
- Demos educativas de LLM sin GPU: el modelo responde saludos en CPU con builds recientes de llama.cpp (verificado por el autor en b13712 para Windows CPU), lo que permite montar talleres sobre inferencia local sin hardware acelerado.
- Pruebas de regresion de inferencia en CI: al ser un archivo unico con sumas SHA-256 publicadas y una salida determinista conocida (`Hi! How can I help?` con temperatura 0), puede usarse como smoke test de versiones de llama.cpp.
- Evaluacion de latencia en entornos de borde: con 4.096 posiciones de contexto y menos de 130 MiB de pesos, es adecuado para medir throughput en dispositivos con memoria restringida antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de comportamiento reportado por el autor es cualitativo: los tres archivos respondieron `Hi! How can I help?` ante el prompt "Hello!" en llama.cpp build b13712 sobre CPU de Windows, lo que verifica el saludo y el token de parada, no la calidad de respuestas largas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 128,7 MiB en Q8_0, 78,4 MiB en Q4_K_M y 241,2 MiB en F16; hay que sumar memoria para el contexto (4.096 posiciones) y buffers del runtime.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con mas de 1 GB de memoria libre es suficiente.
- Cabe holgadamente en GPU de consumo (RTX 3050, RTX 4060, GTX 1660 y inferiores), ademas de CPU y Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf` o con archivo local), y cualquier runtime compatible con GGUF; no hay datos de integracion con vLLM, TGI, Ollama ni endpoints compatibles verificados mas alla de la etiqueta del Hub.
- Latencia y throughput estimados: no disponibles. El autor solo confirma ejecucion funcional en CPU de Windows con llama.cpp b13712.
- Comando de referencia del autor: `llama-cli -hf VGribAI/Tensor-1.6-silicon-GGUF:Q8_0 --jinja -c 2048 -n 160`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tensor 1.6 Silicon (GGUF) | 126M | 4.096 | Ingles | no disponible | GGUF en Hugging Face (F16, Q8_0, Q4_K_M) |
| Qwen3 0.6B | 0,6B | mayor que 4.096 (no detallado en la informacion) | Multilingue | no disponible en la informacion | Pesos y GGUF en Hugging Face |
| SmolLM2 135M | 135M | no disponible en la informacion | Ingles | no disponible en la informacion | Pesos y GGUF en Hugging Face |

La comparativa no incluye metricas de rendimiento porque no se han publicado datos de benchmarks para Tensor 1.6 Silicon en la informacion disponible. En parametros, el modelo se situa en la liga de los modelos de menos de 200 millones, pero con un contexto de 4.096 posiciones, inferior al habitual en modelos conversacionales de 2024-2026.

## Limitaciones y advertencias

- El autor reconoce que el modelo puede repetirse o ignorar instrucciones simples incluso en precision alta; conviene comparar con F16 antes de atribuir un fallo a la cuantizacion.
- Solo soporta ingles; no hay evidencia de calidad multilingue.
- Ventana de contexto reducida (4.096 posiciones) y entrenamiento limitado a ejemplos de hasta 2.048 tokens, segun el ultimo fine-tune.
- Riesgo de alucinacion alto por tamano y falta de datos de evaluacion; no hay benchmarks que coticen fiabilidad.
- Licencia no disponible: no puede asumirse uso comercial seguro sin consultar al autor.
- Uso obligatorio de la plantilla Jinja incrustada: plantillas estandar de Qwen rompen el formato de rol.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento extendido.
- Popularidad nula en el momento de la ficha (0 descargas, 0 likes) y creacion reciente; no hay evidencia de mantenimiento ni de casos de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/VGribAI/Tensor-1.6-silicon-GGUF
- Checkpoint base FP32: https://huggingface.co/VGribAI/Tensor-1.6-silicon
- Archivo Q8_0: https://huggingface.co/VGribAI/Tensor-1.6-silicon-GGUF/resolve/main/Tensor-1.6-silicon-Q8_0.gguf?download=true
- Archivo Q4_K_M: https://huggingface.co/VGribAI/Tensor-1.6-silicon-GGUF/resolve/main/Tensor-1.6-silicon-Q4_K_M.gguf?download=true
- Archivo F16: https://huggingface.co/VGribAI/Tensor-1.6-silicon-GGUF/resolve/main/Tensor-1.6-silicon-F16.gguf?download=true
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
