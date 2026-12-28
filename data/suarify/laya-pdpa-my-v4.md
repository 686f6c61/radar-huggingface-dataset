# Suarify/laya-pdpa-my-v4

## Resumen

laya-pdpa-my-v4 es un modelo de clasificacion de texto afinado por Suarify a partir de `convaiinnovations/laya-multilingual` para detectar exposicion de datos personales en transcripciones de call center bajo la ley malaya PDPA (Personal Data Protection Act). En lugar de responder a una unica pregunta booleana difusa sobre si hay datos sensibles, devuelve diez decisiones tipadas en un solo pase: ocho clases si/no (nombre, direccion, telefono, email, MyKad, tarjeta bancaria, credencial/OTP y salud), una severidad ordenada y un actor que identifica quien revelo el dato.

El modelo tiene 321.908.998 parametros y un repo de 0,7 GB, y se distribuye con licencia Apache 2.0. Su valor real no esta en los formatos fijos (donde unas regex son mejores y mas baratas) sino en las dos preguntas contextuales: `pdpa_severity` (+34,4 puntos sobre la mayoria) y `pdpa_actor` (+29,1 puntos), que distinguen a un agente que *solicita* un NRIC de un cliente que lo ofrece sin que se lo pidan. Es relevante ahora porque propone un despliegue local y offline de cumplimiento normativo, evitando enviar transcripciones con MyKad y OTP a APIs de terceros.

Toda la formacion es sintetica: esqueletos de conversacion con marcadores `{{SLOT}}` generados por un LLM y rellenados por codigo determinista con identidades malayas fabricadas. Ninguna llamada real ha sido etiquetada, lo que constituye la limitacion principal del trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `convaiinnovations/laya-multilingual`; clasificacion de texto con cabeceras tipadas) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (existe una variante `laya-pdpa-onnx-v4-32k` con vocabulario podado de 256k a 32k) |
| Tipos de cuantizacion | no especificados en la model card; la variante ONNX se cuantiza a 4 bits por bloques (189 MB) |
| Idiomas soportados | ms (malayo), en (ingles), zh (chino), ta (tamil); evaluado tambien en manglish |
| Licencia | Apache 2.0 (con clausula de ausencia de garantia "AS IS") |
| Formato de pesos | safetensors; variante adicional ONNX para navegador |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer base ni el volumen de tokens de entrenamiento. Se sabe que parte de `convaiinnovations/laya-multilingual` y que se afina para producir diez salidas tipadas por pase de avance: ocho clasificadores binarios de PII, una salida ordenada de severidad (`pdpa_severity`) y una eleccion de actor (`pdpa_actor`). La severidad se devuelve como expectativa continua (`score`) ademas de la distribucion sobre clases, lo que exige no truncar el valor a entero al evaluar.

Los datos de entrenamiento son integramente sinteticos. Un LLM genero esqueletos de conversacion que solo contenian marcadores `{{SLOT}}` y codigo local determinista sustituyo identidades malayas fabricadas; las etiquetas son un subproducto de esa sustitucion, no el juicio de un modelo. No hubo, segun la informacion disponible, RLHF ni DPO. Se aplico calibracion de temperatura con parametros `[1.032, 1.025, 1.100]` (choice, score, noul) ajustados en validacion; la version v3 usaba `[10.0, 10.0, 7.916]`, que `laya` recorta a 5 al cargar con un aviso.

## Capacidades

- Clasificacion binaria de ocho categorias PII: nombre, direccion, telefono, email, MyKad (NRIC malaya), tarjeta bancaria, credencial/OTP y datos de salud.
- Prediccion ordenada de severidad (`pdpa_severity`) para priorizar colas de revision.
- Identificacion del actor que revela el dato (`pdpa_actor`): agente que solicita frente a cliente que lo ofrece sin peticion previa.
- Procesamiento multilingue en malayo, ingles, chino y tamil, con rendimiento evaluado tambien en mezcla malayo-ingles (manglish).
- Inferencia local y offline, sin llamadas a APIs externas.
- Ejecucion en navegador mediante la variante ONNX cuantizada a 4 bits con `onnxruntime-web` y WebGPU.
- Probabilidades calibradas utilizables en produccion en la version v4 (frente a v3, cuyas confidenzas no son usables).
- No dispone de generacion de texto libre, tool calling, vision ni modo de razonamiento extendido.

