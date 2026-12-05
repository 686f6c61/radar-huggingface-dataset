# nyralabs/pii-token-classifier-de-en-code

## Resumen

pii-token-classifier-de-en-code es un clasificador de entidades a nivel de token (token classification) desarrollado por nyralabs para detectar datos personales (PII) en textos en alemán e inglés, con especial atención a documentos que mezclan prosa con código fuente, logs y documentación técnica. Es una versión ajustada (fine-tuning) del modelo `bardsai/eu-pii-anonimization-multilang`, que a su vez se basa en la arquitectura XLM-RoBERTa.

El problema que resuelve es muy concreto: los modelos generales de anonimización tienden a marcar como datos personales nombres de herramientas, identificadores de código y fechas técnicas cuando analizan repositorios, documentación o registros de aplicaciones. Este modelo corrige ese comportamiento manteniendo la capacidad de detectar nombres de personas reales.

Su relevancia radica en los flujos de trabajo de privacidad y cumplimiento normativo (RGPD) en entornos de desarrollo: anonimizar issues, commits, notas clínicas o chats antes de enviar texto a servicios de terceros. El modelo tiene 277.506.117 parámetros, pesos en safetensors, licencia Apache-2.0 y está optimizado para ejecutarse incluso en portátiles Apple Silicon sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa para token classification (pipeline token-classification) |
| Parametros totales | 277.506.117 |
| Parametros activos | no disponible (no es MoE; modelo denso) |
| Longitud de contexto | 512 tokens por ventana |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en fp; no hay cuantizaciones oficiales) |
| Idiomas soportados | aleman e ingles (evaluados); el modelo base declara 24 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un XLM-RoBERTa de 12 capas de encoder con una capa de clasificación de tokens sobre 34 tipos de entidad en formato BIO (`PERSON_NAME`, `POSTAL_ADDRESS`, `LOCATION`, `DATE_OF_BIRTH`, `EMAIL_ADDRESS`, `PHONE_NUMBER`, `HEALTH_DATA`, entre otros). El tokenizer y el esquema de etiquetas son idénticos a los del modelo base; solo se ajustaron los pesos.

El fine-tuning mantuvo congelados los embeddings y las 6 capas inferiores del encoder, entrenando las 6 capas superiores y la capa de clasificación. Se realizaron dos pasadas sobre unos 10.800 ejemplos cortos, con learning rate de 2e-5, batch size de 16 y longitud máxima de 320 tokens. El ajuste se centró en tres tipos: `PERSON_NAME`, `LOCATION` y `DATE_OF_BIRTH`.

Los datos de entrenamiento, sin datos personales reales, se componen de tres fuentes: (1) código y descripciones de paquetes Python de código abierto (unos 1,6 MB) etiquetados con las predicciones del modelo base, descartando las marcas que un segundo detector (`urchade/gliner_multi_pii-v1`) no confirmaba; (2) personas inventadas en frases alemanas e inglesas (notas clínicas, mensajes de chat, líneas de código y datos), 1.200 aisladas y 3.200 insertadas en medio de código y documentación; y (3) 8.000 frases alemanas del conjunto de entrenamiento de GermEval 2014, etiquetadas por personas, con corrección de las predicciones del modelo base que contradecían las etiquetas humanas.

## Capacidades

- Deteccion de nombres de personas (`PERSON_NAME`) en texto aleman e ingles, en prosa, notas clinicas, mensajes de chat y documentacion.
- Deteccion de nombres de personas insertados dentro de bloques de codigo, logs y documentacion tecnica, evitando falsos positivos sobre identificadores, nombres de herramientas y fechas tecnicas.
- Deteccion de `LOCATION` y `DATE_OF_BIRTH`, tipos incluidos en el ajuste fino.
- Salida en formato BIO con 34 tipos de entidad heredados del modelo base, aunque los tipos no objetivos del fine-tuning no fueron reentrenados ni evaluados.
- Complementariedad con reglas por expresiones regulares: en las mediciones publicadas, correos electronicos, numeros de telefono, IBAN y fechas de nacimiento numericas se detectaron con regex, no con el modelo.
- Funciona con la pipeline `token-classification` de transformers y con estrategia de agregacion `simple`.
- No genera texto, no razona, no ejecuta codigo y no tiene soporte de tool calling ni de agentes: es un modelo discriminativo de NER.

