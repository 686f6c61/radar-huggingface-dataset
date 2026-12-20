# taurusduan/Qwen3.8-Flash-Next-DGX-Spark-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba), del que se distribuye aquí una cuantización GGUF mixta creada por el usuario taurusduan a partir de los pesos NVFP4 en formato NVIDIA del modelo original. El repositorio está pensado para ejecutar el modelo completo en una única NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), manteniendo los 512 expertos sin podar y con un peso medio de 3,55 bits por parámetro (equivalente aproximado a IQ3_M).

El modelo cuenta con 176.943.899.520 parámetros en los pesos completos según los metadatos del Hub y un tamaño de repositorio de 86,9 GB distribuido en tres shards GGUF. La cuantización emplea re-cuantización LDLQ sobre los pesos NVFP4 originales, con una mezcla de tipos por experto (IQ3_XXS 56%, IQ4_NL 42%, IQ3_S 1% en bytes) y una tabla de embeddings por capas de 28,8 GB que se lee desde SSD unas pocas filas por token.

Su relevancia radica en que demuestra que un MoE de casi 177.000 millones de parámetros puede caber y ejecutarse en hardware de escritorio de gama alta con memoria unificada, con velocidades reportadas de 55,8 tok/s en una DGX Spark real usando el motor Abyss (versión BETA, medida entre el 5 y el 7 de noviembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-context 32768`) |
| Tipos de cuantizacion | Mezcla GGUF: IQ3_XXS 56%, IQ4_NL 42%, IQ3_S 1% (por bytes); 3,55 bits por peso de media, ~IQ3_M |
| Idiomas soportados | en, ja |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (3 shards, 86,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo Mixture-of-Experts con 512 expertos por capa, todos ellos conservados en esta cuantización (sin pruning). La cuantización se realizó mediante re-cuantización LDLQ a partir de los pesos NVFP4 en formato NVIDIA, siguiendo el layout de UD-IQ3_XXS de unsloth con gate/up un paso por encima. El resultado es un archivo GGUF mixto cuyo tipo nominal (IQ3_M) corresponde al promedio de bits de los expertos, pero que combina varios tipos reales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card sí menciona la existencia de un "MTP drafter" (multi-token prediction) cuyos archivos de runtime son recomendados: según la propia card, su uso llevó el rendimiento en una DGX Spark de 31 a 47 tok/s, lo que sugiere decodificación especulativa con un modelo borrador. La tabla de embeddings por capas ocupa 28,8 GB y se lee desde SSD unas pocas filas por token, lo que reduce la presión sobre la memoria unificada.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código: no hay documentación específica en la información disponible, pero el modelo base Qwen3.8-Flash-Next es un modelo de propósito general.
- Soporte multilingüe limitado a inglés y japonés según los metadatos del Hub.
- Capacidad de ejecución en local con memoria unificada (DGX Spark, 128 GB) y en configuraciones de PC con GPU de 12 a 24 GB más RAM del sistema (64 GB) mediante repositorios alternativos del mismo autor.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Decodificación especulativa mediante MTP drafter (recomendado por el autor para mejorar el throughput).
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Inferencia local en DGX Spark: el caso de uso principal del repositorio es ejecutar el modelo completo (512 expertos, 86,9 GB) en una única DGX Spark con 128 GB de memoria unificada, usando el motor Abyss con el pool de expertos dimensionado a partir de un presupuesto de memoria único y la vía de CPU desactivada.
- Asistente conversacional en japonés e inglés: el modelo soporta ambos idiomas y está etiquetado como conversacional, por lo que puede usarse para atención al usuario en entornos donde la privacidad exige inferencia local sin salida a la nube.
- Prototipado de agentes con contexto de 32.768 tokens: la configuración de ejemplo fija `--max-context 32768`, suficiente para conversaciones multi-turno y documentos de longitud media en un servidor local con API compatible con endpoints.
- Evaluación de cuantizaciones MoE: el repositorio incluye métricas de divergencia KL (0,083 en 10 secuencias, 0,176 en japonés) frente a la referencia UD-IQ3_XXS, lo que lo convierte en un punto de comparación útil para investigadores que estudian el impacto de la cuantización en modelos MoE grandes.
- Despliegue en PC de gama alta con GPU de 16 GB y 64 GB de RAM: el mismo archivo (byte a byte, mismo `SHA256SUMS`) que el repositorio 16G64G permite ejecutar el modelo en equipos con 16 GB de VRAM y 64 GB de RAM del sistema, ofreciendo una alternativa de bajo coste frente a la DGX Spark.
- Servidor HTTP local con API: el ejemplo de despliegue levanta `serve/server.py` en el puerto 8082 con backend CUDA, lo que permite integrar el modelo en aplicaciones locales mediante peticiones HTTP.
- Benchmarking de motores de inferencia: el repositorio invita a reportar resultados de velocidad en GB10 mediante una plantilla de issue, por lo que sirve como banco de pruebas para comparar Abyss, llama.cpp y otras implementaciones.

## Benchmarks y rendimiento

| Metrica | Este archivo (86,9 GB, 512 expertos) | Referencia unsloth UD-IQ3_XXS (82,0 GB, 512 expertos) |
|---|---|---|
| KL (10 secuencias) | 0,083 | 0,154 |
| KL, japones | 0,176 | 0,317 |
| Velocidad en DGX Spark (Abyss) | 55,8 tok/s (BETA, medida 2026-11-05 a 11-07) | no disponible |
| Velocidad con MTP drafter | 47 tok/s (frente a 31 tok/s sin drafter) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 86,9 GB de archivo GGUF; en la DGX Spark cabe completo en los 128 GB de memoria unificada. La tabla de embeddings por capas (28,8 GB) se lee desde SSD unas pocas filas por token.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) es el objetivo principal. El repositorio 16G64G equivalente está pensado para PC con GPU de 16 GB y 64 GB de RAM; el repositorio 24G64G para GPU de 24 GB y 64 GB de RAM; el repositorio E448-IQ2_M-12G32G para GPU de 12 GB y 32 GB de RAM (con 448 de 512 expertos).
- Cabe en GPU de consumo: sí, en configuraciones con 16 GB de VRAM y 64 GB de RAM del sistema (usando el mismo archivo de 86,9 GB) o con 12 GB de VRAM y 32 GB de RAM (usando la variante E448 de 67,5 GB). No se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: motor Abyss (recomendado por el autor, con configuración CUDA para GB10 y `--glm-pack`), llama.cpp (arquitectura `qwen4exp`, commit upstream `ac8e1694d` del 2026-10-29; no medido en la Spark), y servidor HTTP propio `serve/server.py` con backend CUDA en el puerto 8082.
- Latencia y throughput: 55,8 tok/s en DGX Spark con Abyss (versión BETA); 47 tok/s con MTP drafter frente a 31 tok/s sin él. No se reportan latencias de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-DGX-Spark-GGUF (este) | 176.943.899.520 | 32.768 (configurado) | qwen-community-1.0 | GGUF, 86,9 GB, 512 expertos | KL 0,083 / 0,176 (ja) |
| Qwen3.8-Flash-Next-IQ3_M-16G64G-GGUF | 176.943.899.520 | no disponible | qwen-community-1.0 | GGUF, 86,9 GB, 512 expertos | Mismos archivos byte a byte; para 16 GB GPU + 64 GB RAM |
| Qwen3.8-Flash-Next-IQ3_M-24G64G-GGUF | 176.943.899.520 | no disponible | qwen-community-1.0 | GGUF, 93,7 GB, 512 expertos | Mayor calidad; para 24 GB GPU + 64 GB RAM |
| Qwen3.8-Flash-Next-E448-IQ2_M-12G32G-GGUF | 176.943.899.520 (base) | no disponible | qwen-community-1.0 | GGUF, 67,5 GB, 448 de 512 expertos | Recorta 64 expertos; para 12 GB GPU + 32 GB RAM |
| unsloth UD-IQ3_XXS (referencia) | no disponible | no disponible | no disponible | GGUF, 82,0 GB, 512 expertos | KL 0,154 / 0,317 (ja), peor que este archivo |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Versión BETA: las mediciones de velocidad se realizaron en una DGX Spark alquilada entre el 5 y el 7 de noviembre de 2026 y pueden cambiar con nuevas versiones de Abyss.
- La cuantización mixta (IQ3_XXS, IQ4_NL, IQ3_S) no es un tipo estándar de llama.cpp: el nombre del repositorio indica el tipo más cercano al promedio de bits, pero el archivo combina varios tipos reales.
- Divergencia KL en japonés (0,176) más del doble que en inglés (0,083), lo que indica mayor pérdida de calidad en ese idioma.
- Idiomas soportados limitados a inglés y japonés según los metadatos; no se documenta soporte de español.
- Licencia qwen-community-1.0 con restricciones específicas de la comunidad Qwen; es necesario revisar el enlace de licencia antes de uso comercial.
- El rendimiento en llama.cpp no se ha medido en la DGX Spark; solo se ha verificado que el archivo se ejecuta tal cual con la arquitectura `qwen4exp`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La tabla de embeddings por capas (28,8 GB) se lee desde SSD, lo que introduce dependencia del almacenamiento y puede afectar la latencia en discos lentos.
- No se documentan capacidades de tool calling, visión ni audio; no asumir su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taurusduan/Qwen3.8-Flash-Next-DGX-Spark-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor Abyss: https://github.com/zephel01/Abyss
- Documentación de Abyss para DGX Spark: https://github.com/zephel01/Abyss/blob/main/docs/DGX-SPARK.md
- Repositorio 16G64G (mismos archivos): https://huggingface.co/zephel01/Qwen3.8-Flash-Next-IQ3_M-16G64G-GGUF
- Repositorio 24G64G: https://huggingface.co/zephel01/Qwen3.8-Flash-Next-IQ3_M-24G64G-GGUF
- Repositorio E448-IQ2_M-12G32G: https://huggingface.co/zephel01/Qwen3.8-Flash-Next-E448-IQ2_M-12G32G-GGUF
- Plantilla para reportar resultados de benchmark: https://github.com/zephel01/Abyss/issues/new?template=bench.md&title=Bench:+Qwen3.8-Flash-Next+DGX-Spark+on+GB10
- Imagen de portada: https://huggingface.co/zephel01/Qwen3.8-Flash-Next-DGX-Spark-GGUF/resolve/main/assets/teaser.png
