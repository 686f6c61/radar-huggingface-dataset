# rafiki-ai-paneotech/translation-style-qa

## Resumen

`translation-style-qa` es una herramienta de control de calidad de traducciones publicada por Rafiki AI (PANEOTECH) como release de investigacion. No es un modelo de pesos: es un conjunto de reglas en Python puro, sin dependencias, que compara una traduccion automatica —o cualquier texto generado por un modelo— con su texto fuente y senala que debe revisar una persona antes de aprobarla.

El proyecto se orienta a flujos de localizacion de textos oficiales y de servicios publicos con validacion humana obligatoria: el modelo redacta, el comprobador marca incidencias y una persona aprueba. Cubre dos categorias de comprobaciones: errores bloqueantes (numeros, marcadores, etiquetas HTML, enlaces, terminos protegidos, estructura JSON, caracteres de control, guiones largos) y avisos (proporcion de longitud, alfabeto del idioma destino, presupuesto de SMS en GSM-7/UCS-2, emojis, atribuciones tipo "as an AI language model", palabras vetadas).

Su relevancia actual es practica: las comprobaciones deterministas de numeros, marcadores y enlaces se delegan a codigo en lugar de pedirse al modelo, porque un aviso de salud o de tasas con una cifra alterada es peor que no traducirlo. El repositorio declara soporte para en, fr, pt, sw y ar, pero no incluye glosarios, corpus de cliente ni pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de reglas deterministas en Python puro, sin dependencias (no es una red neuronal) |
| Parametros totales | No disponible (no hay pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no hay ventana de contexto; procesa pares fuente/traduccion linea a linea) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en, fr, pt, sw, ar (el chequeo de alfabeto usa una lista fija de idiomas; el resto no recibe esa comprobacion) |
| Licencia | MIT |
| Formato de pesos | No aplica (codigo Python: `translation_qa.py`; datos de ejemplo en `examples.jsonl`) |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal. La herramienta es un motor de reglas que recibe un par `source`/`target` y devuelve un informe con estado global (`pass`, `warning` o `fail`) y una lista de comprobaciones con su codigo y resultado, ademas de una funcion `fit_sms` que recorta por frases completas para ajustar un mensaje al numero de partes permitido en SMS.

Las comprobaciones bloqueantes son `not_empty`, `no_long_dash`, `no_control_chars`, `placeholders` (variables como `{name}`, `{{ name }}`, `%s`, `%1$s`), `html_tags`, `urls`, `numbers` (normaliza separadores de miles y decimales y lee digitos arabigo-orientales como ASCII), `protected_terms` y `json_structure`. Las advertencias son `not_source_copy`, `length_ratio` (menos de una cuarta parte o mas de tres veces la longitud fuente), `target_script`, `max_length`, `sms_parts` (GSM-7: 160 caracteres y luego 153 por parte; cualquier caracter fuera de GSM-7 pasa a UCS-2: 70 y luego 67), `no_emoji`, `no_ai_attribution` y `banned_words`.

La interfaz es una funcion `check_translation(source, target, target_language=...)` y una CLI que consume un JSONL con un objeto por linea (`source`, `target` y opcionales `target_language`, `field`, `protected`, `max_length`, `json_field`, `sms_max_parts`, `banned_words`). La CLI devuelve codigo de salida 1 cuando alguna linea falla, lo que permite usarla como puerta de entrada en un pipeline. El repositorio incluye `examples.jsonl` con 21 casos (7 pass, 8 fail, 6 warning) en frances, kiswahili, portugues y arabe, y `test_translation_qa.py` con las pruebas de esas muestras y 8 pruebas de reglas.

## Capacidades

- Comprobacion automatica de coherencia numerica entre fuente y traduccion, incluidos agrupadores de miles (`1,500`, `1 500`, `1.500` equivalentes), decimales con punto o coma y digitos arabigo-orientales.
- Verificacion de integridad de marcadores de plantilla, etiquetas HTML y URLs: detecta altas, bajas o cambios.
- Deteccion de terminos protegidos: siglas en mayusculas de 2 a 11 caracteres y terminos aportados por el equipo mediante lista `protected`.
- Validacion de estructura JSON traducida (parseo, claves y longitudes de listas).
- Estimacion de coste en partes de SMS con cambio automatico de GSM-7 a UCS-2, y funcion `fit_sms` para recortar por frases completas.
- Avisos sobre alfabeto incorrecto para el idioma destino, proporcion de longitud anomala, exceso de longitud de campo, emojis decorativos, atribuciones de IA y palabras vetadas.
- Integracion en linea de comandos con codigo de salida apto para gates de CI/CD y procesamiento batch de ficheros JSONL.
- No es un traductor: no genera texto, no tiene modo de razonamiento ni tool calling, ni capacidades multimodales.

## Casos de uso

