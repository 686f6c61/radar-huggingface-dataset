# unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x

## Resumen

Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x es una cuantización mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario unigilby. No se trata de un modelo nuevo, sino de un empaquetado optimizado para hardware concreto: emplea el formato propietario SIOQ0001 (Silicon-Optimized Quantization) del runtime TensorFold, diseñado para maximizar el ancho de banda de memoria en GPUs Blackwell (sm_12x), en particular la NVIDIA DGX Spark GB10 con 128 GiB de memoria unificada.

El modelo base es un transformer MoE de Qwen con aproximadamente 35.900 millones de parámetros totales, de los cuales unos 3.000 millones estarían activos por token (la nomenclatura A3B lo indica), e incluye una tabla de embeddings por capa (PLE) de 10.700 millones de parámetros almacenada en formato mmap de copia cero, además de un codificador visual para tareas image-text-to-text.

La relevancia de esta ficha radica en que documenta una receta de cuantización de precisión mixta (FP6 E2M3 a 6,25 bpw en tensores densos y NVFP4 con group_size=16 en las capas de expertos enrutados), con métricas de rendimiento medidas sobre hardware específico y con verificación de fidelidad numérica frente al modelo sin cuantizar. Es un artefacto de despliegue, no un modelo entrenado desde cero, y su utilidad está condicionada al stack TensorFold y a las GPUs objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con tabla PLE, MTP integrado y codificador de visión BF16 |
| Parametros totales | 35,9B (incluye 10,7B de tabla PLE n-gram) |
| Parametros activos | ~3B por token (nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | 131.072 tokens (128K) verificados en el checkpoint; 113K–115K verificados en pruebas |
| Tipos de cuantizacion | FP6 E2M3 (6,25 bpw) en densos, mixer, hyper-connection y lm_head; NVFP4 (group_size=16) en 41 capas de expertos MoE y MTP; BF16 sin pérdida en codificador visual; media efectiva 7,6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SIOQ0001 v0.8.0 (3 shards page-aligned de 4 KiB); 0 ficheros .safetensors; 31,71 GiB de pesos, 31,77 GiB totales en 27 ficheros con hash |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales: procesa imagen y texto y genera texto, con un codificador visual que en esta cuantización se conserva en BF16 sin pérdida. La nomenclatura A3B indica que, pese a los 35,9B parámetros totales, solo una fracción reducida (del orden de 3B) se activa por token, lo que reduce el coste computacional por paso de decodificación. El checkpoint incorpora además pesos MTP (multi-token prediction) cuantizados a NVFP4 que actúan como drafter especulativo integrado, sin necesidad de descargar un drafter separado.

La receta de cuantización es el elemento diferencial: los tensores densos, de mixer, de hyper-connection y el lm_head se preempaquetan en FP6 E2M3 nativo (6,25 bpw), mientras que las 41 capas de expertos enrutados, los expertos integrados del MTP y las tablas PLE se cuantizan a NVFP4 con group_size=16. La caché KV usa un formato bf16x2 con bloques fp4_e4m3_block16 (1,52 GiB por flujo de 128K, 2,31 veces menor que una KV en BF16). El runtime TensorFold implementa kernels fusionados shared-expert-in-MoE, CUDA decode graphs y streaming mmap de la tabla PLE. No se dispone de información sobre el volumen o composición del dataset de entrenamiento del modelo base, ni sobre si se aplicaron RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen4-35B-A3B, no incluida en la información disponible.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con ventana de contexto de 128K tokens, verificada con pruebas needle-in-a-haystack a 10K y con contexto de 113K–115K.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante codificador visual BF16 conservado sin cuantizar; la configuración de producción habilita `--vision`.
- Razonamiento matemático: la suite de calidad interna obtiene 97/100 en gsm8k.
- Conocimiento general y evaluación tipo MMLU: 77/100 en la suite interna del autor.
- Seguimiento de instrucciones: 20/20 en el conjunto de instrucciones de la suite de calidad.
- Contexto largo: 8/8 en el conjunto long_context de la suite.
- Decodificación especulativa integrada mediante MTP cuantizado a NVFP4, con paridad greedy verificada entre modo plano y MTP.
- Modo thinking conmutable (las pruebas de rendimiento se ejecutan con `thinking=off`); el modelo base soporta etiquetas think según la nomenclatura de Qwen, aunque la model card no detalla su comportamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en DGX Spark GB10 para inferencia local de un modelo multimodal de 35,9B: el checkpoint está empaquetado específicamente para sm_121a con 128 GiB de memoria unificada, con carga en frío de 28,6 s y decodificación de ~104 tok/s en modo T=1.0, lo que permite servir un asistente multimodal en una única máquina de escritorio-sobremesa.
- Análisis de documentos largos con imágenes: la ventana de 128K tokens y el codificador visual habilitado permiten procesar informes, contratos o papers con figuras en una sola pasada, manteniendo el contexto completo sin truncamiento.
- Generación de código asistida con decodificación especulativa: el MTP integrado eleva la decodificación greedy a 127,08 tok/s en código, adecuado para autocompletado interactivo en IDE o revisión de parches en pipelines de CI/CD.
- Servicio conversacional multi-usuario: la configuración verificada usa `--parallel 4`, de modo que cuatro flujos concurrentes comparten el mismo checkpoint con caché KV fp4 de 1,52 GiB por flujo de 128K, lo que encaja en un servidor de atención al cliente interno con contexto largo.
- Reanudación rápida de sesiones largas: la recarga de prefijo KV desde NVMe en frío tarda 10,60 ms para 4K y 1,48 s para 115K, lo que permite reanudar conversaciones o análisis de contexto largo tras un reinicio sin recomputar el prefill.
- Evaluación de fidelidad de cuantización: investigadores que comparan recetas de cuantización pueden usar este checkpoint como referencia, ya que publica KL de 0,0000192 y 100,0% de acuerdo Top-1 frente a BF16 en el lm_head, con suite de calidad reproducible (digest cb6d38c977a7).
- Prototipado de aplicaciones image-text-to-text en estaciones Blackwell: al no requerir drafter separado ni ficheros safetensors, simplifica el despliegue en entornos con TensorFold ya compilado para sm_121a.

## Benchmarks y rendimiento

Medidos por el autor en NVIDIA DGX Spark GB10 (sm_121a, 128 GiB) con `--context 131072 --parallel 4 --vision`:

| Metrica | Resultado | Protocolo |
|---|---:|---|
| Decode T=1.0 c=1 (código / chat) | 104,05 / 104,34 tok/s | 3 semillas (101, 202, 303), top_p=0.95, top_k=20, thinking=off |
| Decode e2e T=1.0 (código / chat) | 101,98 / 102,41 tok/s | misma configuración |
| Decode greedy T=0 con MTP (código / chat) | 127,08 / 98,09 tok/s | E2M3 + NVFP4 + shared-in-MoE fusionado |
| Prefill en frío pp2K / pp8K | 3.516 / 3.588 tok/s | needle-in-a-haystack 10K PASS |
| Contexto 113K–115K | 3.177,4 tok/s prefill / 120,4 tok/s decode | verificado |
| Carga en frío del modelo | 28,6 s | -23,9% frente a carga con empaquetado E2M3 desde safetensors |
| Recarga KV desde NVMe (4K / 115K) | 10,60 ms / 1,48 s | O_DIRECT + H2D, paridad resumed == fresh |
| Suite de calidad 228 ítems | 202/228 (88,6%) | T=0, thinking=off, 148,4 s |
| — gsm8k / mmlu / instructions / long_context | 97/100 / 77/100 / 20/20 / 8/8 | 100% en instrucciones y contexto largo |
| KL divergence lm_head (FP64) | 0,0000192 | E2M3 6,25 bpw vs BF16, V=248.320, SQNR 38,52 dB |
| Acuerdo Top-1 lm_head | 100,0% | mismo ámbito que la KL |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU estándar, HumanEval, GSM8K oficial) más allá de la suite interna del autor.

