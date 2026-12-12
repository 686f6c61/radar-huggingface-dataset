# Sapnil/citeaudit-nli

## Resumen

CiteAudit-nli es un clasificador de inferencia de lenguaje natural (NLI) afinado para una tarea muy concreta: determinar si una cita en un articulo biomedico representa fielmente el articulo citado. Lo desarrolla Sapnil Patel como la mitad clasificadora del sistema CiteAudit, cuyo otro componente es un reranker que localiza las frases mas relevantes del articulo citado. El modelo parte de MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli y se afina sobre las 2141 citas de entrenamiento del dataset Citation-Integrity (Sarol et al., 2024).

La relevancia es practica: la integridad de las citas cientificas es un problema documentado y dificil de auditar a escala. Este checkpoint convierte la verificacion de citas en una tarea de clasificacion de tres clases (ACCURATE, NOT_ACCURATE, NOT ENOUGH INFO) ejecutable en hardware modesto, con 435 millones de parametros y pesos en safetensors.

No es un modelo generativo ni un asistente: es un clasificador de secuencias que recibe como premisa las frases de evidencia del articulo citado y como hipotesis la frase citante sin marcadores de cita. Su utilidad esta en el triaje previo a la revision humana, no en emitir veredictos automaticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large), cabeza de clasificacion NLI de 3 clases |
| Parametros totales | 435.064.835 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite de entrada; aproximadamente 12 frases de evidencia) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DeBERTa-v3-large (encoder transformer con disentangled attention y attention de contenido y posicion relativas) al que se le conserva la cabeza NLI original de tres salidas. Las etiquetas se reasignan: entailment pasa a ACCURATE, contradiction a NOT_ACCURATE y neutral a NOT ENOUGH INFO. Es decir, no se anade una cabeza nueva desde cero, sino que se reaprovecha el espacio de representacion aprendido en el modelo base multilingue de MoritzLaurer.

El afinamiento se realiza sobre las 2141 citas de entrenamiento del dataset Citation-Integrity (Sarol et al., 2024), con 3 epocas, learning rate 1e-5, batch efectivo de 8 y pesos de clase iguales a la raiz cuadrada de la frecuencia inversa. La epoca se selecciona sobre el conjunto de desarrollo. La entrada combina evidencia (premisa, frases del articulo citado ordenadas por relevancia, mejor primero) e hipotesis (frase citante sin marcadores de cita), truncando con `longest_first` a 512 tokens. No se documenta uso de RLHF ni DPO; es un afinamiento supervisado clasico.

## Capacidades

- Clasificacion de integridad de citas en tres clases: ACCURATE, NOT_ACCURATE y NOT ENOUGH INFO.
- Deteccion de citas que contradicen la fuente, que no estan respaldadas por ella, que la sobresimplifican, que la citan incorrectamente o que le atribuyen un punto que el articulo citado solo reporta de terceros.
- Deteccion de citas irrelevantes respecto a la afirmacion (clase NOT ENOUGH INFO).
- Inferencia de lenguaje natural generica en ingles, heredada del modelo base (entailment, contradiction, neutral).
- Integracion en pipeline completo mediante el paquete CiteAudit (`citeaudit check`), que combina este clasificador con un reranker de frases.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es un clasificador de secuencia fija.

## Casos de uso

- Auditoria de referencias en revision por pares: procesar por lotes las citas de un manuscrito biomedico y marcar como NOT_ACCURATE las que requieren revision humana antes de enviar el articulo.
- Control de calidad en revistas y editoriales: triaje automatico de citas en articulos aceptados para detectar atribuciones erroneas que hayan pasado la revision.
- Revision sistematica asistida: verificar que cada afirmacion de un articulo de revision esta respaldada por la fuente citada, reduciendo el trabajo manual de comprobacion.
- Deteccion de citation padding: identificar citas que no respaldan la afirmacion (NOT ENOUGH INFO) y que se incluyen solo para inflar el numero de referencias.
- Formacion en escritura cientifica: herramienta de feedback para estudiantes de posgrado que comprueba si sus citas representan fielmente los articulos que referencian.
- Investigacion sobre integridad cientifica: generar senales a escala sobre prevalencia de citas erroneas en corpus biomedicos, con el clasificador como primer filtro y revision humana posterior.
- Integracion en pipelines de gestion de referencias: conectar el modelo a un gestor bibliografico o a un repositorio institucional para alertar sobre citas dudosas al depositar un preprint.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de Citation-Integrity (606 citas, evidencia generada por el reranker de CiteAudit):

