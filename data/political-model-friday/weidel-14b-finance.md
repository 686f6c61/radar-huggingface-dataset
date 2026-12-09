# political-model-friday/Weidel-14B-Finance

## Resumen

Weidel-14B-Finance es una ficha de modelo ficticia publicada en Hugging Face por el usuario political-model-friday bajo las etiquetas `satire`, `parody` y `not-a-real-model`. No existen pesos, checkpoints ni artefactos descargables: el repositorio contiene unicamente una model card en tono parodico que imita el formato de una especificacion tecnica de un modelo de lenguaje de 14.000 millones de parametros especializado en finanzas. El "modelo" toma su nombre de Alice Weidel, copresidenta del partido politico aleman AfD, y construye la broma alrededor de su trayectoria previa en banca de inversion y de las controversias documentadas sobre su curriculum, su residencia fiscal en Suiza y sus declaraciones publicas.

La relevancia de esta entrada no es tecnica sino documental y critica: sirve como ejemplo de satira politica construida con el vocabulario de la ingenieria de IA (arquitectura, benchmarks, tool calling, cuantizaciones, adaptadores LoRA) y muestra como el formato de model card se ha convertido en un genero discursivo que puede reutilizarse para fines ajenos a la publicacion de modelos. Cualquier lector que llegue al repositorio buscando un modelo funcional debe saber que no lo encontrara.

Por tanto, esta ficha describe lo que la model card declara, sin validar ningun dato como real. Todos los valores tecnicos que aparecen a continuacion son invenciones del autor original y se reproducen unicamente para dejar constancia del contenido del repositorio. No se ha publicado ningun resultado de benchmarks ejecutado sobre pesos reales porque los pesos no existen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ficticio de 14B; la model card menciona "encoder" por idioma y atencion desactivada para la biografia propia (satira) |
| Parametros totales | 14B (declarado, no verificable) |
| Parametros activos | no disponible |
| Longitud de contexto | "un summer interview" (descripcion satirica, sin valor numerico) |
| Tipos de cuantizacion | `finance-fp16`, `finance-chf`, `finance-q2` (nombres parodicos, sin artefactos reales) |
| Idiomas soportados | de, en, zh |
| Licencia | koalitionsvertrag-1.0 (licencia ficticia, variante "oposicion") |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura real. Declara 14.000 millones de parametros y un esquema de "codificadores" por idioma: aleman para campana electoral, ingles para banca y mandarin para la tesis doctoral, con este ultimo "desactivado durante la campana". Tambien menciona dos perfiles de despliegue (`de-wahlkampf` y `ch-wohnsitz`) y una atencion "desactivada para la propia biografia", un guino sobre la reinterpretacion selectiva del curriculum. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones de inferencia.

Los "datos de entrenamiento" listados son referencias a episodios publicos: presentaciones de banca de inversion en Frankfurt, la tesis doctoral sobre el sistema de pensiones chino, discursos de congreso del partido y un livestream de 2025 con un propietario de plataforma estadounidense. El autor indica explicitamente que los datos de entrenamiento no son publicos y que el computo se financio con impuestos, cerrando la broma con una nota al pie en ingles.

## Capacidades

- Generacion de texto satirico en aleman, ingles y chino, segun la declaracion del autor.
- "Tool calling" parodico con funciones como `deployment.select_region`, `spende.receive`, `elite.criticize` e `interview.terminate`.
- Perfiles de despliegue configurables (`de-wahlkampf`, `ch-wohnsitz`) que alteran el comportamiento declarado.
- Adaptadores LoRA ficticios (`lora-union`, `lora-eu-fraktion`, `lora-chrupalla`) con estados de compatibilidad inventados.
- Capacidad declarada de "critica a la elite financiera" usando pesos entrenados por esa misma elite (bucle ironico reconocido como bug).
- No hay evidencia de razonamiento, codigo, matematicas, vision, audio ni agentes multi-paso reales.

## Casos de uso

