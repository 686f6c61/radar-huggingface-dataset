# PickyBinders/cutea

## Resumen

`PickyBinders/cutea` es un repositorio de pesos binarios pre-exportados para cuTEA, un motor de inferencia escrito en CUDA y SIMD multihilo de CPU que funciona sin PyTorch. El paquete contiene el backbone ESM2-650M de Meta (`facebook/esm2_t33_650M_UR50D`) cuantizado en 4 bits FP4 y des-cuantizado a FP16, junto con la cabeza TEA del proyecto `PickyBinders/tea` en FP32 y escalas de calibración SmoothQuant.

El modelo no es una nueva red neuronal entrenada desde cero: es un artefacto de despliegue orientado a la ejecución offline de la tarea TEA (predicción sobre secuencias de proteínas) en entornos HPC y nodos sin GPU de gran capacidad. Su relevancia está en el formato propietario `CUTEA001` v2, que empaqueta pesos, escalas y verificación SHA-256 en un único fichero de 1.246,45 MiB, eliminando la dependencia de PyTorch y de la pila de Hugging Face en tiempo de inferencia.

El repositorio tiene 0 descargas, 0 likes y fue creado el 23 de diciembre de 2026. No se ha publicado pipeline, idiomas ni métricas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM2 (backbone) con cabeza TEA |
| Parametros totales | ~650 M en el backbone ESM2; total exacto no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP4 en origen, des-cuantizado a FP16; escalas SmoothQuant en FP32 |
| Idiomas soportados | No aplica (secuencias de aminoacidos, no texto natural) |
| Licencia | MIT |
| Formato de pesos | Binario propietario `CUTEA001` v2 (`cutea_esm2_650m_fp4.bin`) |

## Arquitectura y entrenamiento

El backbone es `facebook/esm2_t33_650M_UR50D` en el commit `08e4846e537177426273712802403f7ba8261b6c`, un transformer ESM2 de 33 capas con aproximadamente 650 millones de parámetros preentrenado sobre secuencias de proteínas mediante modelado de lenguaje enmascarado. En este repositorio esos pesos se cargan en 4 bits FP4 y se des-cuantizan a FP16 para que coincidan con el flujo de conversión `tea_convert`.

La cabeza TEA proviene de `PickyBinders/tea` (rama `dev`, commit `96c2693cc832a7b16cf16adbc29a4e64798c3ad3`) y se almacena en FP32. La calibración emplea escalas de activación per-channel absmax de SmoothQuant con `alpha = 0.50`, calculadas sobre 64 secuencias de proteínas diversas. No se ha publicado información sobre el proceso de entrenamiento, ajuste fino, RLHF o composición del dataset del modelo TEA.

## Capacidades

- Inferencia sobre secuencias de proteínas en formato FASTA (entrada `input.aa.fa`, salida `output.tea.fa`).
- Ejecución con la herramienta `tea_convert` del proyecto cuTEA.
- Inferencia en CUDA o en CPU multihilo con SIMD, sin PyTorch.
- Descarga automática y verificación SHA-256 de pesos en `~/.cache/cutea/`.
- Predescarga con `cutea --download-weights` para nodos de login en trabajos HPC offline.
- No se ha documentado soporte de tool calling, razonamiento multi-paso ni capacidades agénticas.

## Casos de uso

- **Ejecución offline en clústeres HPC**: predescargar los pesos con `cutea --download-weights` en el nodo de login y ejecutar la inferencia en nodos de cómputo sin acceso a red, sin necesidad de instalar PyTorch.
- **Pipelines de predicción de proteínas a gran escala**: procesar ficheros FASTA con `cutea -f input.aa.fa -o output.tea.fa` como paso batch dentro de un workflow bioinformático.
- **Despliegue en CPU multihilo**: aprovechar el backend SIMD en máquinas sin GPU donde instalar CUDA o PyTorch no es viable.
- **Integración en contenedores ligeros**: el formato binario único de 1,3 GB y la ausencia de framework de deep learning reducen el tamaño de imagen Docker.
- **Reproducibilidad de resultados**: la verificación SHA-256 de `cutea_esm2_650m_fp4.bin` (`70fd1012ce42c87e4387b3b111fa5b23da9e66493c57ddcf76b84244f6bfa134`) permite fijar una versión exacta de los pesos.
- **Investigación con modelos congelados**: usar el artifact como baseline fijo de TEA sin exponer el código de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero de pesos ocupa 1.246,45 MiB, a lo que hay que sumar activaciones y overhead de CUDA.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí dado el tamaño del fichero, pero no está confirmado en la documentación.
- Despliegue: runtime `cutea` (CUDA + SIMD CPU); no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `PickyBinders/cutea` | ~650 M (backbone) | No disponible | `CUTEA001` v2 | MIT | Pesos ESM2-650M + cabeza TEA, motor propio |
| `facebook/esm2_t33_650M_UR50D` | ~650 M | No disponible | safetensors/PyTorch | MIT | Backbone original, carga con Transformers |
| Otros derivados TEA | No disponible | No disponible | No disponible | No disponible | Sin referencias publicadas |

## Limitaciones y advertencias

- El repositorio no es un modelo ejecutable con `transformers`; requiere el runtime cuTEA.
- No hay pipeline declarado ni idiomas definidos; el modelo opera sobre secuencias de aminoácidos, no sobre texto natural.
- No se han publicado métricas de calidad, sesgos ni estudios de alucinación.
- La cuantización FP4 con des-cuantización a FP16 puede introducir pérdida de precisión frente al backbone original; no se cuantifica en la documentación.
- Licencia MIT en el repositorio; verificar también las condiciones del backbone y de `PickyBinders/tea` antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: baja validación comunitaria.
- No hay información sobre longitud máxima de secuencia soportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PickyBinders/cutea
- Motor cuTEA: https://github.com/PickyBinders/cutea
- Proyecto TEA: https://github.com/PickyBinders/tea
- Backbone ESM2: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Cabeza TEA: https://huggingface.co/PickyBinders/tea
