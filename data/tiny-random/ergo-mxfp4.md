# tiny-random/ergo-mxfp4

## Resumen

`tiny-random/ergo-mxfp4` es un checkpoint de prueba de inicialización aleatoria derivado de `Amazon-FMR/Ergo`, publicado por el usuario `tiny-random` con el propósito explícito de validar y depurar la pila de inferencia, no de servir como modelo funcional. Reproduce la estructura arquitectónica de Ergo (un transformer con mezcla de expertos, atención GQA con ventana deslizante y expertos serializados en MXFP4) pero con dimensiones drásticamente reducidas: 4 capas en lugar de 64, 8 cabezas de consulta frente a 64 y anchuras de experto de 128 en lugar de 4.096. El total de parámetros reales asciende a 93.491.968 (unos 93,5 millones), almacenados en un único `model.safetensors` de 217,3 MB.

Su relevancia es puramente de ingeniería: permite comprobar que el cargador de Ergo, la ruta de dequantización MXFP4 y los kernels fusionados de vLLM funcionan con el diseño de tensores publicado por el autor original, sin necesidad de descargar los 626 GB del checkpoint BF16 completo. La model card documenta un despliegue verificado con vLLM compilado desde un PR concreto, sobre dos GPU H20 (SM90) con paralelismo tensorial 2 y paralelismo de expertos.

