# tori29umai/Ming-Image-0.2-Design-Layer-NVFP4FP8

## Resumen

Ming-Image-0.2-Design-Layer-NVFP4FP8 es un paquete experimental de inferencia autocontenido que cuantiza a NVFP4 y FP8 E4M3 el modelo de descomposición en capas de imagen `inclusionAI/Ming-Image-0.2-Design-Layer` (revisión `8cee63bf56703672f8a3a3b0a92fb34b9424d1ec`). Lo publica el usuario `tori29umai` en Hugging Face como conversión independiente y no oficial, bajo licencia MIT heredada del modelo original.

El modelo resuelve un problema concreto de memoria: reproducir la descomposición de una imagen en capas RGBA transparentes (uso típico en edición de diseño gráfico y manga) con una huella de disco y VRAM mucho menor que el checkpoint original. El paquete ocupa 18,55 GB (17,27 GiB) frente a los 65,19 GB de los ficheros de inferencia originales, lo que supone una reducción del 71,55 %. Incluye cargador propio, CLI, tokenizador y configuración, y no requiere ComfyUI ni png2clip.

La relevancia ahora es doble: sirve como referencia técnica de cuantización por bloques (NVFP4 con escalas FP8) en un modelo híbrido MLLM-difusión, y permite ejecutar el pipeline en una GPU de consumo RTX 5090 con 7,09 GiB de VRAM en muestreo. Con todo, es un experimento de conversión de pesos sin conjunto de calibración, y el propio autor advierte de un coste medible de calidad frente al checkpoint INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailingmm_moe_v2_lite` (MLLM MoE con proyecciones de difusión y VAE), código fuente en `third_party/ming_image/` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | NVFP4 con escalas por bloque FP8 y escala global (expertos enrutados del MLLM y feed-forward de difusión); FP8 E4M3 con una escala por tensor (atención, visión y conectores); BF16 sin cambios en embeddings, cabezas de salida, routers, normalizadores, MLP de condicionamiento y VAE |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors, con índices por componente y metadatos de cuantización |

## Arquitectura y entrenamiento

El modelo base es un híbrido `bailingmm_moe_v2_lite`: un modelo multimodal de lenguaje con mezcla de expertos acoplado a un decodificador de difusión, aquí especializado en descomponer una imagen de entrada en capas RGBA transparentes. Esta conversión no entrena el modelo: reescribe los pesos del checkpoint original aplicando cuantización selectiva por tipo de capa. Las proyecciones de expertos enrutados y las feed-forward de la difusión pasan a NVFP4 con escalas FP8 por bloque más una escala global; atención, torre de visión y conectores pasan a FP8 E4M3 con una única escala por tensor; el resto (embeddings, cabezas, routers, normalizadores, MLP pequeño de condicionamiento y VAE completo) permanece en BF16.

Las activaciones se escalan dinámicamente dentro de los kernels matriciales NVFP4 y FP8, que devuelven salidas en BF16. No se usó ningún conjunto de calibración, lo que es el principal compromiso de calidad del paquete. El repositorio incluye el script de conversión (`conversion/build_ming_nvfp4_fp8.py`) y un manifiesto con las fuentes fijadas por hash: arquitectura en `041945f5c36d20cbf0fc6debc0a810a747e19644` y checkpoint en `8cee63bf56703672f8a3a3b0a92fb34b9424d1ec`. El código de inferencia valida tamaños de fichero, nombres y formas de tensor y dtypes cuantizados antes de ejecutar.

## Capacidades

- Descomposición de una imagen en un conjunto de capas PNG RGBA con canal alfa no degenerado, configurable por número de capas (`--layers`).
- Generación de máscaras de transparencia por capa, apta para recomposición en herramientas de diseño.
- Flujo de inferencia autocontenido en CLI (`inference/infer_ming.py`) con parámetros de pasos (`--steps`), semilla (`--seed`) y CFG.
- Control de calidad mínimo mediante ejecución de humo con un solo paso (`--steps 1`).
- Inferencia en Windows con PyTorch 2.11.0 y CUDA 13.0; la senda NVFP4 exige soporte Blackwell y torchao 0.18.0.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades multimodales que no sean el pipeline de imagen a capas.
- Idiomas: no disponibles (no aplica a la tarea, que es de imagen).

## Casos de uso

- Descomposición de ilustraciones manga en capas: el paquete se validó específicamente con cinco paneles de manga a 12 pasos, semilla 42, CFG 2.0 y resolución 512, generando capas RGBA con alfa no degenerado. Es el escenario para el que está calibrado y probado.
- Preparación de assets para diseño gráfico: la salida directa en PNG RGBA permite al equipo de diseño separar fondos, personajes y elementos para edición posterior sin redibujar.
- Reproducibilidad en estación de trabajo Windows: el repositorio trae un entorno virtual, un gestor de descarga del modelo y una CLI, de modo que un equipo puede montar el pipeline en una RTX 50 sin depender de ComfyUI ni de png2clip.
- Prototipado rápido con GPU de consumo: con 7,09 GiB de VRAM en la fase de muestreo cabe en una RTX 5090 junto a otros procesos; útil para experimentar con parámetros antes de lanzar lotes grandes.
- Evaluación de esquemas de cuantización: al incluir el script de conversión y un manifiesto con hashes fijados, sirve a investigadores que quieran reproducir la cuantización NVFP4/FP8 sobre el checkpoint original o compararla con el paquete INT8 publicado.
- Investigación sobre modelos de imagen híbridos MoE-difusión: el repositorio queda como referencia autocontenida de la arquitectura `bailingmm_moe_v2_lite` bajo MIT, con el VAE íntegro en BF16, adecuado para analizar dónde cuantizar sin degradar la reconstrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí reporta las siguientes mediciones de validación en una RTX 5090, para un conjunto reducido de cinco paneles de manga (12 pasos, semilla 42, CFG 2.0, resolución 512):

| Metrica | Valor |
|---|---|
| VRAM pico en condicionamiento | 13,10 GiB |
| VRAM pico en muestreo | 7,09 GiB |
| Tiempo medio de condicionamiento | 25,4 s |
| Tiempo medio de muestreo (incluye carga del modelo) | 27,7 s |
| Error absoluto medio en RGB frente a la imagen de entrada (escala 0-255) | 10,99 |
| Mismo error para el paquete INT8 de referencia | 6,92 |
| Diferencia media entre las dos recomposiciones | 6,85 |
| Reducción de tamaño frente al paquete original | 71,55 % (18,55 GB frente a 65,19 GB) |

## Requisitos de hardware

- VRAM estimada: 13,10 GiB pico para condicionamiento y 7,09 GiB pico para muestreo, medidos en RTX 5090 sobre un repo de 18,55 GB en disco.
- GPU recomendadas: RTX 5090 es la única verificada en el repositorio. La ejecución NVFP4 requiere soporte Blackwell de CUDA y torchao 0.18.0, por lo que GPUs de generaciones anteriores no están cubiertas por la senda cuantizada.
- Capacidad en GPU de consumo: sí cabe en RTX 50 series con la configuración del repositorio; no hay datos para RTX 4090 ni para GPUs Ampere o Ada.
- Entorno de ejecución: PyTorch 2.11.0 y torchvision 0.26.0 con CUDA 13.0, más las dependencias de `inference/requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el paquete usa un cargador propio.
- Latencia y throughput: 25,4 s de media en condicionamiento y 27,7 s de media en muestreo para 12 pasos e imágenes de resolución 512, incluyendo la carga del modelo; no se reporta throughput en imágenes por segundo ni latencia de un solo paso aislado.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la información proporcionada; la única referencia cuantitativa es el paquete INT8 del mismo modelo, que se incluye a continuación junto con el checkpoint BF16 del que deriva.

