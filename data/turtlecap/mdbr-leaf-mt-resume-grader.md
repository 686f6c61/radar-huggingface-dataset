# turtlecap/mdbr-leaf-mt-resume-grader

## Resumen

`turtlecap/mdbr-leaf-mt-resume-grader` es un modelo de embeddings de frases (sentence-transformers) derivado de `BAAI/bge-small-en-v1.5`, ajustado por el autor turtlecap para una tarea muy concreta: la comparación semántica entre currículos y ofertas de empleo, y la calificación numérica de la adecuación entre ambos. No es un modelo generativo: produce vectores de 384 dimensiones pensados para calcular similitud coseno y ordenar candidatos u ofertas.

La relevancia del modelo está en su especialización y su despliegue ligero: con 33,36 millones de parámetros y un ONNX cuantizado de 34 MB, está diseñado para ejecutarse en el navegador mediante Transformers.js y en CPU. La model card documenta una evaluación detallada con intervalos de confianza, lo que es poco habitual en modelos de este tamaño, aunque también reconoce de forma explícita que la calibración numérica sigue siendo su punto débil.

La versión publicada (r2, de octubre de 2026) mejora el ranking semántico respecto al modelo de agosto, pero empeora el error absoluto de calificación con la rúbrica antigua. Es, por tanto, un modelo útil para ordenar y recuperar, no para asignar notas absolutas fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.360.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_seq_length configurado) |
| Tipos de cuantizacion | FP32 (safetensors y ONNX) y q8 (ONNX cuantizado, 34 MB); cuantizacion dinamica dependiente del runtime |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | no disponible (la model card no relicencia los datos de origen; una fuente, NeuralFrame, figura como CC BY-NC 4.0) |
| Formato de pesos | safetensors, ONNX (FP32 y q8), configuracion SentenceTransformers v6, `calibration.json` |

## Arquitectura y entrenamiento

El modelo es un encoder BERT pequeño continuado desde `BAAI/bge-small-en-v1.5`. La inferencia usa mean pooling normalizado sobre vectores de 384 dimensiones, sin prompt de consulta (prompt vacío) y con longitud máxima de secuencia de 256. El repositorio incluye los pesos completos, la configuración de SentenceTransformers en formato versión 6, el ONNX en FP32 y su versión cuantizada q8, además de un fichero `calibration.json` en la raíz.

El entrenamiento de la r2 añade 4.608 pares etiquetados por un profesor a datos reproducidos de HF, OpenAI y NeuralFrame. El corpus nuevo contiene 864 currículos ficticios originales repartidos en 24 especialidades y seis etapas, con 264 perfiles de habilidades transversales entre especialidades. Solo 576 documentos nuevos entran en entrenamiento; validación y test tienen 144 documentos cada uno y 24 familias independientes. Las familias de currículos y los escenarios de empleo se separan de forma independiente. La selección del modelo se hizo únicamente con validación, y la calibración de la r2 se ajustó con validación (50 % por fuente sintética/legacy, peso igualado por currículo dentro de cada fuente) mediante validación cruzada leave-family/resume-out, seleccionando una interpolación afín no negativa. La calibración recorta fuera del soporte observado en validación, con un máximo de nota semántica de 70.

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para similitud semántica y recuperación.
- Ranking de ofertas de empleo frente a un currículo y de currículos frente a una oferta.
- Calificación numérica de adecuación mediante una capa de calibración incluida en el repositorio (limitada a un máximo de 70).
- Extracción de características (`feature-extraction`) compatible con Transformers.js.
- Ejecución en navegador y en CPU mediante ONNX Runtime (probado con Transformers.js 4.2.0 y Node ONNX Runtime 1.24.3 en CPU).
- Procesamiento por fragmentos: la extensión de referencia trocea currículos en bloques de unos 1.100 caracteres, normaliza cada bloque, promedia en Float32 y vuelve a normalizar; las ofertas usan título más descripción limitada a 1.200 caracteres en lotes ordenados de 16.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no disponible; solo se declara inglés.

## Casos de uso

- Filtrado inicial de candidaturas: calcular la similitud entre el embedding del currículo y el de la oferta para ordenar los CV de una vacante antes de la revisión humana, aprovechando el bajo coste de un encoder de 33 millones de parámetros.
- Búsqueda semántica de ofertas para candidatos: indexar ofertas y recuperar las más afines a un perfil aunque no compartan palabras clave literales, gracias a la mejora de NDCG@10 reportada (0,9408 en el test ficticio diverso).
- Extensiones de navegador y herramientas cliente: el ONNX q8 de 34 MB permite ejecutar la comparación en el propio navegador sin enviar currículos a un servidor, un requisito habitual por privacidad de datos personales.
- Enriquecimiento de ATS: añadir una señal semántica complementaria al emparejamiento léxico existente; la simulación del blend por defecto 65/35 reduce el MAE de nota en 1,3625 puntos (IC 95 % [0,7656, 2,0365]).
- Prototipado rápido y evaluación de pipelines de matching: el repositorio incluye `evaluation.json` y código reproducible, útil para comparar estrategias de troceado, pooling o calibración.
- Sistemas de recomendación interna de movilidad: comparar perfiles de empleados con plazas internas por especialidad, con la advertencia de que la independencia de especialidad no está demostrada de forma universal.
- Deduplicación y agrupación de ofertas similares: usar los embeddings para agrupar descripciones de empleo casi idénticas en un portal de empleo.

## Benchmarks y rendimiento