## Casos de uso

- Anonimizacion de repositorios y documentacion antes de compartirlos: puede procesar README, docstrings e issues de un proyecto y marcar solo nombres de personas reales, sin senalar nombres de librerias ni identificadores, lo que reduce el ruido de un pipeline de anonimizacion.
- Cumplimiento del RGPD en registros clinicos alemanes: sobre cartas clinicas sinteticas (GraSCCo) detecta la mayoria de nombres de pacientes y medicos con muy pocos falsos positivos, util como primera capa antes de revisión humana.
- Limpieza de logs de aplicaciones: al analizar logs que mezclan marcas de tiempo, identificadores de proceso y mensajes de usuario, el modelo se centra en nombres de personas y no en artefactos tecnicos.
- Anonimizacion de conversaciones de soporte tecnico: chats donde se combinan nombres de clientes con comandos, rutas y versiones de software; el modelo distingue ambos tipos de contenido.
- Preparacion de datos para entrenar modelos: permite depurar corpus de codigo o documentacion eliminando nombres de autores y contribuidores antes de publicar o entrenar con ellos.
- Ejecucion local en portatiles: con 1,2 GB de memoria tras la carga y unos 0,08 segundos por kB de texto en un procesador Apple Silicon, es viable un flujo de anonimizacion sin GPU ni nube, util para datos sensibles que no deben salir del equipo.
- Ventanado de documentos largos: textos de mas de 512 tokens se procesan con ventanas solapadas (por ejemplo, 512 caracteres con solape de 128 y umbral de puntuacion 0,6) y fusion posterior de spans.

## Benchmarks y rendimiento

Los numeros publicados provienen de una misma pipeline: ventanas de 512 caracteres, umbral de puntuacion 0,6, `LOCATION` contado como direccion, mas reglas regex para correos, telefonos, IBAN y fechas de nacimiento numericas, y un filtro de spans implausibles. Medido en un procesador Apple Silicon con cuatro nucleos de rendimiento. "Base" es `bardsai/eu-pii-anonimization-multilang`; "GLiNER" es `urchade/gliner_multi_pii-v1` con once etiquetas zero-shot.

| Test | GLiNER | Base | Este modelo |
|---|---|---|---|
| Segundos por kB de texto | 0,22–0,25 | 0,09 | 0,08 |
| Memoria tras carga / maxima en 151 escaneos | 2,1 / 4,0 GB | 1,2 / 1,8 GB | 1,2 / 1,8 GB |
| GraSCCo PII v2 (63 cartas clinicas sinteticas): nombres de pacientes encontrados, de 166 | 158 | 161 | 159 |
| GraSCCo: nombres de medicos encontrados, de 154 | 128 | 141 | 143 |
| GraSCCo: spans de nombre sobre algo que no es una persona | 116 | 42 | 38 |
| GermEval 2014 (test, 5.100 frases): personas encontradas, de 1.639 | 1.493 | 1.547 | 1.543 |
| GermEval: spans de nombre sobre algo que no es una persona | 353 | 172 | 137 |
| Nombres inventados en frases aisladas, de 140 (80 alemanes, 60 ingleses) | 139 | 137 | 140 |
| Nombres inventados insertados en codigo, de 140 | 139 | 134 | 139 |
| Nombres de una palabra junto a puntuacion, de 20 | 20 | 19 | 19 |
| Codigo y docs de un proyecto no visto (490 kB): spans marcados | 62 | 145 | 58 |
| Codigo Python abierto no visto (238 kB): spans marcados | 35 | 60 | 19 |

En codigo abierto no visto, 13 de los 19 spans del modelo tienen la forma "Nombre Apellido" y ese texto contiene nombres reales de autores, por lo que buena parte de esos spans son correctos. El propio model card advierte que las filas de nombres inventados fueron escritas por el mismo autor de las frases de entrenamiento, por lo que son optimistas; las filas de GraSCCo y GermEval no tienen ese sesgo.

## Requisitos de hardware

