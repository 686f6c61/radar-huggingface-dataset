# richard-berry/Matilda-Quokka-1-40B-GGUF

## Resumen

Matilda-Quokka-1-40B-GGUF es una cuantización en formato GGUF del modelo base Maincode/Matilda-Quokka-1-40B, publicada por el usuario richard-berry. Se trata concretamente de una variante IQ3_XS generada con matriz de importancia (imatrix), diseñada para ejecutarse íntegramente en una GPU de 24 GB con una ventana de contexto de 64k tokens. Con un tamaño de fichero de 16,35 GiB, el objetivo es hacer viable un modelo de 40B parámetros en hardware de consumo de gama alta.

El modelo base emplea una arquitectura personalizada denominada `quokka`, que no está soportada por el llama.cpp estándar ni por Ollama o LM Studio. Para ejecutarlo es necesario compilar llama.cpp con un parche específico publicado por Maincode. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Esta ficha resulta relevante para desarrolladores que quieran evaluar modelos de 40B en GPUs de 24 GB (como la RX 7900 XTX o la RTX 4090) con contexto largo, asumiendo la fricción técnica que supone el soporte experimental de la arquitectura quokka.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | quokka (arquitectura personalizada; detalles internos no disponibles) |
| Parametros totales | 40B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 64k tokens (configuración recomendada por el autor de la cuantización) |
| Tipos de cuantizacion | IQ3_XS (imatrix); el repo base ofrece GGUF adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Matilda-Quokka-1-40B-IQ3_XS.gguf`, 16,35 GiB) |

## Arquitectura y entrenamiento

El modelo base Maincode/Matilda-Quokka-1-40B utiliza una arquitectura denominada `quokka`, que requiere un parche específico en llama.cpp (fichero `0001-quokka-architecture.patch`). No se dispone en la información proporcionada de detalles sobre el tipo de transformer, número de capas, mecanismos de atención ni composición del dataset de entrenamiento.

La cuantización IQ3_XS se generó a partir de los pesos BF16 originales en safetensors, convertidos primero a GGUF BF16 con `convert_hf_to_gguf.py --outtype bf16`. La matriz de importancia se construyó sobre una cuantización temporal Q4_K_M usando 100 fragmentos de 512 tokens del dataset `calibration_datav3.txt` de bartowski, ejecutado en una AMD RX 7900 XTX mediante el backend Vulkan. La cuantización final se realizó con `llama-quantize --imatrix imatrix.dat ... IQ3_XS` sobre llama.cpp en el commit `aa16847d7c49c1094d076dc8e1cdd2413b485a98` (tag b13085) con el parche de Maincode aplicado.

## Capacidades

- Generación de texto en formato GGUF para llama.cpp (no se documentan capacidades específicas del modelo base en la información disponible).
- Ejecución con contexto de 64k tokens en GPU de 24 GB usando KV cache en Q8_0.
- Compatibilidad con llama-server para despliegue como servidor HTTP.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local en GPU de 24 GB: el modelo está optimizado para cargarse íntegramente en una RX 7900 XTX o RTX 4090 con `-ngl 99`, permitiendo ejecutar un modelo de 40B sin offloading a CPU.
- Procesamiento de documentos largos: con 64k tokens de contexto y KV cache en Q8_0, es adecuado para resumir o analizar contratos, informes o codebases extensos en una sola pasada.
- Servidor de inferencia personal: mediante `llama-server` se puede exponer una API compatible con OpenAI para integrarla en aplicaciones internas de desarrollo.
- Evaluación de arquitecturas experimentales: útil para investigadores que quieran probar la arquitectura quokka y comparar su comportamiento frente a transformers convencionales.
- Prototipado de asistentes conversacionales de contexto largo: la ventana de 64k permite mantener conversaciones multi-turno extensas sin truncar el historial.
- Experimentación con cuantizaciones IQ3_XS: sirve como referencia para estudiar el impacto de cuantizaciones agresivas con imatrix en modelos de 40B y su relación calidad/velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado es la velocidad de generación medida por el autor de la cuantización en una RX 7900 XTX (24 GB): aproximadamente 31,6 tokens/s con un prompt corto y configuración `-c 65536 -ctk q8_0 -ctv q8_0`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,35 GiB para los pesos en IQ3_XS, más el KV cache en Q8_0 para 64k tokens; el autor confirma que cabe en 24 GB.
- GPU recomendadas: AMD RX 7900 XTX (24 GB, verificada por el autor), NVIDIA RTX 4090 (24 GB), A100/H100 para mayor margen.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con KV cache Q8_0; en GPUs de 16 GB el contexto máximo sería menor.
- Opciones de despliegue: llama.cpp compilado con el parche quokka (llama-server, llama-cli). Ollama y LM Studio no son compatibles actualmente con la arquitectura quokka.
- Latencia y throughput: ~31,6 tokens/s en RX 7900 XTX con prompt corto y contexto 64k configurado.
- Nota: en sistemas con múltiples dispositivos Vulkan (por ejemplo, GPU integrada), usar `--device Vulkan0` para seleccionar la GPU discreta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparación cuantitativa fiable con alternativas de 40B. La información disponible solo permite señalar diferencias estructurales:

| Aspecto | Matilda-Quokka-1-40B-GGUF (IQ3_XS) | Alternativas 40B en GGUF |
|---|---|---|
| Parametros | 40B | ~40B (p. ej. variantes tipo Yi-34B/40B, Mixtral) |
| Contexto | 64k configurado | variable según modelo |
| Licencia | Apache 2.0 | variable |
| Soporte llama.cpp | requiere parche quokka | nativo en la mayoría |
| Tamaño IQ3_XS | 16,35 GiB | similar en cuantizaciones Q3/IQ3 |

No disponible información adicional para comparar rendimiento, calidad o disponibilidad.

## Limitaciones y advertencias

- La arquitectura quokka no está soportada por llama.cpp estándar, Ollama ni LM Studio; es imprescindible compilar llama.cpp con el parche de Maincode.
- Cuantización IQ3_XS: es una cuantización agresiva de ~3 bits, con la consiguiente pérdida de calidad frente a BF16 o cuantizaciones superiores (Q4_K_M, Q5, Q8).
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe adecuado.
- Licencia Apache 2.0: permite uso comercial, pero el parche de arquitectura y el modelo base deben verificarse en su repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumirlas en producción sin verificación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richard-berry/Matilda-Quokka-1-40B-GGUF
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- GGUF del modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B-GGUF
- Parche de arquitectura quokka para llama.cpp: https://huggingface.co/Maincode/Matilda-Quokka-1-40B-GGUF/resolve/main/llama.cpp/0001-quokka-architecture.patch
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
