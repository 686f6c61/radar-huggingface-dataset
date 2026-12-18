# sahenjp/Ternary-Bonsai-2.5-27B-KotoQSA-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-KotoQSA-GGUF es una cuantizacion ternaria (formato PTQ1_0 en GGUF) del modelo Qwen/Qwen3.8-27B, publicada por el usuario sahenjp, que incorpora un indexador de atencion dispersa denominado Koto-QSA v3. El modelo base Ternary-Bonsai-2.5-27B-GGUF procede de prism-ml, y el trabajo se enmarca en la linea de Qwen Sparse Attention (QSA), documentada en el paper arXiv:2608.30320. El objetivo es reducir el coste de atencion en contextos muy largos sin sacrificar calidad de recuperacion, manteniendo el modelo completo en una unica GPU de 24 GB.

La aportacion tecnica principal es Koto-QSA v3, un indexador de atencion dispersa entrenado desde cero y agnostico al modelo, que opera en las 16 capas de atencion completa del modelo. Segun la model card, selecciona bloques de claves de cuatro tokens mediante cuatro cabezas de consulta de 128 dimensiones y una cabeza de clave compartida, escogiendo hasta 2048 bloques. Incluye tres extensiones sobre QSA: pooling de saliencia Kototok AsymScript-BEG, convolucion en profundidad sobre claves inspirada en FlashMoBA y gating condicionado por consulta inspirado en DeepSeek-V3.2.

El repositorio ocupa 6,7 GB y esta etiquetado como compatible con llama.cpp, CUDA, atencion dispersa, contexto largo, MTP y conversacional. La licencia es Apache-2.0 y los idiomas declarados son ingles y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa QSA (16 capas de atencion completa) e indexador Koto-QSA v3; etiqueta MTP |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K en las pruebas publicadas (prompts de aguja de 216.407 tokens); evaluacion principal a 128K |
| Tipos de cuantizacion | Ternaria PTQ1_0 (GGUF); caches KV en Q8_0 en los benchmarks |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.8-27B y la modifica mediante un indexador de atencion dispersa Koto-QSA v3 que se ejecuta en las 16 capas de atencion completa. El indexador puntua bloques de claves de cuatro tokens con cuatro cabezas de consulta de 128 dimensiones y una cabeza de clave compartida, y selecciona hasta 2048 bloques. Sobre el QSA original anade tres componentes: pooling de saliencia Kototok AsymScript-BEG con puntuacion dependiente de la clave (`k_sal`) y sesgos aprendidos de clase de token y frontera de script (`k_koto`); una convolucion en profundidad sobre claves (`k_conv`) inspirada en FlashMoBA que anade un residuo de tokens vecinos dentro de cada bloque; y un gating condicionado por consulta (`q_gate`) inspirado en DeepSeek-V3.2 que pondera las cabezas del indexador para cada consulta.

Las tres extensiones suman aproximadamente un 0,6 % de los parametros del indexador QSA original, es decir, 1,3 MB de parametros FP32 repartidos en 16 capas. Kototok almacena un byte por celda de cache en CPU y no anade VRAM al cache KV en GPU. Con inicializacion a cero, el pooling se reduce a una media uniforme, la convolucion a la identidad y el gating preserva la escala original, de modo que el indexador extendido es matematicamente equivalente al QSA original.

El entrenamiento del indexador se realizo en cinco etapas: las etapas 1 a 3 a 8K, 16K y 32K, y las etapas 4 y 5 continuando desde los pesos del propio proyecto. En una sonda de desarrollo de 20 preguntas a 128K, la puntuacion paso de 6/20 en v1 a 13/20 en v2 y 16/20 en v3. En la ablacion emparejada de la etapa 1 sobre las capas 3, 19, 39 y 59, con inicializacion aleatoria identica y los mismos lotes, ambos brazos partieron de una KL de validacion de 3,0031; Koto-QSA alcanzo 0,3990 frente a 0,4339 en el paso 150 (-8,0 % de KL) y 0,3065 frente a 0,3488 en el paso 300 (-12,1 % de KL). La captura de atencion top-64 emparejada fue de 0,6969 frente a 0,6921.

