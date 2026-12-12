# unpatterned-labs/arche-embed-org-118m-v2

## Resumen

arche-embed-org-118m-v2 es un codificador de nombres de organizaciones desarrollado por unpatterned-labs, concebido como un componente de recuperación de candidatos dentro de la herramienta arche, orientada a resolución de entidades y record linkage. El modelo no decide si dos registros corresponden a la misma organización: su función es proponer pares candidatos que los comparadores y la puerta de decisión de arche evalúan después. Resuelve un problema concreto: un acrónimo y el nombre completo que representa ("NPHCDA" frente a "National Primary Health Care Development Agency") no comparten ninguna palabra, por lo que el bloqueo por palabras nunca los sitúa juntos y ningún paso posterior puede recuperar un par que jamás se propuso.

Se trata de un fine-tuning de intfloat/multilingual-e5-small, con 117.653.760 parámetros y licencia Apache 2.0. La segunda versión añade a los pares de entrenamiento de v1 pares de acrónimo y nombre completo, y su validación se documentó con un protocolo de tres intentos, dos fallidos y uno superado, sobre datos de Companies House. La relevancia actual reside en que cubre un modo de fallo específico del bloqueo léxico en nombres de empresa, con métricas de recuperación medidas sobre conjuntos no vistos y con pruebas de privacidad de pertenencia (membership inference) sobre los pesos publicados.

El modelo está pensado para integrarse en pipelines de reconciliación de registros, no como un buscador semántico genérico. Su uso directo requiere prefijar cada nombre con `query: `, aplicar mean pooling y normalizar en L2, y escribir los acrónimos de forma compacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), fine-tuning de intfloat/multilingual-e5-small |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (heredados del modelo base multilingual-e5-small) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | intfloat/multilingual-e5-small |
| Tarea (pipeline) | sentence-similarity / feature-extraction |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT, derivado por fine-tuning de intfloat/multilingual-e5-small. La salida se obtiene con mean pooling sobre las representaciones del encoder y normalización L2, y la similitud se calcula por coseno. Los nombres deben prefijarse con `query: ` cuando se usa el modelo de forma directa, siguiendo la convención del modelo base.

El entrenamiento parte de los pares de la versión v1 y añade pares de acrónimo y nombre completo. El proceso se documenta en tres intentos: E0i (no publicado) usó los pares de v1 más 1.005 pares de acrónimo, cada uno dos veces; la recuperación pasó pero la prueba de privacidad falló, con una pertenencia debida al entrenamiento de 0,064 sobre pares de acrónimo frente a un umbral de 0,05. E0j, con los mismos pares usados una sola vez, pasó privacidad pero no la prueba de no regresión y se quedó corto en recuperación de acrónimos aislados (+4,5 frente al umbral de +5). E0l, con los mismos pesos sin cambios, superó una pregunta nueva sobre datos frescos: añadir v2 a TF-IDF y al bloqueo por palabras con un presupuesto fijo. Los pesos publicados corresponden a E0j y E0l.

Como medida de privacidad, los ficheros publicados no contienen nombres de entrenamiento: el tokenizador es idéntico byte a byte al del modelo base (ids de token idénticos sobre 13.015 nombres) y `arche_training.json` solo incluye ajustes y digests. La inversión de embeddings no se probó. Los nombres de entrenamiento son datos públicos de LEI.

## Capacidades

