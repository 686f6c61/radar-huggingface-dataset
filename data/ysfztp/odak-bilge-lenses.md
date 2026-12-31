# ysfztp/odak-bilge-lenses

## Resumen

Odak es un conjunto de adaptadores de interpretabilidad publicados por ysfztp (Yusuf Öztop) sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo de lenguaje transformer de aproximadamente 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM con enfoque prioritario en turco. El proyecto no reentrena ni modifica Bilge-9B-base: lo que se entrena son tres matrices de Tuned Lens (una por idioma y una bilingüe) que permiten leer, capa a capa, qué token predice el modelo en cada uno de los 36 niveles de su torre transformer.

La utilidad práctica es diagnóstica: en lugar de observar solo la distribución de salida de la última capa, Odak expone las predicciones intermedias y, mediante una transformación lineal aprendida por capa (`h' = h + A·h + b`, optimizada por divergencia KL frente a la distribución final del propio modelo), hace legibles esas representaciones tempranas. Se incluye además un script Python de un solo archivo y un Space interactivo para explorar cómo evoluciona la predicción de un token a lo largo de las 36 capas.

Es relevante ahora porque los adaptadores de interpretabilidad mecanística para modelos abiertos siguen siendo escasos, y menos aún para modelos no ingleses. Publicar lentes calibradas en turco e inglés sobre un modelo de 9B permite estudiar fenómenos concretos como la aparición tardía del token correcto en la lengua destino o la mediatez de un concepto en inglés antes de su equivalente en turco, sin necesidad de reproducir el entrenamiento de las lentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 36 capas, dimensión de representación 4.096 (modelo base); adaptadores Tuned Lens lineales por capa |
| Parametros totales | No disponible para los adaptadores; el modelo base Bilge-9B-base tiene aproximadamente 9.000 millones |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | No especificado en la información disponible; el repositorio ocupa 3,6 GB |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer de 36 capas con vectores de estado de 4.096 dimensiones por token, entrenado con el turco como idioma prioritario. Sobre esa torre, Odak aprende una transformación afín por capa que aproxima la representación intermedia a la salida final del modelo. La inicialización coincide con la del Logit Lens y el objetivo de entrenamiento es la divergencia KL entre la distribución predicha desde la capa transformada y la distribución real del modelo en su última capa; no se usa la respuesta correcta como supervisión, de modo que la lente imita el comportamiento del propio modelo y no lo corrige.

Se publican tres juegos de pesos de lente: uno entrenado para turco, uno para inglés y uno bilingüe, además de la comparación frente al Logit Lens sin entrenamiento. El conjunto de datos citado en los metadatos es Helsinki-NLP/opus-100, lo que resulta coherente con el enfoque bilingüe del proyecto. No se detallan en la información disponible el número de tokens de entrenamiento de las lentes, el hiperparámetro de optimización ni la composición exacta del corpus. El uso previsto del sistema de logits es completamente lineal sobre representaciones ya obtenidas, por lo que las lentes añaden un coste de memoria pequeño frente a la inferencia del modelo base.

## Capacidades