## Casos de uso

- **Cumplimiento PDPA en call centers malayos**: clasificar transcripciones entrantes en las diez dimensiones tipadas para marcar incidencias que requieran notificacion o formacion interna, sin sacar los datos del perimetro local.
- **Priorizacion de colas de revision**: usar `pdpa_severity` como puntuacion continua para ordenar las conversaciones por riesgo y asignar recursos humanos donde mas importa.
- **Deteccion de solicitudes indebidas del agente**: `pdpa_actor` distingue el caso de un agente que pide un NRIC del de un cliente que lo da por iniciativa propia, dos eventos de cumplimiento distintos.
- **Cascada hibrida con regex**: enrutar primero los formatos fijos (email, OTP, tarjeta) a expresiones regulares deterministas (97,9 %, 90,6 %, 82,3 % de precision respectivamente) y reservar el modelo para las dos tareas contextuales, donde aporta +34,4 y +29,1 puntos.
- **Despliegue en navegador para agentes humanos**: la variante ONNX de 189 MB corre en una pestana con WebGPU, de modo que la propia pantalla del operador evalua la llamada sin que nada abandone la pagina.
- **Auditoria retroactiva de grabaciones**: procesar lotes de transcripciones historicas para localizar fugas de MyKad, OTP o datos de salud y documentarlas ante el regulador.
- **Formacion y simulacion de agentes**: generar escenarios sinteticos con identidades fabricadas y usar el modelo como evaluador automatizado del desempeno en materia de proteccion de datos.

## Benchmarks y rendimiento

Evaluacion sobre 96 filas retenidas (32 esqueletos de conversacion x 3 identidades fabricadas), con huella de split `b047809f6f417e10`. Cada cifra se acompana de la linea base de mayoria y de su intervalo de confianza al 95 %, dado que varias clases tienen una base del 84 %.

| Pregunta | Mayoria (%) | v3 (%) | v4 (%) | Ganancia | IC 95 % |
|---|---|---|---|---|---|
| `pdpa_severity` | 40,6 | 61,5 | 75,0 | +34,4 | 65,5 – 82,6 |
| `pdpa_actor` | 34,4 | 59,4 | 63,5 | +29,1 | 53,6 – 72,5 |
| `pdpa_name` | 68,8 | 90,6 | 96,9 | +28,1 | 91,2 – 98,9 |
| `pdpa_address` | 81,2 | 99,0 | 100,0 | +18,8 | 96,2 – 100,0 |
| `pdpa_phone` | 84,4 | 96,9 | 95,8 | +11,4 | 89,8 – 98,4 |
| `pdpa_health` | 81,2 | 85,4 | 89,6 | +8,4 | 81,9 – 94,2 |
| `pdpa_email` | 84,4 | 87,5 | 88,5 | +4,1 | 80,6 – 93,5 |
| `pdpa_mykad` | 84,4 | 87,5 | 88,5 | +4,1 | 80,6 – 93,5 |
| `pdpa_credential_otp` | 84,4 | 85,4 | 87,5 | +3,1 | 79,4 – 92,7 |
| `pdpa_bank_card` | 84,4 | 84,4 | 80,2 | −4,2 | 71,1 – 86,9 |
| **Total** | **72,8** | **83,8** | **86,5** | **+13,7** | |

Por idioma: bm 86,7 % · zh 86,1 % · en 79,5 % · ta 79,0 % · manglish 76,1 %.

