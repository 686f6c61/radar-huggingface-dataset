# samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt

## Resumen

Qwen4-35B-A3B-UD-Q8_K_XL-Basalt es un empaquetado no oficial del modelo Qwen4-35B-A3B de Qwen (Alibaba) en formato Basalt, un motor de inferencia alternativo a llama.cpp. El paquete lo publica el usuario samurai-hps y parte del GGUF UD-Q8_K_XL de Unsloth, que es una cuantizacion casi sin perdida de los pesos originales. La conversion preserva los bytes Q8_0 de los expertos enrutados y anade la cabeza MTP (multi-token prediction) del checkpoint BF16 oficial de Qwen, ademas del torre de vision del modelo.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, lo que permite una decodificacion rapida con un coste computacional similar al de un modelo denso de 3B. La relevancia de esta ficha concreta no esta en el modelo en si, sino en el motor Basalt: el autor reporta mejoras de 2,5 a 2,9 veces en velocidad de decodificacion y de 4 a 6 veces en prefill frente a llama.cpp con los mismos pesos, gracias a una gestion de expertos en VRAM y decodificacion especulativa con la cabeza MTP.

El paquete ocupa 57,4 GiB y esta pensado para servir el modelo en local con contexto largo (hasta 256K tokens con cache KV de 8 bits), incluyendo capacidades multimodales de texto, imagen y video desde la actualizacion del 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con cabeza MTP y torre de vision |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 256K tokens (configurado en las pruebas del autor) |
| Tipos de cuantizacion | Q8_0 en expertos enrutados (UD-Q8_K_XL de Unsloth); cache KV int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (`.basalt`), derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: de los 35B parametros totales, solo 3B se activan por token, lo que reduce el coste de inferencia manteniendo la capacidad del modelo completo. Incluye una cabeza de prediccion multi-token (MTP) que actua como drafter para decodificacion especulativa, y un codificador de vision que permite entrada de imagen y video. El paquete Basalt conserva los pesos Q8_0 de los expertos del GGUF de Unsloth y toma la cabeza MTP y la torre de vision del checkpoint BF16 oficial de Qwen.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este paquete no es el entrenamiento, sino el motor Basalt: mantiene todos los expertos en VRAM (25,6 GiB en una RTX 5090 y 6,3 GiB en una RTX 5070 Ti), usa cache KV int8 y activa la decodificacion especulativa MTP con `spec=8` por defecto, lo que explica las ganancias de velocidad reportadas.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Procesamiento de imagen y video (multimodal, pipeline image-text-to-text).
- Entrada de texto, imagen y video combinados.
- Decodificacion especulativa mediante cabeza MTP integrada.
- Soporte de contexto largo (probado con exito hasta 182K tokens en una sesion de agente).
- Generacion de codigo (probado con un programa Python de 1.200 tokens).
- Salida estructurada y JSON (probado en el bench de vision).
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de codigo de contexto largo: el modelo mantiene 257 tok/s de decodificacion mediana con mas de 150K tokens de contexto, lo que permite sesiones de agente de decenas de turnos sin degradacion apreciable de velocidad.
- Analisis de documentos extensos: con 256K de contexto y prefill de 10K a 14K tok/s, se puede procesar un prompt de 78,8K tokens en 6,6 s, adecuado para resumir o consultar contratos, informes o bases de codigo completas.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones donde el usuario adjunta capturas, fotos de producto o documentos escaneados.
- Procesamiento de video: la torre de vision permite describir o extraer informacion de clips, util para moderacion de contenido o generacion de subtitulos.
- Generacion de codigo en produccion: la velocidad de decodificacion (hasta 400 tok/s en salida JSON estructurada) lo hace viable para autocompletado y generacion en pipelines de CI/CD.
- Extraccion de informacion estructurada: la salida JSON a 400-418 tok/s permite convertir documentos o imagenes en registros estructurados a alta tasa.
- Despliegue local en estaciones de trabajo: el paquete cabe en dos GPU consumer (RTX 5090 + RTX 5070 Ti) con todos los expertos en VRAM, sin necesidad de servidores de datacenter.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del autor, no evaluaciones de calidad estandarizadas.

