# Prince223889/meddroid-v9-gold-anchored-GGUF

## Resumen

MedDroid-v9 Gold-Anchored (GGUF Q4_K_M) es una cuantizacion GGUF de un ajuste fino de MedDroid-v9, a su vez derivado de google/medgemma-4b-it mediante LoRA. Lo publica el usuario Prince223889 en Hugging Face y pertenece a la tarea "Second Opinion" del hackathon MedDroid-v9: aportar una segunda opinion estructurada (diagnostico diferencial con codigos ICD-10-CM y valoracion de un diagnostico de trabajo) a un medico cualificado. No es un dispositivo medico ni esta pensado para uso con pacientes.

Su rasgo distintivo es el anclaje de los datos de entrenamiento: en lugar de entrenar al modelo sobre sus propias respuestas, las respuestas objetivo se generaron a partir del diagnostico confirmado publicado y del razonamiento diferencial de los autores de los casos (MedCaseReasoning), no de una prediccion del modelo. El resultado es un modelo conversacional de unos 3.880 millones de parametros (3,88 B), con ventana de contexto declarada de 1.600 tokens en el flujo de evaluacion, orientado a despliegue offline y en ingles.

Es relevante como ejemplo metodologico mas que por su rendimiento bruto: el autor compara de forma pareada el ajuste contra el modelo base en el mismo arnes de evaluacion y documenta tanto mejoras (problemas de formato reducidos del 32,9 % al 4,3 %) como regresiones (respuestas truncadas por limite de tokens: 48 de 140 frente a 20 en el modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/medgemma-4b-it (familia Gemma); detalles de capas y cabezas no disponibles |
| Parametros totales | 3.880.263.168 (~3,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.600 tokens segun el limite de tokens del arnes de evaluacion citado; no se especifica la ventana nativa del modelo base |
| Tipos de cuantizacion | GGUF Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles |
| Licencia | Otras: Health AI Developer Foundations Terms of Use y Prohibited Use Policy (modelo derivado de HAI-DEF); adiciones de MedDroid restringidas a investigacion y uso no comercial |
| Formato de pesos | GGUF (meddroid-v9-gold-anchored.Q4_K_M.gguf, 2,49 GB) |

Datos adicionales del repositorio: tamano del repo 2,5 GB, 0 descargas, 0 likes, creado y actualizado el 29 de diciembre de 2026. SHA-256 del fichero: `c401881700cf9f58d3f3fdc42dd3caf0d481a7c12fb086a30a97680fc67dbbe1`.

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it y se afina sobre el LoRA existente de MedDroid-v9 (r=8, alpha=16), continuando ese ajuste con Unsloth sobre una GPU Kaggle T4 durante 2 epocas, tasa de aprendizaje 4e-05, planificador coseno y perdida calculada unicamente sobre los tokens de respuesta. El entrenamiento completo fueron 66 pasos sobre 262 ejemplos y 20,1 minutos, con una perdida final de 0,5356.

Los datos de entrenamiento son 262 ejemplos del split de entrenamiento de MedCaseReasoning, sin casos de validacion ni de test (se comprobo que no hubiera solapamiento de PMCID). El proceso de generacion de objetivos fue: MedDroid-v9 (en local, sin API en la nube) reescribio cada caso en el JSON de Second Opinion viendo el diagnostico confirmado y el razonamiento de los autores, mientras que el estudiante solo ve el caso. Se conservaron unicamente los objetivos que, comprobados por codigo, colocaban el diagnostico confirmado en primera posicion, incluian al menos 3 posibilidades distintas con codigos ICD-10-CM validos tomados de la tabla oficial y coherentes con el nombre de la enfermedad, copiaban los hechos del caso (todos los numeros presentes), no repetian texto del prompt, cabian con holgura bajo el limite de 1.600 tokens y pasaban la funcion oficial `validate()`.

Distribucion de tipos de ejemplo: `dx_wd_wrong` 48, `qt` 86, `dx_none` 88, `dx_wd_correct` 40. Cada caso aparece sin diagnostico de trabajo y con un diagnostico de trabajo correcto o incorrecto pero plausible. El autor documenta una debilidad conocida: en 76 de las 86 preguntas/respuestas de tipo `qt` el profesor dio los mismos efectos a todas las preguntas, lo que sospecha que contribuye a los cortes de respuesta; una ejecucion posterior que elimino esos objetivos sin reemplazarlos fue peor (10 de 12 respuestas de comprobacion rapida cortadas), por lo que se conserva esta version. No se mencionan RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con estructura JSON de "segunda opinion" sobre un caso clinico.
- Diagnostico diferencial: propone varias posibilidades ordenadas con codigos ICD-10-CMcoherentes con el nombre de la condicion.
- Valoracion de un diagnostico de trabajo: etiqueta `supported` / `not supported`.
- Copia fiel de hechos numericos del caso a la respuesta (restriccion impuesta durante el filtrado de datos).
- Incluye costes en rupias indias, segun lo exige el prompt de Second Opinion (aproximados y no validos para otros paises).
- Capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision o audio: no disponibles en la informacion proporcionada.
- Multilenguaje: no; solo ingles.

## Casos de uso

- Segunda opinion estructural en consulta especializada: un medico introduce un caso en el prompt de Second Opinion y obtiene un JSON con diagnostico diferencial ordenado y codigos ICD-10-CM, gracias a que los objetivos se anclaron en el diagnostico confirmado publicado.
- Revision de un diagnostico de trabajo dudoso: el modelo reduce el soporte a diagnosticos de trabajo erroneos (24/40 frente a 39/40 del modelo base), por lo que sirve como filtro inicial para que el clinico reevalue hipotesis plausibles pero incorrectas.
- Formacion clinica y simulacion de casos: los ejemplos de entrenamiento cubren casos con y sin diagnostico de trabajo, correcto o incorrecto, lo que permite practicar la evaluacion critica de hipotesis.
- Investigacion sobre anclaje de datos: es un caso de estudio reproducible de ajuste fino donde el profesor ve la clave de respuestas y el estudiante no, con filtrado automatico de calidad por codigo.
- Evaluacion de modelos medicos en entornos offline: el GGUF Q4_K_M (2,49 GB) se ejecuta en local sin API en la nube, util para pilotos con requisitos de confidencialidad.
- Documentacion normativa de limitaciones: el arnes de evaluacion y las reglas de decision previas a la ejecucion pueden reutilizarse como plantilla en proyectos que requieran trazabilidad de por que se conserva una version de modelo.
- Integracion en flujos de acceso a datos estructurados medicos: la salida JSON con codigos ICD-10-CM validados contra la tabla oficial facilita su consumo por sistemas de codificacion, siempre con revision humana.

## Benchmarks y rendimiento

Evaluacion con el arnes oficial `meddroid_eval.py`, mismos prompts y ajustes de llama.cpp para ambos modelos. Conjunto principal: 140 casos (120 de validacion y 20 de test iniciales). Puntuacion por coincidencia de palabras (aproximada; el juicio final es revisado por medicos sobre casos ocultos).

| Metrica | MedDroid-v9 | Este modelo |
|---|---|---|
| Problemas de formato | 46 (32,9 %) | 6 (4,3 %) |
| Top-1 | 29 (20,7 %) | 32 (22,9 %) |
| Top-3 | 48 (34,3 %) | 48 (34,3 %) |
| Top-5 | 50 (35,7 %) | 49 (35,0 %) |
| Respuestas cortadas por limite de tokens | 20 | 48 |
| Segundos por caso (T4) | 31,7 | 25,5 |

Prueba de McNemar exacta (emparejada): top-5 `{"only_v9": 7, "only_ours": 6, "p": 1.0}`; formato correcto `{"only_v9": 3, "only_ours": 43, "p": 0.0}`.

Prueba de diagnostico de trabajo (40 incorrectos y 40 correctos sobre casos de validacion; el incorrecto es el segundo candidato de MedDroid-v9, por lo que es plausible):

| Metrica | MedDroid-v9 | Este modelo |
|---|---|---|
| Diagnostico de trabajo erroneo juzgado "supported" | 39/40 | 24/40 |
| Diagnostico de trabajo erroneo clasificado primero | 40/40 | 36/40 |
| Diagnostico de trabajo correcto juzgado "not supported" | 3/40 | 11/40 |

Excluyendo las respuestas cortadas (el arnes cuenta el veredicto de una respuesta cortada como "not supported"):

| Metrica | MedDroid-v9 | Este modelo |
|---|---|---|
| Diagnostico de trabajo erroneo juzgado "supported" | 39/39 | 21/31 |
| Diagnostico de trabajo correcto juzgado "not supported" | 0/35 | 7/31 |

Regla de decision fijada antes de la ejecucion (mantener si hay menos problemas de formato, se conserva el top-5 y se reduce el soporte a diagnosticos erroneos): KEEP. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa 2,49 GB, por lo que se necesitan aproximadamente 3 GB de VRAM para los pesos mas el overhead de la ventana de contexto (1.600 tokens).
- GPU recomendadas para despliegue: cualquier GPU con 4 GB o mas de VRAM; el propio autor ejecuto la evaluacion en una Kaggle T4.
- Compatibilidad con GPU de consumo: si, cabe holgadamente en tarjetas de 6-8 GB (por ejemplo, RTX 3060, RTX 4060), y probablemente tambien en tarjetas de 4 GB con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (ajustes usados en la evaluacion oficial); vLLM, Ollama, TGI u otros no estan documentados en la informacion disponible.
- Latencia y throughput estimados: 25,5 segundos por caso en una T4 con los ajustes del arnes y el limite de tokens de la evaluacion; no hay datos de throughput agregado.
- Precaucion operativa: 48 de 140 respuestas se cortaron con el limite de tokens del arnes, lo que sugiere que un limite de generacion bajo degrada el veredicto final de la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (140 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Gold-Anchored (este) | ~3,88 B | 1.600 tokens en el arnes | Top-1 22,9 %; Top-3 34,3 %; Top-5 35,0 %; formato OK 4,3 % de errores | HAI-DEF; anadidos MedDroid solo investigacion y no comercial | GGUF Q4_K_M en Hugging Face, 0 descargas |
| MedDroid-v9 (modelo base del ajuste) | ~3,88 B (derivado de medgemma-4b-it) | No disponible | Top-1 20,7 %; Top-3 34,3 %; Top-5 35,7 %; formato OK 67,1 % de errores | MedDroid: investigacion y no comercial | Disponible como CryptoGod97/meddroid-v9 (formato de pesos no disponible en esta informacion) |
| google/medgemma-4b-it | ~4 B | No disponible en esta informacion | No evaluado en este arnes; es el modelo de partida | Health AI Developer Foundations Terms of Use y Prohibited Use Policy | Disponible en Hugging Face |
| MedCaseReasoning | No aplica (conjunto de datos) | No aplica | No aplica | MIT (zou-lab) | Disponible como conjunto de datos de entrenamiento citado |

## Limitaciones y advertencias

- 48 de 140 respuestas (34 %) se cortan por el limite de tokens del arnes, frente a 20 en MedDroid-v9; un corte pierde el final de la respuesta y hace que el veredicto se cuente como "not supported".
- Rechaza indebidamente diagnosticos de trabajo correctos: 11/40 en la muestra completa y 7/31 entre las respuestas no cortadas (0/35 en MedDroid-v9).
- Muestras pequenas, puntuacion automatica por coincidencia de palabras y casos publicados en ingles; ningun clinico ha revisado los datos de entrenamiento ni las salidas.
- Los codigos ICD-10-CM se comprobaron por codigo contra la tabla oficial y su coincidencia con el nombre de la condicion, pero no fueron validados por un clinico.
- Se eliminaron de las respuestas de entrenamiento las advertencias que indicaban al medico detenerse o evitar algo, porque no se pueden comprobar por codigo; esto supone un riesgo de seguridad en uso clinico.
- Las respuestas de entrenamiento fueron generadas por un modelo de 4 B con la clave de respuestas visible y pueden contener contenido erroneo o debil.
- Los costes incluidos estan en rupias indias segun el prompt de Second Opinion; son aproximados y no son validos para otros paises.
- Debilidad conocida en los datos: en 76 de 86 objetivos de tipo pregunta el profesor asigno los mismos efectos a todas las preguntas, posible causa de los cortes de respuesta.
- Solo ingles; no hay soporte multilingue.
- Licencia: derivado de HAI-DEF (`google/medgemma-4b-it`), sujeto a los Health AI Developer Foundations Terms of Use y a la Prohibited Use Policy; los anadidos de MedDroid restringen el uso a investigacion y fines no comerciales. Datos de MedCaseReasoning bajo MIT.
- No es un dispositivo medico, no es un diagnostico y no debe usarse con pacientes; solo como apoyo a la decision de un medico cualificado y como segunda opinion ponderable, nunca como veredicto.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Prince223889/meddroid-v9-gold-anchored-GGUF
- Modelo base del ajuste: https://huggingface.co/CryptoGod97/meddroid-v9
- Modelo de partida: google/medgemma-4b-it (Hugging Face)
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Conjunto de datos citado: MedCaseReasoning (zou-lab, licencia MIT); no se proporciono URL en la informacion disponible
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada
