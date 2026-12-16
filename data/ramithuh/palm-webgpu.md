# ramithuh/palm-webgpu

## Resumen

`ramithuh/palm-webgpu` es un repositorio de pesos cuantizados y empaquetados para ejecución en navegador mediante WebGPU, orientado al diseño de proteínas y a la predicción de propensión amiloide. No es un modelo de lenguaje: contiene los pesos del modelo PALM (ensembles de 5 folds con cabeza LightAttention sobre el backbone ESM-2 8M) y del backbone reutilizable ESM-2 8M de Meta (`facebook/esm2_t6_8M_UR50D`), empaquetados en safetensors por shards de 25 MB o menos para carga nativa en WebGPU.

El repositorio lo publica el usuario `ramithuh` y deriva del código upstream de Novo Nordisk Research (`novonordisk-research/PALM`) y de ESM-2 de Meta, ambos con licencia MIT. Su relevancia radica en que permite ejecutar inferencia de modelos de proteínas íntegramente en el cliente (navegador) sin backend, con cuantización int8 y fp16, lo que facilita demos interactivas y prototipado de predicción de agregación amiloide sin infraestructura GPU dedicada.

El tamaño total del repositorio es de aproximadamente 0,1 GB, con variantes que van desde ~68 KB (PALM_NNK_OH en int8) hasta ~25 MB por bundle (PALM y PALM_NNK en fp16). El autor reporta verificación numérica frente a PyTorch (`transformers.EsmModel` + `LightAttentionModule`) con 28/28 tests superados y errores relativos RMS del orden de 1e-6 en fp16 e int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 8M (transformer de proteínas, 6 capas) + cabeza LightAttention para clasificación de propensión amiloide; ensemble de 5 folds |
| Parametros totales | ~8M (backbone ESM-2 8M); cabeza LightAttention adicional de tamaño no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de secuencias de proteínas; longitud máxima de residuos no especificada en la información) |
| Tipos de cuantizacion | int8 y fp16 |
| Idiomas soportados | No aplica (modelo de secuencias de aminoácidos, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (shards <= 25 MB para WebGPU) |

## Arquitectura y entrenamiento

El componente base es ESM-2 8M (`facebook/esm2_t6_8M_UR50D`), un transformer de proteínas de 6 capas y ~8 millones de parámetros entrenado por Meta sobre secuencias de aminoácidos. Sobre ese backbone, PALM añade una cabeza LightAttention que agrega las representaciones por residuo y produce una puntuación de propensión amiloide. El repositorio incluye ensembles de 5 folds para tres variantes: `PALM`, `PALM_NNK` y `PALM_NNK_OH` (esta última basada en codificación one-hot en lugar de embeddings ESM-2, con bundles de ~68-80 KB).

Los pesos se han convertido a safetensors y cuantizado a int8 y fp16 para su carga en WebGPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplica en un modelo de proteínas). La innovación técnica destacable es el empaquetado por shards de <= 25 MB y la verificación numérica frente a PyTorch (relRMS ~1e-6 en fp16 e int8, y 5.71e-8 en una comprobación cruzada con IAPP y ubiquitina).

## Capacidades

- Predicción de propensión amiloide por residuo o por secuencia mediante ensembles de 5 folds (PALM, PALM_NNK, PALM_NNK_OH).
- Extracción de representaciones de proteínas con el backbone ESM-2 8M standalone.
- Ejecución nativa en navegador mediante WebGPU (Chromium/Vulkan verificado en NVIDIA GB10).
- Carga de pesos en formato safetensors por shards pequeños, apta para entornos con memoria limitada.
- Soporte de dos precisiones (int8 y fp16) para balancear tamaño y fidelidad numérica.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de lenguaje natural (no es un LLM).

## Casos de uso

- Demo interactiva en navegador de predicción de agregación amiloide: cargar el bundle `palm/fp16` (~25 MB) en una página WebGPU y puntuar secuencias introducidas por el usuario sin backend, útil para divulgación y prototipado.
- Cribado preliminar de variantes de péptidos en el cliente: usar `palm_nnk` para evaluar mutaciones puntuales de una secuencia y priorizar candidatos antes de pasar a validación experimental.
- Integración en pipelines de diseño de proteínas: emplear `esm2_t6_8M` standalone para extraer embeddings de secuencias y alimentar modelos downstream de clasificación o clustering.
- Herramientas educativas de bioinformática: ejecutar ESM-2 8M y PALM en un portátil con GPU integrada compatible con WebGPU, sin instalar PyTorch ni CUDA.
- Comparación de codificaciones (ESM-2 vs one-hot): usar `palm_nnk_oh` (~68 KB) como línea base ligera frente a `palm_nnk` para estudiar el aporte de los embeddings preentrenados.
- Prototipado de servicios edge: desplegar inferencia de propensión amiloide en entornos sin servidor GPU, aprovechando el tamaño reducido de los bundles int8 (~13 MB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta verificación numérica frente a PyTorch: 28/28 tests superados, con relRMS peor de 3.87e-6 en fp16 y 2.87e-6 en int8 en GPU, y 5.71e-8 en la comprobación cruzada con IAPP y ubiquitina sobre `palm`.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para los bundles int8 (~13 MB de pesos) y fp16 (~25 MB), más overhead de activaciones y del runtime WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chromium sobre Vulkan, Metal o D3D12). Verificado en NVIDIA GB10.
- Cabe en GPU de consumo: sí, en cualquier GPU integrada o dedicada con WebGPU habilitado; también en GPUs de móvil compatibles.
- Opciones de despliegue: navegador con WebGPU (Chromium); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ramithuh/palm-webgpu` | ~8M (ESM-2 8M) | No disponible | Propensión amiloide + embeddings | MIT | Hugging Face, WebGPU |
| `facebook/esm2_t6_8M_UR50D` | ~8M | No disponible | Embeddings de proteínas | MIT | Hugging Face |
| `novonordisk-research/PALM` (upstream) | ~8M + LightAttention | No disponible | Propensión amiloide | MIT | GitHub |
| ESM-2 650M (`facebook/esm2_t33_650M_UR50D`) | ~650M | No disponible | Embeddings de proteínas | MIT | Hugging Face |

La ventaja diferencial de `palm-webgpu` frente a los upstream es el empaquetado en safetensors por shards <= 25 MB y la cuantización int8/fp16 lista para WebGPU; frente a ESM-2 650M, ofrece un tamaño 80 veces menor a costa de capacidad representacional.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La información disponible no detalla sesgos del dataset de entrenamiento ni el dominio de aplicación validado (solo se menciona IAPP y ubiquitina en la verificación).
- La precisión int8 introduce un error numérico mayor que fp16 (relRMS 2.87e-6 frente a 3.87e-6), aceptable para demos pero a considerar en uso científico.
- La licencia MIT permite uso comercial, pero los pesos derivan de ESM-2 de Meta y de PALM de Novo Nordisk Research; conviene conservar la atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado documentación sobre validación biológica independiente.
- La longitud máxima de secuencia soportada no está especificada; secuencias muy largas pueden exceder la ventana del backbone.

## Enlaces

- Hugging Face: https://huggingface.co/ramithuh/palm-webgpu
- Upstream PALM (Novo Nordisk Research): https://github.com/novonordisk-research/PALM
- Backbone ESM-2 8M: https://huggingface.co/facebook/esm2_t6_8M_UR50D
