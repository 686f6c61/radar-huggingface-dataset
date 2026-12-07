# OrilinZ/Sapling-4B

## Resumen

Sapling-4B es un modelo multimodal de 4.547.291.949 parámetros (aproximadamente 4,5 mil millones) publicado por el usuario OrilinZ en Hugging Face. Su propósito declarado no es la generación libre de texto, sino responder preguntas tipadas sobre un estado compartido, ya sea textual o visual: dado un conjunto de preguntas y, opcionalmente, imágenes ordenadas, un único forward pass produce decisiones estructuradas como elecciones, puntuaciones y cajas delimitadoras (bounding boxes). El pipeline declarado en el Hub es `feature-extraction`, aunque la model card describe un uso de toma de decisiones multimodal.

El modelo se presenta con etiquetas de multimodalidad y decision-making, y emplea código personalizado (`custom-code`, `custom_code`), lo que implica que no se puede cargar con un `AutoModel` estándar sin confiar en código remoto. La model card menciona un motor de inferencia propio, `sapling_engine:Sapling64K`, que gestiona contexto compilado de hasta 65.536 tokens y hasta 1.638.400 píxeles por imagen, si bien la configuración empaquetada por defecto baja a 16.384 tokens.

La relevancia de esta ficha es limitada por la escasez de información verificable: cero descargas, cero likes, licencia no declarada para los pesos y ausencia de datos sobre idiomas, dataset de entrenamiento o benchmarks estándar. La información disponible se limita a la model card y a los recuentos de parámetros y tamaño del repositorio (9,1 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card cita componentes upstream SingVL; no se detalla la arquitectura interna) |
| Parámetros totales | 4.547.291.949 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el perfil evaluado (motor `Sapling64K`); 16.384 tokens por defecto en la configuración empaquetada |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible para los pesos; los componentes upstream de texto se declaran bajo Apache 2.0 y el snapshot de pesos SingVL no declara licencia |
| Formato de pesos | safetensors (librería transformers, código personalizado) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de referencias a componentes upstream: la model card indica que la configuración y la interfaz del modelo se adaptaron para Sapling-4B y que se incluye un snapshot de pesos de SingVL (`inclusionAI/SingVL_S1_4B`). No se especifica si se trata de un transformer denso, un modelo híbrido o una combinación de codificador visual y torre de texto, ni se detalla el mecanismo de atención o el tokenizador.

En cuanto al entrenamiento, la model card describe únicamente la etapa final: 512 actualizaciones del optimizador sobre 2.048 presentaciones de ejemplo. La receta muestreó directamente 384 ejemplos de texto y 384 de visión del Decision Index Public, junto con datos limpios, ejemplos de habilidades específicas y repetición de benchmarks internos. Una auditoría de toda la receta encontró 407 solicitudes de texto y 410 de visión del conjunto Public coincidentes exactamente, usando entradas completas de una sola pregunta y hashes ordenados del contenido de las imágenes; la exposición a ancestros, coincidencias parciales y casi duplicados quedaron fuera de la auditoría. No se indica el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado compartido de texto o imagen, con un único forward pass que produce decisiones para todas las preguntas de una solicitud.
- Salidas estructuradas: elecciones entre opciones, puntuaciones (ratings) y cajas delimitadoras sobre contenido visual.
- Procesamiento multimodal con imágenes ordenadas y hasta 1.638.400 píxeles por imagen en el perfil evaluado.
- Contexto compilado de hasta 65.536 tokens en el motor de inferencia `Sapling64K`.
- Probabilidades de decisión nativas a temperatura 1.0, según la model card.
- No se documentan capacidades de generación libre de texto, tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades multilingües ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Clasificación y elección entre opciones sobre documentos largos: el modelo puede recibir un texto de hasta 65.536 tokens y devolver una elección por pregunta en una sola pasada, lo que encaja en tareas de enrutamiento o selección de respuestas candidatas.
- Análisis de documentos con preguntas múltiples: al aceptar varias preguntas sobre un mismo estado compartido, permite extraer decisiones heterogéneas (elecciones y puntuaciones) sin repetir el contexto en cada llamada.
- Detección y localización visual: la salida de bounding boxes permite su uso en tareas de localización de regiones sobre imágenes, como anotación asistida o verificación de recortes.
- Puntuación de contenido visual: la salida de ratings sobre imágenes ordenadas puede emplearse para priorizar o filtrar lotes de imágenes en pipelines de revisión.
- Evaluación comparativa interna: el modelo está diseñado en torno al Decision Index Public, por lo que resulta adecuado como componente de un banco de pruebas propio de toma de decisiones multimodal.
- Prototipado de sistemas de decisión con contexto largo: su ventana de 65.536 tokens y su motor dedicado permiten experimentar con arquitecturas de decisión sobre estados extensos, siempre que se acepte la dependencia de código personalizado.