No debe confundirse con el modelo base: la generación de texto no es significativa porque los pesos son aleatorios. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), GQA, atención global cada 4 capas y ventana deslizante de 512 |
| Parametros totales | 93.491.968 (93,5 M) |
| Parametros activos | No disponible (expertos enrutados: 8 por token de 256 totales) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 2048` |
| Tipos de cuantizacion | Expertos serializados en MXFP4 (bloque de 32 elementos, escala UE8M0 en U8, dos valores E2M1 por byte); resto en BF16 y FP32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (un único archivo, `model.safetensors`, 217,3 MB) |

## Arquitectura y entrenamiento

El checkpoint replica el esqueleto de Ergo: 4 capas con un bloque denso inicial y atención global cada cuarta capa, atención GQA con 8 cabezas de consulta y 4 de clave/valor, `head_dim` de 64 y ventana de atención de 512. La capa MoE mantiene 256 expertos enrutados con 8 activos por token, router sigmoide con top-k, sesgo de corrección en FP32 y escalado `sqrt(8)`, además de una normalización RMS por experto con escala aprendida en FP32 de forma `[256, 128]`. La anchura de experto y de MLP compartido es de 128, y el primer bloque denso tiene anchura 512. El vocabulario es de 262.144 entradas con embeddings atados desactivados (`tied embeddings: false`), embeddings en FP32 y cabeza de salida en BF16.

Los expertos de las 3 capas MoE están serializados en MXFP4 con el mismo diseño de bloque que el modelo grande. No hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni etapas de RLHF o DPO: el checkpoint es de inicialización aleatoria y no ha sido entrenado. La innovación técnica relevante es la fidelidad del layout de tensores, que permite probar la ruta de dequantización MXFP4 en hardware Hopper mediante el runner de emulación OCP-MX de vLLM con `amd-quark`.

## Capacidades

- No dispone de capacidades funcionales de generación: los pesos son aleatorios y la salida no es coherente.
- Sirve como banco de pruebas para validar carga de pesos MXFP4, dequantización en vuelo y kernels fusionados de vLLM.
- Permite verificar el comportamiento de la normalización RMS por experto y del router sigmoide con top-k en el layout real.
- Valida la ruta de paralelismo de expertos (`--enable-expert-parallel`) con paralelismo tensorial mayor que 1.
- Comprueba la compatibilidad del backend de atención FLEX_ATTENTION con la ventana deslizante de 512.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; no aplica.

## Casos de uso

- Validación de integraciones de vLLM: comprobar que una compilación concreta (por ejemplo, el commit del PR #71117) carga el modelo Ergo y sirve peticiones sin errores de forma de tensor, usando solo 217 MB de pesos.
- Depuración de kernels MXFP4: verificar que la dequantización con `amd-quark` produce tensores con las dimensiones esperadas antes de escalar al checkpoint completo de 626 GB.
- Pruebas de CI en pipelines de inferencia: ejecutar tests de humo de carga, tokenización y generación en entornos con recursos limitados, sin descargar el modelo real.
- Verificación de paralelismo de expertos: reproducir la configuración `--tensor-parallel-size 2 --enable-expert-parallel` en dos GPU para confirmar que la normalización por experto exige salidas completas en un mismo rango.
- Comparación de backends de atención y MoE: alternar entre FLEX_ATTENTION y otras rutas para medir compatibilidad con la ventana deslizante y el enrutado sigmoide.
- Formación de ingenieros: servir como ejemplo mínimo y reproducible de la estructura de un transformer MoE con expertos cuantizados, útil para estudiar el layout de pesos sin coste de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 217,3 MB en disco; con estados de ejecución y buffers de vLLM, el ejemplo verificado reserva `--gpu-memory-utilization 0.2` por GPU, por lo que cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: el despliegue documentado se verificó en dos H20 (SM90) con paralelismo tensorial 2 y paralelismo de expertos, CUDA 13.0 y GCC 14.3. No se documenta una ruta verificada en GPU de consumo.
- GPU de consumo: no hay confirmación de que funcione en RTX 4090 u otras; la ruta probada depende de emulación OCP-MX y de compilación desde fuente con GCC >= 13.
- Opciones de despliegue: vLLM compilado desde el commit `0f15915d99e0f64e0efbfa750a71a7a14297c70c` (PR #71117), con `amd-quark==0.13` para la dequantización MXFP4. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el checkpoint es de prueba y no se han publicado métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Proposito |
|---|---|---|---|---|---|
| tiny-random/ergo-mxfp4 | 93,5 M | No disponible (ejemplo a 2048) | No disponible | safetensors MXFP4 | Prueba de la pila Ergo en vLLM |
| Amazon-FMR/Ergo (base) | 20,94 B BF16 + 2,28 B F32 + 574,99 B U8 en checkpoint | No disponible | No disponible | safetensors (626 GB, 65 archivos) | Modelo MoE completo |
| Alternativas de prueba tipo tiny-random | No disponible | No disponible | No disponible | No disponible | No se dispone de comparables documentados |

## Limitaciones y advertencias

- Pesos de inicialización aleatoria: la generación de texto no es significativa y no debe usarse en producción ni para evaluación de calidad.
- No es un modelo entrenado: no ha visto datos, por lo que no tiene conocimiento factual ni capacidades lingüísticas reales.
- Sesgos: no evaluables, al no existir entrenamiento; cualquier salida es ruido estadístico.
- Riesgo de alucinación: total por definición, ya que no hay aprendizaje subyacente.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar el repositorio del modelo base `Amazon-FMR/Ergo`.
- Idiomas no declarados: no hay soporte multilingüe verificado.
- Dependencia de una compilación concreta de vLLM desde fuente y de `amd-quark`; la ruta MXFP4 nativa (Marlin) no es compatible con la normalización RMS por experto de Ergo en SM90.
- El despliegue con paralelismo tensorial mayor que 1 exige `--enable-expert-parallel`; en hosts con driver anterior a CUDA 13 hay que anteponer una biblioteca de compatibilidad en `LD_LIBRARY_PATH`.
- El repositorio está generado por `DeepSeek-V4.1-Flash` según la model card; conviene tratar la documentación con la cautela habitual en artefactos autogenerados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiny-random/ergo-mxfp4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- PR de vLLM con soporte de Ergo: https://github.com/vllm-project/vllm/pull/71117
- Commit de vLLM usado en la verificación: https://github.com/vllm-project/vllm/commit/0f15915d99e0f64e0efbfa750a71a7a14297c70c
- Script de creación del checkpoint: https://huggingface.co/tiny-random/ergo-mxfp4/blob/main/.meta/create_model.py
- Log de estructura del modelo: https://huggingface.co/tiny-random/ergo-mxfp4/blob/main/.meta/model.log
- Entorno de creación: https://huggingface.co/tiny-random/ergo-mxfp4/blob/main/.meta/env.json
