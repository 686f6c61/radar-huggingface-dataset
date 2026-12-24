# shir0ha/llama-cpp-colab-cuda13

## Resumen

`shir0ha/llama-cpp-colab-cuda13` no es un modelo de lenguaje, sino un repositorio de artefactos de ejecución (plugins CUDA y binarios complementarios) para compilar y usar `llama.cpp` build `b13562` con CUDA 13.0 nativo sobre GPU `sm_80`, específicamente orientado a la A100-SXM4-40GB típica de Google Colab. Lo publica el usuario `shir0ha` y su propósito es acelerar la fase de prefill de inferencia GGUF en hardware Ampere mediante una ruta híbrida que combina kernels MMQ con cuBLAS en FP16.

El problema que resuelve es concreto: obtener un plugin `libggml-cuda` funcional con CUDA 13.0 para `sm_80` sin tener que recompilar `llama.cpp` manualmente en cada sesión de Colab, además de aplicar un parche al código fuente (`mmq.cu` y `mm.cu`) que redirige los lotes de prefill grandes (`ne11 >= 128`) a cuBLAS. Según el autor, esto proporciona aproximadamente 3,1–3,25k tok/s de prefill en un modelo de 28B cuantizado en Q8_0, unas 2,1 veces más rápido que MMQ puro.

