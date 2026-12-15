# WUrbane/igsm-optimizer-arms-130m

## Resumen

`WUrbane/igsm-optimizer-arms-130m` es una colección de 14 modelos de 130M de parámetros publicados por el usuario WUrbane como parte de RebindEval, un benchmark académico que estudia si un modelo ajustado con problemas de razonamiento generados por reglas ejecuta realmente el cómputo aprendido o depende de la memorización. La evaluación compara el rendimiento sobre números nuevos ("Seen") frente a nombres entrenados reubicados en roles que nunca ocuparon ("Rebind").

Cada uno de los 14 modelos parte de un checkpoint de 130M preentrenado con AdamW o con Muon (10.000 millones de tokens) y se ajusta durante una época sobre la tarea iGSM. Las variantes "component arm" aplican Muon a un subconjunto de matrices ocultas (atención y/o MLP) y AdamW al resto; las variantes "spectral arm" actualizan todas las matrices ocultas con U Σ^p V^T, donde p controla cuánto se conservan los valores singulares del momento (p=0 equivale a Muon con ortogonalización exacta, p=1 conserva los valores singulares originales).

El interés de esta publicación es metodológico: permite reproducir y auditar comparativas entre optimizadores (Muon frente a AdamW) a escala pequeña y con arquitectura Llama estándar, sirviendo como banco de pruebas para estudiar cómo el optimizador afecta a la generalización composicional y al "variable binding".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, hidden size 512, MLP size 2048, 8 cabezas) |
| Parámetros totales | 265,6M (134,3M no-embedding) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | Inglés (en) |
| Licencia | other / base-model-terms (hereda términos del modelo base) |
| Formato de pesos | safetensors (carpeta completa por submodelo: pesos, config, tokenizer, model card, EXPORT.json) |
| Modelos base | OptimizerStudy/adamw_130m_4 @ e904726c24e1; OptimizerStudy/muon_130m_4 @ f28cd92dd492 |
| Tamaño del repositorio | 14,9 GB (14 submodelos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal tipo Llama con 32 capas, dimensión oculta 512, tamaño de MLP 2048 y 8 cabezas de atención. El preentrenamiento de los checkpoints base se realizó con 10.000 millones de tokens, usando AdamW en un caso y Muon en el otro. Posteriormente, cada uno de los 14 modelos se ajusta durante una época sobre la tarea iGSM (problemas de razonamiento aritmético generados por reglas, con aritmética módulo 23 según el prompt de ejemplo).

Las variantes "component arm" aplican Muon a un subconjunto de matrices ocultas y AdamW al resto: `muon_qk` (W_Q, W_K; 12,5% de los parámetros ocultos), `muon_vo` (W_V, W_O; 12,5%), `muon_ffn` (todas las matrices MLP; 75%) y `muon_vo_ffn` (87,5%). Las variantes "spectral arm" actualizan todas las matrices ocultas con U Σ^p V^T rescalado a la misma norma de Frobenius, con p = 0 (ortogonalización exacta, equivalente a Muon), p = 0,5 y p = 1 (conserva los valores singulares del momento). Los learning rates se seleccionaron por arm y por fuente (AdamW: 1e-3, 3e-3 o 3e-4 según la variante; Muon: 3e-4 o 1e-4).

La innovación técnica destacable es precisamente el diseño experimental: aislar el efecto del optimizador sobre la generalización composicional comparando dos fuentes de preentrenamiento (AdamW y Muon) con arms que varían qué matrices reciben actualizaciones Muon y cuánta información espectral se retiene.

## Capacidades

- Generación de texto autoregresiva con arquitectura causal tipo Llama.
- Resolución de problemas de razonamiento aritmético sintético de la tarea iGSM (aritmética módulo 23 en el prompt de ejemplo).
- Capacidad de generalización composicional evaluable mediante las particiones Seen (números nuevos) y Rebind (nombres entrenados reubicados en roles nuevos) del benchmark RebindEval.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado (el modelo está entrenado específicamente en la tarea iGSM de un solo problema por prompt).
- Capacidades multilingües: limitadas al inglés (único idioma declarado).
- Capacidades especiales: no se declaran modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación sobre optimizadores: comparar empíricamente el efecto de Muon frente a AdamW sobre la generalización composicional usando los 14 arms como condiciones experimentales controladas, con la misma arquitectura y presupuesto de preentrenamiento.
- Estudio de "variable binding" en modelos pequeños: evaluar si un modelo entrenado con problemas de razonamiento generados por reglas ejecuta el algoritmo o memoriza asociaciones, mediante las particiones Rebind y Seen del benchmark.
- Reproducibilidad de resultados académicos: los checkpoints publicados con subcarpetas independientes, `EXPORT.json` y learning rates documentados permiten replicar los experimentos del paper RebindEval.
- Análisis de intervenciones a nivel de actualización: las spectral arms con p = 0, 0,5 y 1 permiten estudiar cómo la retención de valores singulares del momento afecta a la capacidad de rebinding.
- Prototipado de pipelines de evaluación de razonamiento sintético: el modelo y su prompt de ejemplo (aritmética módulo 23) sirven como banco de pruebas para construir evaluadores de cadenas de razonamiento en modelos pequeños.
- Docencia y formación: modelo de 130M con arquitectura estándar Llama, adecuado para ilustrar cómo se diseña un experimento controlado sobre optimizadores sin necesidad de grandes recursos de cómputo.
- No se recomienda su uso en producción generalista de generación de texto, atención al cliente ni generación de código, ya que el ajuste está orientado a una única tarea sintética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper *Same Fit, Different Bindings: Muon and AdamW Diverge on Variable Rebinding* (secciones "Why the Deficit Arises" y apéndice "Update-Level Interventions") y al dataset de registros de evaluación `WUrbane/rebindeval-results`, pero no incluye cifras numéricas en el README.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, 265,6M de parámetros ocupan aproximadamente 1,06 GB de pesos (más activaciones y caché KV); en fp16/bf16 alrededor de 530 MB; en cuantización int8 aproximadamente 265 MB; en int4 aproximadamente 133 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida), y también en CPU con llama.cpp.
- Opciones de despliegue: transformers (la model card muestra un ejemplo con `AutoModelForCausalLM.from_pretrained` y `subfolder`), y por formato estándar safetensors/Llama debería ser convertible a GGUF para llama.cpp/Ollama; vLLM y TGI son compatibles con checkpoints Llama, aunque no están documentados específicamente en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WUrbane/igsm-optimizer-arms-130m | 265,6M totales (134,3M no-embedding) | no disponible | iGSM / RebindEval | base-model-terms | Hugging Face (14 subcarpetas) |
| OptimizerStudy/adamw_130m_4 | 130M (aprox.) | no disponible | preentrenamiento base AdamW | no disponible | Hugging Face |
| OptimizerStudy/muon_130m_4 | 130M (aprox.) | no disponible | preentrenamiento base Muon | no disponible | Hugging Face |
| Llama pequeños de referencia (p. ej. variantes 130M de la familia Llama) | ~130M | no disponible | generación de texto general | según variante | Hugging Face |

La comparativa con modelos de propósito general no es directamente significativa: los 14 modelos de este repositorio están ajustados a una única tarea sintética y su valor es experimental, no de rendimiento generalista.

## Limitaciones y advertencias

- Modelo de 130M parámetros: capacidad muy limitada fuera de la tarea iGSM; no debe usarse como generador de texto generalista.
- Entrenado exclusivamente en inglés; no hay soporte multilingüe documentado.
- El ajuste se limita a problemas de aritmética módulo 23 generados por reglas; el riesgo de alucinación fuera de ese dominio es alto.
- Licencia "other" con nombre "base-model-terms": hereda los términos de los modelos base `OptimizerStudy/adamw_130m_4` y `OptimizerStudy/muon_130m_4`, cuyos términos no están detallados en la información disponible; verificar antes de cualquier uso comercial.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta sin consultar la configuración del modelo.
- El repositorio ocupa 14,9 GB porque contiene 14 checkpoints completos; descargar solo la subcarpeta necesaria con el parámetro `subfolder`.
- Publicación con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- Los resultados de evaluación del benchmark RebindEval no están incluidos en la model card; deben consultarse en el dataset `WUrbane/rebindeval-results` o en el paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/igsm-optimizer-arms-130m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Repositorio de código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos y datos: https://huggingface.co/collections/WUrbane/rebindeval-models-and-data-6b02e99f64daa99e5a95a36a
- Dataset de registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_130m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_130m_4