- Puerta de calidad previa a revision humana en traduccion de textos de servicios publicos: el sistema recibe los pares fuente/traduccion, ejecuta `check_translation` y envia a revision solo los que fallan en numeros, marcadores o URLs; reduce el tiempo de quien revisa y evita errores en cifras de tasas o plazos.
- Validacion de plantillas de interfaz con variables: en flujos de localizacion de aplicaciones, `placeholders` detecta si `{name}` o `%1$s` desaparecen o cambian de forma antes de fusionar la traduccion en el repositorio.
- Control de mensajes SMS en campanas multilingues: `sms_parts` y `fit_sms` calculan el numero de partes real teniendo en cuenta el cambio a UCS-2 que provoca un solo caracter acentuado y recortan por frases completas en lugar de repetir el prompt.
- Verificacion de traducciones de correos con HTML: `html_tags` y `urls` comprueban que ninguna etiqueta o enlace se pierde o se renombra en el texto final.
- Control de calidad de respuestas JSON de un asistente multilingue: `json_structure` valida que el objeto traducido sigue parseando y mantiene claves y longitudes de lista.
- Integracion como gate de CI en un pipeline de traduccion automatica: la CLI lee el JSONL de salida del traductor, devuelve codigo 1 si hay fallos y bloquea el despliegue hasta que se corrijan.
- Higiene de marca en textos generados por modelos: `no_ai_attribution` y `banned_words` filtran frases del tipo "as an AI language model" o terminos vetados antes de la publicacion.
- Preparacion de datos para evaluaciones humanas: los avisos `length_ratio` y `target_script` priorizan que segmentos enviar primero a un revisor nativo, util en idiomas con alfabeto latino como el kiswahili frente a arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta el banco de pruebas funcional: `examples.jsonl` con 21 ejemplos (7 pass, 8 fail, 6 warning) y 8 pruebas de reglas adicionales ejecutables con `python3 -B -m unittest test_translation_qa`.

## Requisitos de hardware

- VRAM: no aplica; no se ejecuta ningun modelo de pesos, solo codigo Python sin dependencias.
- GPU: no requiere GPU; funciona en CPU en cualquier entorno con Python 3.
- Cabe en cualquier maquina, incluidos contenedores minimos de CI, portatiles o instancias sin acelerador.
- Despliegue: ejecucion directa como script (`python3 translation_qa.py pairs.jsonl`) o importando `check_translation` y `fit_sms` desde `translation_qa`; se puede integrar en vLLM, llama.cpp, Ollama o TGI como etapa posterior de filtrado, no como servidor de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser reglas deterministas sobre texto, el coste escala con la longitud de los pares procesados y no con parametros de modelo.
- Almacenamiento: minimo (el script, los ejemplos JSONL y las pruebas unitarias).

## Comparativa con modelos similares

| Herramienta | Tipo | Comprobaciones | Dependencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rafiki-ai-paneotech/translation-style-qa` | Reglas en Python | Numeros, marcadores, HTML, URLs, JSON, SMS, alfabeto, palabras vetadas | Ninguna | MIT | Hugging Face (repo de codigo) |
| Linter de localizacion tipo QA de formato (p. ej., reglas de TMS) | Reglas | Depende de la configuracion del TMS | Segun plataforma | Segun plataforma | No disponible como comparativa verificada |
| Modelos LLM de evaluacion de traduccion (por ejemplo, un juez generativo) | Inferencia neuronal | Juicios cualitativos, sin garantias deterministas en cifras | Pesos y GPU | Diversas | No disponible como comparativa verificada |

No se dispone de datos comparativos de rendimiento con herramientas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- La comprobacion de numeros solo compara cifras escritas con digitos; los numeros escritos con palabras ("five") no se detectan.
- El chequeo de alfabeto funciona con una lista fija de idiomas; cualquier otro idioma queda sin comprobacion de script.
- Las siglas se detectan como palabras en mayusculas de 2 a 11 caracteres, de modo que un titulo escrito integramente en mayusculas marcara sus palabras como terminos protegidos.
- Un resultado `pass` solo significa que ninguna regla ha saltado; no implica que la traduccion sea correcta. La validacion humana sigue siendo obligatoria.
- No incluye glosario, corpus de cliente ni pesos de modelo: los terminos protegidos deben declararse por proyecto.
- Las reglas de estilo encajadas por defecto (`no_long_dash`, `no_emoji`, `banned_words`) son decisiones de estilo de la casa y pueden requerir ajuste segun el proyecto.
- No se han publicado datos de sesgo, alucinacion ni evaluaciones de cobertura mas alla de los 21 ejemplos incluidos.
- Licencia MIT: permite uso comercial y modificacion; no se documentan restricciones adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rafiki-ai-paneotech/translation-style-qa
- Rafiki AI: https://rafikiai.io
- Prompt pack relacionado: https://huggingface.co/datasets/rafiki-ai-paneotech/african-assistant-prompt-pack
- Evaluacion de citas fundamentadas: https://huggingface.co/datasets/rafiki-ai-paneotech/grounded-citation-eval
