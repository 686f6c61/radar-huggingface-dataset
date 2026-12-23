# SceneWorks/muse-glimmer-1.5-30b-mlx-q8-v3

## Resumen

SceneWorks/muse-glimmer-1.5-30b-mlx-q8-v3 es una conversión cuantizada en formato MLX Q8 (afín, 8 bits) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por SceneWorks. Se trata de un derivado de un modelo de Meta de 30.000 millones de parámetros orientado a generación de texto, con licencia Apache 2.0. El repositorio ocupa 40,9 GB y contiene pesos en safetensors junto con ficheros de metadatos (PRECISION.json y SOURCE_REVISION.json) que documentan qué matrices se cuantizaron y cuáles se mantuvieron en BF16.

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino un artefacto de despliegue para el ecosistema MLX (Apple Silicon). La model card indica explícitamente que la instantánea requiere un lector MLX Glimmer Q8 compatible y que la cualificación en tiempo de ejecución es un proceso separado, por lo que no hay garantía de que funcione sin verificación previa. No se han publicado datos de benchmarks, idiomas soportados, arquitectura detallada ni pipeline en la información disponible.

Para evaluar el modelo conviene consultar la ficha del modelo base de Meta; esta ficha describe únicamente la variante cuantizada y sus particularidades de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo indica 30B y 52 capas de decodificador según la descripción de la cuantización) |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX CPU affine Q8 v3 (8 bits, grupos de 32 filas, escalas y sesgos en BF16, códigos en U32 con cuatro códigos por palabra, byte bajo primero) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX Q8), con ficheros auxiliares PRECISION.json y SOURCE_REVISION.json |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base más allá de la referencia a 52 capas de decodificador que aparece en la descripción del esquema de cuantización. No se indica si es un transformer denso, un MoE ni si emplea mecanismos alternativos como atención lineal o modelos de estado espacio-temporal. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica documentada en esta variante es exclusivamente el esquema de cuantización MLX CPU affine Q8 v3. Según la model card, se conservan en BF16 las salidas de atención y las proyecciones down del MLP en las 52 capas del decodificador, mientras que el resto de matrices empaquetadas se cuantizan en una rejilla afín con grupos de 32 filas y acumuladores FP32. El algoritmo calcula el rango por grupo, fija s = max((max-min)/255, 1e-7), ajusta el borde y redondea al más cercano con empate al par (RNE). Los códigos de 8 bits se almacenan en palabras U32 (cuatro códigos por palabra, byte bajo primero) junto con escalas y sesgos en BF16. El fichero PRECISION.json enumera cada matriz modificada y cada tensor retenido en BF16, y SOURCE_REVISION.json registra las revisiones de origen y del productor.

## Capacidades

- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje de 30B, aunque no hay documentación específica en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados en la ficha de Hugging Face).
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX Q8 está diseñado para ejecutarse en el framework MLX de Apple, por lo que el caso principal es desplegar un modelo de 30B en equipos con chip de la serie M y memoria unificada suficiente. Es adecuado porque evita la dependencia de CUDA y reduce el peso del modelo respecto al BF16 original.
- Evaluación comparativa de cuantizaciones: el repositorio incluye PRECISION.json, lo que permite auditar qué matrices se mantuvieron en BF16 y comparar la calidad de la Q8 frente a otras variantes del mismo modelo base en un pipeline de evaluación interno.
- Prototipado de asistentes conversacionales en estación de trabajo: un modelo de 30B cuantizado a 8 bits puede ejecutarse en un Mac con memoria unificada amplia para pruebas de concepto de chat multi-turno, siempre que se valide primero la compatibilidad del lector MLX Glimmer Q8.
- Generación de texto por lotes en local: para tareas de resumen, redacción o clasificación de documentos en entornos sin GPU NVIDIA, esta variante ofrece una alternativa de despliegue en hardware Apple.
- Reproducibilidad de artefactos: SOURCE_REVISION.json permite reconstruir la conversión desde la revisión concreta del modelo base de Meta, lo que resulta útil en entornos que exigen trazabilidad de artefactos.
- Integración en pipelines de CI para validación de formato: el repositorio puede usarse como caso de prueba para verificar que un lector MLX Q8 v3 implementa correctamente el esquema de empaquetado U32, escalas BF16 y redondeo RNE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 40,9 GB, pero la ficha advierte explícitamente de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible. No hay datos sobre si cabe en una RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: MLX (requiere un lector MLX Glimmer Q8 compatible según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/muse-glimmer-1.5-30b-mlx-q8-v3 | 30B (no verificado) | no disponible | MLX Q8 / safetensors | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B (no verificado) | no disponible | BF16 (según la model card) | no disponible en esta ficha | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La model card advierte de que esta instantánea requiere un lector MLX Glimmer Q8 compatible y que la cualificación en tiempo de ejecución es un proceso separado; no hay garantía de funcionamiento sin verificación previa.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni los requisitos de VRAM.
- No se han publicado benchmarks, idiomas soportados ni pipeline, lo que impide evaluar la calidad del modelo a partir de esta ficha.
- El modelo base es de Meta y la model card remite a su política de uso (USAGE_POLICY.md); conviene revisarla antes de un despliegue en producción, aunque la licencia declarada sea Apache 2.0.
- Riesgo de alucinación y sesgos conocidos: no disponible.
- Restricciones de uso comercial: la licencia es Apache 2.0, pero la política de uso del modelo base de Meta puede imponer condiciones adicionales que no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-mlx-q8-v3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión del modelo base citada en la model card: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