| Modelo | Cuantizacion | Tamano | Error RGB medio (0-255) | Licencia | Notas |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer-NVFP4FP8 | NVFP4 + FP8 E4M3 + VAE y capas selectas en BF16 | 18,55 GB | 10,99 | MIT | Conversión no oficial de tori29umai |
| Paquete INT8 de referencia del mismo modelo | INT8 (no se detalla el esquema) | no disponible | 6,92 | MIT | Referencia comparativa citada por el autor |
| Checkpoint original BF16 | BF16 | 65,19 GB (ficheros de inferencia) | no disponible | MIT | Modelo base `inclusionAI/Ming-Image-0.2-Design-Layer` |

## Limitaciones y advertencias

- Es un experimento de conversión de pesos sin conjunto de calibración: el propio autor indica que la calidad de imagen debe evaluarse frente a los checkpoints BF16 e INT8 publicados.
- Hay un coste de calidad medible: error RGB medio de 10,99 frente a 6,92 del INT8 de referencia, en un conjunto de validación de solo cinco paneles. Esas cifras no demuestran equivalencia general de calidad.
- La senda NVFP4 solo está verificada en Blackwell (RTX 5090) con CUDA 13.0 y torchao 0.18.0; no hay soporte ni pruebas documentadas para otra GPUs ni para otros sistemas operativos distintos de Windows.
- Conversión independiente y no oficial: no es un lanzamiento de inclusionAI y no cuenta con respaldo del equipo autor del modelo base.
- Sin datos de sesgo ni de idioma: no hay información sobre sesgos, composición del dataset de entrenamiento ni cobertura multilingüe.
- Riesgo de alucinación no evaluado en la información disponible; la tarea es de imagen, pero no se aportan métricas de fidelidad estructural al margen del error RGB.
- Licencia MIT: permite uso comercial con atribución, pero conserva el `LICENSE` original del proyecto Ming.
- Comunidad nula: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en producción ni soporte de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tori29umai/Ming-Image-0.2-Design-Layer-NVFP4FP8
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Los resultados de búsqueda recibidos (database.lichess.org y lichess.org/training/daily) no guardan relación con este modelo y no aportan enlaces relevantes; no se dispone de paper, blog ni demo adicionales en la información proporcionada.
