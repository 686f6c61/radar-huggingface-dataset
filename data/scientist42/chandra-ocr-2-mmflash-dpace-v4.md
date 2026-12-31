# Scientist42/chandra-ocr-2-mmflash-dpace-v4

## Resumen

Chandra-OCR-2 MMFlash DPACE v4 es un borrador (drafter) de difusión por bloques multimodal de 5 capas, publicado por el usuario Scientist42, diseñado para acelerar la decodificación especulativa sin pérdida sobre el modelo objetivo `datalab-to/chandra-ocr-2`. No es un modelo OCR autónomo: propone bloques de tokens que el modelo objetivo verifica en una sola pasada, de modo que la transcripción resultante es matemáticamente idéntica a la que produciría `chandra-ocr-2` por sí solo (TVD = 0).

El borrador deriva de `FSCCS/Qwen3.5-4B-MMFlash` (base tipo Qwen3.5 multimodal de 4B) y se ha entrenado mediante destilación on-policy en dos etapas sobre 2.400 rollouts reales de documentos OCR de `chandra-ocr-2`, sin datos sintéticos y excluyendo explícitamente OmniDocBench y olmOCR-bench del entrenamiento. Frente a la versión v3 (1.200 rollouts), v4 duplica la cobertura de datos y mejora la longitud media de bloque aceptado de 5,98 a 6,19 tokens por ronda en cinco dominios OCR no vistos, con especial énfasis en documentos en alemán y escritura manuscrita.

Su relevancia actual radica en que permite reducir el coste de inferencia de un VLM OCR pesado con un borrador de tan solo 299 MiB en cuantización Q4_0, compatible con `llama.cpp`, vLLM y SGLang, y con un coste de VRAM adicional de 0 bytes respecto a versiones anteriores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador multimodal de difusión por bloques (*block-diffusion drafter*), 5 capas, 58 tensores canónicos `DFlashDraftModel`; base Qwen3.5-4B-MMFlash |
| Parámetros totales | 537.427.200 parámetros (metadatos del Hub); ~1,03 GiB en BF16 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; las pruebas en vivo emplean ventanas de hasta 32.768 tokens (`-c 32768`) y colas con `-c 196608` en modo KV unificado |
| Tipos de cuantización | BF16 (safetensors), GGUF Q4_0 (299 MiB), GGUF Q8_0 (556 MiB) |
| Idiomas soportados | Inglés y alemán (según la model card y los tags del Hub) |
| Licencia | `open-rail-m-modified` (etiqueta `other`; enlace a la licencia del modelo base `datalab-to/chandra-ocr-2`) |
| Formato de pesos | `safetensors` (BF16), GGUF (Q4_0 y Q8_0), `config.json` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa que combina atención multimodal con un esquema de difusión por bloques: en lugar de generar tokens de forma autorregresiva secuencial, predice en paralelo todas las posiciones enmascaradas de un bloque de hasta 15 tokens (B = 16 incluyendo el token ancla) en una única pasada de forward. Esto reduce la lectura de pesos desde VRAM a una sola vez por bloque, frente a 15 pasadas seriales de un borrador autorregresivo. La arquitectura consta de 5 capas y 58 tensores canónicos con el formato `DFlashDraftModel` de Hugging Face Transformers, y se distribuye también en GGUF para su uso con `llama.cpp` bajo el tipo de especulación `draft-dflash`.

El entrenamiento se realizó con destilación on-policy en dos etapas sobre 2.400 rollouts greedy reales generados por `chandra-ocr-2` a partir de páginas OCR públicas, cubriendo documentos en alemán, manuscritos, formularios, artículos académicos, LaTeX y tablas HTML. No se emplearon datos sintéticos de respaldo y se excluyeron estrictamente OmniDocBench y olmOCR-bench. La verificación con muestreo de rechazo exacto garantiza cero distancia de variación total (TVD = 0), por lo que las transcripciones finales coinciden bit a bit con las del modelo objetivo; las pruebas en vivo sobre RTX 3090 confirman coincidencia SHA en 5 de 5 páginas de hasta 8K tokens.

## Capacidades

- Decodificación especulativa sin pérdida para el modelo objetivo `datalab-to/chandra-ocr-2`: propone bloques de hasta 15 tokens que el VLM objetivo verifica en una pasada batched.
- Difusión por bloques en paralelo (hasta B = 16 posiciones por ronda), con predicción simultánea de posiciones enmascaradas.
- Soporte de OCR sobre documentos estructurados: tablas HTML, fórmulas LaTeX, formularios y manuscritos.
- Cobertura lingüística orientada a inglés y alemán, con mejoras medidas en documentos alemanes y escritura manuscrita.
- Integración con `llama.cpp` (`llama-server` con `--spec-type draft-dflash`), vLLM y SGLang, y con Text Generation Inference y endpoints compatibles según los tags del Hub.
- Compatibilidad con el formato conversacional y la pipeline `image-text-to-text` de Transformers.
- No dispone de capacidades propias de generación libre, tool calling, agentes ni razonamiento multi-paso: su función es exclusivamente proponer tokens para el modelo objetivo.

