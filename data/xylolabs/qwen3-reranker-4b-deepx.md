# Xylolabs/Qwen3-Reranker-4B-DEEPX

## Resumen

Qwen3-Reranker-4B-DEEPX es una exportación cuantizada en formato DXNN v9 del modelo de reranking Qwen3-Reranker-4B de Qwen, preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: es una compilación del original con grafos mixtos de 6 y 8 bits (127 grafos de evaluación token a token y 108 grafos de prompt que leen 16 tokens por llamada) que ocupa 3,38 GiB de DRAM en la NPU.

El modelo base resuelve una tarea concreta de recuperación: reordenar un conjunto de pasajes candidatos según su relevancia respecto a una consulta, devolviendo una probabilidad de "sí" por par consulta-pasaje. Es la etapa final del pipeline RAG, donde un recall barato (búsqueda vectorial o BM25) se refina con un cross-encoder de mayor calidad. El base tiene 4B parámetros, arquitectura transformer densa derivada de Qwen3 y 32k tokens de contexto.

Su relevancia radica en que demuestra la viabilidad de ejecutar rerankers de 4B en hardware de borde con NPU en lugar de GPU, con 1,56 s por par (106 tokens de media) y una desviación media de 0,0011 en la probabilidad frente a FP32. El proyecto es comunitario e independiente, no afiliado a DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), compilado como grafos DXNN v9 con cuantizacion mixta 6/8 bits |
| Parametros totales | 4B (modelo base Qwen3-Reranker-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32k tokens (modelo base) |
| Tipos de cuantizacion | Mixta 6/8 bits en formato DXNN para NPU; pesos FP32 de referencia no disponibles |
| Idiomas soportados | 100+ idiomas segun el modelo base; no se detalla en la ficha del export |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-Reranker-4B) |
| Formato de pesos | Grafos DXNN v9 (carpetas `pack` y `graphs`, `prefill_s16`); no emplea safetensors ni GGUF |
| Tamano del repo | 7.6 GB |
| Memoria en NPU | 3.38 GiB de DRAM |
| Pipeline | text-ranking (cross-encoder consulta-pasaje) |
| Libreria | dxrt |
| Hardware objetivo | DEEPX DX-M1 (M.2) con dx-open-runtime v0.7.2 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es la de Qwen3-Reranker-4B: un transformer denso derivado de los modelos fundacionales Qwen3, entrenado específicamente como cross-encoder de reranking. Recibe la consulta y el pasaje como entrada conjunta y produce una puntuación de relevancia mediante logits de "sí"/"no" transformados con softmax. El modelo soporta instrucciones definidas por el usuario para adaptar el comportamiento a dominios, idiomas o tareas concretas.

La exportación de Xylolabs no describe el proceso de entrenamiento del base. Lo que documenta es la compilación a grafos DXNN v9 con cuantización mixta 6/8 bits: 127 grafos de evaluación token a token y 108 grafos de prompt que procesan 16 tokens por llamada compartiendo los mismos pesos. El changelog del 24 de diciembre de 2026 indica la sustitución de `balanced.f32` y `norms.f32`, reduciendo el tiempo hasta el primer token de 11,4 s a 1,8 s y la divergencia KL de 0,0029 a 0,0026, con una similitud coseno de 0,9970 frente a FP32.

## Capacidades

- Reranking de pares consulta-pasaje: devuelve la probabilidad P("sí") de relevancia por par mediante `softmax([L[2152], L[9693]])[1]` sobre los logits.
- Cálculo de probabilidades concentrado en dos tokens específicos del vocabulario (2152 y 9693), suficiente para la tarea de ranking binario.
- Soporte de instrucciones definidas por el usuario en el modelo base para adaptar el ranking a dominios concretos.
- Capacidades multilingües y cross-lingües heredadas de Qwen3 (100+ idiomas y lenguajes de programación, según la ficha del base).
- Comprensión de textos largos: el base tolera hasta 32k tokens de contexto, útil para pasajes extensos o documentos técnicos.
- Ejecución en NPU de borde (DX-M1) mediante dx-open-runtime, con un binario `dx_open_llm` y modo `--continuation-only`.
- Sin capacidad de generación libre: es un modelo de puntuación, no de texto abierto.
- No dispone de tool calling, agentes, visión ni audio.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar 50-100 candidatos con búsqueda vectorial, ejecutar los pares consulta-pasaje en la NPU y ordenar por P("sí"). El modelo base está entrenado para esta tarea y la cuantización mantiene la decisión correcta en 16/16 pares de validación.
- Búsqueda documental en dispositivos de borde: desplegar en sistemas con NPU DX-M1 sin GPU, donde 3,38 GiB de DRAM y 1,56 s por par permiten grandes volúmenes de reordenación en cliente.
- Filtrado de preguntas frecuentes en aplicaciones de soporte: usar el reranker para seleccionar la respuesta más relevante de un corpus interno grande, con instrucciones por dominio.
- Ordenación de resultados en motores de búsqueda de código: el modelo base ha sido entrenado en recuperación de código y soporta múltiples lenguajes de programación.
- Deduplicación y clustering de textos: convertir el ranking en umbrales de similitud para clasificar o agrupar documentos por relevancia frente a una consulta temática.
- Evaluación offline en CI/CD: pruebas automáticas de pipelines de recuperación usando el export como referencia cuantizada rápida, comprobando consistencia con FP32 con tolerancia ~0,0011 en P("sí").
- Protección de datos en entornos regulados: la inferencia se ejecuta localmente en NPU, sin enviar consultas ni pasajes a servicios externos.