Comparativa indirecta con reglas regex citada en la model card: email 97,9 % frente a 88,5 %; `credential_otp` 90,6 % frente a 87,5 %; `bank_card` 82,3 % frente a 80,2 %. Las tres categorias en las que el intervalo del modelo contiene su propia linea base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; con 321,9 M de parametros, el checkpoint en safetensors ronda 0,7 GB en fp32/bf16 segun precision.
- GPU recomendadas: no especificadas; un modelo de este tamano es viable en cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) y tambien en CPU.
- Cabe en GPU consumer: si, con margen amplio, y tambien en CPU para el checkpoint pequeno.
- Variante en navegador: `Suarify/laya-pdpa-onnx-v4-32k`, 189 MB, 4 bits, ejecutable con `onnxruntime-web` y WebGPU sin salir de la pestana.
- Opciones de despliegue: inferencia local con librerias de transformer; la model card menciona la libreria `laya`; variante ONNX para navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | laya-pdpa-my-v4 | Reglas regex (referencia de la model card) | LLM generico mediante API |
|---|---|---|---|
| Parametros | 321,9 M | no aplica | cientos de miles de millones (no especificado) |
| Contexto | no disponible | no aplica | no disponible |
| Email | 88,5 % | 97,9 % | dependente del prompt |
| Credencial/OTP | 87,5 % | 90,6 % | dependente del prompt |
| Tarjeta bancaria | 80,2 % | 82,3 % | dependente del prompt |
| Severidad | 75,0 % | no aplica | dependente del prompt |
| Actor | 63,5 % | no aplica | dependente del prompt |
| Ejecucion offline | si | si | no (transferencia a terceros) |
| Licencia | Apache 2.0 | no aplica | segun proveedor |

La model card no cita otros modelos de la misma categoria. El argumento defendido frente a un LLM generico es normativo: la transcripcion a evaluar contiene el MyKad y el OTP, y enviarla a una API externa es en si misma una transferencia que habria que justificar bajo la ley a la que se pretende cumplir.

## Limitaciones y advertencias

- Toda la formacion y toda la evaluacion son sinteticas: no se ha etiquetado ninguna llamada real. Las cifras describen el desempeno sobre texto escrito por el propio generador, lo que la model card identifica como limitacion estructural.
- Tres clases (`pdpa_email`, `pdpa_mykad`, `pdpa_credential_otp`) tienen intervalos que contienen su linea base y a este tamano de muestra no se distinguen de responder siempre "no".
- `pdpa_bank_card` esta por debajo de su linea base (80,2 % frente a 84,4 %): usar regex para tarjetas.
- Las probabilidades de v3 son inutilizables porque su temperatura se recorta a 5 al cargar; v4 si esta calibrada.
- En la evaluacion publicada hubo dos errores corregidos: truncar `score` de severidad a entero (`int(ans["score"])`) hunde una prediccion confiable por encima del umbral, ya que `score: 2,84` con 87 % de masa en clase 3 se convertia en "medium"; y la comparacion inicial contra v3 leia splits distintos.
- Rendimiento por idioma desigual: en 79,5 % y ta 79,0 % estan por debajo de bm y zh (86,7 % y 86,1 %).
- El uso es especificamente malayo: las categorias MyKad y PDPA refieren al marco legal de Malasia.
- Licencia Apache 2.0, pero la model card declara ausencia de garantia expresa o implicita y sin cobertura de responsabilidad por cualquier uso.
- Decisiones de despliegue: la cascada recomendada es regex para formatos fijos, este modelo para juicios contextuales y LLM solo si la politica de datos permite salida externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/laya-pdpa-my-v4
- Variante ONNX para navegador: `Suarify/laya-pdpa-onnx-v4-32k` (referenciada en la model card; no se proporciona URL directa)
- Modelo base: `convaiinnovations/laya-multilingual` (referenciado en la model card; no se proporciona URL directa)
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios ni demos.
