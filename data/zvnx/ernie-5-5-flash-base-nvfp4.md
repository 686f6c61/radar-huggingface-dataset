# zvnx/ERNIE-5.5-Flash-Base-NVFP4

## Resumen

ERNIE-5.5-Flash-Base-NVFP4 es una versión cuantizada en formato NVFP4 del modelo base baidu/ERNIE-5.5-Flash-Base-BF16, publicada por el usuario zvnx en Hugging Face. Se trata de una conversión de pesos a 4 bits en punto flotante (NVFP4) realizada con NVIDIA ModelOpt, orientada a su despliegue con el motor de inferencia SGLang. El modelo subyacente pertenece a la familia ERNIE 5.5 de Baidu y emplea una arquitectura de mezcla de expertos (MoE), con aproximadamente 151.000 millones de parámetros totales según los pesos en safetensors.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño con un coste de memoria muy inferior al de la versión en BF16 (el repositorio ocupa unos 170 GB frente a los más de 300 GB que ocuparía el modelo en bf16). La cuantización NVFP4 reduce el ancho de bits de los pesos a 4 bits con escalas de bloque, lo que habilita el despliegue en nodos con menos GPUs o en configuraciones de menor coste, manteniendo el pipeline de text-generation.

No obstante, la información publicada por el autor es muy escasa: la model card solo declara el modelo base, la relación de cuantización, la licencia y las etiquetas técnicas, sin detallar composición del dataset, número de tokens de entrenamiento, resultados de benchmarks ni el número de parámetros activos. Esta ficha recoge únicamente los datos verificables y marca como "no disponible" todo aquello que no consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia ERNIE 5.5 |
| Parametros totales | 150.954.228.058 (≈151 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en punto flotante), generado con NVIDIA ModelOpt; el modelo base está en BF16 |
| Idiomas soportados | en, zh |
| Licencia | ernie-5.5-flash-base-model-license-v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (cuantización NVFP4); repo de 170,0 GB |
| Pipeline | text-generation |
| Motor de inferencia recomendado | SGLang (etiqueta del autor) |
| Modelo base | baidu/ERNIE-5.5-Flash-Base-BF16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) identificada en las etiquetas como "ernie5_5_moe", propia de la familia ERNIE 5.5 de Baidu. Los pesos publicados suman 150.954.228.058 parámetros totales, aunque no se especifica cuántos de ellos se activan por token ni el número de expertos ni su dimensión. La model card no aporta detalles sobre el número de capas, la dimensión oculta, el mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Respecto al entrenamiento, la información disponible no incluye el número de tokens, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste por instrucciones. La model card únicamente declara que se trata de una cuantización del modelo baidu/ERNIE-5.5-Flash-Base-BF16, es decir, un modelo base (no ajustado para chat) convertido a NVFP4 mediante NVIDIA ModelOpt. La innovación técnica destacable de esta publicación concreta es precisamente la cuantización NVFP4 con escalas por bloque, pensada para maximizar el rendimiento en GPUs NVIDIA recientes y para su uso con SGLang.

## Capacidades

- Generación de texto en inglés y chino, al ser un modelo base orientado a text-generation.
- Razonamiento y conocimiento general heredados del modelo ERNIE 5.5 subyacente (no verificable con benchmarks en la información disponible).
- Capacidad multilingüe limitada a los idiomas declarados: inglés (en) y chino (zh).
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte explícito de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- Al ser un modelo base, no incluye ajuste conversacional; requiere prompting de completado o un ajuste posterior para uso en diálogo.

## Casos de uso

- Generación de texto a gran escala en inglés y chino: el modelo puede emplearse como motor de completado en pipelines de generación de contenido, aprovechando su naturaleza de modelo base para tareas de continuación y redacción.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de NVFP4 frente a BF16 en un MoE de 151 mil millones de parámetros, comparando calidad y velocidad de inferencia en SGLang.
- Despliegue con recursos reducidos: la versión NVFP4 reduce el peso del repositorio a 170 GB, lo que permite ejecutar el modelo en nodos con menos memoria que la versión BF16, útil en entornos con presupuesto de GPUs limitado.
- Prototipado de aplicaciones de texto en chino: adecuado para experimentar con generación de texto en chino en entornos de investigación donde se requiera un modelo de gran tamaño pero con huella de memoria contenida.
- Base para ajuste fino posterior: al ser un modelo base, puede servir de punto de partida para tareas de ajuste supervisado o instrucción en dominios concretos, siempre que la licencia lo permita.
- Benchmarking de infraestructura: útil para medir throughput y latencia de SGLang con cuantización NVFP4 en GPUs NVIDIA, como referencia para dimensionar despliegues de modelos MoE similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio NVFP4 ocupa 170,0 GB, por lo que se necesita al menos esa cantidad de memoria de GPU (o repartida entre varias GPUs) para cargar los pesos, más overhead de activaciones y caché KV.
- La versión BF16 del modelo base requeriría aproximadamente el doble de memoria (del orden de 300 GB o más), por lo que la cuantización NVFP4 reduce sustancialmente el requisito.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño, se requieren configuraciones multi-GPU de clase数据中心 (A100, H100, H200 o similares) con suficiente memoria agregada.
- No cabe en GPUs de consumo individuales (RTX 4090, 24 GB) por el tamaño de los pesos; requeriría múltiples GPUs o técnicas de offload.
- Opciones de despliegue: el autor etiqueta SGLang como motor recomendado; también podría evaluarse vLLM u otros motores compatibles con NVFP4, aunque no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zvnx/ERNIE-5.5-Flash-Base-NVFP4 | ≈151 mil millones | no disponible | NVFP4 | ernie-5.5-flash-base-model-license-v1.0 | Hugging Face |
| baidu/ERNIE-5.5-Flash-Base-BF16 | ≈151 mil millones (mismo modelo) | no disponible | BF16 | ernie-5.5-flash-base-model-license-v1.0 | Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de otros fabricantes en la información proporcionada, por lo que la comparación se limita a la versión BF16 del mismo modelo.

## Limitaciones y advertencias

- La model card es mínima: no documenta parámetros activos, contexto, dataset ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Al ser un modelo base, no está ajustado para diálogo ni instrucciones; su uso directo en chat puede producir respuestas incoherentes.
- Solo soporta inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran tamaño, no cuantificado en la información disponible.
- Posibles sesgos derivados de los datos de entrenamiento del modelo base, no documentados.
- La licencia "ernie-5.5-flash-base-model-license-v1.0" está etiquetada como "other"; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones.
- La cuantización NVFP4 puede degradar ligeramente la calidad respecto a BF16; no se aportan métricas de esa pérdida.
- El modelo está pensado para SGLang y GPUs NVIDIA compatibles con NVFP4; su uso en otros motores o hardware puede no estar soportado.
- El autor de la publicación (zvnx) no es el desarrollador original (Baidu), por lo que la conversión no está necesariamente avalada por el creador del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/zvnx/ERNIE-5.5-Flash-Base-NVFP4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base-BF16
- Licencia: LICENSE (referenciada en la model card del repositorio)