## Casos de uso

- Digitalización masiva de documentos alemanes: el borrador eleva la longitud media de bloque aceptado de 3,78 a 4,13 tokens por ronda en documentos en alemán (B = 16), lo que reduce el número de pasadas de verificación del VLM objetivo en archivos administrativos y legales.
- Reconocimiento de escritura manuscrita y formularios: con una mejora de +0,35 tokens aceptados por ronda en el dominio `handwriting_forms`, resulta adecuado para pipelines de digitalización de actas, cuestionarios y formularios escaneados.
- Extracción de tablas HTML en lotes concurrentes: en ráfagas de 16 páginas concurrentes (`-np 16`, batch total 96) alcanza 784,75 tok/s con Q4_0 y 777,50 tok/s con Q8_0, por encima de v3 (769,21 tok/s), lo que lo hace útil en servicios de extracción tabular de alta concurrencia.
- Procesamiento de artículos académicos con fórmulas LaTeX: el dominio `math_latex` sube de 6,375 a 6,4875 tokens aceptados por ronda, adecuado para digitalización de papers científicos con ecuaciones.
- Servicio OCR en producción sobre GPU de consumo: el borrador Q4_0 ocupa 299 MiB y se ejecuta junto al modelo objetivo en una única RTX 3090 de 24 GB con `VmSwap = 0 kB`, permitiendo despliegues en hardware de gama alta consumer.
- Colas continuas de digitalización con contexto largo: con 32 clientes en cola (`-np 16 -c 196608 --kv-unified`) mantiene 16,50 páginas por minuto sin purgas de KV cache, apto para servicios de digitalización por lotes con ventanas de 32K tokens.
- Aceleración de pipelines existentes de `chandra-ocr-2` sin cambios en la salida: al ser una decodificación sin pérdida (TVD = 0), puede insertarse como drafter en infraestructuras ya basadas en `llama.cpp` o vLLM sin riesgo de alterar transcripciones.

## Benchmarks y rendimiento

Evaluación out-of-domain en cinco dominios OCR no vistos (longitud media de bloque aceptado en tokens por ronda):

| Dominio no visto | v3 (B = 16) | v4 (B = 16) | Delta B = 16 | v3 (B = 8) | v4 (B = 8) |
|---|---:|---:|---:|---:|---:|
| Documentos alemanes (`de_docs`) | 3,7833 | 4,1333 | +0,3500 | 3,9194 | 3,9113 |
| Manuscritos y formularios (`handwriting_forms`) | 4,7478 | 5,0957 | +0,3479 | 4,4034 | 4,6429 |
| Tablas HTML (`tables_html`) | 8,4250 | 8,6000 | +0,1750 | 6,0403 | 6,1210 |
| Matemáticas LaTeX (`math_latex`) | 6,3750 | 6,4875 | +0,1125 | 4,9441 | 5,0994 |
| Artículos en inglés (`en_papers`) | 6,5769 | 6,6442 | +0,0673 | 5,0865 | 5,1442 |
| Media macro (5 dominios) | 5,9816 | 6,1921 | +0,2105 | 4,8787 | 4,9838 (+0,1050) |

Rendimiento en vivo sobre una única RTX 3090 (GGUF, hasta EOS real y 8.192 tokens por página, `VmSwap = 0 kB`):

| Carga OCR | v3-Q4_0 | v4-Q4_0 | v4-Q8_0 | Observación |
|---|---:|---:|---:|---|
| Página única (`-np 1`), 5 páginas hasta 8K (5/5 SHA idéntico) | 645,07 tok/s | 626,28 tok/s (-2,9 %) | 631,50 tok/s (-2,1 %) | v3 ligeramente superior en páginas limpias en inglés con HTML/matemáticas |
| Ráfaga concurrente de 16 páginas (`-np 16`, batch total 96) | 769,21 tok/s (39,49 % aceptación) | 784,75 tok/s (39,20 % aceptación) | 777,50 tok/s (39,92 % aceptación) | v4 gana en throughput de ráfaga y Q8_0 en aceptación |
| Cola continua de 32 clientes (`-np 16 -c 196608 --kv-unified`) | 915,81 tok/s (16,47 pg/min) | 861,04 tok/s (16,50 pg/min) | No disponible | 0 purgas de KV; tasa de páginas completadas empatada |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible, dado que el modelo es un borrador auxiliar y no un modelo de lenguaje autónomo.

