# rex-clemens/alnair-mini

## Resumen

Alnair mini es un clasificador de intenciones de texto en frances desarrollado por rex-clemens dentro del ecosistema Sydra (asistente Alnair, en fase de pruebas). El modelo lee una frase en frances y determina a cual de ocho intenciones predefinidas corresponde: OUVRIR_PRODUIT, FACTURE, SITUATION_ARTISTE, PAUSE_MACHINE, ETAT_PROJETS, OUVRIR_APPAREILS, CONSIGNE_SECURITE e INCONNUE. Su funcion es, por tanto, enrutar peticiones de usuario hacia el flujo adecuado de un asistente conversacional de dominio cerrado.

Tecnicamente es un transformer encoder diminuto: 6 capas, 4 cabezas de atencion y anchura 128, con un total de 841 480 parametros. La tokenizacion opera byte a byte sobre UTF-8, lo que le permite tolerar faltas de ortografia y ausencia de acentos en la entrada. El entrenamiento se realizo durante 12 epocas sobre CPU convencional, sin GPU.

Su relevancia es acotada pero clara: demuestra que una tarea de clasificacion de intenciones con vocabulario controlado puede resolverse con menos de un millon de parametros, un modelo exportable a ONNX y ejecutable en navegador o Android. No es un modelo generativo ni compite en la liga de los LLM; es un componente de enrutamiento ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 6 capas, 4 cabezas de atencion, anchura 128 |
| Parametros totales | 841 480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch y ONNX sin cuantizacion declarada) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`alnair-mini.pt`) y ONNX (`alnair-mini.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 6 capas con 4 cabezas de atencion y dimension oculta de 128, sumando 841 480 parametros. La entrada se procesa a nivel de byte UTF-8, decision que le permite manejar texto sin normalizar: errores tipograficos, omision de acentos y variaciones ortograficas no rompen la clasificacion. La salida es una distribucion sobre ocho clases de intencion.

El entrenamiento consistio en 12 epocas sobre un procesador convencional, sin aceleracion por GPU, empleando el dataset sintetico `rex-clemens/alnair-intentions`. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO, algo esperable en un clasificador de este tamano. La metrica declarada es una precision del 97,3 % sobre frases nunca vistas, aunque no se especifica el tamano ni la construccion del conjunto de evaluacion.

## Capacidades

- Clasificacion de intenciones en frances sobre ocho clases cerradas: OUVRIR_PRODUIT, FACTURE, SITUATION_ARTISTE, PAUSE_MACHINE, ETAT_PROJETS, OUVRIR_APPAREILS, CONSIGNE_SECURITE e INCONNUE.
- Tolerancia a faltas de ortografia y ausencia de acentos gracias a la tokenizacion byte a byte.
- Ejecucion en navegador y en Android mediante el artefacto ONNX.
- Inferencia en CPU sin requisitos de GPU.
- No genera texto, no razona de forma multi-paso, no soporta tool calling ni function calling.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Capacidad multilingue limitada al frances; no se declara soporte de otros idiomas.

## Casos de uso

- Enrutamiento de peticiones en un asistente de dominio cerrado: el modelo recibe la frase del usuario y la asigna a una de las ocho intenciones para que el backend active el flujo correspondiente (por ejemplo, FACTURA deriva al modulo de facturacion).
- Clasificacion en el navegador: al exportarse a ONNX, puede ejecutarse del lado del cliente para preclasificar la intencion antes de enviar la peticion al servidor, reduciendo llamadas de red en el caso de intenciones triviales.
- Aplicacion movil Android: el artefacto ONNX permite integrar la clasificacion en una app sin depender de un servicio remoto, util para asistentes con conectividad intermitente.
- Filtrado de seguridad en un asistente: la clase CONSIGNE_SECURITE permite detectar peticiones relacionadas con instrucciones de seguridad y derivarlas a un canal especifico.
- Prototipado rapido de asistentes verticales: con menos de un millon de parametros y entrenamiento en CPU, sirve como base para validar un conjunto de intenciones antes de invertir en un modelo mayor.
- Deteccion de peticiones fuera de dominio: la clase INCONNUE permite descartar entradas que no encajan en el flujo del asistente y redirigirlas a un fallback o a un modelo generativo de mayor capacidad.
- Preetiquetado de datos: puede usarse para clasificar de forma masiva frases recogidas en produccion y generar candidatos a etiqueta que luego se revisen manualmente.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision (justesse) | 97,3 % | Frases nunca vistas (tamano no especificado) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento es la precision del 97,3 % declarada por el autor sobre un conjunto de evaluacion propio cuya construccion y tamano no se detallan.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier formato; con 841 480 parametros, los pesos en fp32 ocupan aproximadamente 3,4 MB y en fp16 unos 1,7 MB.
- GPU recomendadas: no requiere GPU; el autor entreno el modelo en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos moviles.
- Opciones de despliegue: ONNX Runtime (navegador y Android), PyTorch nativo, y exportacion a otros runtimes de inferencia si se convierte el artefacto ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia por peticion en CPU deberia ser de orden de milisegundos, pero no se aporta medicion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, los clasificadores de intenciones basados en modelos tipo DistilBERT o MiniLM suelen manejar decenas de miles de parametros mas y requieren tokenizadores subword con vocabulario fijo, mientras que Alnair mini opta por tokenizacion byte a byte y un tamano mucho menor. No se dispone de cifras para establecer una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alnair mini | 841 480 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que los datos de entrenamiento son sinteticos; las frases reales dirigidas al asistente (privadas) aun no se han incorporado, por lo que el rendimiento en produccion puede diferir del 97,3 % declarado.
- El conjunto de evaluacion no esta documentado en tamano ni en metodo de construccion, lo que impide verificar la cifra de precision de forma independiente.
- Ambito de idioma restringido al frances; no se declara soporte de otros idiomas ni de mezcla de lenguas.
- Clasificador de dominio cerrado con ocho clases: cualquier intencion no contemplada caera en INCONNUE, sin capacidad de generalizacion semantica mas alla del vocabulario aprendido.
- No genera texto ni razona; no debe emplearse como sustituto de un LLM en tareas generativas.
- Riesgo de sesgo y de alucinacion no evaluado en la informacion disponible; al ser un clasificador, el riesgo principal es la clasificacion erronea, no la fabricacion de contenido.
- Licencia Apache 2.0, que permite uso comercial y modificacion con atribucion; no obstante, la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia y las condiciones de los datos sinteticos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rex-clemens/alnair-mini
- Demo en el navegador: https://huggingface.co/spaces/rex-clemens/alnair-mini
- Dataset de intenciones: https://huggingface.co/datasets/rex-clemens/alnair-intentions