- Generación de embeddings de nombres de organización para similitud semántica y recuperación de candidatos.
- Resolución de entidades y record linkage: propuesta de pares candidatos para que los comparadores de arche decidan.
- Correspondencia entre acrónimos y nombres completos, incluidos casos en que el acrónimo no son las iniciales literales del nombre (por ejemplo, CAPGEN para CAPITAL GENERATION).
- Manejo de nombres escritos como letras sueltas ("B.F.D.N. LIMITED") tras la estandarización de nombres de arche.
- Capacidades multilingües heredadas del modelo base multilingual-e5-small.
- Integración con el ecosistema arche mediante `arche.resolve.reconcile` y `arche.retrieval.TextEncoder`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- No soporta tool calling, agentes, visión ni audio: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Deduplicación de registros de empresas: el modelo propone candidatos acrónimo-nombre que el bloqueo por palabras no genera, y los comparadores de arche confirman o descartan cada par. Adecuado porque cubre exactamente el hueco del bloqueo léxico.
- Enriquecimiento de un CRM con datos de registros públicos: al cruzar una cartera de clientes con un registro como Companies House, v2 añade candidatos para nombres abreviados y siglas, con un presupuesto de 10 candidatos por consulta.
- Cumplimiento normativo y KYC: verificación de que el nombre abreviado de un proveedor corresponde a la entidad legal registrada, usando la recuperación de candidatos como paso previo a la revisión manual.
- Conciliación de proveedores en compras: emparejamiento entre el listado interno de proveedores y el registro mercantil, donde las siglas internas no coinciden con la razón social.
- Resolución de entidades en datos sanitarios o de ONG: organizaciones como agencias nacionales de salud aparecen con siglas en unos sistemas y con nombre completo en otros; el modelo propone los pares y arche decide.
- Construcción de pipelines de record linkage a medida: uso de `reconcile(retrieve=encoder, retrieve_k=10)` para añadir una ruta de candidatos adicional a las existentes, con la opción `initials=True` para acrónimos que son iniciales del nombre.
- Investigación en recuperación de entidades: evaluación de estrategias de bloqueo combinadas (TF-IDF más encoder) sobre conjuntos de nombres de empresa, con métricas de recall reproducibles.

## Benchmarks y rendimiento

Resultados publicados en la model card. El conjunto de prueba E0l consta de 352 consultas de 350 empresas del Reino Unido (Companies House, 2026-11-01) no vistas ni puntuadas por ningún modelo, buscadas entre 30.355 nombres de empresa.

| Candidatos por consulta | Empresa correcta encontrada | Candidatos |
|---|---|---|
| TF-IDF por caracteres, top 20 | 0,560 | 20,0 |
| TF-IDF top 10 y v2 top 10 | 0,798 | 18,3 |
| v2 top 10 solo | 0,778 | 10,0 |
| v1 top 10 solo | 0,597 | 10,0 |

- Mejora de +23,9 puntos [+19,0, +28,7] sobre TF-IDF con el mismo presupuesto (umbral: +5, intervalo por encima de 0).
- En consultas donde el acrónimo no son las iniciales literales del nombre (134 consultas): +9,0 [+3,8, +14,3].
- Detrás del bloqueo por palabras de arche, medido con `reconcile(retrieve=...)`: recall sobre los pares verdaderos de 0,824 (palabras y TF-IDF top 20) a 0,877 (palabras, TF-IDF top 10 y v2 top 10), +5,3 puntos [+2,8, +8,1] con un 1,6% más de pares (umbral: +1 con como máximo un 5% más de pares).

Comparación con v1 sobre los tests propios de v1 (otros nombres de una misma entidad legal, GLEIF LEI), recall@10:

| Ambito | v1 | v2 |
|---|---|---|
| Africa | 0,702 | 0,709 |
| Fuera de Africa | 0,775 | 0,772 |

Dentro del margen de 1 punto en ambos casos (v2 − v1: Africa +0,7 [+0,1, +1,4]; fuera −0,2 [−0,5, +0,1]). Estos tests ya se habían usado antes, por lo que sus cifras no son frescas.

Prueba de pertenencia (membership inference) sobre los pesos publicados:

