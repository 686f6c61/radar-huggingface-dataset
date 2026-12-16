# WUrbane/igsm-optimizer-arms-520m

## Resumen

`WUrbane/igsm-optimizer-arms-520m` es una colección de 36 modelos de 520M de parámetros publicada por WUrbane como parte del proyecto de investigación RebindEval, orientado a estudiar cómo divergen los optimizadores Muon y AdamW en tareas de razonamiento con reasignación de variables (variable rebinding). Cada modelo parte de un checkpoint base de 520M preentrenado con AdamW o con Muon (42B tokens) y se afina durante una época sobre el conjunto sintético iGSM, un benchmark de problemas de razonamiento generados por reglas.

La particularidad de esta release es que no es un modelo único, sino un barrido experimental de "brazos de componentes" (component arms): en cada variante, Muon actualiza un subconjunto distinto de las matrices ocultas de atención y MLP (desde ninguna, equivalente a AdamW puro, hasta todas, equivalente a Muon puro), mientras AdamW actualiza el resto. El objetivo es aislar qué matrices son responsables de la brecha de rendimiento entre optimizadores y de la capacidad de generalizar a reasignaciones de nombres.

Es relevante ahora porque permite reproducir y auditar empíricamente afirmaciones sobre Muon frente a AdamW en un modelo pequeño, abierto en formato safetensors y con arquitectura Llama estándar, lo que facilita su inspección con `transformers`. No es un modelo pensado para producción conversacional, sino una herramienta de investigación sobre dinámica de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, hidden size 1.024, MLP size 4.096, 16 cabezas) |
| Parametros totales | 799,6M (536,9M no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `other` / `base-model-terms` (términos del modelo base) |
| Formato de pesos | safetensors |
| Modelos en la release | 36 (uno por subcarpeta `pretrain-<source>_arm-<arm>`) |
| Modelos base | `OptimizerStudy/adamw_520m_4` (7e6e842fee2e), `OptimizerStudy/muon_520m_4` (a30dc82601fb) |
| Dataset de afinado | `WUrbane/rebindeval-igsm-v1` |
| Tamaño del repo | 115,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con 32 capas, dimensión oculta de 1.024, dimensión de MLP de 4.096 y 16 cabezas de atención. Los checkpoints base se preentrenaron sobre 42B tokens con dos optimizadores distintos (AdamW y Muon), y cada uno de los 36 modelos se afinó durante una época sobre iGSM.

El diseño experimental es el núcleo del proyecto: los "component arms" definen qué matrices ocultas actualiza Muon y cuáles AdamW. Los brazos cubren desde `none` (AdamW en todas las matrices, 0% de parámetros ocultos bajo Muon) hasta `all` (Muon en todas), pasando por subconjuntos específicos: `q`, `k`, `v`, `o` (cada uno 6,25% de los parámetros ocultos), `qk`, `vo` (12,5%), `attn` (25%), `gate`, `up`, `down` (25% cada uno) y `ffn_every3` (matrices MLP de una de cada tres capas, 11 de 32, 25,8%). Las tasas de aprendizaje reportadas son 3e-5 para el brazo `none` con fuente AdamW y 1e-5 con fuente Muon, y 1e-3 (fuente AdamW) o 3e-4 (fuente Muon) para el resto de brazos.

La evaluación RebindEval mide si el modelo ejecuta el cómputo aprendido o depende de la memorización: prueba con números nuevos (Seen) y con nombres entrenados desplazados a roles que nunca ocuparon (Rebind). El paper asociado discute por qué surge la brecha entre optimizadores y cómo mantener los valores singulares afecta al rebinding.

## Capacidades

- Generación de texto en inglés con arquitectura Llama estándar, compatible con `transformers`.
- Razonamiento sobre problemas sintéticos de tipo iGSM (aritmética y reglas generadas).
- Evaluación de generalización a reasignación de variables (rebinding) y a números no vistos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio iGSM.
- Capacidades multilingües: solo inglés según la model card.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación sobre optimizadores: comparar sistemáticamente Muon frente a AdamW actualizando subconjuntos de matrices, usando los 36 brazos como puntos de control reproducibles.
- Estudio de variable binding y rebinding: evaluar si un modelo pequeño ejecuta reglas aprendidas o memoriza nombres, con el dataset `rebindeval-igsm-v1` y los registros de evaluación publicados.
- Análisis de valores singulares y dinámica de pesos: inspeccionar cómo el brazo `attn` o `ffn_every3` afecta a la estructura espectral de las matrices ocultas.
- Reproducción de experimentos de scaling pequeño: validar hipótesis sobre la brecha de rendimiento entre optimizadores antes de escalar a modelos mayores.
- Docencia y formación: usar un modelo de 520M con arquitectura Llama conocida para explicar efectos de optimizadores en un entorno controlado.
- Auditoría de afirmaciones sobre Muon: verificar de forma independiente los resultados del paper con los checkpoints publicados y el código del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los registros de evaluación en el dataset `WUrbane/rebindeval-results` y a las secciones del paper, pero no incluye cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,6 GB para los 799,6M de parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,8 GB; en 4 bits, alrededor de 0,4 GB (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para inferencia en precisión reducida; para afinado se recomienda A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `WUrbane/igsm-optimizer-arms-520m` | 799,6M totales (536,9M no-embedding) | no disponible | `other` / base-model-terms | Hugging Face, 36 subcarpetas |
| `OptimizerStudy/adamw_520m_4` | 520M (checkpoint base) | no disponible | no disponible | Hugging Face |
| `OptimizerStudy/muon_520m_4` | 520M (checkpoint base) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: entrenado sobre datos sintéticos iGSM, no apto para uso conversacional general.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación no evaluado fuera del dominio iGSM.
- Licencia `other` con términos del modelo base (`base-model-terms`): es necesario revisar las condiciones antes de cualquier uso comercial.
- Longitud de contexto no documentada; no asumir ventanas largas.
- El repo ocupa 115,2 GB por contener 36 checkpoints; descargar solo la subcarpeta necesaria.
- Sesgos conocidos: no disponibles.
- No se documentan cuantizaciones oficiales ni formatos GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/igsm-optimizer-arms-520m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset iGSM: https://huggingface.co/datasets/WUrbane/rebindeval-igsm-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_520m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_520m_4
