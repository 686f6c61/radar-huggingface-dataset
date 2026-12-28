# Saara0789/Meta-Logic-AI-Guardrail

## Resumen

Meta-Logic Verification Gate (Λ = 7) es un marco de verificación y guardrail para detección de alucinaciones en modelos de lenguaje, publicado por el investigador independiente MD. Asraful Alam (Sherpur, Bangladesh) bajo licencia CC BY 4.0. No se trata de un modelo de lenguaje entrenado con pesos neuronales, sino de un filtro determinista post-cálculo que normaliza la relación entre la salida generada por una IA (X) y un límite factual o físico establecido (Ω) mediante una constante de referencia de 7.

El problema que aborda es la detección de afirmaciones fabricadas o incompletas sin recurrir a un segundo modelo verificador de gran tamaño. Su propuesta es un cálculo aritmético simple: si X = Ω, la salida se marca como verificada; si X > Ω, se rechaza como alucinación; si X < Ω, se señala como déficit de datos. La relevancia actual es limitada en términos de adopción (0 descargas, 0 likes en Hugging Face) y el marco no cuenta con validación empírica publicada más allá de cuatro casos de prueba ilustrativos.

No hay arquitectura de transformer, parámetros, contexto ni cuantización asociados al artefacto: el repositorio contiene una descripción matemática y una implementación en Python de una función de unas pocas líneas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (marco algorítmico determinista, sin red neuronal) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible (código Python y documentación) |

## Arquitectura y entrenamiento

No existe una arquitectura de red neuronal ni un proceso de entrenamiento. El marco define tres leyes matemáticas sobre una constante de referencia Λ = 7 (denominada "Indivisible Prime Proportional Benchmark") y un parámetro derivado P = 49:

- Ley 1 (equilibrio proporcional): Λ = 7 × (X / Ω). Cuando X coincide con Ω, Λ = 7,00 y P = 49,00, y la salida se clasifica como verificada.
- Ley 2 (exclusión de frontera): si Λ > 7,00 (equivalente a X > Ω), la salida se rechaza como alucinación o sobreafirmación y se marca como nula (Ø).
- Ley 3 (detección de déficit): si Λ < 7,00 (X < Ω), se marca como respuesta parcial o incompleta.

La matriz de decisión asigna además un bit digital a cada estado: 11 para verificado, 01 para parcial y 00 para rechazado. La implementación de referencia es una función `meta_logic_gate(tested_value_X, established_limit_Omega)` que devuelve un diccionario con el ratio R = X/Ω, Λ, P y la decisión de la compuerta. No se documentan datos de entrenamiento, ajuste fino, RLHF ni DPO, porque el artefacto no es un modelo entrenado.

## Capacidades

- Clasificación determinista de una afirmación o medición en tres estados: verificada, parcial o rechazada.
- Detección de sobreafirmaciones (X > Ω) como indicador de alucinación.
- Detección de respuestas incompletas (X < Ω) como indicador de déficit de datos.
- Asignación de un bit digital (11, 01, 00) por estado para integración en pipelines.
- Implementación en Python sin dependencias externas, con una única función de cálculo.
- No soporta generación de texto, razonamiento, código, matemáticas avanzadas, visión ni audio.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Filtrado de respuestas en un pipeline RAG: tras generar una respuesta, se compara el número de hechos afirmados (X) con el número de hechos recuperados de la base documental (Ω); si X > Ω, la respuesta se bloquea antes de mostrarla al usuario.
- Validación de resúmenes factuales: se cuenta el número de entidades o cifras presentes en el resumen (X) frente a las del documento fuente (Ω) para detectar resúmenes que añaden información no contenida en el original.
- Control de calidad en generación de informes financieros: se compara el número de métricas reportadas (X) con el número de métricas disponibles en los datos de origen (Ω) para señalar informes incompletos o con cifras inventadas.
- Guardrail en asistentes de atención al cliente: se contrasta el número de políticas o condiciones citadas por el modelo (X) con las definidas en la base de conocimiento (Ω) antes de enviar la respuesta.
- Verificación de extracción estructurada: en tareas de extracción de campos de documentos, se compara el número de campos rellenados (X) con el número de campos presentes en el documento (Ω) para detectar campos alucinados.
- Auditoría de respuestas en evaluación de modelos: se aplica como métrica auxiliar para contar afirmaciones no respaldadas por la evidencia proporcionada en el prompt.
- Comprobación de consistencia en cálculos físicos o biológicos: el propio autor incluye un caso de paridad de Chargaff (A+G frente a T+C) con X = 50 y Ω = 50, clasificado como verificado.