El parche de motor `koto-qsa-engine.patch` incluye una guarda de seguridad `kpool_is_blk_aligned()` en `llama-memory-hybrid-idx.h` y `llama-memory-hybrid-idx.cpp`, usada en `src/models/qwen35.cpp`. La ruta directa de CUDA block-sparse solo es exacta cuando cada k-pool activo se mapea a un bloque KV contiguo y alineado; la guarda evita una desalineacion silenciosa de indices tras un desalojo parcial de cache KV mediante `seq_rm`.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Recuperacion en contexto largo: evaluado con tareas de aguja en un contexto de hasta 256K tokens, con 23/23 agujas senuelo de un caracter encontradas.
- Atencion dispersa configurable: la variable `LLAMA_QSA_DENSE=1` permite conmutar a atencion completa sobre el mismo GGUF para comparaciones A/B.
- Indexador de atencion entrenado de forma agnostica al modelo, con biblioteca Python portable (`koto_qsa/`) y parche C++/CUDA para llama.cpp.
- Soporte de decodificacion en llama.cpp con backend CUDA.
- Etiqueta MTP (multi-token prediction) declarada en el repositorio.
- Capacidad de ejecucion en una unica GPU de 24 GB para cargas de 256K.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Analisis de documentos largos en japones e ingles: el modelo puede procesar prompts de hasta 216.407 tokens con un pico de 17.371 MiB de VRAM, lo que permite resumir, extraer y responder preguntas sobre contratos, informes o expedientes que no caben en modelos de contexto corto.
- Recuperacion de agujas en contexto masivo: adecuado para tareas de tipo needle-in-a-haystack donde el dato relevante esta enterrado entre cientos de miles de tokens, gracias a la seleccion de hasta 2048 bloques por el indexador Koto-QSA.
- Despliegue en hardware de gama media: al caber en una GPU de 24 GB (por ejemplo, L40S o RTX 4090) con la carga completa de 256K, permite servir contexto largo sin infraestructura multi-GPU.
- Evaluacion comparativa de atencion dispersa frente a densa: la variable `LLAMA_QSA_DENSE=1` facilita experimentos A/B sobre el mismo GGUF para medir el impacto de la dispersion en perplejidad y latencia.
- Integracion en pipelines de llama.cpp: el parche C++/CUDA y la biblioteca Python `koto_qsa` permiten incorporar el indexador a servidores de inferencia existentes basados en llama.cpp.
- Investigacion sobre indexadores de atencion: el diseno es agnostico al modelo y se entrena desde cero, por lo que sirve como base para reproducir y extender tecnicas de pooling de saliencia, convolucion de claves y gating condicionado por consulta.
- Procesamiento de texto mixto japones-ingles: los sesgos aprendidos de clase de token y frontera de script (por ejemplo, el sesgo negativo de Hiragana/BEG en 15 de 16 capas) estan orientados a manejar texto japones con particulas y pegamento gramatical.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se midieron en una NVIDIA L40S con CUDA y caches KV en Q8_0, salvo donde se indica.

| Prueba | Resultado | Notas |
|---|---|---|
| Recall-Grid 128K (240 preguntas) | 179/240 (74,58 %) | L40S, Koto-QSA v3, mismo conjunto que los brazos de comparacion |
| Recall-Grid 128K (referencia T4) | 182/240 (75,83 %) | Etiquetado como referencia separada en Tesla T4 |
| Agujas senuelo de un caracter a 256K | 23/23 encontradas | Prompt de hasta 216.407 tokens |
| VRAM pico en carga 256K | 17.371 MiB | Cabe en una GPU de 24 GB |
| Velocidad a 64K (T4) | 22,87 tok/s disperso frente a 7,90 tok/s denso | Referencia T4 |
| Sonda de desarrollo 128K (20 preguntas) | 6/20 (v1), 13/20 (v2), 16/20 (v3) | Progreso por versiones del indexador |
| Ablacion etapa 1, paso 150 | KL 0,3990 frente a 0,4339 (-8,0 %) | Koto-QSA frente a QSA original |
| Ablacion etapa 1, paso 300 | KL 0,3065 frente a 0,3488 (-12,1 %) | Koto-QSA frente a QSA original |
| Captura de atencion top-64 emparejada | 0,6969 frente a 0,6921 | Koto-QSA frente a QSA original |

