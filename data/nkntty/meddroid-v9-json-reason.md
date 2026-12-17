# nkntty/meddroid-v9-json-reason

## Resumen

MedDroid-v9-json-reason es un ajuste fino mediante LoRA del modelo MedDroid-v9 (a su vez un fine-tune de google/medgemma-4b-it), distribuido como cuantizacion GGUF Q4_K_M de aproximadamente 2,5 GB y desarrollado por el usuario nkntty. El modelo esta disenado para el escenario de "segunda opinion" medico: recibe un caso clinico junto con el diagnostico de trabajo de un facultativo y devuelve dos respuestas JSON estructuradas, una con un diagnostico diferencial ordenado con codigos ICD-10, hechos verificables y banderas rojas, y otra con las preguntas y pruebas que cambiarian el orden del diferencial.

La relevancia del modelo radica en que fuerza una salida estructurada y verificable en lugar de texto libre: los codigos ICD-10 se validan contra la tabla ICD-10-CM, los hechos deben aparecer literalmente en el texto del caso y se exige una comprobacion explicita de anclaje cognitivo respecto al diagnostico del medico. Con 3.880.263.168 parametros totales y licencia Health AI Developer Foundations (uso de investigacion y no comercial), esta pensado como herramienta de apoyo a la decision para personal sanitario cualificado, no como sistema diagnostico autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/medgemma-4b-it) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it, un modelo multimodal de la familia Gemma de Google orientado al ambito sanitario, y sobre el se aplico un ajuste fino LoRA en dos etapas mediante Unsloth y TRL SFT, con la perdida calculada unicamente sobre las respuestas. La etapa 1 se entreno con 1422 ejemplos durante 2 epocas y tasa de aprendizaje 1e-4; la etapa 2 con 3700 ejemplos, 1 epoca y tasa 5e-5, continuando desde el adaptador de la etapa 1. El resultado se exporto como GGUF Q4_K_M.

Los datos de entrenamiento provienen exclusivamente del split de train de MedCaseReasoning (zou-lab, licencia MIT, informes de casos de acceso abierto de PMC); no se usaron los splits de validacion ni de test. En la etapa 1 los objetivos JSON se generaron offline con el propio MedDroid-v9 usando el diagnostico publicado como pista solo en el momento de la generacion, y despues se verificaron y repararon por codigo: los hechos deben aparecer en el caso, los codigos ICD-10 se validan contra la tabla ICD-10-CM, y las banderas rojas y preguntas se filtran. La etapa 2 anade razonamiento diagnostico publicado de otros casos de train (caso -> razonamiento -> diagnostico confirmado), mezclado con una repeticion de los pares JSON de la etapa 1. No se utilizaron APIs en la nube ni registros reales de pacientes.

## Capacidades

- Generacion de texto en ingles con salida JSON estructurada en dos bloques: diferencial ordenado con codigos ICD-10, hechos y banderas rojas, y preguntas y pruebas adicionales.
- Razonamiento diagnostico diferencial a partir de texto de caso clinico.
- Verificacion de anclaje cognitivo respecto al diagnostico de trabajo del medico.
- Emision de banderas rojas clinicas y de pruebas diagnosticas sugeridas.
- Codificacion ICD-10 con validacion contra la tabla ICD-10-CM.
- Capacidad conversacional (tag conversational en el Hub).
- Capacidad multimodal heredada de MedGemma-4B-it (no documentada explicitamente en la model card de este fine-tune).
- Soporte de tool calling, agentes y modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Segunda opinion clinica en consulta: el facultativo introduce el caso y su diagnostico de trabajo y el modelo devuelve un diferencial ordenado con codigos ICD-10 y banderas rojas, util como lista de comprobacion antes de cerrar el diagnostico.
- Revision de sesgos de anclaje: la salida incluye una comprobacion explicita de anclaje respecto al diagnostico del medico, lo que permite auditar casos donde el clinico podria estar pasando por alto alternativas.
- Generacion de preguntas de anamnesis: el segundo bloque JSON enumera las preguntas que cambiarian el orden del diferencial, aprovechable como guia estructurada para entrevistas clinicas.
- Planificacion de pruebas diagnosticas: el modelo sugiere que pruebas merece la pena solicitar (media de 6,5 pruebas por caso en la evaluacion), util para protocolos de estudio de pacientes complejos.
- Triage documental en entornos de investigacion: al forzar hechos verificables y codigos ICD-10 validos, la salida es procesable por codigo para construir bases de datos de casos estructurados.
- Despliegue offline en entornos con restricciones de conectividad: al estar en GGUF Q4_K_M de 2,5 GB, puede ejecutarse en local sin enviar datos clinicos a servicios externos, lo que encaja con requisitos de privacidad.
- Formacion medica: uso como herramienta de apoyo en simulaciones de casos para mostrar diferenciales razonados y banderas rojas, siempre bajo supervision de un tutor.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre 200 casos de validacion de MedCaseReasoning, con el mismo conjunto para ambos modelos (coincidencia por palabras aproximada; la puntuacion real es revisada por medicos):

