# ryugyosoft/Qwen4-35B-A3B-onwx

## Resumen

Qwen4-35B-A3B-onwx es una conversión del modelo Qwen4-35B-A3B de Alibaba Cloud, empaquetada por el usuario ryugyosoft para su ejecución en las NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx. El modelo original es un transformer híbrido de tipo MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, distribuidos en 256 expertos, y combina 30 capas DeltaNet con 10 capas de atención. Esta conversión no modifica la arquitectura, sino que reorganiza los pesos en formato int4 y añade programas NPU precompilados para que la inferencia se reparta entre la NPU y la CPU.

La relevancia de esta ficha reside en que demuestra la viabilidad de ejecutar un modelo MoE de 35B en hardware de consumo con NPU integrada, algo poco habitual fuera de los entornos de datacenter. El repositorio ocupa 51,8 GB, la descarga principal son 33,1 GB y el uso de memoria en inferencia completa ronda los 21,5 GB, con opción de descargar expertos desde SSD para equipos con menos RAM.

El modelo es multimodal (procesa imagen y texto), soporta japonés e inglés, incluye modo de razonamiento con niveles de profundidad, tool calling y decodificación especulativa mediante capas MTP. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 30 capas DeltaNet y 10 capas de atención, hyper-connections, n-gram embeddings y QSA (atención dispersa) |
| Parametros totales | 35B |
| Parametros activos | 3B por token (256 expertos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | int4 con escalas bf16 cada 128 entradas, doble int4 en matrices de atención (≈8 bits), GPTQ en DeltaNet/atención/expertos compartidos, tabla n-gram en IQ4_NL, KV cache en int8 |
| Idiomas soportados | Japonés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Blobs propietarios de onwx (`blobs/L*.wgt`, `.npz`, `ple_table.bin`, `embed.bf16`); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B sigue el esquema de Qwen3.6 con innovaciones propias de Qwen4: hyper-connections (cuatro flujos residuales mezclados mediante gates de bajo rango), n-gram embeddings en la segunda capa (tabla de 160 millones de filas indexada por hash de los 2-3 tokens anteriores), output gate sigmoide en DeltaNet en lugar de silu, y QSA, que limita la atención a 2.048 tokens relevantes. El MoE cuenta con 256 expertos más uno compartido, con enrutamiento calculado en CPU a fp32.

El proceso de cuantización es destacable por su rigor: el autor documenta que Qwen4 es muy sensible a la cuantización y que un int4 estándar producía una divergencia KL de 0,16 frente a fp32 (frente a 0,004 en Qwen3.6). Para corregirlo aplicó doble int4 en las matrices de atención, GPTQ con calibración de unos 4.000 tokens en DeltaNet, atención y expertos compartidos, y rotación Hadamard con signos aleatorios antes de cuantizar. El resultado final es una KL de 0,07-0,10 frente al modelo original en fp32. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable en tres niveles: low, high y xhigh.
- Procesamiento de imagen (ViT de 27 capas y anchura 1.152, misma estructura que Qwen3.6) y de vídeo mediante fotogramas extraídos en el chat o enviados por API.
- Soporte de tool calling y function calling.
- Capacidades multilingües en japonés e inglés.
- Decodificación especulativa mediante capa MTP (multi-token prediction) activa a temperatura 0, con ganancia de hasta 20 tok/s en generación de código.
- Conversación multi-turno con contexto de hasta 262.144 tokens.
- API compatible con OpenAI en `http://127.0.0.1:8100/v1`.

## Casos de uso

- Asistente local de escritorio con NPU: el modelo se ejecuta íntegramente en un Ryzen AI Max+ 395 con 21,5 GB de memoria, sin GPU dedicada, ofreciendo conversación multimodal con imágenes pegadas en el chat.
- Generación de código en estación de trabajo: con MTP activo a temperatura 0 alcanza unos 20 tok/s en código, suficiente para autocompletado interactivo y generación de funciones en un IDE local.
- Procesamiento de documentos largos en japonés e inglés: la ventana de 262.144 tokens permite analizar contratos, informes o bases de código extensas, aunque la velocidad decae tras 32.000 tokens (de 16-18 tok/s a unos 10 tok/s).
- Automatización de agentes con tool calling: la API compatible con OpenAI permite integrarlo en frameworks de agentes que encadenen llamadas a funciones y razonamiento multi-paso.
- Análisis de imágenes y vídeo en local: codifica una imagen de 512×512 en unos 2 segundos en la NPU, útil para inspección visual, accesibilidad o moderación de contenido sin enviar datos a la nube.
- Despliegue en equipos con poca RAM: configurando los expertos en SSD, el consumo baja a unos 8 GB con rendimiento de 9 tok/s, lo que permite ejecutarlo en portátiles Ryzen AI 300 con 16 GB.
- Servicio interno de inferencia: al exponer una API compatible con OpenAI, puede servir como backend para aplicaciones internas en entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos por el autor en Ryzen AI Max+ 395 son los siguientes:

| Métrica | Windows 11 | Ubuntu 26.04 |
|---|---|---|
| Carga de prompt 1.000 tokens | 1,7 s (560-720 tok/s) | 1,7 s (590-810 tok/s) |
| Carga de prompt 2.000 tokens | 2,7 s | 2,4 s |
| Carga de prompt 8.000 tokens | 10,8 s | 9,6 s |
| Carga de prompt 32.000 tokens | 43,2 s | 37,7 s |
| Generación | 16-18 tok/s (10 tok/s tras 32k) | 16-18 tok/s (10 tok/s tras 32k) |
| Generación con MTP (temp. 0) | 17-20 tok/s | 18-20 tok/s |
| Codificación de imagen 512×512 | ≈2 s | ≈2 s |
| Divergencia KL vs fp32 | 0,07-0,10 | 0,07-0,10 |

## Requisitos de hardware

- NPU XDNA2 obligatoria: Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395) o Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370).
- CPU con AVX-512 para las hyper-connections y n-gram embeddings (los Ryzen AI 300 y Max lo soportan).
- Memoria: 21,5 GB con todos los pesos en RAM, más 24 MB por cada 1.000 tokens de contexto; con expertos en SSD baja a unos 8 GB.
- Sistema operativo: Windows 11 con driver NPU de AMD, o Ubuntu con driver amdxdna y XRT.
- Almacenamiento: 33,1 GB de descarga (51,8 GB de repo); actualización desde onwx 1.7-1.9 de unos 18,7 GB.
- Software: onwx 2.0.0 o superior (versiones anteriores no leen estos ficheros).
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: los pesos son blobs propios de onwx y los programas NPU están precompilados para XDNA2.
- Throughput medido: 560-810 tok/s en carga de prompt, 16-20 tok/s en generación según modo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución en NPU XDNA2 | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-onwx | 35B (3B activos) | 262.144 | Apache 2.0 | Sí, nativa | Blobs onwx |
| Qwen4-35B-A3B (original) | 35B (3B activos) | 262.144 | Apache 2.0 | No | Safetensors |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B (3B activos) | 262.144 | Apache 2.0 | No | GGUF (llama.cpp) |
| Qwen3.6-35B-A3B | 35B (3B activos) | no disponible | no disponible | Parcial (programas NPU reutilizados) | Safetensors / GGUF |

La comparativa con otros modelos de la misma categoría fuera del ecosistema Qwen no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en NPU AMD XDNA2 con onwx 2.0.0 o superior; no es portable a otras plataformas ni a GPUs convencionales.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está documentado.
- La cuantización int4 introduce divergencia KL de 0,07-0,10 frente a fp32, mayor que en modelos menos sensibles; la decodificación MTP puede divergir del muestreo token a token.
- QSA aproxima la atención completa durante la generación (KL 0,007 hasta 4.000 tokens); en contextos muy largos la fidelidad puede degradarse.
- La velocidad cae de 16-18 tok/s a unos 10 tok/s tras 32.000 tokens de contexto.
- Con expertos en SSD el rendimiento baja a 9 tok/s y depende de la velocidad del NVMe.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la model card no incluye garantías sobre el comportamiento del modelo base original.
- La tabla n-gram ocupa 11,5 GB en disco y se lee bajo demanda; en equipos con almacenamiento lento puede penalizar la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onwx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- GGUF de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Instalador de onwx (Windows): https://huggingface.co/ryugyosoft/onwx/resolve/main/install.ps1
