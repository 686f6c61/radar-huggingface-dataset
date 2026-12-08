# Taykhoom/Evo2-1B-8K

## Resumen

Evo2-1B-8K es un port a Hugging Face del modelo fundacional de ADN Evo 2 1B base, desarrollado originalmente por el Arc Institute y reempaquetado por Taykhoom para que sea cargable con `transformers` mediante `from_pretrained` y `trust_remote_code=True`. Se trata del miembro mas pequeno de la familia Evo 2, construido sobre la arquitectura StripedHyena 2, que intercala bloques de atencion multi-cabeza con cascadas Hyena para modelar secuencias genomicas a nivel de byte.

El modelo resuelve un problema practico de ingenieria: el checkpoint original de Arc Institute se distribuye como un `.pt` que exige los paquetes `evo2` y `vortex` incluso para inferencia, no expone una API publica de pesos de atencion y no sigue las convenciones de Hugging Face. Este port elimina esas dependencias, ofrece extraccion nativa de estados ocultos capa por capa y de matrices de atencion, y permite seleccionar el backend de atencion en tiempo de ejecucion.

Con aproximadamente 1.108 millones de parametros, 25 capas y una ventana de contexto de 8.192 tokens, esta pensado para tareas de genomica computacional: prediccion de secuencias, anotacion de variantes, analisis de efectos de mutaciones y extraccion de representaciones para modelos downstream. Su licencia Apache 2.0 y su paridad bit-exacta con el modelo original lo hacen adecuado como base reproducible para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StripedHyena 2 (cascada Hyena intercalada con bloques MHA) |
| Parametros totales | 1.107.991.801 (~1,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; proyecciones de entrada FP8 opcionales) |
| Idiomas soportados | no disponible (modelo de ADN, vocabulario byte-level de 512 tokens) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, archivo unico, repo de 4,4 GB) |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas | 25 |
| Cabezas de atencion | 15 |
| Dimension de embedding | 1.920 |
| Tamano MLP interno | 5.120 |
| Vocabulario | 512 (byte-level UTF-8) |
| Indices de bloques de atencion | 3, 10, 17, 24 (4 bloques) |
| Indices de bloques Hyena | 21 restantes (patron hcs / hcm / hcl) |
| Codificacion posicional | RoPE (base = 10.000) |
| dtype de entrenamiento | bfloat16 (`log_poles`/`residues` de Hyena e `inv_freq` rotatorio en fp32) |
| Proyecciones de entrada FP8 | si (requiere TransformerEngine) |

## Arquitectura y entrenamiento

StripedHyena 2 combina dos mecanismos en una misma pila de 25 capas: cuatro bloques de atencion multi-cabeza (en los indices 3, 10, 17 y 24) y veintiun bloques Hyena organizados en el patron hcs / hcm / hcl. Los bloques Hyena usan filtros modales con `log_poles` y `residues` mantenidos en fp32 por estabilidad numerica, mientras que la atencion emplea RoPE con base 10.000. El vocabulario es byte-level de 512 entradas, lo que permite procesar cualquier secuencia genomica sin tokenizador especifico de especie.

El preentrenamiento sigue un objetivo causal de prediccion del siguiente token a nivel de byte sobre OpenGenome2, un corpus de 8,8 billones de tokens que cubre todos los dominios de la vida. El checkpoint fuente es `arcinstitute/evo2_1b_base`. La innovacion tecnica principal de este port no esta en el entrenamiento sino en la fidelidad de la reimplementacion: con `attn_implementation="flash_attention_2"` los logits y la salida de cada bloque son bit-exactos (`max_abs_diff = 0.000e+00`) respecto al modelo vortex original, tanto con proyecciones FP8 activadas como desactivadas. Para lograrlo se reconstruyen los valores de `inv_freq` redondeados a bf16 tal como los almacena el checkpoint (usar los exactos desvia las frecuencias hasta un 0,4% y rompe la paridad) y se cargan las escalas FP8 entrenadas por capa, manteniendolas fijas en inferencia.

## Capacidades

- Modelado de secuencias de ADN a nivel de byte, sin tokenizador dependiente de especie.
- Prediccion causal del siguiente token sobre secuencias genomicas.
- Extraccion de estados ocultos capa por capa de forma nativa.
- Extraccion de matrices de pesos de atencion con forma `(B, H, T, T)`, algo que el modelo original descarta al usar Flash Attention.
- Seleccion del backend de atencion en tiempo de ejecucion (`flash_attention_2`, `sdpa`, `eager`).
- Carga directa con `from_pretrained` y `trust_remote_code=True`, sin instalar `evo2` ni `vortex`.
- Soporte de mascaras de atencion booleanas, enteras o flotantes 1/0, con exclusion de claves rellenadas.
- Capacidades de generacion de texto, codigo, matematicas, vision, tool calling o agentes: no disponibles (modelo especializado en genomica, no en lenguaje natural).

## Casos de uso

