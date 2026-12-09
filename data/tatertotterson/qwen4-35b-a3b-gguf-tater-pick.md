# TaterTotterson/Qwen4-35B-A3B-GGUF-Tater-Pick

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba), distribuido aqui en formato GGUF por el usuario TaterTotterson bajo la etiqueta "Tater Pick". Se trata de un empaquetado curado de la conversion UD-Q4_K_M realizada por Unsloth del modelo original, pensado para su uso con llama.cpp en la aplicacion Tater. El modelo combina capacidades de generacion de texto y comprension de imagenes (pipeline image-text-to-text), lo que lo situa en la categoria de modelos multimodales abiertos.

El repositorio incluye el archivo principal de pesos cuantizados, un proyector de vision independiente (mmproj-F16.gguf) y un manifiesto de origen con revisiones y sumas de verificacion. La nomenclatura "35B-A3B" indica aproximadamente 35 mil millones de parametros totales con unos 3 mil millones activos por token, aunque el dato real de safetensors reportado por Hugging Face asciende a 56.376.690.560 parametros totales, cifra que conviene tratar con cautela por posibles discrepancias entre el conteo del repositorio base y la etiqueta comercial.

Su relevancia actual radica en que ofrece una via practica para ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo mediante cuantizacion Q4_K_M, con soporte para vision y plantilla de chat integrada, y con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal con proyector de vision |
| Parametros totales | 56.376.690.560 (dato de safetensors); la etiqueta comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (unica cuantizacion incluida en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos, en la que solo una fraccion de los parametros totales se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El repositorio incluye, segun la model card, la tabla engram del modelo upstream y tensores MTP (multi-token prediction), lo que sugiere soporte para decodificacion especulativa o prediccion multi-token. La componente multimodal se resuelve mediante un proyector de vision separado en precision F16, copiado sin modificaciones de la misma revision upstream.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a GGUF fue realizada por Unsloth en cuantizacion dinamica UD-Q4_K_M, y este repositorio unicamente fusiona las dos partes upstream con `llama-gguf-split --merge`, preservando contenido de tensores, cuantizacion y plantilla de chat. El comportamiento de razonamiento (etiquetas think) permanece configurable a traves de los ajustes normales de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat integrada.
- Comprension de imagenes mediante el proyector de vision incluido (image-text-to-text).
- Razonamiento configurable mediante etiquetas think en la plantilla de chat.
- Soporte de cuantizacion para ejecucion en CPU y GPU via llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en un equipo de sobremesa gracias a su cuantizacion Q4_K_M y a la plantilla de chat embebida, sin necesidad de conexion a servicios en la nube.
- Analisis de imagenes en local: con el proyector mmproj-F16.gguf se pueden procesar capturas, diagramas o fotografias y generar descripciones o respuestas sobre su contenido, util para herramientas de accesibilidad o catalogacion.
- Prototipado de aplicaciones multimodales: desarrolladores que integran Tater o llama.cpp pueden validar flujos image-text-to-text antes de invertir en infraestructura GPU mayor.
- Documentacion tecnica asistida: el modelo puede resumir y responder preguntas sobre capturas de pantalla de interfaces o diagramas de arquitectura, combinando vision y generacion de texto.
- Educacion y tutoria: explicacion de figuras, graficos o esquemas en entornos sin conectividad, aprovechando la ejecucion local en CPU verificada por el autor.
- Investigacion en eficiencia de MoE: el empaquetado permite reproducir experimentos de inferencia con un modelo de ~35B totales y ~3B activos en hardware modesto, midiendo latencia y consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal en Q4_K_M ocupa aproximadamente 20-22 GB, por lo que se recomienda al menos 24 GB de VRAM para carga completa en GPU; el repo completo pesa 36,1 GB incluyendo el proyector F16.
- GPU recomendadas: RTX 3090/4090 (24 GB) para carga completa en Q4_K_M; A100 o H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, 4090); en tarjetas de 16 GB requeriria offloading parcial a RAM.
- Ejecucion en CPU: verificada por el autor con el binario oficial macOS ARM64 b12977 de llama.cpp, tanto para generacion de texto como para comprension de imagenes.
- Opciones de despliegue: llama.cpp (requiere build reciente con soporte de tokenizer Qwen4), aplicacion Tater; otros motores no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Multimodal, empaquetado para llama.cpp |
| Qwen4-35B-A3B (upstream Unsloth) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (multiples cuantizaciones) | Conversion original, sin fusionar |
| Qwen4-35B-A3B (original Qwen) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Pesos completos, referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia entre la etiqueta comercial (35B) y el conteo real de parametros reportado por Hugging Face (56,4B); conviene verificar antes de dimensionar infraestructura.
- Requiere una build reciente de llama.cpp con soporte de tokenizer Qwen4; versiones antiguas pueden fallar con un pre-tokenizer `qwen4` desconocido.
- Solo se incluye la cuantizacion UD-Q4_K_M; no hay alternativas de mayor o menor precision en este repositorio.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El modelo es un empaquetado de terceros: la responsabilidad de la cuantizacion recae en Unsloth y la del modelo original en Qwen; el autor del repo solo fusiona artefactos.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base original antes de uso comercial.
- El rendimiento en vision depende de cargar correctamente el proyector mmproj-F16.gguf junto al modelo principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TaterTotterson/Qwen4-35B-A3B-GGUF-Tater-Pick
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de Unsloth para llama.cpp: https://unsloth.ai/docs/models/qwen4#run-qwen4-in-llama-cpp
- Release de llama.cpp v1.1.1: https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1