- Memoria estimada tras la carga: 1,2 GB; pico de 1,8 GB en escaneos prolongados sobre CPU. El repositorio ocupa 1,1 GB.
- No requiere GPU: las mediciones oficiales se hicieron en un procesador Apple Silicon (cuatro nucleos de rendimiento), a unos 0,08 segundos por kB de texto.
- En GPU Apple Silicon (MPS) los resultados son identicos y los textos largos van unas 1,6 veces mas rapido, pero el asignador de memoria de la GPU crecio de 1,8 GB a 9,7 GB tras 1.000 escaneos de textos de distinta longitud; en CPU la memoria no crece.
- No hay datos publicados sobre VRAM en GPUs NVIDIA ni sobre modelos concretos (A100, RTX 4090, etc.); por el tamano del modelo (278M de parametros), cualquier GPU de consumo con 4 GB o mas de VRAM es mas que suficiente para inferencia en fp32 o fp16, aunque esta estimacion no esta verificada en la documentacion.
- Despliegue: libreria `transformers` con la pipeline `token-classification`. No se mencionan soportes oficiales para vLLM, llama.cpp, Ollama o TGI; al ser un modelo encoder de clasificacion, lo habitual es usar transformers directamente.
- Para textos largos es necesario implementar ventanado con solapamiento y fusion de resultados, ya que el modelo solo lee 512 tokens por pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| nyralabs/pii-token-classifier-de-en-code | 277,5M | 512 tokens | Apache-2.0 | PII en aleman/ingles, robusto ante codigo y logs |
| bardsai/eu-pii-anonimization-multilang (base) | 277,5M | 512 tokens | Apache-2.0 | PII multilingue (24 idiomas), mas falsos positivos en codigo |
| urchade/gliner_multi_pii-v1 | no disponible | no disponible | no disponible | GLiNER zero-shot multilingue para PII, mas lento (0,22–0,25 s/kB) y mas falsos positivos en las mediciones publicadas |

Frente a su modelo base, este fine-tuning reduce los falsos positivos en codigo y documentacion de 145 a 58 spans (proyecto no visto de 490 kB) y de 60 a 19 (codigo Python no visto de 238 kB), manteniendo la deteccion de nombres en GraSCCo y GermEval practicamente intacta. Frente a GLiNER, es unas tres veces mas rapido y comete muchos menos falsos positivos, aunque GLiNER cubre mas tipos de entidad en modo zero-shot.

## Limitaciones y advertencias

- Evaluado solo para nombres de personas, y solo en aleman e ingles. El efecto del fine-tuning sobre los otros 22 idiomas del modelo base y sobre los tipos de etiqueta no objetivos no fue medido.
- Las pruebas de nombres inventados fueron creadas por el mismo autor de las frases de entrenamiento inventadas; comparten estilo, por lo que esas metricas son optimistas.
- Sigue omitiendo nombres: en los dos conjuntos alemanes con etiquetas humanas falla en torno a 4-7 de cada 100. Es una capa de una herramienta de privacidad, no una garantia de anonimizacion.
- Entradas cortas y sin contexto son dificiles: una unica palabra capitalizada sin frase a su alrededor suele ser una suposicion.
- Telefonos, correos electronicos, IBAN y fechas de nacimiento numericas se detectaron con expresiones regulares en las mediciones, no con el modelo; un despliegue real deberia combinar ambos mecanismos.
- Fuga de memoria en GPU Apple Silicon (MPS): el asignador crece de 1,8 GB a 9,7 GB tras 1.000 escaneos; para procesos de larga duracion se recomienda CPU o reinicio periodico.
- Las mediciones de velocidad y memoria provienen de una unica maquina, por lo que los numeros pueden no generalizar a otros entornos.
- Los tipos de etiqueta no objetivos del fine-tuning (por ejemplo, `EMAIL_ADDRESS`, `PHONE_NUMBER`, `HEALTH_DATA`) no fueron reentrenados ni evaluados: su comportamiento tras el ajuste es desconocido.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de falsos positivos y negativos en deteccion, criticos en contextos de cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nyralabs/pii-token-classifier-de-en-code
- Modelo base: https://huggingface.co/bardsai/eu-pii-anonimization-multilang
- Detector secundario usado en el entrenamiento: https://huggingface.co/urchade/gliner_multi_pii-v1
- Conjunto de evaluacion GraSCCo: no disponible (no se facilita enlace en la model card)
- Conjunto de evaluacion GermEval 2014: no disponible (no se facilita enlace en la model card)