| Sistema | Accuracy | Macro-F1 | F1 de NOT_ACCURATE |
|---|---|---|---|
| Sarol et al. 2024 (MultiVerS, BM25 + MonoT5), reproduccion del autor | 0.584 | 0.524 | 0.426 |
| Este checkpoint (semilla 1 de 3, elegida en dev) | 0.662 | 0.546 | 0.394 |
| Misma receta, media de 3 semillas (3x coste de inferencia) | 0.691 | 0.577 | 0.442 |
| Este clasificador combinado con Claude Opus 5.5 mediante modelo aprendido (no incluido en el repo) | 0.711 | 0.671 | 0.530 |

La mejora de accuracy frente al sistema reproducido del paper es de +7,8 puntos (McNemar p = 0,002). La ganancia en macro-F1 no es estadisticamente significativa y en F1 de NOT_ACCURATE el checkpoint queda por debajo del paper. La variacion entre semillas de entrenamiento en macro-F1 de test es de aproximadamente ±0,02; esta semilla empató en dev y fue la mas debil de las tres en test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,8 GB para los pesos (435 M de parametros) mas activaciones; en fp16 alrededor de 0,9 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomienda A100, H100, L4 o RTX 4090. En CPU es viable para volumenes moderados dado el tamano del modelo.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers (pipeline text-classification), Text Embeddings Inference (el modelo declara compatibilidad con text-embeddings-inference), endpoints compatibles de Hugging Face, y el paquete CiteAudit para el pipeline completo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un encoder de 435 M de parametros con entradas de hasta 512 tokens, el coste por inferencia es bajo en GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CiteAudit-nli (este modelo) | 435 M | 512 tokens | Clasificacion de integridad de citas (NLI de 3 clases) | MIT | Hugging Face, 62 descargas |
| MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli (base) | 435 M | 512 tokens | NLI generico multilingue | MIT | Hugging Face, ampliamente usado |
| MultiVerS (Sarol et al., 2024) | no disponible en la informacion | no disponible | Verificacion de atribuciones cientificas | no disponible | Codigo del paper |
| DeBERTa-v3-large NLI estandar (sin afinamiento especifico) | 435 M | 512 tokens | NLI generico | MIT | Hugging Face |

La comparacion directa con MultiVerS solo esta disponible a traves de la reproduccion del autor (accuracy 0,584, macro-F1 0,524), no de cifras oficiales del paper original. No se dispone de datos de otros clasificadores especificos de integridad de citas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con 2141 citas de articulos biomedicos; puede no transferir a otros dominios (fisica, ciencias sociales, humanidades).
- Alrededor de un tercio de sus decisiones son erroneas segun el propio autor, y falla en mas de la mitad de las citas que tergiversan su fuente (F1 de NOT_ACCURATE de 0,394). Debe usarse para marcar citas a revision humana, nunca como veredicto.
- Solo procesa hasta 512 tokens de evidencia (unas 12 frases) y solo ve la frase citante, no el parrafo que la rodea; el contexto discursivo completo queda fuera del modelo.
- Solo ingles; no soporta otros idiomas.
- La ganancia en macro-F1 frente al sistema del paper no es estadisticamente significativa, y la variabilidad entre semillas (±0,02) implica que el resultado de un unico checkpoint no debe sobreinterpretarse.
- La mejora de rendimiento mediante combinacion con un modelo frontera (Claude Opus 5.5) requiere una API de pago y no esta incluida en el repositorio.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la exactitud de las clasificaciones.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de falsos negativos y falsos positivos sistematicos en la deteccion de citas erroneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapnil/citeaudit-nli
- Repositorio CiteAudit: https://github.com/SapnilPatel/CiteAudit
- Detalles de resultados: https://github.com/SapnilPatel/CiteAudit/blob/main/results/release_v1.md
- Resultados de la combinacion con modelo frontera: https://github.com/SapnilPatel/CiteAudit/blob/main/results/classification/frontier/combine.json
- Modelo base: https://huggingface.co/MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli
