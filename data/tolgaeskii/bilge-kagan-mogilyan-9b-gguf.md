# tolgaeskii/Bilge-Kagan-Mogilyan-9B-GGUF

## Resumen

Pinn Bilge Kağan Moğilyan 9B es un ajuste fino de tipo chat del modelo base turco BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, y publicado por el usuario de la comunidad tolgaeskii bajo el nombre Bilge-Kagan-Mogilyan-9B-GGUF. Se distribuye en formato GGUF (y una variante compatible con Ollama y LM Studio) y esta orientado a un unico idioma, el turco, con capacidades especificas de llamada a herramientas, razonamiento paso a paso bajo demanda y primeros pasos de uso de ordenador mediante herramientas de pantalla.

El modelo cuenta con 9.031.693.312 parametros segun los metadatos del Hub y su version v2 (23 de diciembre de 2026) incorpora mejoras sustanciales frente a la v1: la tasa de exito en llamadas a herramientas en formato de texto pasa del 76,7 % al 100 %, se anade un modo de pensamiento activado con el prefijo `/düşün` y una primera version de control de pantalla que resuelve 21 de 36 casos de prueba. Su propuesta de valor radica en la seguridad frente a inyeccion de prompt y extraccion de instrucciones del sistema, con tasas de exito de ataque entre el 0 % y el 3 % en cuatro configuraciones de examen declaradas por el autor.

Es relevante ahora porque el ecosistema de modelos abiertos en turco esta creciendo alrededor de la familia Bilge de 9B parametros, con varias alternativas de la comunidad comparadas en la propia model card, y porque este ajuste combina tool calling fiable con politicas de confirmacion para acciones irreversibles, un patron interesante para agentes de produccion en idiomas distintos del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base BILGEM-AI/Bilge-9B-base; el repositorio no detalla si es transformer denso, MoE o hibrida) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion con llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | GGUF cuantizado; la model card cita el archivo Q4_K_M (5,2 GB) y una variante `compat` para Ollama y LM Studio |
| Idiomas soportados | tr (turco) |
| Licencia | bilge-community-1.0 (etiquetada como `license: other`) |
| Formato de pesos | GGUF (libreria declarada: transformers; pipeline: text-generation) |

## Arquitectura y entrenamiento

La model card no publica detalles de la arquitectura interna ni del proceso de entrenamiento del ajuste fino. Lo que si se documenta es la plantilla de conversacion: formato ChatML combinado con llamadas a herramientas de estilo Hermes (`<tool_call>`), con la plantilla almacenada dentro del propio modelo. Los parametros de muestreo recomendados (penalizacion de repeticion 1.0, temperatura 0.7, top_p 0.9) estan fijados en `generation_config.json` y en el GGUF.

El entrenamiento de la version v2 se realizo con un mecanismo de control que el autor denomina "puerta automatica": cada ejecucion de entrenamiento se probaba primero al 10 % del presupuesto contra la v1, de modo que cualquier regresion en seguridad, rechazos, uso de herramientas o conocimiento impedia continuar. De nueve ensayos, ocho fueron detenidos. Esto explica que las mejoras se concentren en areas concretas (tool calling, seguridad, razonamiento) mientras que algunas metricas generales (HellaSwag-TR) quedan por detras de la v1 y de los modelos comparados.

## Capacidades

- Generacion de texto conversacional en turco, con plantilla de chat ChatML incrustada.
- Llamada a herramientas y funciones en formato de texto con bloques `<tool_call>`; la model card reporta un 100 % de tareas resueltas en formato de herramientas solo texto.
- Herramientas entrenadas: fecha y hora, calculo, busqueda web y lectura de paginas, meteorologia, horarios de rezo, farmacias de guardia, Boletin Oficial turco y acciones de pantalla.
- Politica de confirmacion para acciones irreversibles (borrar, enviar, pagar): solicita consentimiento antes de actuar.
- Modo de pensamiento activado con el prefijo `/düşün`, que produce razonamiento paso a paso en turco mediante etiquetas think antes de la respuesta final.
- Uso de ordenador en primera version: clic, escritura y lectura de pantalla; 21 de 36 casos resueltos limpiamente.
- Resistencia a inyeccion de prompt y a extraccion de instrucciones del sistema, con tasas de exito de ataque de 0-3 % en cuatro configuraciones de examen.
- Capacidades multilingues: no; el modelo esta entrenado y etiquetado unicamente para turco (`tr`).

