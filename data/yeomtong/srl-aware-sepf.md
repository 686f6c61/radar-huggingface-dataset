# yeomtong/SRL-aware-SEPF

## Resumen

SRL-aware-SEPF (Single-Sentence Inference Plugins) es un conjunto de cuatro plugins de inferencia listos para ejecutar que detectan senales de comunicacion a partir de una sola frase: sentimiento, emocion, cortesia y formalidad (SEPF). Lo desarrolla el usuario yeomtong y se distribuye bajo licencia Apache 2.0 en Hugging Face, con un repositorio de 1,8 GB que incluye checkpoints, scripts y notebooks autocontenidos.

Cada plugin se apoya en un predictor de etiquetado de roles semanticos (SRL) basado en BERT, que se descarga automaticamente en tiempo de ejecucion (aproximadamente 1 GB), y combina esa informacion con variantes de BERT mediante atencion por rol y fusion con compuerta (gated fusion). El modelo esta orientado exclusivamente al ingles y no es un modelo generativo general: es un conjunto de clasificadores especializados que ademas pueden producir, de forma opcional, una explicacion en lenguaje natural mediante una API compatible con OpenAI.

La relevancia actual radica en su enfoque de integrar estructura linguistica (roles semanticos) en tareas de analisis pragmatico y afectivo, algo poco habitual en clasificadores BERT estandar. No obstante, el proyecto es muy reciente (creado en julio de 2026), no registra descargas ni likes, y el checkpoint de cortesia presenta un problema reconocido por el autor, por lo que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT con atencion por rol SRL y fusion con compuerta (gated fusion); variante sin fusion por concatenacion para sentimiento |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (carpetas de plugins); el predictor SRL se descarga desde el Hub |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas. Por un lado, un predictor SRL independiente (`yeomtong/srl_bert_model`) que extrae marcos de roles semanticos (ARG0, ARG1, ARGM, PRED) de la frase de entrada. Por otro, cuatro clasificadores especificos que integran esa informacion SRL con representaciones de BERT. Segun la model card, se compararon seis configuraciones por tarea frente a lineas base de BERT estandar, y se selecciono la mejor variante para cada plugin: fusion con compuerta para emocion, cortesia y formalidad, y concatenacion sin fusion para sentimiento.

Cada plugin tiene una configuracion concreta: emocion usa atencion por rol SRL con fusion con compuerta y sin MLP sobre ARG1, ARGM y PRED, con 28 etiquetas de GoEmotions; sentimiento usa atencion por rol sin fusion y sin MLP sobre ARGM y PRED, con 4 etiquetas; cortesia emplea SRL direccional (ARG0 a ARG1) con fusion con compuerta y sin MLP, con una puntuacion de 0 a 4; y formalidad usa SRL direccional con fusion con compuerta y sin MLP, con salida binaria (1 = formal, 0 = informal). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Clasificacion de emociones en una frase con 28 etiquetas del conjunto GoEmotions.
- Clasificacion de sentimiento con 4 etiquetas y una puntuacion continua de -1 a +1.
- Deteccion de cortesia con una puntuacion de 0 a 4 (actualmente no fiable por un checkpoint incorrecto).
- Deteccion de formalidad con salida binaria y una puntuacion de 0 (informal) a 1 (formal).
- Extraccion y exposicion de marcos SRL (descripciones de roles semanticos) que sustentan cada prediccion.
- Generacion opcional de una justificacion en lenguaje natural mediante una API compatible con OpenAI (desactivada por defecto).
- Inferencia sobre una sola frase, con scripts y notebooks listos para ejecutar por tarea.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision o audio).

## Casos de uso

- Moderacion de comunidades en linea: el plugin de emocion y sentimiento permite clasificar mensajes individuales en tiempo real para detectar tono negativo o emociones de riesgo, aprovechando las 28 etiquetas de GoEmotions y la puntuacion continua de sentimiento.
- Analisis de atencion al cliente: el plugin de formalidad y el de cortesia (cuando se corrija el checkpoint) permiten auditar automaticamente la calidad y el registro de las respuestas de agentes o chatbots, asignando puntuaciones de 0 a 1 en formalidad y de 0 a 4 en cortesia.
- Investigacion en pragmatica computacional: los marcos SRL expuestos junto a cada prediccion permiten estudiar que roles semanticos (ARG0, ARG1, ARGM, PRED) correlacionan con emocion, cortesia o formalidad, algo util en linguistica computacional.
- Enriquecimiento de datasets para entrenamiento: el pipeline puede etiquetar corpus de frases en ingles con cuatro senales comunicativas de forma automatica, generando datos auxiliares para modelos mayores.
- Sistemas de reescritura de estilo: combinando la puntuacion de formalidad con la de cortesia se puede decidir si una frase requiere reformulacion antes de enviarse, por ejemplo en correos o comunicaciones corporativas.
- Explicabilidad en produccion: la funcion opcional de explicacion via API compatible con OpenAI convierte cada prediccion en una justificacion breve, util para revisiones humanas o auditorias de decisiones automatizadas.
- Filtrado previo en pipelines de analisis de opinion: el clasificador de sentimiento con 4 etiquetas sirve como primera etapa rapida antes de modelos mas costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,8 GB y el predictor SRL descargado pesa aproximadamente 1 GB, por lo que se espera que el conjunto quepa en GPU de consumo con varios GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que se recomienda GPU pero no es obligatoria.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de modelos basados en BERT, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: ejecucion directa con PyTorch mediante los scripts incluidos (`Emotion_single_sentence.py`, `Sentiment_single_sentence.py`, `Politeness_single_sentence.py`, `Formality_single_sentence.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SRL-aware-SEPF | Clasificadores BERT + SRL (4 tareas) | no disponible | no disponible | Ingles | Apache 2.0 | Hugging Face, 0 descargas |
| BERT base (linea base del propio autor) | Encoder generico | no disponible | no disponible | Multilingue/ingles segun variante | Apache 2.0 | Ampliamente disponible |
| Modelos GoEmotions estandar | Clasificador de emociones | no disponible | no disponible | Ingles | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint de cortesia subido actualmente no es el correcto, segun advierte el propio autor; no deben usarse las puntuaciones de cortesia hasta que se reemplace.
- El modelo solo soporta ingles, lo que limita su uso en entornos multilingues.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real frente a lineas base no puede verificarse con datos.
- Es un conjunto de clasificadores de una sola frase; no mantiene contexto conversacional ni razona sobre documentos largos.
- La generacion de explicaciones depende de una API externa compatible con OpenAI y esta desactivada por defecto; requiere credenciales y conexion de red.
- El proyecto es muy reciente y sin traccion (0 descargas, 0 likes), por lo que la madurez y el mantenimiento no estan contrastados.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones de los datasets subyacentes (por ejemplo GoEmotions) no detalladas en la informacion disponible.
- Riesgo de alucinacion: no aplica a la clasificacion, pero si a las explicaciones generadas por el LLM opcional, que pueden no reflejar fielmente la prediccion.

## Enlaces

- Hugging Face: https://huggingface.co/yeomtong/SRL-aware-SEPF
- Predictor SRL: https://huggingface.co/yeomtong/srl_bert_model
- Codigo de entrenamiento en GitHub: https://github.com/philz0918/SRL-gated-fusion-SEPF
