# yujiepan/ergo-bf16-tiny-random

## Resumen

`yujiepan/ergo-bf16-tiny-random` es un checkpoint de test de inicialización aleatoria construido a partir de `Amazon-FMR/Ergo-bf16`, un modelo de mezcla de expertos (MoE) de gran escala desarrollado por Amazon FMR. No es un modelo entrenado ni utilizable para generación real: su propósito es verificar que el layout de tensores, el loader y los kernels del modelo Ergo original cargan y ejecutan correctamente en vLLM antes de desplegar el checkpoint completo de 1,10 billones de parámetros en BF16 (2,22 TB en 65 ficheros safetensors).

El repo reproduce fielmente la estructura del modelo original a escala reducida: 4 capas en lugar de 64, anchos de experto de 128 en lugar de 4.096, y atención GQA con 8 cabezas de consulta y 4 de clave-valor con `head_dim` 64. Mantiene invariantes clave del diseño Ergo como el periodo de atención global cada 4 capas, la ventana de atención de 512 tokens, 256 expertos enrutados con top-8 por token, router sigmoid-topk con bias de corrección en FP32 y RMSNorm de salida por experto.

Es relevante para ingenieros de infraestructura que necesiten validar el soporte de Ergo en vLLM (que aún no tiene implementación publicada y requiere compilar el PR #71117 desde fuente) sin disponer de los recursos para cargar el modelo completo. El checkpoint ocupa 254 MB y 93,5 millones de parámetros, lo que permite iterar rápidamente en un entorno de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GQA y atención global periódica (cada 4 capas), router sigmoid-topk con bias de corrección FP32 |
| Parametros totales | 93.491.968 (checkpoint tiny); modelo base Ergo: 1,10 T en BF16 + 2,28 B en FP32 |
| Parametros activos | 8 expertos enrutados de 256 por token (top-8); parámetros activos totales no disponibles |
| Longitud de contexto | Ventana de atención de 512 tokens; `max-model-len` configurado a 2048 en el ejemplo de vLLM |
| Tipos de cuantizacion | BF16 nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 254,3 MB) |
| Capas | 4 (modelo base: 64) |
| Bloques densos | 1 (modelo base: 1) |
| Atención | GQA 8 Q / 4 KV, head_dim 64, ventana 512 (base: GQA 64 Q / 8 KV, head_dim 128) |
| Expertos enrutados / por token | 256 / 8 |
| Ancho MLP experto / compartido | 128 / 128 (base: 4.096 / 8.192) |
| Ancho primer bloque denso | 512 (base: 32.768) |
| Vocabulario | 262.144, embeddings no atados (tied=false) |
| Precisión embeddings / cabeza | FP32 / BF16 |

## Arquitectura y entrenamiento

El modelo sigue el diseño Ergo de Amazon FMR: un transformer MoE con atención de grupo (GQA) y un patrón de atención global que se activa cada cuarta capa, combinado con atención de ventana local de 512 tokens en el resto. El router emplea sigmoid-topk con un bias de corrección en FP32 y escalado sqrt(8), seleccionando 8 expertos de 256 por token. Cada experto aplica un RMSNorm de salida con escala aprendida en FP32 de forma [256, 128] en esta versión tiny ([256, 8192] en el modelo base). Los embeddings se mantienen en FP32 y la cabeza de salida en BF16, sin atado entre ambas.

No hay entrenamiento: el checkpoint está inicializado aleatoriamente. El repo documenta el script de creación en `.meta/create_model.py`, la estructura en `.meta/model.log` y el entorno en `.meta/env.json`. El modelo base Ergo-bf16 tiene 1,10 T de parámetros en BF16 y 2,28 B en FP32, distribuidos en 65 ficheros safetensors que suman 2,22 TB. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF o DPO en el modelo base.

## Capacidades

- El checkpoint es de inicialización aleatoria: no genera texto coherente. Su función es validar la carga del layout de tensores y la ejecución de kernels.
- Sirve como test de integración para el soporte de Ergo en vLLM: verifica el loader, el runner de expertos en Triton, la atención FlexAttention y el RMSNorm por experto en Hopper.
- Permite validar el despliegue con tensor parallelism y expert parallelism (`--enable-expert-parallel` es obligatorio para TP>1 por el RMSNorm por experto).
- No dispone de capacidades de razonamiento, código, matemáticas, visión, tool calling ni agentes, al no estar entrenado.
- El modelo base Ergo-bf16 (del que deriva) no tiene model card pública en la información disponible, por lo que sus capacidades reales no están documentadas aquí.

## Casos de uso

