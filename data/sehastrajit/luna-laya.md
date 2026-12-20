# Sehastrajit/luna-laya

## Resumen

Luna Laya es un conjunto de tres cabezales de clasificación de texto (router, feeling y moment) desarrollados por Sehastrajit para el asistente de voz Luna. No es un modelo de lenguaje completo: son redes pequenas que se ejecutan sobre el motor Laya (`vegaml`), que a su vez lee caracteristicas de `Qwen/Qwen3.5-0.8B`. El repositorio no copia el modelo base ni el motor; Laya los descarga en tiempo de ejecucion (aproximadamente 1,8 GB).

El proposito es dar al asistente tres decisiones rapidas y calibradas: enrutar la intencion del mensaje del usuario (14 clases), clasificar la emocion del hablante (9 clases) y determinar la actividad y accion recomendada a partir de un momento en la habitacion. Los cabezales son muy ligeros (3 MB, 37 MB y 6 MB) y pueden ejecutarse tanto en CPU como en GPU.

Es relevante por su enfoque de despliegue local-first con calibracion conformal: cuando la confianza de una respuesta cae por debajo de un umbral, el sistema marca `abstain` y el asistente recurre a su modelo principal o a reglas basadas en palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales de clasificacion sobre el motor Laya (`vegaml`) con caracteristicas de `Qwen/Qwen3.5-0.8B` |
| Parametros totales | No disponible (los cabezales ocupan 3 MB, 37 MB y 6 MB en disco) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (carpetas con `manifest.json` que fija SHA-256 del motor) |

## Arquitectura y entrenamiento

Luna Laya no es un transformer completo, sino un conjunto de cabezales de clasificacion entrenados sobre las representaciones del motor Laya (`vegaml`), que procesa la entrada a traves de `Qwen/Qwen3.5-0.8B`. Cada cabezal resuelve una pregunta concreta: el router decide la intencion (ignore, chat, lookup, music, apps, pc, away, trip, schedule, messages, memory, camera, dev, calculate), el cabezal feeling clasifica la emocion (happy, excited, amused, love, curious, sad, afraid, angry, none) y el cabezal moment predice actividad y accion recomendada (working, gaming, watching, etc.; nothing, start_sleep_mode, suggest_break, etc.).

El entrenamiento se realizo con datos etiquetados procedentes del uso real de Luna en un hogar, ejemplos generados y preguntas factuales publicas. El cabezal feeling se ajusto sobre unos 18.000 mensajes etiquetados. Los cabezales router y moment incorporan calibracion conformal: si la respuesta cae por debajo de la linea de confianza, se marca `abstain` y el asistente recurre a su modelo principal o a reglas por palabras. Los cabezales solo almacenan numeros y nombres de etiqueta; no contienen texto de mensajes.

## Capacidades

- Clasificacion de intencion de mensajes de asistente de voz en 14 categorias (router).
- Clasificacion de emocion del hablante en 9 categorias (feeling).
- Prediccion de actividad del usuario y accion recomendada del asistente a partir de un momento de la habitacion (moment).
- Calibracion conformal con mecanismo de `abstain` para delegar en el modelo principal o en reglas.
- Ejecucion local en CPU o GPU sin salida de datos del dispositivo.
- Integracion con el asistente Luna mediante descarga automatica del motor y los cabezales.
- API en Python via `laya.Agent` con carga de calibracion por carpeta.

## Casos de uso

- Enrutamiento de comandos en asistente de voz domestico: el cabezal router clasifica cada transcripcion en una de 14 intenciones (musica, apps, camara, calculo, etc.) y permite despachar la accion sin invocar el modelo generativo completo, reduciendo latencia y consumo.
- Moderacion de ruido conversacional: la clase `ignore` permite descartar mensajes que no van dirigidos al asistente, evitando activaciones falsas en entornos con varias personas.
- Adaptacion emocional de respuestas: el cabezal feeling permite que Luna ajuste el tono de su respuesta segun el estado emocional detectado (por ejemplo, respuestas mas sobrias ante `sad` o `angry`).
- Automatizacion de habitacion inteligente: el cabezal moment detecta actividades como `working` o `gaming` y sugiere acciones como `suggest_break` o `start_sleep_mode`, integrándose con reglas de domotica.
- Despliegue en dispositivos de borde: al ocupar 3-37 MB por cabezal y ejecutarse en CPU, puede correr en Raspberry Pi o mini-PC junto al motor Laya sin GPU dedicada.
- Servicio Laya remoto: mediante `LAYA_ROUTER_URL` se puede delegar la inferencia a otro equipo de la red, manteniendo los datos dentro de la red local.
- Evaluacion rapida de intenciones en pipelines de voz: los cabezales pueden usarse de forma independiente con `laya.Agent` para prototipar clasificadores de intencion y emocion sobre caracteristicas de Qwen3.5-0.8B.

## Benchmarks y rendimiento

| Cabezal | Resultado | Conjunto |
|---|---|---|
| router | 90,1 % de acierto en 1.676 filas; 98,3 % en el 84 % de mensajes con confianza | Ejemplos retenidos no usados en ajuste |
| feeling | 76 % de acierto en test sellado; 91 % cuando el modelo se declara seguro | Test sellado |
| moment | actividad 100 %, accion 96,7 % | Conjunto retenido pequeno |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para los cabezales en si (3-37 MB en disco); el motor Laya con Qwen3.5-0.8B requiere aproximadamente 1,8 GB de descarga y su huella en memoria no se especifica.
- GPU recomendadas: no disponible; el autor indica que funciona en CPU o GPU.
- Cabe en GPU de consumo: si, segun la model card puede ejecutarse en CPU, por lo que cualquier GPU consumer es suficiente.
- Opciones de despliegue: motor `laya` (version probada 0.5.10) con `vegaml` 0.20.5, ejecutable en entorno Python local; soporte de servicio remoto via `LAYA_ROUTER_URL`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (cabezales de clasificacion de intencion y emocion sobre un motor de caracteristicas especifico).

## Limitaciones y advertencias

- Entrenados sobre datos de un solo hogar y frases en ingles; el rendimiento puede degradarse fuera de ese dominio y estilo.
- Solo soportan ingles (`en`); no hay soporte multilingue declarado.
- El cabezal feeling no es adecuado para juzgar emociones o comportamiento de personas en contextos con consecuencias (advertencia explicita del autor).
- El cabezal router tiene un 90,1 % de acierto global; el 9,9 % restante requiere el mecanismo de `abstain` o reglas de respaldo.
- Dependencia fuerte del motor Laya (`vegaml`) y de la version exacta fijada por SHA-256 en `manifest.json`; Laya rechaza carpetas con archivos no listados.
- El modelo base `Qwen/Qwen3.5-0.8B` y el motor no se incluyen en el repositorio; requieren descarga adicional de unos 1,8 GB.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento fuera del dominio de entrenamiento no esta garantizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Sehastrajit/luna-laya
- Repositorio Luna: https://github.com/Sehastrajit-S/Luna
- Motor Laya: https://huggingface.co/convaiinnovations/laya
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base vega-U: https://huggingface.co/nandakishorm/vega-U