- Analisis de satira politica digital: estudiar como se reescribe el formato de model card para construir critica politica mediante vocabulario tecnico.
- Docencia sobre alfabetizacion en IA: usar el repositorio como ejemplo de por que hay que verificar la existencia de pesos, tamanos y benchmarks antes de evaluar un modelo.
- Investigacion sobre desinformacion: analizar como una ficha con apariencia tecnica puede confundirse con una publicacion real si se cita fuera de contexto.
- Periodismo tecnologico: ilustrar la confusion entre model cards reales y parodias en agregadores de modelos.
- Curaduria de datasets: ejemplo de entradas que deberian excluirse de catalogos de modelos por no contener artefactos.
- Estudios culturales sobre AfD y politica alemana: la ficha condensa referencias a controversias documentadas (residencia en Suiza, donaciones, tesis doctoral, declaraciones historicas).
- Formacion en etica de IA: discutir los limites de usar nombres de personas reales en ejercicios de ficcion tecnica.

## Benchmarks y rendimiento

La model card incluye una tabla de "benchmarks" con puntuaciones inventadas. Se reproduce a continuacion solo como registro del contenido, no como resultado medible:

| Benchmark | Score declarado | Naturaleza |
|---|---|---|
| Finance-QA | 91,2 | inventado |
| Anti-Elite-Rhetorik | 97,8 | inventado |
| Selbstreferenz-Konsistenz | `ZeroDivisionError` | chiste |
| Heimatverbundenheit | 99,1 (medido desde Suiza) | inventado |
| History-QA | "ver #HIST-1" | referencia a bug parodico |

No se han publicado resultados de benchmarks reales en la informacion disponible, porque no existen pesos sobre los que ejecutarlos.

## Requisitos de hardware

- VRAM estimada: no disponible; al no existir pesos, no hay requisitos reales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue: la model card sugiere `ollama run weidel:finance`, pero ese tag no corresponde a ningun modelo publicado.
- Latencia y throughput: no disponible.

Cualquier intento de descargar o ejecutar el modelo fallara porque el repositorio no contiene ficheros de pesos, tokenizador ni configuracion.

## Comparativa con modelos similares

No hay modelos comparables en el sentido tecnico, ya que Weidel-14B-Finance no es un modelo ejecutable. A modo de contexto, un modelo real de 14B como Qwen2.5-14B o Phi-4 (14B) ofrece pesos safetensors, contexto de decenas de miles de tokens y benchmarks publicados; esta ficha no ofrece ninguno de esos elementos.

| Criterio | Weidel-14B-Finance | Modelo real de ~14B (referencia generica) |
|---|---|---|
| Pesos descargables | No | Si (safetensors, GGUF) |
| Contexto declarado | "un summer interview" | Decenas de miles de tokens |
| Benchmarks verificables | No | Si, publicados |
| Licencia | Ficticia (`koalitionsvertrag-1.0`) | Licencias reales (Apache 2.0, MIT, etc.) |
| Uso comercial | No aplicable | Segun licencia |
| Proposito | Satira | Inferencia real |

## Limitaciones y advertencias

- No es un modelo real: no hay pesos, tokenizador, configuracion ni artefactos de inferencia.
- Las etiquetas `satire`, `parody` y `not-a-real-model` lo declaran explicitamente; debe citarse siempre como parodia.
- Los benchmarks, cuantizaciones, adaptadores y tool calls son invenciones del autor; no deben usarse como referencia tecnica.
- La licencia `koalitionsvertrag-1.0` es ficticia; no concede derechos de uso comercial ni de ningun otro tipo.
- El contenido incluye referencias a una persona politica real y a episodios controvertidos; su uso periodistico o academico requiere contextualizacion para no difundir afirmaciones falsas como si fueran tecnicas.
- Riesgo de confusion en agregadores automaticos de modelos que indexan por metadatos sin verificar la presencia de pesos.
- No debe incluirse en pipelines de produccion, evaluaciones comparativas ni seleccion de modelos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/political-model-friday/Weidel-14B-Finance
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados en la informacion proporcionada.