- Validación de despliegue en vLLM: cargar el checkpoint tiny en una instancia con vLLM compilado desde el PR #71117 para comprobar que el loader de Ergo reconoce el layout de tensores antes de intentar el modelo de 2,22 TB.
- Test de kernels en Hopper: ejecutar el runner de expertos en Triton y la atención FlexAttention con el checkpoint reducido para verificar que el RMSNorm por experto funciona en SM90 sin necesidad de GPUs con 2 TB de VRAM.
- Integración continua en el repositorio de vLLM: usar este checkpoint como fixture en tests automatizados que comprueben que los cambios en el código de Ergo no rompen la carga ni la inferencia.
- Depuración de tensor parallelism: validar la ruta `--tensor-parallel-size 2 --enable-expert-parallel` en dos GPUs pequeñas, verificando que el reparto de expertos y el RMSNorm por experto se comportan como se espera.
- Pruebas de compatibilidad de CUDA: comprobar que la compilación con GCC >= 13 y CUDA 13.0 carga el checkpoint y ejecuta una generación (sin sentido semántico) en entornos con drivers anteriores mediante la librería de compatibilidad en `LD_LIBRARY_PATH`.
- Desarrollo de herramientas de perfilado: usar el modelo tiny como banco de pruebas para medir latencia de carga, uso de memoria y throughput de los kernels MoE de Ergo sin consumir recursos de un clúster.
- Verificación de precisión mixta: comprobar que la combinación FP32 (embeddings, bias del router, escala de RMSNorm) y BF16 (expertos, cabeza) se serializa y deserializa correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint es de inicialización aleatoria y no produce salidas evaluables. El ejemplo de vLLM documenta una ejecución verificada en dos GPUs H20 (SM90) con tensor parallelism 2 y expert parallelism, CUDA 13.0 y GCC 14.3, pero no reporta métricas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 254,3 MB en BF16, por lo que cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre para el modelo y los buffers de vLLM.
- GPU recomendadas para el test: el autor verificó en dos H20 (SM90) con TP=2. Para el checkpoint tiny, cualquier GPU con soporte CUDA 13 y arquitectura compatible con Triton y FlexAttention es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante) con drivers compatibles con CUDA 13.
- Opciones de despliegue: exclusivamente vLLM compilado desde el commit `0f15915d99e0f64e0efbfa750a71a7a14297c70c` del PR #71117. No hay soporte publicado en llama.cpp, Ollama, TGI ni transformers.
- Requisitos de build: GCC >= 13 (el host code de DeepGEMM usa `` de C++20), CUDA toolkit y `TORCH_CUDA_ARCH_LIST=9.0` para Hopper. En hosts con driver anterior a CUDA 13, colocar la librería de compatibilidad de CUDA 13 al principio de `LD_LIBRARY_PATH`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (checkpoints tiny de test para validar arquitecturas MoE específicas en vLLM). El propio modelo base `Amazon-FMR/Ergo-bf16` es la única referencia directa, y no se dispone de sus especificaciones completas de rendimiento ni de alternativas equivalentes documentadas.

## Limitaciones y advertencias

- El checkpoint está inicializado aleatoriamente: las salidas no tienen significado y no debe usarse para generación, evaluación ni producción.
- No se ha entrenado, por lo que no tiene capacidades lingüísticas, de razonamiento ni de código.
- Requiere compilar vLLM desde un PR no fusionado (#71117); no hay soporte en versiones estables ni en otras librerías.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial. El modelo base Ergo-bf16 tampoco documenta licencia en la información proporcionada.
- El RMSNorm por experto exige que las salidas completas de cada experto residan en un solo rank, por lo que TP>1 obliga a `--enable-expert-parallel`; sin esa opción el despliegue falla.
- La compilación requiere GCC >= 13 y CUDA 13; entornos con toolchains más antiguos no podrán construir vLLM con soporte Ergo.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas del modelo base, al no existir model card pública accesible en la información disponible.
- El checkpoint se generó con DeepSeek-V4.1-Flash según la model card; conviene revisar el script `.meta/create_model.py` antes de confiar en la reproducibilidad del layout.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/ergo-bf16-tiny-random
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- PR de vLLM con soporte Ergo: https://github.com/vllm-project/vllm/pull/71117
- Commit de vLLM verificado: https://github.com/vllm-project/vllm/commit/0f15915d99e0f64e0efbfa750a71a7a14297c70c
- Script de creación: https://huggingface.co/yujiepan/ergo-bf16-tiny-random/blob/main/.meta/create_model.py
- Log de estructura: https://huggingface.co/yujiepan/ergo-bf16-tiny-random/blob/main/.meta/model.log
- Entorno de creación: https://huggingface.co/yujiepan/ergo-bf16-tiny-random/blob/main/.meta/env.json