## Requisitos de hardware

- VRAM del borrador: 299 MiB en Q4_0, 556 MiB en Q8_0 y ~1,03 GiB en BF16; la model card indica 0 bytes de VRAM adicional respecto a v1/v3.
- GPU recomendadas: RTX 3090 (24 GB) validada en las pruebas en vivo; por tamaño del modelo objetivo, GPU de 24 GB o superiores (RTX 4090, A100, H100) son las candidatas naturales.
- Cabe en GPU de consumo: sí, junto con el modelo objetivo `chandra-ocr-2` en una RTX 3090 de 24 GB, siempre que el modelo objetivo cuantizado y la KV cache dejan margen suficiente.
- Opciones de despliegue: `llama-server` (llama.cpp) con `--spec-type draft-dflash --spec-draft-n-max 15 -md <gguf>`; también se listan vLLM, SGLang y Text Generation Inference en los tags del Hub.
- Latencia y throughput: 626,28–645,07 tok/s en página única, 777,50–784,75 tok/s en ráfaga de 16 páginas y 861,04–915,81 tok/s en cola de 32 clientes, medidos en una sola RTX 3090 con cuantización Q4_0/Q8_0.
- Ajuste de contexto empleado en las pruebas: `-c 32768` por petición y `-c 196608` con KV unificado para colas concurrentes, con `-fa on` y cuantización de KV en q8_0.

## Comparativa con modelos similares

La categoría es la de borradores de decodificación especulativa para VLM OCR, por lo que las alternativas directas son versiones anteriores del mismo linaje y borradores genéricos. No se dispone de datos de borradores de terceros para esta comparativa.

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chandra-ocr-2-mmflash-dpace-v4 (este) | 537.427.200 | No disponible explícito; pruebas con 32.768 y 196.608 | 6,1921 tokens aceptados/ronda (B = 16); 784,75 tok/s en ráfaga de 16 páginas | `open-rail-m-modified` | Hub de Hugging Face |
| chandra-ocr-2-mmflash-dpace-v3 | No disponible | No disponible | 5,9816 tokens aceptados/ronda (B = 16); 769,21 tok/s en ráfaga; 645,07 tok/s en página única | No disponible | Hub de Hugging Face (`Scientist42/chandra-ocr-2-mmflash-dpace-v3`) |
| Borrador autoregresivo genérico para `chandra-ocr-2` | No disponible | No disponible | No disponible; requiere 15 pasadas seriales para un bloque de 15 tokens frente a 1 pasada de v4 | No disponible | Comentado en la model card sin identificador concreto |

En términos de eficiencia por bloque, v4 y v3 son comparables en carga de página única (v3 es un 2,9 % más rápido en Q4_0) mientras que v4 es superior en dominios no ingleses, manuscritos y concurrencia.

## Limitaciones y advertencias

- Es un borrador auxiliar: no puede ejecutarse como modelo independiente y depende íntegramente de `chandra-ocr-2` como verificador.
- En página única con documentos limpios en inglés (HTML y matemáticas), la v4 es entre un 2,1 % y un 2,9 % más lenta que la v3 en Q4_0/Q8_0; la model card recomienda mantener v3 para ese perfil de carga.
- En la prueba de cola continua de 32 clientes con Q4_0, v4 cae a 861,04 tok/s frente a 915,81 tok/s de v3, aunque la tasa de páginas completadas está empatada (16,50 frente a 16,47 pg/min).
- En el dominio `de_docs` con B = 8, v4 (3,9113) es ligeramente inferior a v3 (3,9194), por lo que el ajuste de B debe validarse por caso de uso.
- Idiomas cubiertos únicamente inglés y alemán: no hay soporte acreditado para castellano ni otras lenguas.
- Riesgo de alucinación: aunque la verificación es sin pérdida (TVD = 0) por muestreo de rechazo exacto, cualquier uso fuera del esquema de decodificación especulativa con el verificador correcto invalidaría esa garantía.
- La licencia `open-rail-m-modified` con enlace a la licencia de `datalab-to/chandra-ocr-2` impone condiciones adicionales; debe revisarse antes de uso comercial.
- Los datos de evaluación se limitan a cinco dominios OCR y a una única GPU (RTX 3090); no hay validación publicada en otras GPU ni en otros idiomas.
- Los benchmarks de propósito general y los resultados en OmniDocBench/olmOCR-bench no se han publicado porque esos conjuntos se excluyeron del entrenamiento.
- El repositorio tiene 0 likes y 540 descargas, con una creación el 25 de diciembre de 2026: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace-v4
- Versión anterior v3: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace-v3
- Modelo base OCR: https://huggingface.co/datalab-to/chandra-ocr-2
- Licencia del modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Modelo base del borrador: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