- Inspección capa a capa de las predicciones de siguiente token en las 36 capas de Bilge-9B-base.
- Selección de una posición concreta del prompt mediante el argumento `position` para analizar ese punto a lo largo de las capas.
- Lectura de distribuciones completas de vocabulario por capa, no solo del top-1.
- Comparación entre tres lentes (turco, inglés y bilingüe) y el Logit Lens sin entrenar.
- Detección de transiciones interlingüísticas: casos en los que un concepto aparece primero en inglés y solo después en turco, o al revés.
- Medición de la proximidad entre las predicciones intermedias y la predicción final del modelo.
- Soporte de prompts en turco y en inglés.
- No es una herramienta de generación de texto por sí misma: se apoya en la inferencia del modelo base y en la lectura de sus estados ocultos.
- No incluye visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de traducción implícita del modelo: introducir un prompt en turco o con una palabra de otro idioma y comprobar en qué capa emerge el equivalente correcto en la lengua destino, útil para diagnosticar si el modelo traduce mentalmente al inglés antes de responder en turco.
- Investigación en interpretabilidad mecanística: extraer series de distribuciones por capa y posición para estudiar la evolución de la confianza del modelo, validando hipótesis sobre dónde se forma la decisión léxica en un transformer de 9B.
- Evaluación de modelos antes de desplegarlos: analizar prompts conflictivos y ver en qué capa el modelo se decanta por una opción, como indicio de comportamientos de copia, atajo o seguimiento de plantilla.
- Análisis de fallos de terminación de frases: cuando una autocompletación es incorrecta, inspeccionar si la predicción correcta existía en capas medias y quedó desplazada por la final, lo que orienta a depuración de prompts y de datos de ajuste.
- Estudio comparado de lentes: reproducir la comparación entre Logit Lens y las tres lentes Tuned Lens sobre un mismo prompt para comprobar cuánta estabilidad aporta la transformación aprendida en cada capa, un experimento que se integra sin reentrenar el modelo.
- Educación y divulgación técnica en turco: usar el Space interactivo para explicar con ejemplos reales cómo un modelo de lenguaje construye una predicción acumulando información capa a capa, con material ya disponible en el idioma de la comunidad.
- Monitorización bilingüe de sesgos léxicos: observar con qué probabilidad aparecen términos sensibles en turco frente a inglés y en qué capa se disparan, para documentar sesgos antes de usar Bilge-9B-base en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 3,6 GB; la inferencia completa exige cargar además Bilge-9B-base (aproximadamente 9.000 millones de parámetros).
- VRAM estimada (orientativa por tamaño del modelo base, no publicada por el autor): unos 18-20 GB en FP16/BF16, 9-11 GB en cuantización de 8 bits y 5-6 GB en cuantización de 4 bits. Las lentes Tuned Lens añaden una sobrecarga pequeña frente a esos valores.
- GPU recomendadas: A100 40 GB, H100 o L40S para carga en precisión nativa sin cuantizar; en consumer, RTX 4090 (24 GB) permite BF16 con margen y RTX 3090/4080 lo permiten con cuantización de 8 bits.
- En GPUs de 8-12 GB (RTX 3060 12 GB, 4070) es viable únicamente con cuantización de 4 bits y contextos moderados; en 8 GB puede resultar ajustado.
- Opciones de despliegue: PyTorch con Transformers y el script Python de un archivo incluido en el repositorio; llama.cpp u Ollama si se dispone de cuantizaciones GGUF del modelo base, aunque la herramienta Odak está escrita para inspeccionar estados ocultos y requiere acceso a las representaciones internas, por lo que la vía natural es Transformers o un servidor TGI/vLLM con soporte de hidden states.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Odak (sobre Bilge-9B-base) | Adaptadores Tuned Lens | ~9B en el base; adaptadores no dimensionados | No disponible | tr, en | bilge-community-1.0 | Hugging Face (0 descargas en el momento consultado) |
| Logit Lens (implementación de referencia del proyecto) | Método sin entrenamiento | No aplica | Depende del modelo anfitrión | No aplica | No aplica | Incluido en Odak como comparativa |
| Tuned Lens (Belrose et al., 2023) | Método general de interpretabilidad | No aplica | Depende del modelo anfitrión | Depende del modelo anfitrión | Según implementación | arXiv:2303.08112 |

No se dispone de información sobre otros conjuntos de lentes publicados para modelos turcos comparables, por lo que la comparación se limita a métodos y no a productos equivalentes.

## Limitaciones y advertencias

- Solo cubre Bilge-9B-base: las lentes no son transferibles a otros modelos ni a versiones ajustadas de Bilge sin reentrenarlas.
- La lente se entrena para aproximar la distribución final del propio modelo, por lo que puede reproducir con fidelidad sus sesgos y errores; no es una herramienta de evaluación de veracidad.
- Los idiomas efectivamente cubiertos son turco e inglés; no hay garantías de comportamiento interpretable en otros idiomas.
- El repositorio no documenta la longitud de contexto del modelo base ni el número de tokens usados para entrenar las lentes.
- La licencia bilge-community-1.0 es de tipo comunitario y con nombre propio; debe revisarse el texto completo en https://bilge.gov.tr/license antes de cualquier uso comercial o redistribución, y enlaza a la licencia del modelo base.
- El proyecto indica que no se reentrena Bilge-9B-base, así que el uso práctico depende de aceptar los términos del modelo base además de los del repositorio.
- Las predicciones por capa deben interpretarse como evidencia aproximada: el Logit Lens sin entrenar puede dar resultados poco fiables en capas tempranas, y las lentes Tuned Lens mitigan pero no eliminan esa limitación.
- Con 0 descargas y 0 likes en el momento de la consulta, se trata de una publicación reciente y sin validación externa documentada; conviene reproducir los experimentos antes de integrarla en un flujo de análisis.
- No se documentan benchmarks ni evaluaciones cuantitativas de calidad de la interpretación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ysfztp/odak-bilge-lenses
- Demo interactiva (Space): https://huggingface.co/spaces/ysfztp/odak
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Sitio de Bilge: https://bilge.gov.tr/license
- Perfil del autor: https://huggingface.co/ysfztp
- Paper Tuned Lens: arXiv:2303.08112
- Paper de referencia adicional citado en las etiquetas: arXiv:2402.10588
- Dataset citado: https://huggingface.co/datasets/Helsinki-NLP/opus-100