## Benchmarks y rendimiento

El autor publica cuatro casos de prueba en la model card. No son benchmarks estándar (MMLU, HumanEval, GSM8K) sino pruebas ilustrativas del propio marco:

| Caso | Escenario | X | Ω | R | Λ | Resultado |
|---|---|---|---|---|---|---|
| Test 1 | Resumen factual con 10 de 10 hechos correctos | 10 | 10 | 1,000 | 7,00 | Verificado |
| Test 2 | Alucinación con 13 afirmaciones para 10 hechos (3 fabricadas) | 13 | 10 | 1,300 | 9,10 | Rechazado |
| Test 3 | Salida incompleta con 8 de 10 hechos clave | 8 | 10 | 0,800 | 5,60 | Déficit |
| Test 4 | Paridad de Chargaff en ADN (A+G frente a T+C) | 50 | 50 | 1,000 | 7,00 | Verificado |

No se han publicado resultados de benchmarks estándar ni comparaciones con modelos de detección de alucinaciones en la información disponible.

## Requisitos de hardware

- No requiere GPU: la implementación es una función Python con operaciones aritméticas básicas.
- No requiere VRAM ni memoria significativa; el consumo es despreciable frente a cualquier modelo de lenguaje.
- Puede ejecutarse en CPU en cualquier máquina, incluidos entornos embebidos.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos que servir.
- Latencia estimada: del orden de microsegundos por llamada a la función, dado que solo realiza divisiones y comparaciones.
- Throughput: limitado únicamente por el coste de contar o extraer X y Ω del texto, que debe hacer el sistema anfitrión.

## Comparativa con modelos similares

No hay modelos comparables directos en la información disponible. Los marcos de guardrail y detección de alucinaciones más habituales (clasificadores entrenados, verificadores NLI o jueces basados en LLM) no se han incluido en la documentación proporcionada, por lo que no se puede establecer una comparación cuantitativa.

| Criterio | Meta-Logic Verification Gate | Alternativas de la categoría |
|---|---|---|
| Tipo | Regla aritmética determinista | No disponible |
| Parámetros | No aplica | No disponible |
| Contexto | No aplica | No disponible |
| Licencia | CC BY 4.0 | No disponible |
| Validación empírica | 4 casos ilustrativos | No disponible |

## Limitaciones y advertencias

- El marco exige que el sistema anfitrión proporcione un valor numérico X y un límite Ω; no define cómo contar hechos, afirmaciones o métricas de forma automática y fiable, lo que traslada el problema principal a la capa previa.
- La constante Λ = 7 y el parámetro P = 49 son elecciones arbitrarias sin justificación empírica publicada; no hay estudios de calibración ni comparación con umbrales alternativos.
- No se ha validado frente a conjuntos de datos de alucinaciones reconocidos (TruthfulQA, HaluEval u otros), por lo que no hay evidencia de precisión o recall en condiciones reales.
- La clasificación en tres estados asume que X y Ω son magnitudes comparables y exactas; en texto libre, la definición de "hecho" es ambigua y puede producir tanto falsos positivos como falsos negativos.
- No hay información sobre sesgos, idiomas soportados ni comportamiento en dominios distintos de los cuatro casos de prueba.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero no se documentan términos adicionales ni garantías.
- El repositorio tiene 0 descargas y 0 likes, y el artefacto se creó y actualizó en la misma fecha; no hay evidencia de adopción, mantenimiento ni revisión por pares.
- El DOI de Zenodo referenciado corresponde a un manual del autor y no a una publicación revisada; conviene verificar su disponibilidad antes de citarlo en producción.
- No debe considerarse un sustituto de un sistema de verificación factual basado en recuperación o en un modelo juez; su utilidad práctica depende por completo de la calidad con la que se obtengan X y Ω.

## Enlaces

- Hugging Face: https://huggingface.co/Saara0789/Meta-Logic-AI-Guardrail
- Zenodo DOI: https://doi.org/10.5281/zenodo.25512562