## Benchmarks y rendimiento

La model card incluye resultados del Decision Index Public v0.3, no benchmarks estándar como MMLU, HumanEval o GSM8K. No se han publicado resultados de benchmarks estándar en la información disponible.

| Decision Index Public v0.3 | Índice | Solicitudes exitosas |
|---|---:|---:|
| Texto | 70,01 | 140.178 / 140.178 |
| Visión | 78,05737206534265 | 12.210 / 12.210 |

No se dispone de comparaciones con otros modelos en estos índices.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo denso de 4,5 mil millones de parámetros en fp16 requiere aproximadamente 9 GB solo para pesos, a los que hay que sumar caché KV para contexto de hasta 65.536 tokens y el procesamiento de imágenes de hasta 1,6 megapíxeles; en cuantización de 8 bits o 4 bits las necesidades de pesos bajarían a unos 4,5 GB y 2,3 GB respectivamente, pero no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con 12-16 GB o más en fp16, y en GPUs de datacenter (A100, H100) para contextos largos y lotes grandes, pero no hay validación oficial.
- Compatibilidad con GPU de consumo: probable por tamaño, no confirmada por el autor.
- Opciones de despliegue: la model card exige el motor `sapling_engine:Sapling64K` incluido con los resultados de evaluación; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El uso de código personalizado obliga a `trust_remote_code=True` en transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados por el autor. Como referencia estructural, el modelo declara basarse en componentes de SingVL (`inclusionAI/SingVL_S1_4B`), pero no se aportan métricas cruzadas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sapling-4B | 4.547.291.949 | 65.536 tokens (motor) / 16.384 por defecto | No disponible para pesos | Hugging Face, código personalizado |
| SingVL_S1_4B (upstream citado) | No disponible en la información | No disponible | No declarada en el snapshot citado | Hugging Face |
| Alternativas de 4B multimodales | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia de pesos no declarada: la model card solo aclara que los componentes upstream de texto llevan Apache 2.0 y que el snapshot de pesos SingVL no declara licencia, lo que impide confirmar el uso comercial.
- Código personalizado obligatorio: la carga requiere confiar en código remoto (`custom-code`), con el riesgo de seguridad y mantenimiento que ello implica.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado; el modelo produce decisiones estructuradas, pero no hay análisis de calibración ni de errores.
- Idiomas: no se declara ningún idioma soportado, por lo que no puede asumirse cobertura multilingüe.
- Contexto: el perfil evaluado usa 65.536 tokens, pero la configuración empaquetada por defecto es de 16.384 tokens; usar el límite superior exige el motor específico.
- Madurez: cero descargas y cero likes en el momento de la consulta, creación y actualización en diciembre de 2026, sin señales de adopción ni mantenimiento.
- Datos de entrenamiento: la auditoría descrita excluye coincidencias parciales y casi duplicados, y no se detalla la composición completa del dataset ni el número de tokens.
- Benchmarks: los únicos resultados son del índice propietario Decision Index Public, sin comparaciones con benchmarks estándar ni con modelos alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrilinZ/Sapling-4B
- Resultados del Decision Index y runner: https://huggingface.co/datasets/OrilinZ/Sapling-4B-Decision-Index-results
- Snapshot de pesos upstream SingVL: https://huggingface.co/inclusionAI/SingVL_S1_4B/tree/c0846efa6a53bd21537f0f78e262dadcdabf39f7
- Texto de licencia Apache 2.0 incluido: licenses/Sapling-Apache-2.0.txt (ruta dentro del repositorio del modelo)
