# SallySims/indicatorfinder-gho-minilm

## Resumen

IndicatorFinder (IndFin) es un modelo de embeddings de frases derivado de `sentence-transformers/all-MiniLM-L6-v2` mediante ajuste fino, disenado especificamente para emparejar consultas en lenguaje natural con los nombres de los indicadores del Global Health Observatory (GHO) de la Organizacion Mundial de la Salud. Lo desarrolla SallySims y resuelve un problema acotado pero recurrente en investigacion en salud publica: encontrar, entre las 2856 entradas del catalogo GHO, el indicador correcto a partir de una descripcion informal del fenomeno que se quiere medir.

Tecnicamente es un transformer BERT de tipo encoder con 22,7 millones de parametros, orientado exclusivamente a similitud semantica (pipeline `sentence-similarity`). No genera texto ni predice datos de salud: solo produce vectores para busqueda por similitud sobre metadatos. Su relevancia es la de un componente de recuperacion especializado y ligero, integrable en un RAG o en un buscador interno con recursos minimos.

El modelo se publica con licencia CC BY-NC-SA 3.0, lo que restringe el uso comercial, y esta disponible unicamente en ingles. Su interes practico reside en que mejora la recuperacion top-1 del modelo base en un conjunto sintetico de evaluacion, aunque la evidencia sobre consultas humanas reales es todavia limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (MiniLM, 6 capas) |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de all-MiniLM-L6-v2, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles unicamente |
| Licencia | cc-by-nc-sa-3.0 |
| Formato de pesos | safetensors |
| Dimension de embeddings | no disponible en la informacion proporcionada |
| Tamano del repositorio | 0.2 GB |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 |
| Libreria | sentence-transformers |
| Compatibilidad | text-embeddings-inference, endpoints compatibles |

## Arquitectura y entrenamiento

El modelo parte de `all-MiniLM-L6-v2`, un encoder BERT MiniLM de 6 capas y 22,7 millones de parametros optimizado para generar embeddings de frases. El ajuste fino emplea la funcion de perdida `MultipleNegativesRankingLoss` durante 2 epocas con una tasa de aprendizaje de 2e-05. Los negativos duros se minaron con el propio modelo base aplicando un tope de similitud de 0.85, de modo que los ejemplos negativos fueran dificiles pero no practicamente identicos al positivo.

El conjunto de entrenamiento consta de 79.361 pares unicos (consulta, nombre de indicador) que cubren 2428 indicadores. Las consultas son parafrasis generadas por `Qwen/Qwen2.5-3B-Instruct` en tres estilos distintos, mas el nombre del indicador limpio. Se reservaron 428 indicadores por completo para evaluacion. Una innovacion destacable es que los pesos publicados no son los del ajuste fino puro, sino una mezcla lineal de los pesos del modelo base y los del modelo ajustado con alpha = 0.5; el valor de alpha se selecciono sobre un conjunto de validacion sintetico y sobre la mitad de desarrollo de las consultas escritas a mano. Esta interpolacion de pesos actua como regularizacion y evita el deterioro del rendimiento general del encoder.

## Capacidades

- Generacion de embeddings de frases para busqueda por similitud semantica.
- Recuperacion de indicadores del catalogo GHO a partir de consultas en lenguaje natural.
- Emparejamiento consulta-metadato especializado en terminologia de salud publica.
- Interpolacion de pesos que conserva parte de las capacidades generales del modelo base.
- Integracion en pipelines de recuperacion (retrieval) y en arquitecturas RAG.
- Compatibilidad con text-embeddings-inference y endpoints estandar de sentence-transformers.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.
- No es multilingue: solo procesa ingles.

## Casos de uso

- Buscador interno del catalogo GHO: un investigador escribe "adult smoking rates" y el modelo devuelve los indicadores candidatos ordenados por similitud, sustituyendo la busqueda por coincidencia exacta de cadenas sobre 2856 entradas.
- Asistente de descubrimiento de datos en portales de salud publica: se indexan los nombres de indicadores como vectores y se ofrece una caja de busqueda semantica que tolera parafrasis y sinonimos.
- Componente de recuperacion en un RAG sobre metadatos de la OMS: el modelo actua como retriever de primer nivel y un LLM posterior redacta la respuesta con el indicador seleccionado.
- Normalizacion de referencias en articulos y hojas de calculo: dado un texto libre que menciona una metrica, el modelo propone el identificador GHO correspondiente para trazabilidad.
- Enriquecimiento de pipelines de datos epidemiologicos: mapear columnas de datasets heterogeneos a indicadores oficiales antes de la consolidacion.
- Herramienta de curacion para documentalistas: revision asistida de listados de indicadores, con el modelo sugiriendo equivalencias para validacion humana.
- Prototipado rapido en entornos con pocos recursos: al ocupar 0.2 GB y 22,7 millones de parametros, se puede desplegar en CPU o en una GPU consumer para demos y pruebas internas.