| Grupo | Score | Membership AUC | Modelo base | Debido al entrenamiento [95%] |
|---|---|---|---|---|
| Africa | coseno | 0,505 | 0,482 | +0,023 [0,011, 0,035] |
| Africa | rank | 0,529 | 0,494 | +0,035 [0,024, 0,047] |
| Fuera | coseno | 0,510 | 0,495 | +0,015 [0,007, 0,024] |
| Fuera | rank | 0,510 | 0,495 | +0,015 [0,008, 0,023] |
| Acrónimos | coseno | 0,541 | 0,493 | +0,048 [0,026, 0,069] |
| Acrónimos | rank | 0,531 | 0,492 | +0,039 [0,020, 0,058] |

El umbral era AUC máxima de 0,60, como máximo 0,05 debido al entrenamiento y tope del intervalo en 0,08. El grupo de acrónimos es el más próximo al límite.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 (117,6 M de parámetros); aproximadamente 0,25 GB en fp16 y menos de 0,15 GB en cuantización de 8 bits, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 y en GPU de datacenter como A100 o H100, donde el cuello de botella será el throughput de lotes, no la memoria.
- Cabe en GPU de consumo y en CPU para cargas moderadas, dado el tamano reducido del modelo.
- Opciones de despliegue: transformers, text-embeddings-inference (etiqueta del repositorio) y endpoints compatibles; integración nativa con la librería arche.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arche-embed-org-118m-v2 | 117,6 M | no disponible | Embeddings de nombres de organización con pares acrónimo-nombre | Apache 2.0 | Hugging Face |
| intfloat/multilingual-e5-small (base) | 117,6 M | no disponible | Embeddings multilingües de propósito general | MIT (modelo base) | Hugging Face |
| arche-embed-org-118m-v1 | 117,6 M | no disponible | Embeddings de nombres de organización sin pares de acrónimo | Apache 2.0 | Hugging Face |

La comparación cuantitativa disponible es la de v2 frente a v1: recall@10 de 0,709 frente a 0,702 en Africa y de 0,772 frente a 0,775 fuera de Africa, y recuperación de acrónimos de 0,778 frente a 0,597 en el test E0l. Frente al modelo base no se publican cifras de recuperación en la información disponible.

## Limitaciones y advertencias

- El modelo propone candidatos; no decide si dos registros son la misma organización. La decisión corresponde a los comparadores y a la puerta de arche.
- No superó el umbral de +5 puntos frente a TF-IDF en la recuperación de una empresa a partir de un acrónimo aislado: obtuvo +4,5 [+2,2, +6,9] sobre 1.122 nombres de Companies House que son solo un acrónimo y no sus iniciales literales. Ese test (E0j, P1) falló y no se repite.
- No aporta mejora en listas sin acrónimos: en proveedores de cuidados del Reino Unido frente a Companies House, el bloqueo propio de arche ya proponía todos los pares verdaderos y ningún encoder añadió candidatos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la propuesta de candidatos, que deben filtrarse con los comparadores.
- La prueba de privacidad de pertenencia se acerca al umbral en el grupo de acrónimos (AUC 0,541 en coseno, +0,048 debido al entrenamiento frente al límite de 0,05). La inversión de embeddings no se probó.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de Companies House y GLEIF, la cobertura geográfica y de formatos de nombre puede estar sesgada hacia el Reino Unido y hacia nombres de entidad legal.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; el soporte multilingüe se hereda del modelo base y no se han publicado evaluaciones por idioma.
- Para uso directo es obligatorio prefijar los nombres con `query: `, aplicar mean pooling y normalizar en L2; los acrónimos deben escribirse compactos ("BFDN", no "B.F.D.N.").
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base multilingual-e5-small y de los datos de entrenamiento (LEI públicos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unpatterned-labs/arche-embed-org-118m-v2
- Versión anterior v1: https://huggingface.co/unpatterned-labs/arche-embed-org-118m-v1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Companies House (fuente de datos de evaluación): https://www.gov.uk/government/organisations/companies-house
- GLEIF LEI (fuente de datos de evaluación): https://www.gleif.org/
