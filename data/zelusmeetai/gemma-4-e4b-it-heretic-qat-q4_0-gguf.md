# zelusmeetai/gemma-4-E4B-it-heretic-QAT-Q4_0-GGUF

## Resumen

`zelusmeetai/gemma-4-E4B-it-heretic-QAT-Q4_0-GGUF` es una cuantizacion en formato GGUF de un modelo derivado de la familia Gemma 4 E4B, publicada por el usuario zelusmeetai. Se trata de una reedicion "pura Q4_0" del checkpoint `coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic`, pensada para entornos on-device y para el backend Qualcomm Hexagon (NPU) de llama.cpp, que exige pesos por bloques en Q4_0.

El modelo base se presenta como una variante "heretic" de Gemma 4 E4B-it con cuantizacion consciente de cuantizacion (QAT). El repo ocupa 4,3 GB y los metadatos del Hub indican 7.463.013.674 parametros de pesos completos, aunque el nombre "E4B" sugiere una arquitectura de tipo Mixture-of-Experts con parametros efectivos reducidos; no se dispone de datos confirmados sobre esa arquitectura.

Su relevancia practica es acotada: es un artefacto de cuantizacion con 0 descargas y 0 likes, orientado a pruebas de inferencia local y a despliegues en NPU, no a un lanzamiento principal de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4 E4B-it; arquitectura exacta no documentada) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (pura por bloques; `per_layer_model_proj.weight` en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`gemma-4-E4B-it-heretic-QAT-Q4_0.gguf`, 4.255.274.784 B) |

## Arquitectura y entrenamiento

No se documenta en la informacion disponible ni la arquitectura interna (transformer denso, MoE u otra) ni los detalles de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF/DPO o innovaciones tecnicas como decodificacion especulativa. El tag `base_model_relation: quantized` y el nombre del checkpoint indican que el modelo base fue sometido a QAT (cuantizacion consciente de cuantizacion) antes de la cuantizacion final.

El proceso de generacion de este artefacto si esta documentado: se parte de `gemma-4-E4B-it-heretic-QAT-UD-Q4_K_XL.gguf` (repo `buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF`, revision `5b15f41bcbfbd60ba41245d85243efd8976600c5`) y se ejecuta `llama-quantize --allow-requantize --pure ... Q4_0` con llama.cpp release b13368. El objetivo es mantener todos los pesos por bloques en Q4_0, ya que los GGUF publicados mezclan tipos y el backend Hexagon (NPU) de llama.cpp y las pruebas de GPU del autor requieren bloques Q4_0 homogeneos. La excepcion es `per_layer_model_proj.weight`, que llama.cpp mantiene en BF16 para los tensores de la serie E de Gemma 4.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repo.
- Inferencia on-device mediante llama.cpp (tag `on-device`).
- Compatibilidad con endpoints del Hub (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles en la informacion.
- Modo thinking, vision o audio: no disponibles en la informacion.

## Casos de uso

- Inferencia en NPU Qualcomm Hexagon: el artefacto se creo especificamente para el backend Hexagon de llama.cpp, que exige pesos Q4_0 por bloques. Se usaria cargando el GGUF con llama.cpp en dispositivos con esa NPU para ejecutar generacion de texto local sin mezcla de tipos de cuantizacion.
- Pruebas de autoverificacion en GPU: el autor menciona que sus pruebas de GPU requieren Q4_0 puro; este archivo sirve como referencia reproducible (SHA-256 documentado) para validar kernels de cuantizacion Q4_0.
- Despliegue local en equipos de consumo: con 4,3 GB de pesos en Q4_0, el modelo cabe en GPUs de consumo de 6-8 GB de VRAM usando llama.cpp u Ollama, para asistencia conversacional offline.
- Integracion en pipelines de CI con `llama-quantize`: al documentarse el comando exacto y el commit de origen, se puede reproducir la cuantizacion en un pipeline para verificar que el proceso produce un binario identico (comparando el SHA-256 `bd8df75e...`).
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad de Q4_0 puro frente a mezclas como Q4_K_XL en el mismo modelo base, ejecutando el mismo conjunto de prompts en ambos GGUF.
- Prototipado conversacional en entornos sin conexion: el tag `conversational` y el formato GGUF permiten montar un chatbot local basico con llama.cpp server, sin dependencias de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 4.255.274.784 B (aproximadamente 4,0 GiB); con overhead de contexto y buffers de llama.cpp, se estima un minimo de 5-6 GB de VRAM o memoria unificada, aunque no se proporcionan mediciones.
- GPU recomendadas: no disponible en la informacion. El backend objetivo declarado es la NPU Qualcomm Hexagon.
- GPU de consumo: por tamano del archivo, es compatible con GPUs de 6-8 GB o superiores; no se confirma con datos del autor.
- Opciones de despliegue: llama.cpp (release b13368 o posterior, usado para generar el archivo), backend Qualcomm Hexagon (NPU), y por formato GGUF es compatible con Ollama y otros runners de llama.cpp; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/gemma-4-E4B-it-heretic-QAT-Q4_0-GGUF | 7.463.013.674 (metadatos) | no disponible | GGUF Q4_0 puro | Apache-2.0 | 0 descargas, 0 likes; orientado a NPU Hexagon |
| buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF | no disponible | no disponible | GGUF (UD-Q4_K_XL y otros) | no disponible | Fuente del archivo requantizado |
| coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic | no disponible | no disponible | no disponible (unquantized) | no disponible | Modelo base declarado en el Hub |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion. El sufijo "heretic" del modelo base sugiere una modificacion de comportamiento respecto al Gemma original, pero no se documenta su alcance.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponibles; el repo no declara idiomas soportados.
- Restricciones de licencia: Apache-2.0, que permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; el archivo `LICENSE` del repo es el texto canonico de Apache-2.0.
- Cuantizacion Q4_0 pura: al ser una cuantizacion agresiva y homogenea, es esperable cierta perdida de calidad frente a mezclas Q4_K_XL o formatos de mayor precision, aunque no hay mediciones que lo cuantifiquen.
- Excepcion BF16: `per_layer_model_proj.weight` permanece en BF16, por lo que el archivo no es 100 % Q4_0 en sentido estricto.
- Madurez del artefacto: 0 descargas y 0 likes; creado y actualizado el 2026-12-18 con 17 segundos de diferencia, lo que indica un repo recien publicado y sin validacion comunitaria.
- Trazabilidad: la reproducibilidad depende de la revision concreta de llama.cpp (b13368) y del commit del repo origen; cambios posteriores en `llama-quantize` pueden alterar el resultado.

## Enlaces

- Repo Hugging Face: https://huggingface.co/zelusmeetai/gemma-4-E4B-it-heretic-QAT-Q4_0-GGUF
- Modelo base declarado: https://huggingface.co/coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic
- Repo fuente de la cuantizacion: https://huggingface.co/buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