## Benchmarks y rendimiento

Recuperacion sobre las 2856 entradas del catalogo GHO. Cuanto mas alto, mejor.

| Conjunto | Modelo | R@1 | R@5 | R@10 |
|---|---|---|---|---|
| Test sintetico reservado | base (all-MiniLM-L6-v2) | 0.3023 | 0.5654 | 0.6561 |
| Test sintetico reservado | ajuste fino (alpha=1) | 0.3495 | 0.6332 | 0.7346 |
| Test sintetico reservado | IndicatorFinder (alpha=0.5) | 0.3612 | 0.6435 | 0.7495 |

La ganancia en R@1 es de +0.058 con intervalo de confianza al 95% de [+0.040, +0.076] (bootstrap emparejado por indicadores).

| Conjunto | Modelo | hit@1 | hit@3 | hit@5 |
|---|---|---|---|---|
| Mitad de test escrita a mano (34 consultas) | base (all-MiniLM-L6-v2) | 0.853 | 0.941 | 0.971 |
| Mitad de test escrita a mano | ajuste fino (alpha=1) | 0.824 | 0.971 | 0.971 |
| Mitad de test escrita a mano | IndicatorFinder (alpha=0.5) | 0.882 | 1.000 | 1.000 |

La diferencia en hit@1 frente al base es de +0.029 con intervalo de confianza al 95% de [-0.059, +0.118]; al incluir el cero, no se puede establecer una mejora en top-1 sobre consultas humanas con este conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (22,7 millones de parametros, repositorio de 0,2 GB); en la practica cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para busquedas individuales. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente para servir lotes.
- Cabe en GPU consumer: si, en practicamente todas, incluidos portatiles con grafica integrada.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (declarado compatible), endpoints de Hugging Face, integracion en bases vectoriales (FAISS, Qdrant, pgvector) para la busqueda por similitud.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un coste de codificacion muy bajo por consulta, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicatorFinder (IndFin) | 22,7 M | no disponible | Embeddings especializados en indicadores GHO | CC BY-NC-SA 3.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | no disponible | Embeddings generales | Apache 2.0 | Hugging Face |
| Modelos de embeddings multilingues de sentence-transformers | no disponible | no disponible | Embeddings generales multilingues | variable segun modelo | Hugging Face |

Frente al modelo base, IndicatorFinder mejora la recuperacion en el dominio GHO a costa de una licencia mas restrictiva (no comercial) y de un alcance muy acotado. Frente a embeddings multilingues genericos, ofrece mejor precision en su dominio pero carece de cobertura en otros idiomas y de capacidades fuera de la busqueda de indicadores. No se dispone de datos de benchmark comparativos con otros modelos especializados en salud publica.

## Limitaciones y advertencias

- Solo ingles: no procesa consultas en castellano ni en otros idiomas.
- Cubre unicamente nombres de indicadores, sin definiciones ni metadatos adicionales, y sobre una unica instantanea del catalogo GHO, que puede quedar desactualizada.
- Las consultas de entrenamiento fueron generadas por un modelo pequeno (`Qwen2.5-3B-Instruct`) y pueden no reflejar como buscan realmente los investigadores.
- El test escrito a mano es muy reducido (34 consultas), redactado con asistencia de IA y no validado de forma independiente; diferencias de una o dos consultas no son significativas.
- Puede devolver indicadores relacionados pero no equivalentes: por ejemplo, para "adult smoking rates" aparece en el top tres un indicador de metadatos de encuesta sobre tabaco sin humo.
- Los resultados varian entre ejecuciones de entrenamiento.
- Licencia CC BY-NC-SA 3.0: prohibe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- No debe usarse para decisiones clinicas; no contiene ni predice datos de salud.
- Riesgo de alucinacion en el sentido de recuperar indicadores plausibles pero incorrectos; requiere validacion humana en contextos criticos.
- Antes de reutilizar los nombres de indicadores, conviene comprobar los terminos de uso vigentes de la OMS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SallySims/indicatorfinder-gho-minilm
- Dataset de pares de entrenamiento: https://huggingface.co/datasets/SallySims/indfin-gho-pairs
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo generador de consultas: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- API OData del Global Health Observatory de la OMS: https://www.who.int/data/gho
