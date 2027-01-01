# open-athena/snowball-67b-a2b-lce-r4-262k-step157916

## Resumen

Snowball 67B-A2B LCE r4 262K es un checkpoint de extensión de contexto largo (long-context extension, LCE) de la familia Snowball, desarrollado por open-athena y entrenado con la infraestructura Marin. Se trata de la exportación en formato BF16 a Hugging Face del checkpoint sellado en el paso 157.916, que continúa el entrenamiento del modelo base `open-athena/snowball-67b-a2b-base-262k-qk175-skew8` (paso 157.000) durante 916 pasos adicionales, equivalentes a unos 61.500 millones de tokens, con una longitud de secuencia de 262.144 tokens.

El modelo tiene 67.078.882.816 parámetros según los metadatos del Hub y emplea una arquitectura de mezcla de expertos (MoE) identificada por la etiqueta `grug_moe`, con una asignación A2B (aproximadamente 2.000 millones de parámetros activos, inferido de la nomenclatura del modelo). El entrenamiento se realizó sobre una mezcla descontaminada de datos naturales, código y datos sintéticos de contexto largo denominada r4, de aproximadamente 200.000 millones de tokens, según el issue de seguimiento del proyecto.

La relevancia de esta publicación es doble: por un lado, documenta un artefacto de investigación con ventana de contexto de 262.144 tokens orientado a tareas de contexto largo; por otro, el propio autor advierte explícitamente de que se trata de un artefacto de investigación no evaluado ni probado adecuadamente y que no es necesariamente seguro para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `grug_moe`), transformer; detalles internos no disponibles |
| Parametros totales | 67.078.882.816 |
| Parametros activos | no disponible (la nomenclatura A2B sugiere ~2.000 millones, sin confirmación en la información proporcionada) |
| Longitud de contexto | 262.144 tokens (longitud de entrenamiento de la LCE) |
| Tipos de cuantizacion | no disponible (exportación en BF16; el repo almacena safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (exportación BF16 a Hugging Face) |

## Arquitectura y entrenamiento

La model card indica que el modelo pertenece a la familia Snowball (Marin) y emplea la arquitectura `grug_moe`, una variante MoE de la que no se publican detalles internos en la información disponible: número exacto de expertos, granularidad de enrutamiento, dimensión oculta o configuración de atención. El identificador del modelo base incluye la anotación `qk175-skew8`, que sugiere modificaciones específicas en las proyecciones Q/K, aunque su definición no está documentada en el material proporcionado.

El entrenamiento de la LCE consta de 916 pasos adicionales (unos 61.500 millones de tokens) a una longitud de secuencia de 262.144 tokens, partiendo del checkpoint del paso 157.000 del modelo base. La mezcla de datos r4 (~200.000 millones de tokens) combina datos naturales, código y datos sintéticos de contexto largo, y se describe como descontaminada. El seguimiento del experimento se documenta en el issue `marin-community/marin-logbooks#162` y el checkpoint fuente en Levanter se encuentra en un bucket S3 de la infraestructura Marin. No se menciona en la información disponible el uso de RLHF, DPO ni otras fases de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en BF16 con ventana de contexto de 262.144 tokens, orientada a tareas de contexto largo.
- Procesamiento de contexto largo: el entrenamiento específico en secuencias de 262K habilita casos de uso sobre documentos extensos, aunque el autor no publica evaluaciones que lo confirmen.
- Arquitectura MoE con activación parcial de parámetros (nomenclatura A2B), lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.
- Capacidad de código: la mezcla de entrenamiento incluye datos de código, por lo que se espera competencia básica en generación y comprensión de código (sin benchmarks publicados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en los metadatos.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Análisis de documentos extensos: con una ventana de 262.144 tokens, el modelo puede ingerir contratos, informes o expedientes completos en una sola pasada sin fragmentación ni resúmenes intermedios, lo que resulta adecuado para tareas de extracción y preguntas y respuestas sobre documentos largos.
- Revisión de código a escala de repositorio: la combinación de contexto de 262K y datos de código en el entrenamiento permite analizar ficheros y dependencias múltiples en una misma ventana, útil para detección de patrones, generación de documentación o revisión asistida.
- Investigación sobre extensión de contexto: el modelo es un artefacto experimental sobre el que se puede reproducir el proceso de LCE (916 pasos sobre la mezcla r4) y estudiar el efecto del entrenamiento a 262K tokens sobre el rendimiento en tareas de contexto largo.
- Evaluación de arquitecturas MoE: al ser un MoE de 67B con activación parcial, sirve como objeto de estudio para medir el trade-off entre parámetros totales, parámetros activos y throughput en despliegues reales.
- Generación de datos sintéticos de contexto largo: dado que la mezcla de entrenamiento incluye datos sintéticos y una ventana de 262K, el modelo puede utilizarse para producir corpus sintéticos de secuencias largas, siempre que se valide la calidad de la salida.
- Prototipado de pipelines de análisis de series temporales o registros: la ventana de 262K permite volcar horas de logs en una única secuencia para tareas de resumen o detección de anomalías, con la advertencia de que no hay evaluaciones publicadas que respalden el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan aproximadamente 134 GB (67.078.882.816 parámetros a 2 bytes), por lo que se necesita un mínimo de ~140 GB de VRAM para cargar los pesos, sin contar caché KV ni overhead.
- VRAM estimada en cuantización de 8 bits: ~67 GB de pesos, más caché KV; en cuantización de 4 bits: ~34 GB de pesos, más caché KV. No se han publicado versiones cuantizadas oficiales ni recetas de cuantización.
- Caché KV a 262.144 tokens: depende de la configuración de capas y cabezas, no disponible en la información proporcionada; en cualquier caso, la atención sobre 262K tokens exige una gestión explícita de memoria (p. ej., paginación de caché KV).
- GPU recomendadas: no disponibles de forma explícita en la información proporcionada. Por tamaño de pesos, un despliegue en BF16 requiere varias GPU de 80 GB (p. ej., H100, A100 80GB, MI300X) con paralelismo tensorial o de expertos.
- ¿Cabe en GPU de consumo? En BF16 no; en 4 bits podría acercarse a una GPU de consumo con 48 GB de VRAM, aunque con la ventana completa de 262K la caché KV hará inviable el uso en una sola unidad consumer.
- Opciones de despliegue: no se citan herramientas específicas en la información proporcionada; el checkpoint procede de Levanter y se exporta en safetensors, por lo que los motores de inferencia estándar de Hugging Face (vLLM, TGI, transformers) serían los candidatos habituales, sujetos a la compatibilidad con la arquitectura `grug_moe`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Snowball 67B-A2B LCE r4 262K (este modelo) | 67,1B totales (activos no disponibles) | 262.144 | openmdw-1.1 | Checkpoint de investigación sin evaluar |
| open-athena/snowball-67b-a2b-base-262k-qk175-skew8 | 67,1B (modelo base) | 262.144 (contexto de extensión; no confirmado) | no disponible | Modelo base del que parte esta LCE |
| Otros modelos de 60-70B con contexto largo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones suficiente de alternativas comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card advierte explícitamente de que se trata de un artefacto de investigación que no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; el uso en producción es bajo responsabilidad de quien lo emplee.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni en tareas de contexto largo.
- Riesgo de alucinación: al ser un modelo base de preentrenamiento sin fases de alineación documentadas, se espera una tendencia a generar texto plausible sin verificación factual.
- Idiomas no declarados: no es posible confirmar el soporte multilingüe ni el rendimiento fuera del inglés.
- Sesgos conocidos: no disponibles en la información proporcionada; los modelos entrenados con datos web y sintéticos heredan sesgos del corpus, que aquí no se documenta.
- Detalles de arquitectura opacos: la configuración `grug_moe` y la anotación `qk175-skew8` no están documentadas en el material disponible, lo que dificulta predecir la compatibilidad con motores de inferencia.
- Licencia openmdw-1.1: es una licencia de pesos abiertos de la Open Model Foundation; las condiciones de uso comercial no están detalladas en la información proporcionada y deben consultarse antes de un despliegue productivo.
- Contexto de 262K con coste computacional elevado: incluso con activación parcial MoE, la atención sobre secuencias muy largas exige recursos significativos y técnicas de memoria eficiente.
- Fecha de publicación reciente (diciembre de 2026) y muy pocas descargas (2) y likes (0), lo que reduce la evidencia de uso en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/snowball-67b-a2b-lce-r4-262k-step157916
- Issue de seguimiento: https://github.com/marin-community/marin-logbooks/issues/162
- Modelo base: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew8
- Checkpoint fuente (Levanter, S3): `s3://marin-rno2a/marin/checkpoints/snowball/snowball-lce-mix-262k-16node/2026.12.23.1/checkpoints/step-916`
- Exportación fuente (Hugging Face, S3): `s3://marin-rno2a/marin/checkpoints/snowball/snowball-lce-mix-262k-16node/2026.12.23.1/hf/step-916`
