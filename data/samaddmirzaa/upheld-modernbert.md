# samaddmirzaa/upheld-modernbert

## Resumen

Upheld es un modelo de clasificación de texto en inglés que estima la probabilidad de cada posible dictamen del Housing Ombudsman (Defensor del Pueblo de Vivienda del Reino Unido) en una queja contra un arrendador social: «not upheld» (no estimada), «service failure» (fallo de servicio), «maladministration» (mala administración) o «severe maladministration» (mala administración grave). Lo desarrolla samaddmirzaa y se publica en Hugging Face bajo licencia Apache 2.0 con el identificador `samaddmirzaa/upheld-modernbert`.

Técnicamente es un fine-tuning de `answerdotai/ModernBERT-base` (arquitectura transformer de codificador con RoPE y atención de longitud variable, alrededor de 149 millones de parámetros) con una capa final de agregación por media enmascarada, dropout y una proyección lineal. La entrada es un par de textos —el problema planteado («issue») y los hechos del caso («facts»)— y la salida son probabilidades sobre cuatro clases ordinales.

Su relevancia es doble: por un lado, ataca una tarea muy específica y poco cubierta en la literatura (predicción de resolución de disputas de vivienda pública en el Reino Unido); por otro, lo hace con un proceso de evaluación temporal riguroso (entrenamiento con casos de 2023-2025 y test con 2.590 asuntos decididos a partir de marzo de 2026), lo que permite medir generalización real y no fuga de datos. Está pensado como herramienta orientativa (priorización de casos, análisis de riesgo), nunca como asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (ModernBERT-base) con RoPE; cabeza de clasificación: media enmascarada de tokens + dropout + capa lineal |
| Parametros totales | 149.017.348 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (ModernBERT-base tiene una ventana nativa de 8.192 tokens; el modelo card no confirma el valor usado en fine-tuning) |
| Tipos de cuantizacion | No disponible (pesos publicados en precisión completa; no se declaran variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tarea | Clasificación ordinal en 4 clases (not upheld, service failure, maladministration, severe maladministration) |
| Modelo base | answerdotai/ModernBERT-base |
| Tamaño del repositorio | 0,6 GB |
| Descargas / likes en el Hub | 38 descargas, 0 likes (a fecha de la ficha) |
| Fecha de creación / actualización | 2026-12-27 / 2026-12-27 |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder de 149 millones de parámetros de la familia ModernBERT. Sobre ese backbone, el autor añade una cabeza de clasificación muy sencilla: media enmascarada de los embeddings de los tokens (para ignorar token de padding) seguida de dropout y una única capa lineal que proyecta al número de clases. El fine-tuning se realizó con un bucle de entrenamiento en PyTorch sobre una GPU de 8 GB de un portátil, lo que da una idea del coste computacional y del margen práctico para reentrenar el modelo.

Los datos de entrenamiento son 26.640 «issues» extraídos de resoluciones publicadas en la web del Housing Ombudsman británico entre 2023 y 2025. Solo se usan el problema y los hechos descritos en el informe, nunca el razonamiento del Ombudsman, de modo que el modelo aprende a asociar descripción fáctica con nivel de dictamen sin acceder a la argumentación jurídica explícita. El texto íntegro de las resoluciones no se distribuye.

La evaluación es temporal: el conjunto de test son 2.590 issues decididos a partir de marzo de 2026 (posteriores a todo el datos de entrenamiento) y se utilizó una sola vez, tras fijar todas las decisiones de diseño. Los intervalos de confianza al 95 % se obtienen remuestreando casos completos. No se menciona uso de RLHF, DPO ni decodificación especulativa, lo cual es coherente con un modelo de clasificación.

## Capacidades

- Clasificación de texto en inglés en cuatro etiquetas ordinales de gravedad: `not upheld`, `service failure`, `maladministration`, `severe maladministration`.
- Salida con probabilidades calibradas (en el test, la probabilidad media de «upheld» se desvía menos de 4 puntos porcentuales de lo observado en cinco grupos equiprobables).
- Predicción de probabilidad de ser establecido o no («upheld or not») con AUC de 0,726; sirve para ordenar casos por riesgo.
- Clasificación multi-nivel: predicción exacta del nivel en el 52 % de los casos y dentro de un nivel de error en el 84 %.
- Tarea de par de textos: toma un «issue» (problema alegado) y unos «facts» (hechos redactados al estilo del informe del Ombudsman).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador puro.
- Capacidad multilingüe: solo inglés; no se declara manejo de otros idiomas.
- Etiquetas think: no aplica; el modelo no es de razonamiento generativo y no usa etiquetas think.

## Casos de uso

- **Triaje previo de reclamaciones de vivienda social**: un bufete o un servicio de asesoramiento puede pasar cada reclamación por el modelo para obtener la probabilidad de cada dictamen y priorizar por riesgo de «severe maladministration». El modelo devuelve una distribución sobre cuatro niveles, lo que permite ordenar por probabilidad de ser estimado.
- **Análisis de carteras de reclamaciones**: para un arrendador social, procesar cientos de expedientes en lote y detectar qué tipos de caso (reparaciones, humedades, gestión de quejas) concentran mayor riesgo. La evaluación por subgrupos del modelo (AUC 0,74 en reparaciones, humedades y moho; 0,64 en gestión de quejas) ayuda a priorizar áreas.
- **Herramienta de orientación a inquilinos**: dado un relato convertido al formato «issue» + «facts», mostrar probabilidades apiladas como indicador de fortaleza del caso. El autor advierte que es una guía, no asesoramiento legal, y recomienda el modelo hermano `upheld-story-modernbert` para texto escrito por el inquilino.
- **Investigación sobre decisiones del Housing Ombudsman**: construir un clasificador comparable a la línea base de regresión logística con TF-IDF (QWK 0,270) y utilizarlo para estudiar sesgos o evolución de criterios por año, tipo de reclamación o arrendador.
- **Control de calidad en law firms y legal tech**: validar revisiones humanas comparando la clasificación del modelo con la decisión del revisor; las discrepancias señalan casos que requieren revisión adicional.
- **Integración en pipelines de análisis documental**: al ser un encoder de 149 M y 0,6 GB, se puede desplegar en infraestructura modesta junto con extracción previa de «issue» y «facts» de los informes; la inferencia por par de textos es de milisegundos en GPU consumer.
- **Benchmark interno de LLMs en una tarea legal específica**: el propio autor compara contra Amazon Nova 2 Lite con prompting (AUC 0,550 frente a 0,720 del modelo), por lo que sirve como línea base de referencia para prompts o modelos generalistas en esta tarea.

## Benchmarks y rendimiento

Test set: 2.590 issues decididos a partir de marzo de 2026, posteriores a todos los datos de entrenamiento; usado una única vez tras congelar el diseño. Los intervalos de confianza al 95 % se calculan remuestreando casos completos.

| Modelo | QWK (IC 95 %) | Macro-F1 | AUC (upheld o no) |
|---|---|---|---|
| TF-IDF + regresión logística | 0,270 (0,232 a 0,314) | 0,326 | 0,657 |
| **upheld-modernbert** | **0,380 (0,343 a 0,410)** | **0,392** | **0,726** |
| Amazon Nova 2 Lite (prompt, sin entrenamiento) | No disponible | No disponible | 0,550 (sobre 1.000 issues) |

Métricas adicionales del modelo:

- Predicción exacta del nivel de dictamen: 52 %.
- Predicción dentro de un nivel: 84 %.
- Calibración: en cinco grupos equiprobables del test, la probabilidad media de ser estimado difiere menos de 4 puntos porcentuales de la frecuencia observada.
- Por tipo de caso (AUC en validación): 0,74 en reparaciones, humedades y moho; 0,64 en gestión de quejas.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas.

## Requisitos de hardware

- **VRAM para inferencia**: el checkpoint completo ocupa unos 0,6 GB (149 millones de parámetros en precisión completa, aproximadamente 600 MB en fp32; en fp16/bf16 rondaría 300 MB). Dado que se entrenó en una GPU de 8 GB, la inferencia y el reentrenamiento caben cómodamente en hardware consumer.
- **GPU recomendadas**: cualquier GPU con 1 GB de VRAM o más es suficiente para inferencia; una RTX 3060, RTX 4070 o superior resulta sobrada para lotes grandes. No se requieren A100 ni H100.
- **GPUs consumer**: cabe en todas las tarjetas gráficas actuales con al menos 1-2 GB de VRAM dedicada; también en CPU para volúmenes moderados.
- **Opciones de despliegue**: al publicarse en safetensors y ser un `AutoModelForSequenceClassification` estándar de Hugging Face Transformers, se puede servir con PyTorch, `transformers` + `text-classification` pipeline, o compilado con TorchScript/ONNX. No se documentan configuraciones específicas para vLLM, llama.cpp, Ollama o TGI (no son el formato natural para un clasificador de este tipo). El autor publica un paquete Python `upheld` (módulos `upheld.data`, `upheld.model`) con un ejemplo de uso.
- **Latencia y throughput estimados**: no se publican mediciones. Por tamaño (0,6 GB) y ventana no declarada, la inferencia de un par «issue» + «facts» es del orden de milisegundos por muestra en GPU consumer, pero no es un dato del autor.
- **Restricción específica**: los años en los hechos deben desplazarse de modo que el último evento quede en 2025, como en el entrenamiento (función `shift_years` en el código del proyecto).

## Comparativa con modelos similares

| Aspecto | upheld-modernbert | Amazon Nova 2 Lite (prompt, sin entrenamiento) | TF-IDF + regresión logística |
|---|---|---|---|
| Tipo | Encoder fine-tuned | LLM generalista con prompt | Línea base lineal |
| Parámetros | 149 M | No disponible | No disponible |
| Contexto | Ventana del backbone ModernBERT-base (no confirmada en el model card) | No disponible | N/A |
| QWK (test) | 0,380 (0,343 a 0,410) | No disponible | 0,270 (0,232 a 0,314) |
| Macro-F1 | 0,392 | No disponible | 0,326 |
| AUC (upheld o no) | 0,726 | 0,550 (sobre 1.000 issues) | 0,657 |
| Licencia | Apache-2.0 | Propietaria del proveedor | No disponible |
| Disponibilidad | Hugging Face, safetensors | API del proveedor | Reimplementable en local |

No se dispone de otros modelos comparables publicados para esta tarea concreta (predicción de niveles de dictamen del Housing Ombudsman británico) en la información proporcionada. El modelo hermano `upheld-story-modernbert` cubre el caso de texto escrito por el inquilino, no el de texto en formato informe.

## Limitaciones y advertencias

- **No es asesoramiento legal**: el propio autor lo advierte. Muchas predicciones individuales son incorrectas; las probabilidades deben usarse como guía, no como decisión.
- **Clase severa muy poco reconocida**: solo detectó 2 de 28 casos de «severe maladministration» en validación. Una probabilidad baja de esta clase no implica que el caso no sea grave.
- **Punto débil en gestión de quejas**: AUC en validación de 0,64 frente a 0,74 en reparaciones, humedades y moho.
- **Datos sesgados por selección**: el modelo aprende de casos que llegaron al Ombudsman; la mayoría de reclamaciones nunca llegan, por lo que el comportamiento fuera de ese subconjunto puede diferir.
- **Dependencia del formato de entrada**: está entrenado con hechos tal como los describe el informe del Ombudsman. Para texto redactado por el inquilino se recomienda `upheld-story-modernbert`.
- **Requisito de preprocesado**: los años en los hechos deben desplazarse de forma que el último evento quede en 2025 (función `shift_years` del código del proyecto). Sin este ajuste, la entrada queda fuera de la distribución de entrenamiento.
- **Idioma**: solo inglés; el dominio legal británico de vivienda social. El uso con textos en otros idiomas o con otra terminología jurídica no está validado.
- **Licencia**: Apache-2.0, permisiva para uso comercial; el código y el modelo pueden redistribuirse con atribución. No se imponen restricciones adicionales de uso comercial documentadas.
- **Metadatos de la ficha**: el autor etiqueta con `housing`, `legal` y `uk` pero la evaluación no cubre otras jurisdicciones ni otros tipos de disputa.
- **Frescura de los datos**: el entrenamiento cubre resoluciones de 2023-2025; los criterios del Ombudsman pueden cambiar con el tiempo, por lo que el modelo puede degradar en distribuciones futuras. La evaluación temporal de 2026 mitiga, pero no elimina, este riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samaddmirzaa/upheld-modernbert
- Modelo hermano para texto del inquilino: https://huggingface.co/samaddmirzaa/upheld-story-modernbert
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Housing Ombudsman (fuente de los datos de entrenamiento): no se incluye URL en la información proporcionada; búsqueda web recomendada por el nombre del organismo