Su relevancia es operativa más que algorítmica: es un ejemplo de optimización de runtime para cuantizaciones heterogéneas (`Q8_0 + Q4_K`) en entornos efímeros como Colab, con variables de entorno documentadas para revertir el comportamiento. El repositorio ocupa 0,3 GB y contiene además un overlay en Rust llamado `glimmer-g2` para `--backend-sampling`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: artefactos de runtime CUDA para llama.cpp (no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No aplica al repositorio; el plugin optimiza rutas `Q8_0` y `Q4_K` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | No aplica; artefactos `.so.xz`, `.tar.xz` y parches `.patch`/`.sh` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Su componente principal es `libggml-cuda-b13562-cuda13-sm80.so.xz` (51.900.772 bytes, SHA256 `438157b6...a0e979`), un plugin nativo compilado para `sm_80` con CUDA 13.0 que implementa una ruta híbrida de prefill: para lotes con `ne11 >= 128` desvía `Q8_0` y `Q4_K` hacia cuBLAS en FP16 con acumulación FP32 (o FP16 si se activa `GGML_CUDA_F16_ACC=1`), y para lotes menores mantiene MMQ. El parche exacto está en `patches/b13562-sm80-prefill-cublas.patch` (afecta a `mmq.cu` y `mm.cu`) y el script de compilación en `patches/build-sm80-cuda13-plugin.sh`.

El segundo artefacto, `glimmer-g2.tar.xz` (6.018.252 bytes, SHA256 `eb9972b2...c36a5b77`), es un overlay escrito en Rust que habilita la opción `--backend-sampling`. La configuración se controla con tres variables de entorno: `GGML_CUDA_Q8_CUBLAS_MIN_BATCH` (por defecto 128; 0 revierte a MMQ puro), `GGML_CUDA_Q4K_CUBLAS` (por defecto 1; 0 desactiva el prefill cuBLAS para `Q4_K`) y `GGML_CUDA_F16_ACC` (por defecto 0, que usa `CUBLAS_COMPUTE_32F` con salida F32 directa en `sm_80`; 1 usa `CUBLAS_COMPUTE_16F`). No hay información sobre datos de entrenamiento, RLHF ni innovaciones algorítmicas más allá de este enrutado híbrido de kernels.

## Capacidades

- Aceleración de prefill en `llama.cpp` build `b13562` sobre CUDA 13.0 y arquitectura `sm_80` (A100).
- Enrutado híbrido `Q8_0 + Q4_K` hacia cuBLAS FP16 cuando el lote de prefill es grande (`ne11 >= 128`).
- Overlay `glimmer-g2` en Rust para `--backend-sampling`.
- Control fino mediante variables de entorno documentadas para desactivar o ajustar cada ruta.
- Parche reproducible y script de compilación para recrear el plugin en una A100 de Colab.
- Generación de texto y el resto de capacidades propias de `llama.cpp`: dependen del modelo GGUF que se cargue, no de este repositorio.
- Soporte de tool calling, agentes o multilingüismo: no disponible a nivel de repositorio; heredado del modelo subyacente.

## Casos de uso

- Sesiones de Google Colab con A100-SXM4-40GB: cargar el plugin precompilado evita la recompilación de `llama.cpp` con CUDA 13.0 en cada una de las sesiones, que es el cuello de botella habitual en este tipo de notebooks.
- Inferencia de modelos GGUF de 28B en Q8_0 con prompts largos: el parche de prefill cuBLAS permite procesar contextos largos a 3,1–3,25k tok/s según el autor, lo que reduce drásticamente la latencia del primer token en tareas de RAG con documentos extensos.
- Comparación de rendimiento MMQ frente a cuBLAS: alternando `GGML_CUDA_Q8_CUBLAS_MIN_BATCH=0` y el valor por defecto se puede hacer un benchmark A/B controlado sin cambiar de binario.
- Servidores de inferencia con modelos `Q4_K` en Ampere: la ruta `GGML_CUDA_Q4K_CUBLAS` acelera el prefill de cuantizaciones de 4 bits ampliamente usadas en despliegues de memoria ajustada.
- Integración en notebooks de investigación reproducibles: los SHA256 publicados permiten verificar la integridad de los artefactos antes de cargarlos en el entorno de ejecución.
- Añadir sampling personalizado con `--backend-sampling`: el overlay `glimmer-g2` permite experimentar con estrategias de muestreo sin tocar el código principal de `llama.cpp`.
- Base para builds propios en otras GPUs `sm_80`: el script y el parche sirven de plantilla para recompilar el plugin para A100 de otras tolerancias o para versiones futuras de CUDA.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son de rendimiento de prefill:

| Métrica | Valor | Contexto |
|---|---|---|
| Prefill `Q8_0` en 28B | 3,1–3,25k tok/s | `ne11 >= 128`, ruta híbrida cuBLAS |
| Mejora frente a MMQ puro | ~2,1x | Según el autor |
| Tamaño del plugin | 51.900.772 B | `libggml-cuda-b13562-cuda13-sm80.so.xz` |
| Hash SHA256 | `438157b6eedd25a4d5b6c41f4b1ce57d047e6b874c32e95037f2d9bc14a0e979` | Verificación del artefacto |

No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- GPU objetivo: `sm_80` (Ampere), documentada por el autor como A100-SXM4-40GB. El plugin está compilado exclusivamente para `sm_80`, por lo que no funcionará en `sm_86`, `sm_89` ni `sm_90` sin recompilación.
- CUDA 13.0 y controlador compatible con esa versión. No se indica versión mínima de `llama.cpp` más allá de build `b13562`.
- VRAM: no disponible a nivel de repositorio; depende del GGUF cargado (el autor menciona un caso de 28B en Q8_0, que requiere del orden de 30 GB, propio de una A100 de 40 GB).
- Cabe en GPU de consumo: no, al menos con el plugin precompilado, dado que está ligado a `sm_80` y la referencia de memoria es de un modelo de 28B.
- Despliegue: `llama.cpp` build `b13562` con el plugin CUDA sustituido, más el overlay `glimmer-g2` si se activa `--backend-sampling`. No hay información sobre vLLM, Ollama, TGI ni otras alternativas.
- Latencia y throughput: prefill de 3,1–3,25k tok/s en 28B Q8_0; no se documenta velocidad de decodificación (tokens por segundo en generación).

## Comparativa con modelos similares

No se dispone de datos de licencia, parámetros ni benchmarks para comparar con artefactos equiparables. Como referencia cualitativa de la categoría:

| Proyecto | Tipo | GPU objetivo | Licencia |
|---|---|---|---|
| `shir0ha/llama-cpp-colab-cuda13` | Plugin CUDA + parche para `llama.cpp` | `sm_80` (A100) | no disponible |
| Plugins CUDA oficiales de `llama.cpp` | Build estándar de `llama.cpp` | `sm_60`–`sm_90` | Licencia MIT de `llama.cpp` (a verificar) |
| Wheels precompilados de terceros para `llama.cpp` | Distribuciones de binarios | Variable | Variable |

No disponible para una comparativa cuantitativa con modelos o builds concretos.

## Limitaciones y advertencias

- No es un modelo: no tiene capacidades propias, idiomas ni rendimiento de calidad evaluable. Cualquier uso requiere además un GGUF compatible.
- Licencia no declarada en la información proporcionada. Antes de uso comercial hay que verificar la licencia del repositorio y, en su caso, la de `llama.cpp` y sus dependencias CUDA/cuBLAS.
- El plugin está compilado exclusivamente para `sm_80` y CUDA 13.0. Su uso en otras arquitecturas o versiones de CUDA fallará o requerirá recompilación con el script proporcionado.
- Los parches modifican ficheros de `llama.cpp` (`mmq.cu`, `mm.cu`) y están anclados al commit `d0a75b311e636c2aee571ba7ef0b555a60370523`. Actualizaciones de `llama.cpp` pueden invalidarlos.
- El SHA256 de los artefactos debe verificarse antes de la carga; sin firma ni atestación, la cadena de confianza depende de que el autor haya publicado los hashes correctos.
- Los datos de rendimiento (2,1x frente a MMQ, 3,1–3,25k tok/s) los proporciona el autor sin metodología de medición ni condiciones de entorno documentadas más allá de la GPU y el modelo; deben tratarse como orientativos.
- El repositorio no incluye pipeline, idiomas ni descripción de uso, y registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de terceros.
- La variable `GGML_CUDA_F16_ACC=1` reduce la precisión de acumulación a FP16 en `sm_80`, con el riesgo de pérdida numérica que ello implica.

## Enlaces

- Hugging Face: https://huggingface.co/shir0ha/llama-cpp-colab-cuda13
- Repositorio de `llama.cpp` (referencia del build `b13562`): https://github.com/ggml-org/llama.cpp
- Commit de referencia: `d0a75b311e636c2aee571ba7ef0b555a60370523`
