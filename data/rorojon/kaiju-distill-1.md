# RoRoJon/kaiju-distill-1

## Resumen

kaiju-distill-1 es un modelo de clasificación de texto en ingles desarrollado por RoRoJon, orientado a una unica tarea: estimar la probabilidad de que una presentacion corporativa estadounidense (SEC Form 8-K) revele una sorpresa negativa grave para la empresa (fraude, ciberataque, quiebra, impago, reformulacion de cuentas, investigacion gubernamental, cancelacion de un acuerdo, deterioro contable importante o retirada de producto). No genera texto: devuelve una probabilidad por documento.

Tecnicamente es un ajuste fino de Laya (`typed-decisions`), un modelo de decision basado en ModernBERT-large con 421 millones de parametros, destilado a partir de las respuestas de un modelo mucho mayor, mammoth-1 (27B). El resultado es un clasificador compacto que cabe en una GPU de portatil de 6 GB y que procesa un dia completo de 300 presentaciones en unos 13 segundos.

Su relevancia es practica: demuestra un patron de destilacion de etiquetas generadas por un modelo grande hacia un encoder pequeno para una tarea de dominio muy concreto (finanzas regulatorias), con un objetivo de ranking dentro del dia y no solo de clasificacion binaria. Es un modelo de nicho, sin descargas ni traccion publica en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder, modelo de decision `typed-decisions` de Laya); sin generacion de texto |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada de entrenamiento son los primeros 2.500 caracteres del documento) |
| Tipos de cuantizacion | no disponible (la model card solo menciona fp16 para el servicio) |
| Idiomas soportados | ingles |
| Licencia | MIT para los cambios en los pesos; el modelo base mantiene su licencia (mit-and-apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `typed-decisions` de Laya (revision `ed6524f5`), un encoder ModernBERT-large de 421M parametros especializado en decisiones tipadas con salida de probabilidad. Sobre esa base se aplico destilacion desde mammoth-1 (27B): el profesor respondio a la misma pregunta sobre 53.241 presentaciones 8-K, y el alumno se entreno para reproducir esas probabilidades como objetivos suaves (entropia cruzada binaria con temperatura 2.0) mas una perdida de ranking intra-dia (ListNet, peso 0.5). El split fue de 48.031 documentos para entrenamiento y 5.210 para validacion (15 dias reservados).

El entrenamiento se ejecuto en una A100 de 40 GB en Google Colab, 2 epocas, 3.416 pasos en 3.224 segundos y un pico de memoria de 13,8 GiB; se conservo la epoca con mejor acuerdo con el profesor en los dias de validacion. La innovacion destacable no es arquitectonica sino metodologica: combinar destilacion de probabilidades con una perdida de orden dentro del dia, de modo que el modelo aprende no solo el nivel del profesor sino su orden relativo, que es lo que la aplicacion final necesita.

## Capacidades

- Clasificacion binaria con salida de probabilidad sobre una pregunta fija relativa a sorpresas negativas graves en presentaciones 8-K.
- Ranking de documentos dentro de un mismo dia segun la probabilidad estimada.
- Procesamiento de texto financiero regulatorio en ingles (item text de formularios 8-K, con eliminacion previa de la portada).
- Inferencia en CPU o GPU mediante el paquete `laya` y servicio HTTP mediante `laya-serve`.
- Ejecucion en fp16 con un consumo de unos 2 GB de VRAM (1.988 MiB medidos).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No genera texto: es exclusivamente un cabezal de decision.

## Casos de uso

- Priorizacion de noticias regulatorias: dado un lote diario de presentaciones 8-K, ordenar por probabilidad de sorpresa negativa para que el analista lea primero lo relevante; es el uso para el que fue entrenado y el que la herramienta Kaiju implementa.
- Monitorizacion de cartera: ejecutar el modelo sobre las presentaciones de las empresas en cartera y generar alertas cuando la probabilidad supere un umbral validado con ejemplos propios.
- Filtrado en pipelines de datos financieros: descartar o marcar documentos antes de pasarlos a un modelo mayor, reduciendo coste de inferencia en el resto del pipeline.
- Investigacion academica sobre eventos corporativos: usar la probabilidad como variable continua para estudios de reaccion de mercado a sorpresas negativas, con la cautela de que no esta calibrada.
- Prototipado rapido en entornos con hardware limitado: desplegar en una GPU de 6 GB o en CPU para validar una hipotesis de producto antes de invertir en un modelo mayor.
- Servicio interno de triaje via HTTP: montar `laya-serve` con `LAYA_CHECKPOINT_DIR` apuntando al checkpoint y exponer la probabilidad a otras aplicaciones internas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a los cuatro criterios de aceptacion definidos antes del entrenamiento, no a benchmarks estandar de la comunidad.

| Prueba | Metrica | kaiju-distill-1 | Laya sin ajustar |
|---|---|---|---|
| A. Acuerdo con el profesor (15 dias reservados) | Correlacion de Spearman | 0,923 | 0,449 |
| A. Acuerdo con el profesor | Misma primera empresa | 10 de 15 dias | 2 de 15 dias |
| B. Dias tranquilos (60 dias) | Primera presentacion claramente grave, juez Claude | 41 de 60 | 22 de 60 |
| B. Dias tranquilos (60 dias) | Primera presentacion claramente grave, juez Gemini | 41 de 60 | 25 de 60 |
| C. Eventos reales (35 eventos) | Mean reciprocal rank | 0,339 | 0,188 |
| D. Portatil (dia de 300 presentaciones) | Tiempo / memoria | 298 documentos en 13,3 s, pico 2,37 GiB | no disponible |

Significacion reportada: McNemar unilateral p = 1,0e-5 y 7e-5 en la prueba B; p = 9e-5 exacta unilateral en la prueba C.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 2 GB en fp16 (1.988 MiB medidos en el servicio con `LAYA_HALF=1`); pico de 2,37 GiB procesando un dia de 298 presentaciones.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas; el autor cita una RTX 3060 de 6 GB como referencia. Para entrenamiento, A100 de 40 GB.
- Cabe en GPU consumer: si, en RTX 3060 y superiores; tambien funciona en CPU.
- Opciones de despliegue: paquete `laya` (version 0.3.4) para uso en Python y `laya-serve` para servicio HTTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 298 presentaciones en 13,3 segundos en una RTX 3060 de 6 GB, ejecutandose junto a otro modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kaiju-distill-1 | 421M | no disponible (entrada de 2.500 caracteres) | Clasificacion 8-K, pregunta unica | MIT sobre los cambios; base mit-and-apache-2.0 | Hugging Face, 0 descargas |
| Laya (`typed-decisions`) | 421M | no disponible | Decisiones tipadas genericas | no disponible en la informacion | Hugging Face (convaiinnovations/laya) |
| mammoth-1 (profesor) | 27B | no disponible | Generacion y juicio general | no disponible en la informacion | Hugging Face (baselabs/mammoth-1) |

No se dispone de informacion sobre otros clasificadores financieros comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Una sola pregunta y un solo tipo de documento: solo fue entrenado con formularios 8-K estadounidenses y con la pregunta concreta descrita; en otro texto o con otras preguntas su comportamiento es el de Laya con una deriva de magnitud desconocida.
- Aprendio el juicio de un modelo, no de personas: las etiquetas provienen de mammoth-1 y las pruebas B y C se evaluaron con listas de eventos selladas y con otros modelos; ningun humano etiqueto los datos de entrenamiento.
- Las probabilidades no estan calibradas: no debe interpretarse 0,7 como "70% de probabilidad" ni fijarse un umbral sin validarlo con ejemplos propios.
- Ordena, no decide: en Kaiju la mayoria de las lineas diarias provienen de reglas, y los codigos de shock quedan exentos del limite de rareza; los casos obvios no dependen solo del modelo.
- Solo ingles.
- Campo obsoleto: el bloque `training` de `rl_agent_config.json` se hereda del entrenamiento de Laya (7.313 actualizaciones, 1,96 horas); el entrenamiento real de este modelo esta en el bloque `distill`.
- Sin traccion publica: 0 descargas y 0 likes en el momento de la ficha, lo que limita la validacion independiente.
- Licencia: los cambios en los pesos son MIT, pero el modelo base conserva su licencia propia; conviene revisar el archivo LICENSE antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoRoJon/kaiju-distill-1
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Modelo profesor mammoth-1: https://huggingface.co/baselabs/mammoth-1
- Servicio HTTP laya-serve: https://github.com/ElRroRo/laya-serve