## Benchmarks y rendimiento

Datos proporcionados por el autor en la ficha (DX-M1 M.2, condiciones en `BENCHMARKS.md`):

| Metrica | Valor |
| --- | ---: |
| Misma decision que FP32 (umbral 0.5) / pares en el orden correcto | 16/16 / 8/8 |
| Diferencia media de P(yes) frente a FP32 | 0.0011 |
| Tiempo por par (106 tokens de media) | 1.56 s |
| Primer token con prompt de 128 tokens | 1.76 s |
| Decodificacion posterior | 103.5 ms/tok |
| Descarga, grafos y pack | 7.6 GB |
| Memoria de NPU | 3.38 GiB |

No se han publicado resultados de benchmarks estándar (MTEB, MMLU, etc.) del export en la información disponible. La ficha del base menciona que el modelo de embedding de 8B alcanzó el puesto 1 en MTEB multilingual (70,58) en junio de 2025, pero no aporta cifras del reranker de 4B.

## Requisitos de hardware

- NPU DEEPX DX-M1 (M.2) con 3,38 GiB de DRAM reservados para el modelo; con este consumo no cabe en placas con menos de 4 GB libres en la NPU.
- Plataforma de ejecución: Ubuntu 26.04 x86-64 con `dxm1-open` y CPU con AVX2/FMA.
- Software: `dx-open-runtime` v0.7.2 y `dx-open-suite`; instalación de `uv` y `huggingface-hub`.
- Almacenamiento: 7,6 GB para el pack de descarga, grafos y prefill.
- No se ha publicado soporte para GPU (CUDA, ROCm) en la ficha; para GPU habría que usar el modelo base en safetensors.
- No se documentan opciones GGUF, llama.cpp, Ollama, vLLM ni TGI para esta build; el modelo base Qwen3-Reranker-4B sí puede cargarse con esas herramientas si se dispone de hardware GPU.
- Latencia y throughput: 1,56 s por par de 106 tokens, 1,76 s de primer token con prompt de 128 tokens y 103,5 ms/token en decodificación. El rendimiento agregado con batching no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-Reranker-4B-DEEPX | 4B (cuantizacion mixta 6/8 bits) | 32k | NPU DX-M1 | DXNN v9 | Apache 2.0 | Hugging Face, repo publico |
| Qwen/Qwen3-Reranker-4B | 4B | 32k | GPU/CPU | safetensors | Apache 2.0 | Hugging Face, difundido |
| Qwen/Qwen3-Reranker-8B | 8B | no disponible en esta ficha | GPU | safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | 0.6B | no disponible en esta ficha | GPU/CPU | safetensors | Apache 2.0 | Hugging Face |

Frente al modelo original en safetensors, la build de Xylolabs añade soporte de NPU y un footprint de 3,38 GiB, pero pierde portabilidad a GPU y no ofrece variantes GGUF. Frente a la familia Qwen3-Reranker (0.6B, 4B, 8B), el modelo base comparte entrenamiento, y las diferencias son de tamaño y hardware objetivo.

## Limitaciones y advertencias

- Es un export compilado: solo se ejecuta en NPU DX-M1 con `dx-open-runtime`; no es portable a otros aceleradores.
- La cuantización mixta 6/8 bits introduce divergencias frente a FP32, aunque pequeñas (0,0011 de diferencia media en P("sí") y 16/16 decisiones coincidentes en la validación publicada).
- Solo la validación de 16 pares está documentada; la generalización a dominios o idiomas distintos no se ha medido.
- Depende de tokenizadores y de un vocabulario concreto (los tokens 2152 y 9693 del modelo base); cualquier cambio de tokenizador invalida la clasificación binaria.
- Los grafos de prompt procesan 16 tokens por llamada; prompts muy largos o con muchos pares degradan la latencia por el coste por token (103,5 ms/tok en decodificación).
- Riesgo de alucinación: no aplica en generación, pero el reranker puede puntuar como relevante un pasaje incorrecto si el modelo base tiene sesgos; el umbral de 0,5 debe calibrarse por dominio.
- Licencia Apache 2.0 permite uso comercial; no obstante, no hay garantía de soporte del autor y el proyecto es comunitario, sin afiliación con DEEPX Co., Ltd.
- La versión del 24 de diciembre de 2026 sustituyó archivos (`balanced.f32`, `norms.f32`); builds anteriores a esa fecha tienen el primer token mucho más lento (11,4 s frente a 1,8 s) y deben descargarse de nuevo.
- El tamaño del repo (7,6 GB) y la necesidad de instalación de runtime hacen que el despliegue en dispositivos pequeños requiera planificación de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Reranker-4B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B/tree/22e683669bc0f0bd69640a1354a6d0aebcfeede5
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-reranker-4b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Instalador del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3 Embedding: https://qwenlm.github.io/blog/qwen3-embedding/
- Benchmark detallado (relativo al repo del export): BENCHMARKS.md
- Paper de referencia citado en tags: arxiv:2506.05176