| Prueba | llama.cpp b12973 | Basalt (este pack) | Mejora |
|---|---:|---:|---:|
| Decodificacion, 3 prompts (media ponderada) | 94,0 tok/s | 269,7 tok/s | 2,9x |
| Decodificacion, programa Python de 1.200 tokens | 105,5 tok/s | 265,5 tok/s | 2,5x |
| Prompt de 78,8K tokens + respuesta corta (tiempo total) | 33,2 s | 6,6 s | 5,0x |
| Prefill, tokens nuevos | ~2.400 tok/s | 10.212-13.810 tok/s | 4-6x |

En una sesion de agente real de 49 turnos con 104K-182K tokens de contexto, la decodificacion en Basalt tuvo una mediana de 230 tok/s (257 tok/s por encima de 150K) y el primer token llego en una mediana de 0,4 s. Con vision activada, la decodificacion fue de 400-418 tok/s en salida JSON estructurada y 213-215 tok/s en conversacion.

Comprobaciones de calidad puntuales (identicas en ambos motores): 4/4 preguntas cortas de razonamiento a temperatura 0 y un hecho "needle" encontrado en un prompt de 78,8K tokens. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 57,4 GiB de pesos; en las pruebas, 25,6 GiB en una RTX 5090 (32 GB) y 6,3 GiB en una RTX 5070 Ti (16 GB), con todos los expertos en VRAM.
- GPU recomendadas: RTX 5090 (32 GB) + RTX 5070 Ti (16 GB) como configuracion minima probada; configuraciones con mas VRAM permiten mayor margen de contexto.
- Cabe en GPU consumer: si, en la combinacion de dos tarjetas citada; una sola GPU de 32 GB no es suficiente para el pack completo.
- Opciones de despliegue: motor Basalt (requerido para este formato); el GGUF de origen funciona en llama.cpp b12973 con CUDA 13.5; el modelo base esta disponible en otros formatos para vLLM, TGI u Ollama, aunque no se confirma en la informacion disponible.
- Latencia y throughput: prefill de 10K-14K tok/s, decodificacion de 213-418 tok/s segun tarea, primer token en ~0,4 s de mediana en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-UD-Q8_K_XL-Basalt (este) | 35B | 3B | 256K (probado) | Basalt pack | Apache 2.0 |
| Qwen4-35B-A3B-Basalt (jesdga, oficial NVFP4) | 35B | 3B | no disponible | Basalt pack | Apache 2.0 |
| Qwen4-35B-A3B (GGUF Unsloth UD-Q8_K_XL) | 35B | 3B | 256K | GGUF | Apache 2.0 |
| Qwen4-35B-A3B (checkpoint BF16 oficial) | 35B | 3B | no disponible | safetensors | Apache 2.0 |

La diferencia principal entre el pack de este repositorio y el NVFP4 oficial de jesdga es el tamano: este prioriza fidelidad a los pesos de 8 bits a costa de 57,4 GiB, mientras que el NVFP4 es mas pequeno. Frente a llama.cpp con el mismo GGUF, la ventaja es de velocidad (2,5-2,9x en decodificacion) con calidad identica en las comprobaciones puntuales.

## Limitaciones y advertencias

- Conversion no oficial de la comunidad; no cuenta con el respaldo de Qwen ni de Unsloth.
- Solo funciona con el motor Basalt; no es compatible con llama.cpp, vLLM u Ollama en su formato actual.
- Requiere al menos dos GPU consumer de gama alta (32 GB + 16 GB) para mantener todos los expertos en VRAM.
- Los benchmarks publicados son mediciones de velocidad del autor, no evaluaciones de calidad estandarizadas; las comprobaciones de calidad son puntuales (4 preguntas y un needle).
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados no especificados; el comportamiento multilingue no esta documentado en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la conversion.
- El pack de vision solo esta disponible desde la actualizacion del 7 de diciembre de 2026; la version anterior (texto solo) permanece en el historial git.

## Enlaces

- Hugging Face: https://huggingface.co/samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Pack NVFP4 oficial de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