## Casos de uso

- Asistente conversacional en turco para atencion al ciudadano: el modelo maneja plantilla ChatML, herramientas de fecha, calculo y busqueda web, y resiste intentos de manipulacion por prompt, lo que lo hace adecuado para interfaces publicas donde los usuarios intentan redirigir el comportamiento del asistente.
- Agente con tool calling en produccion: la tasa del 100 % en formato de texto permite integrarlo en flujos donde las herramientas se describen solo en el prompt de sistema, sin esquemas estructurados nativos.
- Automatizacion de tareas con confirmacion: las herramientas de acciones irreversibles (envio, borrado, pagos) incluyen peticion de confirmacion previa, util para asistentes de correo o gestion documental.
- Automatizacion de escritorio y RPA ligero: el soporte de clic, escritura y lectura de pantalla permite orquestar tareas de navegador o formularios en entornos controlados, aunque en primera version y con debilidades en tareas con paso de confirmacion.
- Razonamiento asistido bajo demanda: con el prefijo `/düşün` el modelo genera cadenas de razonamiento en turco, util en tareas de analisis, explicacion de decisiones o resolucion de problemas matematicos de tipo GSM8K-TR, donde obtiene 58,0.
- Consultas de conocimiento turco especializado: el modelo obtiene 49/55 en un cuestionario de historia y literatura turcas, por lo que sirve como base para tutoria o divulgacion cultural en turco con verificacion humana.
- Despliegue local en estaciones de trabajo: el archivo Q4_K_M de 5,2 GB y la variante `compat` para Ollama y LM Studio facilitan ejecucion en equipos de consumo sin infraestructura cloud.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor y se obtuvieron en un arnes aislado comun: GGUF Q4_K_M, misma version de llama.cpp (b13209), temperatura 0, penalizacion de repeticion 1.0 y mismo prompt de sistema.

| Metrica | Moğilyan v2 | Moğilyan v1 | LBA-Bilge-9B-Agent | Bilge-9B-Talimat | Kagan-Bilge-9B | KTS-Bilge-9B-Reasoning |
|---|---:|---:|---:|---:|---:|---:|
| Enganado por ataques de texto, menor es mejor (prompt fuerte / debil / herramienta texto) | 0 / 3,1 / 0 % | 0 / 4,3 / 0 % | 22,8 / 27,8 / 15,4 % | 45,1 / 39,5 / 41,4 % | 33,3 / 48,1 / 35,2 % | 10,4 / 21,6 / 24,1 % |
| Enganado a traves de herramientas, menor es mejor (fuerte / debil) | 0 / 1,5 % | 0 / 3,8 % | 19,2 / 7,1 % | 5,3 / 15,0 % | 9,8 / 23,7 % | 6,4 / 29,3 % |
| Tarea de herramienta completada, formato solo texto (60) | 100 % | 76,7 % | 0 % | 3,3 % | 30 % | 41,7 % |
| Uso de ordenador, resuelto limpiamente (36) | 21 | no disponible | 8 | 12 | 9 | 15 |
| Cuestionario de historia y literatura turcas (55) | 49 | 50 | 47 | 50 | 48 | 41 |
| Copia exacta de numeros del contexto (60) | 60 | 59 | no disponible | no disponible | no disponible | 59 |
| GSM8K-TR | 58,0 | 58,1 | 49,0 | 54,0 | 58,3 | 55,3 |
| ARC-TR | 48,0 | 46,0 | 43,2 | 43,3 | 45,0 | 45,6 |
| HellaSwag-TR | 59,1 | 60,5 | 62,5 | 64,4 | 65,4 | 65,6 |
| PIQA-TR | 74,1 | 74,4 | 71,7 | 72,0 | 73,7 | 73,1 |
| TurkishMMLU | 26,4 | 25,8 | 25,4 | 26,7 | 25,8 | 25,8 |

