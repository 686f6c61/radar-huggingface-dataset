# SergioHC95/stellarcoil-c6-rungb-fix

## Resumen

SergioHC95/stellarcoil-c6-rungb-fix es un modelo publicado en Hugging Face por el usuario SergioHC95, orientado al dominio de la fusión por confinamiento magnético, en concreto a la generación o evaluación de bobinas de stellarator (etiquetas `coilstellaration` y `stellarator`). Se distribuye en formato ONNX y la model card indica que se trata de una pasada única en FP32 puro con entrada de dimensiones 512x960x4 y sin cuantización INT8 ("0 INT8").

La información pública es muy escasa: el repositorio ocupa 0.0 GB, no declara pipeline, licencia ni idiomas, y no se especifican parámetros, arquitectura interna ni contexto. La model card sí reporta métricas de evaluación sobre el conjunto DESC completo Tier-2 (n=2,743): 0,8312 en modo estricto, 0,9547 de media y 0,7073 en la variante Tight, además de un tiempo de proyección en Hugging Face de 0,287 ms.

Su relevancia actual es acotada pero técnica: se declara compatible únicamente con la pista `fixed_shape` y con cumplimiento de "clean-room" (`no_eval_training: true`), es decir, sin exposición a los límites del split `eval` del dataset `proxima-fusion/coilstellaration` durante entrenamiento, generación del profesor, calibración o selección. Esto lo hace potencialmente útil para investigación reproducible en optimización de bobinas, pero no es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere una red de una sola pasada con entrada 512x960x4 en FP32, no confirmada por el autor) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 512x960x4) |
| Tipos de cuantizacion | FP32 puro; la model card indica "0 INT8" (sin cuantización INT8) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (etiqueta `onnx`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo: ni tipo de red, ni número de capas, ni número de parámetros. La única información técnica explícita es que la inferencia se realiza en una sola pasada (`single-pass`), en precisión FP32 completa, sobre tensores de dimensiones 512x960x4, y que no se aplica cuantización INT8. La etiqueta `onnx` confirma que el artefacto exportado está en formato ONNX.

Respecto al entrenamiento, la model card declara cumplimiento "clean-room" con `no_eval_training: true`: no hubo exposición a los límites del split `eval` del dataset `proxima-fusion/coilstellaration` durante el entrenamiento, la generación del modelo profesor, la calibración ni la selección de checkpoints. No se detallan número de tokens, composición del dataset, ni si se emplearon técnicas como RLHF o DPO (poco habituales en este dominio de optimización física). Tampoco se indica el proceso de exportación a ONNX ni si hubo destilación desde un modelo profesor.

## Capacidades

- Dominio específico de stellarators: la etiqueta `stellarator` y el prefijo `stellarcoil` sugieren que el modelo opera sobre representaciones de bobinas o configuraciones magnéticas.
- Entrada de forma fija: la model card indica como única pista soportada `fixed_shape`, con tensor de entrada 512x960x4.
- Inferencia de una sola pasada en FP32: no hay bucle autoregresivo ni decodificación por pasos según la model card.
- Ejecución en ONNX: compatible con runtimes ONNX (onnxruntime), lo que facilita despliegue en CPU y GPU.
- Calibración y selección sin fuga de evaluación: el autor declara cumplimiento `no_eval_training: true`, lo que respalda la validez de las métricas reportadas sobre DESC Tier-2.
- Métricas reportadas: 0,8312 estricto, 0,9547 media y 0,7073 Tight sobre DESC Tier-2 con n=2,743.
- Latencia de proyección en Hugging Face: 0,287 ms por proyección según la model card.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de configuraciones de bobinas en pipelines de investigación: el modelo puede integrarse en un script de exploración que reciba tensores 512x960x4 con `fixed_shape` y devuelva una puntuación o proyección en 0,287 ms, permitiendo cribar miles de candidatos antes de lanzar simulaciones magnetohidrodinámicas completas.
- Screening previo a optimización fina: dado su coste de inferencia bajo en ONNX, puede usarse como filtro rápido de configuraciones iniciales antes de una optimización numérica más costosa (por ejemplo, con métodos de gradiente sobre códigos de bobina).
- Verificación reproducible en trabajos académicos: el autor declara que no hubo exposición al split `eval` de `proxima-fusion/coilstellaration`, lo que permite usar este modelo como línea base limpia en comparativas de métodos de generación de bobinas para stellarators.
- Despliegue en entornos con recursos limitados: al estar en ONNX y en FP32 sin INT8, puede ejecutarse con onnxruntime en CPU o en GPU de gama media sin requerir cuantización adicional, útil para laboratorios sin clúster dedicado.
- Integración en lazos de control o diseño iterativo: la inferencia en una sola pasada con latencia sub-milisegundo en proyección facilita su inclusión en ciclos de optimización donde se evalúan muchos candidatos por iteración.
- Comparativa de estrategias de selección de modelo: las métricas strict/mean/Tight sobre DESC Tier-2 permiten comparar el efecto de cambios de diseño del modelo (por ejemplo, eliminación de INT8, tamaño de entrada) manteniendo el protocolo de evaluación.

## Benchmarks y rendimiento

La model card reporta resultados sobre el conjunto DESC completo Tier-2 con n=2,743. No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible.

| Metrica | Valor |
|---|---|
| DESC Tier-2 strict | 0,8312 |
| DESC Tier-2 mean | 0,9547 |
| DESC Tier-2 Tight | 0,7073 |
| Tamano de evaluacion (n) | 2.743 |
| Latencia de proyeccion en HF | 0,287 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. La entrada es de 512x960x4 en FP32 (aproximadamente 7,9 MB por muestra en entrada bruta) y el repo pesa 0.0 GB según Hugging Face, lo que sugiere un artefacto ONNX muy pequeño; sin embargo, el número de parámetros no está publicado y no se puede calcular la huella exacta en VRAM.
- GPUs recomendadas: no disponibles. Por el tamaño declarado del repositorio y la ausencia de cuantización, es razonable esperar que quepa en GPUs de consumo (RTX 3060, RTX 4090), aunque el autor no lo confirma.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el modelo debería poder ejecutarse en CPU con onnxruntime dado el formato ONNX y el reducido tamaño del repositorio.
- Opciones de despliegue: onnxruntime (CPU o GPU) es el runtime natural por el formato ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: la model card reporta 0,287 ms para la proyección en Hugging Face; no se especifican throughput ni latencia total extremo a extremo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma categoría ni referencias a alternativas dentro del ecosistema `coilstellaration`.

## Limitaciones y advertencias

- Información mínima: no se declaran parámetros, arquitectura, licencia, idiomas ni pipeline; es imposible evaluar la idoneidad del modelo fuera de las métricas reportadas.
- Pista única: la model card indica explícitamente que solo es compatible con `fixed_shape`; entradas con otras formas no están soportadas según el autor.
- Sin cuantización: el modelo declara "0 INT8", lo que implica que no se ofrecen variantes cuantizadas para reducir memoria o acelerar inferencia.
- Licencia no disponible: al no especificarse, el uso comercial no está autorizado por defecto en ausencia de términos explícitos; conviene contactar al autor antes de cualquier uso productivo.
- Métricas no verificadas de forma independiente: los valores (0,8312 strict, 0,9547 mean, 0,7073 Tight) proceden únicamente de la model card del autor.
- Sin datos sobre sesgos ni alucinación: al no ser un modelo de lenguaje generativo, no aplican en el sentido habitual, pero no se documenta su comportamiento fuera de la distribución del dataset de evaluación.
- Creado y actualizado el mismo día (2027-01-01), con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c6-rungb-fix
- Dataset referenciado en la model card: `proxima-fusion/coilstellaration` (URL de Hugging Face no incluida en la información proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