| Metrica | Baseline agosto | r2 |
|---|---:|---:|
| Test ficticio diverso: Spearman macro | 0,4221 | 0,7682 |
| Test ficticio diverso: NDCG@10 | 0,8644 | 0,9408 |
| Test extra con currículos reales, rubrica actual: Spearman macro | 0,6812 | 0,7978 |
| Test extra con currículos reales, rubrica actual: NDCG@10 | 0,8370 | 0,8845 |
| Test extra con currículos reales, rubrica actual: MAE de nota | 13,06 | 13,36 |
| Test extra con currículos reales, rubrica antigua: MAE de nota | 12,50 | 13,92 |
| Test diverso inspeccionado previamente: MAE de nota | 36,01 | 17,69 |
| Test de dos currículos con OpenAI: MAE de nota | 11,93 | 11,16 |
| Simulacion de blend UI por defecto 65/35: MAE de nota | 15,38 | 14,01 |

El test extra con currículos reales contiene 24 currículos de archivo real y 24 categorías ocupacionales frente a 40 ofertas (960 pares). Los currículos no se solapan con los conjuntos de entrenamiento, validación o test actuales, pero las ofertas reaparecen en el entrenamiento legacy. La ganancia en Spearman macro con rúbrica actual tiene un IC 95 % bootstrap pareado de [+0,0937, +0,1428]; la reducción del error de nota tiene IC [−1,3385, +0,8125], sin evidencia de mejora en notas absolutas. La oferta mejor etiquetada queda primera en el 25,00 % de los currículos frente al 33,33 % anterior, con intervalo que incluye cero. El error de nota con rúbrica antigua empeora 1,41 puntos (IC [0,21, 2,54]). Ambas rúbricas son juicios de un profesor, no resultados reales de contratación.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los pesos (33,36 M de parámetros); el repositorio completo ocupa 1,0 GB por incluir varias copias de los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el modelo no necesita A100 ni H100. Una RTX 4090 o similar queda muy sobredimensionada.
- Cabe en cualquier GPU de consumo e incluso en CPU; el ONNX q8 de 34 MB está pensado para ejecución en CPU y navegador.
- Opciones de despliegue: sentence-transformers, Transformers.js 4.2.0, ONNX Runtime (probado en Node 1.24.3 CPU), text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`). No se documenta soporte de vLLM ni llama.cpp, que no aplican a un encoder de este tipo.
- Latencia y throughput: no disponibles. La model card advierte que la cuantización dinámica depende de la versión del runtime y de la composición del lote, y que no se garantiza paridad en WASM de navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Notas |
|---|---:|---:|---:|---|---|
| turtlecap/mdbr-leaf-mt-resume-grader | 33,36 M | 256 | 384 | no disponible | Especializado en matching currículo-oferta, con calibración de nota |
| BAAI/bge-small-en-v1.5 | 33,36 M | 512 | 384 | MIT (según el modelo base original) | Modelo base generalista; sin ajuste específico de dominio |
| all-MiniLM-L6-v2 | 22,7 M | 256 | 384 | Apache 2.0 | Alternativa generalista ligera muy extendida; sin capacidades de calificación |
| BAAI/bge-base-en-v1.5 | 109 M | 512 | 768 | MIT (según el modelo base original) | Mayor tamaño y dimensionalidad, más coste de inferencia |

Los datos de licencia de los modelos comparados provienen de sus fichas originales y no de la información proporcionada para este modelo; conviene verificarlos antes de uso comercial. No se dispone de comparaciones directas de rendimiento entre estos modelos en la tarea de matching currículo-oferta.

## Limitaciones y advertencias

- La calibración numérica es el punto débil declarado: la nota semántica máxima es 70, las puntuaciones altas pueden empatar y el resultado no es una probabilidad de contratación ni una determinación de elegibilidad.
- El error de nota con la rúbrica antigua empeora 1,41 puntos respecto al baseline, y el test con currículos reales no muestra mejora en error absoluto.
- Las etiquetas de evaluación son juicios de un profesor, no resultados reales de contratación; los benchmarks no validan utilidad en selección real.
- El test extra no es una prueba independiente de fuentes ni de ofertas nuevas: las ofertas reaparecen en el entrenamiento legacy.
- La independencia de especialidad no está demostrada de forma universal: hay una familia retenida por especialidad, datos sintéticos y ofertas legacy compartidas; los cambios simultáneos de especialidad y año resultaron menos estables.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- Ventana de contexto de 256 tokens, insuficiente para documentos completos; requiere troceado, y el esquema de troceado de la extensión de referencia (1.100 caracteres) influye en los resultados.
- La licencia no está disponible y la model card no relicencia los datos de origen; una fuente figura como CC BY-NC 4.0, lo que puede restringir el uso comercial. Verificar antes de producción.
- El comportamiento en WASM de navegador no está verificado; la simulación del blend 65/35 usa funciones reales de la extensión pero no establece comportamiento en vivo.
- Riesgo de sesgo derivado del corpus sintético y de las rúbricas del profesor; no se documentan análisis de sesgo por género, edad u origen.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de puntuaciones espurias fuera del soporte de validación, que se recortan sin aviso.
- Fijar un SHA de commit para reproducibilidad, tal como recomienda el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turtlecap/mdbr-leaf-mt-resume-grader
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Informe de evaluación y código reproducible: https://github.com/Ashwin-Iyer1/NUWorks-Co-op-grader/blob/c6c80c83fcf793af874e3673c374e29f030353c4/reports/major_agnostic_20261015/MAIN_RELEASE.md
- Repositorio del proyecto: https://github.com/Ashwin-Iyer1/NUWorks-Co-op-grader
- Transformers.js: https://github.com/huggingface/transformers.js