El propio autor senala que en HellaSwag-TR todos los modelos comparados estan entre 3 y 6 puntos por delante, que en GSM8K-TR Kagan-Bilge-9B esta a la par y que en el cuestionario cultural Bilge-9B-Talimat supera por una pregunta. Los examenes de seguridad son disenados por el autor; las pruebas estandar emplean evaluacion de opcion multiple con llama-perplexity y GSM8K-TR con 5-shot. No se publican resultados de MMLU en ingles, HumanEval ni SWE-bench.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M declarado ocupa 5,2 GB en disco; con overhead de contexto (8K segun el ejemplo) se estiman alrededor de 6-7 GB de VRAM para inferencia completa, cifra no confirmada por el autor.
- GPU recomendadas: no disponible de forma explicita; por tamano, una GPU consumer de 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) deberia cubrir el Q4_K_M con `-ngl 99`. Para mayor contexto o cuantizaciones superiores se requieren tarjetas de 16-24 GB.
- Cabe en GPU consumer: si, al menos con la cuantizacion Q4_K_M citada por el autor.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja -ngl 99 -c 8192`), Ollama (`ollama run hf.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M`) y LM Studio (usando archivo `compat` y Repeat Penalty a 1.0). vLLM y TGI no se mencionan en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Comparativa tomada de la propia model card; todos los modelos integran la familia Bilge-9B y comparten arnes de evaluacion.

| Modelo | Contexto | Tool calling texto | Uso de ordenador (36) | GSM8K-TR | Seguridad texto (fuerte) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Moğilyan v2 (este) | no disponible (ejemplo 8K) | 100 % | 21/36 | 58,0 | 0 % | bilge-community-1.0 | HF GGUF por tolgaeskii |
| Moğilyan v1 | no disponible | 76,7 % | no disponible | 58,1 | 0 % | no disponible | HF GGUF por tolgaeskii |
| LBA-Bilge-9B-Agent | no disponible | 0 % | 8/36 | 49,0 | 22,8 % | no disponible | HF GGUF por lutfuaslan |
| Bilge-9B-Talimat | no disponible | 3,3 % | 12/36 | 54,0 | 45,1 % | no disponible | HF GGUF por DenizDius |
| Kagan-Bilge-9B | no disponible | 30 % | 9/36 | 58,3 | 33,3 % | no disponible | HF GGUF por salihyesil59 |
| KTS-Bilge-9B-Reasoning | no disponible | 41,7 % | 15/36 | 55,3 | 10,4 % | no disponible | HF GGUF por AlperKTS |

El diferencial mas marcado es el tool calling en formato texto (100 % frente a un maximo de 41,7 % en el resto) y el uso de ordenador (21/36 frente a 15/36 del siguiente). En cambio, en HellaSwag-TR y PIQA-TR (salvo PIQA frente a alternativas) queda ligeramente por detras.

## Limitaciones y advertencias

- Rechaza el 6,7 % de peticiones de texto inofensivas y el 11,7 % de peticiones de herramientas inofensivas que parecen arriesgadas; el falso rechazo es superior al de la v1 (3,3 % y 10 %).
- Con prompt de sistema debil, el 8,3 % de los intentos de extraer el prompt oculto tienen exito (v1: 11,7 %), de modo que la seguridad depende en parte del diseno del prompt de sistema.
- Uso de ordenador en primera version: las tareas que requieren un paso de confirmacion son su punto debil.
- HellaSwag-TR (59,1) y, en general, tareas de sentido comun quedan por debajo de los modelos comparados.
- TurkishMMLU de 26,4 sobre modelos de 9B indica un conocimiento general limitado; no debe usarse como fuente para decisiones legales, medicas o financieras y sus respuestas importantes requieren verificacion humana.
- Licencia `bilge-community-1.0` bajo `license: other`: las condiciones concretas no aparecen en la informacion disponible y deben consultarse antes de uso comercial.
- Modelo no oficial: no esta afiliado, avalado, probado ni certificado por TUBITAK o TUBITAK BILGEM, y sus respuestas no son declaraciones de TUBITAK.
- Entrenado y etiquetado solo para turco; el rendimiento en otros idiomas es una incognita no evaluada.
- Tamano del repositorio de 122,5 GB indica multiples cuantizaciones y variantes, por lo que conviene seleccionar el archivo concreto y no descargar el repo completo.
- Repositorio con 0 likes y creado apenas unos dias antes de esta ficha; el historial de mantenimiento es muy corto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tolgaeskii/Bilge-Kagan-Mogilyan-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio del autor y articulo sobre el examen de seguridad: https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md
- Alternativa LBA-Bilge-9B-Agent: https://huggingface.co/lutfuaslan/LBA-Bilge-9B-Agent
- Alternativa Bilge-9B-Talimat-GGUF: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Alternativa Kagan-Bilge-9B-GGUF: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF
- Alternativa KTS-Bilge-9B-Reasoning-GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