## Requisitos de hardware

- VRAM/memoria: 31,77 GiB de pesos en disco; en DGX Spark GB10 se sirve con 128 GiB de memoria unificada y caché KV fp4 de 1,52 GiB por flujo de 128K. Con `--parallel 4` y contexto completo se requiere holgadamente más de 40 GiB de memoria disponible.
- GPU objetivo: NVIDIA DGX Spark GB10 (sm_121a) y GPUs Blackwell workstation sm_12x. No compatible con arquitecturas anteriores (Ampere, Hopper, Ada) según la información del autor, que compila para `-Dsm=121`.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090, 24 GiB) por tamaño de pesos y por requerir sm_12x; no hay indicación de que funcione en RTX 5090 u otras Blackwell de consumo.
- Despliegue: exclusivamente mediante el runtime TensorFold (rama sioq), compilado con Zig 0.17.0 y CUDA 13.0+. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, dado el formato SIOQ0001 propietario.
- Throughput y latencia: ~104 tok/s en decodificación T=1.0 c=1, ~127 tok/s greedy con MTP en código, prefill de ~3.500 tok/s, carga en frío de 28,6 s. Cifras medidas únicamente en DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x (este) | 35,9B totales, ~3B activos | 128K | Apache 2.0 | SIOQ0001, solo TensorFold, solo sm_12x | Cuantización mixta E2M3 + NVFP4, MTP integrado |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales, ~3B activos | no disponible | Apache 2.0 | safetensors, ecosistema estándar | Sin cuantizar; referencia de fidelidad para este checkpoint |
| RadixArk/Qwen4-35B-A3B-Dflash2 | derivado del mismo base | no disponible | no disponible | drafter especulativo separado | Opcional; no requerido para servir con MTP |

No se dispone en la información proporcionada de comparativas con otros modelos de tamaño o categoría similares (por ejemplo, otras familias MoE multimodales) ni de sus cifras de rendimiento.

## Limitaciones y advertencias

- Dependencia total del runtime TensorFold: el formato SIOQ0001 no es legible por safetensors, transformers, vLLM ni llama.cpp; sin TensorFold compilado para sm_121a el checkpoint es inutilizable.
- Restricción de hardware: solo funciona en GPUs Blackwell sm_12x; no hay soporte para Ampere, Hopper ni Ada, lo que excluye la mayoría de GPUs de consumo y de centro de datos actuales.
- Licencia Apache 2.0 en el empaquetado, pero conviene verificar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial, ya que la información disponible no detalla restricciones adicionales.
- Sesgos conocidos: no disponible en la información proporcionada; al ser una cuantización del base, hereda los sesgos del modelo original, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; la suite interna de 228 ítems no mide alucinación de forma específica.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe ni calidad por idioma.
- La suite de calidad obtiene 202/228 (88,6%), con 77/100 en mmlu y 97/100 en gsm8k; son cifras de una suite interna del autor, no benchmarks estándar, y no son directamente comparables con resultados publicados de otros modelos.
- Las métricas de rendimiento proceden de un único hardware (DGX Spark GB10) y de un único autor; no hay replicación independiente en la información disponible.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción por terceros.
- El uso de decodificación especulativa MTP y de caché KV fp4 puede alterar ligeramente las salidas frente al modelo base; el autor reporta paridad greedy y 100% de acuerdo Top-1 solo en el ámbito del lm_head.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime TensorFold: https://github.com/gilby/TensorFold
- Drafter especulativo opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