La model card menciona una tabla de perplejidad en streaming sobre cinco benchmarks con columnas `bonsai25-v1` y `higa2515-v2`, pero el contenido de esa tabla no aparece completo en la informacion proporcionada, por lo que no se reproducen sus cifras.

## Requisitos de hardware

- VRAM estimada: 17.371 MiB de pico en la carga de 256K con caches KV en Q8_0, segun la medicion en L40S. El repositorio ocupa 6,7 GB en disco.
- GPU recomendadas: NVIDIA L40S para las mediciones principales; Tesla T4 como referencia separada; cualquier GPU con al menos 24 GB de VRAM para la carga completa de 256K.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090, segun el pico de VRAM reportado para 256K.
- Opciones de despliegue: llama.cpp con backend CUDA, mediante el parche `patches/koto-qsa-engine.patch`; biblioteca Python `koto_qsa/` para el indexador. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: en Tesla T4 a 64K, 22,87 tok/s en modo disperso frente a 7,90 tok/s en modo denso. No se proporcionan cifras de throughput para L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-KotoQSA-GGUF | No disponible (base Qwen3.8-27B) | Hasta 256K | Cuantizacion ternaria PTQ1_0 + atencion dispersa QSA con indexador Koto-QSA v3 | Apache-2.0 | Hugging Face (sahenjp) |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | No disponible | No disponible | Cuantizacion ternaria PTQ1_0 sin el indexador Koto-QSA v3 | No disponible en la informacion | Hugging Face (prism-ml) |
| Qwen/Qwen3.8-27B | 27B (segun el nombre del modelo base) | No disponible | Transformer denso de Qwen | No disponible en la informacion | Hugging Face (Qwen) |

La comparativa se limita a los tres modelos referenciados en la informacion proporcionada. No hay datos de benchmarks de los dos modelos alternativos en el material disponible, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- Los benchmarks principales se midieron en una unica NVIDIA L40S; las cifras de Tesla T4 se etiquetan como referencia separada y no son directamente comparables.
- La ruta directa de CUDA block-sparse solo es exacta si cada k-pool activo se mapea a un bloque KV contiguo y alineado; tras un desalojo parcial de cache KV mediante `seq_rm`, la guarda `kpool_is_blk_aligned()` desactiva esa ruta, lo que puede reducir el rendimiento.
- Los sesgos aprendidos de Kototok (por ejemplo, el sesgo negativo de Hiragana/BEG en 15 de 16 capas) son especificos del corpus de entrenamiento y pueden no generalizar a otros dominios o idiomas.
- Los idiomas declarados son solo ingles y japones; no hay soporte documentado para castellano ni otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B y el modelo intermedio de prism-ml tienen condiciones que no se detallan en la informacion disponible y deben verificarse antes de produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 18 de diciembre de 2026, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sahenjp/Ternary-Bonsai-2.5-27B-KotoQSA-GGUF
- Modelo base intermedio: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de Qwen Sparse Attention: https://arxiv.org/abs/2608.30320
- README en japones: README.ja.md (referenciado en la model card)
- Biblioteca Python del indexador: `koto_qsa/` (incluida en el repositorio)
- Parche C++/CUDA para llama.cpp: `patches/koto-qsa-engine.patch` (incluido en el repositorio)
- Informe de entrenamiento etapa 5: `benchmarks/koto_qsa_stage5_v3_report.json` (incluido en el repositorio)
- Informe de perplejidad, agujas y VRAM v3 en L40S: `benchmarks/koto_qsa_v3_l40s_ppl_needles_vram.json` (incluido en el repositorio)
- Imagenes de ablacion y saliencia: `assets/koto_qsa_ablation_and_ppl.png`, `assets/koto_qsa_kototok_salience.png` (incluidas en el repositorio)