- Prediccion de secuencias genomicas: el modelo puede puntuar la probabilidad de secuencias de ADN de hasta 8.192 tokens, util para filtrar regiones candidatas en pipelines de anotacion genomica.
- Analisis de efectos de variantes: comparando la verosimilitud de una secuencia de referencia frente a una con una variante puntual, se puede priorizar mutaciones con impacto funcional probable en estudios de asociacion.
- Extraccion de embeddings para modelos downstream: los estados ocultos por capa permiten entrenar clasificadores ligeros de elementos regulatorios, sitios de union o regiones codificantes sin ajustar el modelo completo.
- Interpretabilidad de mecanismos de atencion: la API de pesos de atencion hace posible analizar que posiciones atiende cada bloque en regiones genomicas concretas, algo imposible con el checkpoint original basado en Flash Attention.
- Investigacion sobre arquitecturas hibridas: al ser un port limpio y bit-exacto, sirve como banco de pruebas para estudiar el comportamiento de StripedHyena 2 frente a transformers puros en tareas de secuencia larga.
- Integracion en pipelines de Hugging Face: al cargarse con `from_pretrained`, se puede encadenar con `Trainer`, `accelerate` o `datasets` sin adaptadores propios, lo que simplifica el ajuste fino supervisado sobre datos genomicos etiquetados.
- Reproducibilidad de resultados publicados: la paridad bit-exacta con vortex permite replicar experimentos del Arc Institute sin depender de sus paquetes, util en entornos con restricciones de dependencias.
- Despliegue en entornos H100/H200 con FP8: las proyecciones FP8 con TransformerEngine reducen el coste de inferencia en GPUs Hopper para cribados a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta la verificacion de paridad numerica con el modelo original (diferencia absoluta maxima de 0,000e+00 en logits y salidas por bloque con Flash Attention 2 en H100), no metricas de calidad en tareas genomicas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,2 GB solo para pesos, mas memoria para activaciones y cache; en la practica conviene reservar 6-8 GB para secuencias cercanas a los 8.192 tokens.
- VRAM estimada en float32: unos 4,4 GB para pesos, con mayor consumo de activaciones.
- GPU recomendadas para FP8: H100 o H200 (clase Hopper), obligatorias si se activan las proyecciones FP8 con TransformerEngine.
- GPU recomendadas sin FP8: cualquier GPU con soporte de bfloat16, incluidas A100, L40S, RTX 4090 y RTX 3090.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen amplio; tambien en GPUs de 8-12 GB para contextos moderados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; vLLM, llama.cpp, Ollama y TGI no estan confirmados como compatibles en la informacion disponible, dado que la arquitectura StripedHyena 2 requiere codigo personalizado.
- Latencia y throughput: no disponibles.
- Nota de precision: float16 no esta soportado porque los filtros modales son numericamente inestables en esa precision; usar bfloat16 o float32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Taykhoom/Evo2-1B-8K | ~1,1B | 8.192 | StripedHyena 2 | Apache 2.0 | Port HF con paridad bit-exacta y API de atencion |
| Taykhoom/Evo2-7B-8K | 7B | 8.192 | StripedHyena 2 | Apache 2.0 | Mismo port, mayor tamano |
| Taykhoom/Evo2-7B-1M | 7B | 1.048.576 | StripedHyena 2 | Apache 2.0 | Contexto de un millon de tokens |
| arcinstitute/evo2_1b_base | ~1,1B | 8.192 | StripedHyena 2 | Apache 2.0 | Checkpoint original en `.pt`, requiere `evo2` y `vortex` |

No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas genomicas como Nucleotide Transformer o DNABERT en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ADN: no es un modelo de lenguaje natural y no debe esperarse calidad en generacion de texto, codigo o conversacion.
- Riesgo de alucinacion: como modelo generativo, puede producir secuencias genomicas plausibles pero no reales; no debe usarse como fuente de verdad biologica sin validacion experimental.
- Sesgos del corpus: OpenGenome2 cubre todos los dominios de la vida, pero la representacion de taxones puede estar desequilibrada hacia organismos mejor secuenciados, lo que afecta al rendimiento en especies poco representadas.
- Dependencia de hardware para FP8: las proyecciones FP8 requieren TransformerEngine y GPU Hopper; sin ellas, cargar con `use_fp8_input_projections=False` produce salidas que difieren notablemente del modelo original.
- Precision restringida: float16 no es compatible por inestabilidad numerica de los filtros modales; usar bfloat16 o float32.
- Paridad condicionada: la coincidencia bit-exacta con vortex exige `flash_attention_2`; con `sdpa` o `eager` la coincidencia es aproximada, y en PyTorch 2.12 el backend SDPA seleccionado por defecto cambia a cuDNN, por lo que puede ser necesario forzar `SDPBackend.FLASH_ATTENTION`.
- Contexto limitado a 8.192 tokens en esta variante: para secuencias genomicas mas largas existen las variantes de 262K y 1M de la misma coleccion.
- Adopcion muy baja: 42 descargas y 0 likes en el momento de la consulta, lo que implica escasa validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Arc Institute y de los datos de entrenamiento antes de explotacion comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taykhoom/Evo2-1B-8K
- Checkpoint original: https://huggingface.co/arcinstitute/evo2_1b_base
- Archivo de pesos original: https://huggingface.co/arcinstitute/evo2_1b_base/blob/main/evo2_1b_base.pt
- Organizacion Arc Institute en Hugging Face: https://huggingface.co/arcinstitute
- Coleccion de ports de Taykhoom: https://huggingface.co/collections/Taykhoom/evo2-6a24b06c05955a295025a006
- Dataset OpenGenome2: https://huggingface.co/datasets/arcinstitute/opengenome2
- Repositorio evo2: https://github.com/ArcInstitute/evo2
- Repositorio vortex: https://github.com/Zymrael/vortex
- TransformerEngine: https://github.com/NVIDIA/TransformerEngine
- Variante 7B con contexto de 8K: https://huggingface.co/Taykhoom/Evo2-7B-8K
- Variante 7B con contexto de 262K: https://huggingface.co/Taykhoom/Evo2-7B-262K
- Variante 7B con contexto de 1M: https://huggingface.co/Taykhoom/Evo2-7B-1M
- Variante 20B con contexto de 1M: https://huggingface.co/Taykhoom/Evo2-20B-1M
- Variante 40B con contexto de 8K: https://huggingface.co/Taykhoom/Evo2-40B-8K
- Variante 40B con contexto de 1M: https://huggingface.co/Taykhoom/Evo2-40B-1M
