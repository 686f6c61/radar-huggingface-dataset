# rleo/needle3-telephone-fr

## Resumen

Needle 3 Telephone FR es un ajuste fino en francés de Needle 3, el modelo de Cactus-Compute orientado a la ejecución de llamadas a funciones en dispositivos. Lo publica el usuario independiente `rleo` bajo licencia Apache 2.0 y su propósito es convertir una frase hablada de teléfono en una de 102 acciones con sus argumentos, funcionando completamente sin conexión. El repositorio ocupa aproximadamente 0,1 GB (63 MB de pesos en formato `.cact`, más un clasificador auxiliar de 3,4 MB, la definición de acciones y scripts de ejemplo).

La relevancia de este modelo radica en su enfoque de despliegue: en lugar de un LLM de gran tamaño, utiliza un sistema en dos etapas con un clasificador ligero (`trieur.npz`) que preselecciona 5 acciones candidatas entre 102 y descarta peticiones fuera de dominio, y después Needle 3 elige una acción y rellena sus campos. Sobre un Redmi Note 10 Pro, el autor reporta una mediana de 0,53 s por orden y unos 145 MB de memoria en uso, integrado en una aplicación Android.

Se trata de una versión experimental con limitaciones importantes documentadas por el propio autor, entre ellas un mal manejo de la negación ("no borres el correo…" puede devolver `mail_delete`), por lo que cualquier aplicación que lo integre debe validar la llamada y pedir confirmación antes de ejecutar acciones destructivas. El modelo no está afiliado a Cactus Compute.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivado de Cactus-Compute/needle3; arquitectura base no detallada en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en formato nativo `.cact` (63 MB); no se detallan otros esquemas de cuantizacion |
| Idiomas soportados | Frances (`fr`) unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (pesos del modelo) y `.npz` (clasificador `trieur.npz`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Needle 3 de Cactus-Compute (relación `base_model_relation: finetune`) sobre el que se ha realizado un entrenamiento adicional con comandos de teléfono en francés. El pipeline de inferencia combina dos componentes: un clasificador `trieur.npz` de 3,4 MB que selecciona 5 acciones candidatas de un catálogo de 102 definidas en `actions.json` y detecta peticiones fuera de dominio, y a continuación Needle 3, que fue entrenado para elegir entre esas 5 opciones y rellenar los campos correspondientes.

El autor advierte explícitamente que el clasificador debe mantenerse: Needle 3 está entrenado para escoger entre 5 acciones y, si se le presentan las 102 simultáneamente, la tasa de acierto cae drásticamente (27 % sin clasificador frente a 74 % con él en su conjunto de evaluación). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. El autor indica que las frases de entrenamiento fueron escritas con ayuda de IA.

## Capacidades

- Traducción de comandos de teléfono en francés hablado a llamadas a funciones estructuradas: una acción más sus campos (por ejemplo, "mets un minuteur de 10 minutes pour les pâtes" genera `timer_start {"duration": "10 minutes", "label": "Pâtes"}`).
- Cobertura de 102 acciones predefinidas en `actions.json`, entre ellas temporizadores, llamadas, correo, clima (`weather {"when": "samedi"}`) y otras operaciones de teléfono.
- Detección de peticiones fuera de dominio mediante el clasificador auxiliar (devuelve lista vacía cuando no comprende, cuando la petición está fuera de alcance o cuando falta un campo obligatorio).
- Ejecución totalmente local y sin conexión, con integración orientada a Android.
- Una única acción por frase; no se soporta encadenamiento de varias acciones en una misma orden.
- No se documentan capacidades de razonamiento general, código, matemáticas ni visión: el modelo está especializado en llamadas a funciones.

## Casos de uso

- Asistentes de voz offline en Android: el modelo traduce la transcripción de una orden hablada en una llamada estructurada sin salida a red, con una mediana de 0,53 s por comando en un Redmi Note 10 Pro y ~145 MB de memoria.
- Gestión de temporizadores y recordatorios: comandos del tipo "pon un temporizador de 10 minutos para la pasta" se convierten en `timer_start` con duración y etiqueta; la aplicación debe convertir las expresiones temporales en valores reales.
- Consulta del tiempo y otras acciones de sistema: "¿qué tiempo hace el sábado?" devuelve `weather {'when': 'samedi'}`, que la app resuelve con el servicio correspondiente.
- Automatización de acciones de comunicación (llamadas, mensajería, correo) con validación obligatoria: dado el fallo conocido con la negación, el flujo debe exigir confirmación explícita antes de enviar, llamar o borrar.
- Clasificación previa de intención en pipelines de voz: el componente `trieur.npz` puede usarse para filtrar peticiones fuera de dominio antes de invocar cualquier acción, aunque el autor reporta solo un 22 % de rechazo correcto sobre 657 peticiones fuera de alcance de MASSIVE.
- Prototipado de interfaces de voz en francés para investigación: el repositorio incluye `exemple.py` y `actions.json`, lo que permite evaluar el enfoque de two-stage routing en dispositivos de recursos limitados sin depender de la nube.

## Benchmarks y rendimiento

Evaluación del autor sobre 400 comandos en francés ausentes del entrenamiento ("juste" = acción correcta y todos los campos exactos, o rechazo cuando correspondía rechazar):

| Modelo | Sin clasificador | Con clasificador |
|---|---|---|
| Needle 3 original | 77 (19 %) | 174 (44 %) |
| Este modelo | 106 (27 %) | 295 (74 %) |

Detalle de este modelo con su clasificador:

| Métrica | Resultado |
|---|---|
| Acción correcta | 318 / 382 |
| Acción correcta entre las 5 candidatas del clasificador | 374 / 382 |
| Peticiones fuera de dominio rechazadas correctamente | 11 / 18 |
| Latencia mediana (Redmi Note 10 Pro, app Android) | 0,53 s |
| Latencia p95 | 0,81 s |
| Memoria en uso | ~145 MB |

El propio autor advierte que estas 400 órdenes son favorables (mismo autor que las frases de entrenamiento y parcialmente usadas para seleccionar la versión) y que, sobre formulaciones realmente nuevas, mide aproximadamente un 59 %.

## Requisitos de hardware

- Inferencia en dispositivo: los pesos ocupan 63 MB y el uso de memoria reportado integrado en una app Android es de unos 145 MB, por lo que cabe en teléfonos de gama media como el Redmi Note 10 Pro utilizado en las mediciones.
- No se documentan requisitos de VRAM para GPU dedicadas ni modelos de GPU recomendados.
- La librería de ejecución es `cactus-compute==4.4.2`, junto con `numpy` y `huggingface_hub` para la descarga; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia reportada: mediana de 0,53 s y p95 de 0,81 s por comando en el dispositivo citado. No se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rleo/needle3-telephone-fr | 63 MB (`.cact`) + 3,4 MB clasificador | Frances | Función calling en dispositivo, 102 acciones | Apache 2.0 | Hugging Face |
| Cactus-Compute/needle3 | No disponible | No disponible | Modelo base de function calling en dispositivo | Licencia base no detallada en la informacion disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (asistentes de comandos offline en francés para teléfono).

## Limitaciones y advertencias

- Negación no comprendida: el autor documenta que "ne supprime pas le mail de Haja" devuelve `mail_delete`, es decir, lo contrario de lo pedido. Cualquier aplicación debe bloquear eliminaciones negadas y pedir confirmación antes de acciones destructivas (borrar, enviar, llamar, bloquear).
- Rechazo deficiente de peticiones fuera de dominio: sobre 657 peticiones fuera de alcance tomadas de MASSIVE, solo el 22 % fue rechazado; en el resto dispara una acción sin relación.
- Evaluación optimista: las 400 órdenes de test son del mismo autor que las frases de entrenamiento y parte se usó para elegir la versión; con formulaciones nuevas el autor mide ~59 %.
- Solo francés y una única acción por frase; sin probar con un amplio panel de voces.
- Las fechas, horas y duraciones se devuelven tal como se dijeron ("demain à 8 h"); la conversión a valores reales corre a cargo de la aplicación. "Une heure" puede devolverse como "heure".
- Es obligatorio mantener el clasificador `trieur.npz`: sin él el acierto cae del 74 % al 27 %.
- Licencia Apache 2.0 con las obligaciones habituales de atribución; el modelo deriva de Needle 3 de Cactus Compute y es un proyecto independiente no afiliado a dicha empresa.
- Versión experimental: el autor recomienda que la aplicación valide los campos y solicite confirmación antes de ejecutar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rleo/needle3-telephone-fr
- Modelo base: https://huggingface.co/Cactus-Compute/needle3
- Dataset MASSIVE (usado en la evaluación de peticiones fuera de dominio): https://huggingface.co/datasets/AmazonScience/massive