| Metrica | MedDroid-v9 base | Este modelo |
|---|---|---|
| Casos | 200 | 200 |
| Problemas de formato % | 42,5 | 2,0 |
| Top-1 % (coincidencia oficial por palabras) | 18,5 | 23,0 |
| Top-3 % | 27,5 | 32,0 |
| Top-5 % | 29,5 | 34,5 |
| Top-1 % (coincidencia estricta) | 18,5 | 24,0 |
| Top-5 % (coincidencia estricta) | 28,5 | 34,0 |
| Codigos ICD-10 bien formados % | 90,5 | 98,0 |
| Casos con al menos 1 bandera roja % | 65,5 | 98,5 |
| Comprobacion de anclaje presente % | 78,5 | 98,5 |
| Media de banderas rojas por caso | 1,4 | 1,4 |
| Media de preguntas por caso | 3,0 | 2,8 |
| Media de pruebas por caso | 5,9 | 6,5 |
| Media de segundos por caso | 28,4 | 16,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 2,5 GB, por lo que la huella de pesos ronda ese tamano; con overhead de contexto y runtime se puede estimar un uso total en torno a 3-4 GB de VRAM.
- GPU recomendadas: no hay recomendaciones publicadas por el autor; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia poder cargarlo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas (por ejemplo, RTX 3050 8 GB, RTX 4060, RTX 4090), aunque no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: al ser GGUF, es compatible con llama.cpp, Ollama y otros runtimes GGUF; no hay datos de vLLM o TGI para este artefacto.
- Latencia y throughput: la evaluacion del autor reporta una media de 16,9 segundos por caso (frente a 28,4 del modelo base), sin especificar el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9-json-reason | 3,88 mil millones | No disponible | Top-1 23,0 % en 200 casos de validacion MedCaseReasoning | Health AI Developer Foundations (no comercial) | GGUF en Hugging Face |
| MedDroid-v9 (base) | No disponible | No disponible | Top-1 18,5 % en el mismo conjunto | No disponible | Hugging Face (CryptoGod97/meddroid-v9) |
| google/medgemma-4b-it | Aproximadamente 4 mil millones | No disponible | No disponible en la informacion proporcionada | Health AI Developer Foundations | Hugging Face (google/medgemma-4b-it) |

No se dispone de datos de otros modelos medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Herramienta de apoyo a la decision para un medico cualificado; explicitamente no es un sistema de diagnostico.
- Licencia Health AI Developer Foundations: restringida a investigacion y uso no comercial segun la model card; revisar los terminos de Google antes de cualquier uso en produccion.
- Solo ingles: no hay soporte multilingue documentado.
- La evaluacion se basa en coincidencia aproximada por palabras sobre 200 casos, con puntuacion real pendiente de revision medica; los porcentajes de acierto top-1 (23 %) son bajos y no deben interpretarse como fiabilidad diagnostica.
- Riesgo de alucinacion: aunque el entrenamiento filtra hechos y valida codigos ICD-10, el modelo puede generar contenido no verificado; la model card no documenta tasas de alucinacion especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto no documentada, lo que limita la planificacion de casos clinicos extensos.
- Entrenado solo con informes de casos de acceso abierto de PMC (MedCaseReasoning train), lo que puede sesgar la distribucion hacia ese tipo de literatura.
- Unica cuantizacion publicada (Q4_K_M); no hay variantes de mayor o menor precision en el repo.
- El repo tiene 482 descargas y 0 likes, con muy poca validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-reason
- Modelo base MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9
- Modelo base original MedGemma-4B-it: https://huggingface.co/google/medgemma-4b-it
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
