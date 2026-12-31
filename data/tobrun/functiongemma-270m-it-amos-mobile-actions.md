# tobrun/functiongemma-270m-it-amos-mobile-actions

## Resumen

`tobrun/functiongemma-270m-it-amos-mobile-actions` es un ajuste fino (fine-tuning) de `google/functiongemma-270m-it`, un modelo de 268 millones de parámetros orientado a la generación de llamadas a funciones. Lo publica el usuario tobrun el 28 de diciembre de 2026 y está entrenado sobre el dataset `tobrun/amos-mobile-actions` para convertir una petición breve en inglés dirigida a un teléfono en exactamente una llamada a función.

El modelo conoce únicamente ocho herramientas de Android: `open_app`, `set_alarm`, `create_event`, `share_text`, `get_location`, `get_calendar`, `find_contact` y `get_notifications`. Para cualquier otra petición responde con el literal `SERVER`, indicando que la solicitud debe delegarse a un modelo mayor. No es un modelo general de function calling y el autor advierte explícitamente de que no se ha probado con otras herramientas.

Su relevancia radica en el enfoque de despliegue: un modelo muy pequeño que ejecuta en dispositivo (on-device), combinado con una comprobación determinista en código (`copied.py`) que rechaza llamadas cuyos argumentos (nombre de app, título de evento, texto compartido o contacto) no aparecen literalmente en la petición. Con ese filtro, el autor reporta un 0,1 % de llamadas erróneas en validación frente al 20,1 % del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 3 text (`gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors de precisión completa) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Gemma (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it`, un modelo de tipo `gemma3_text` con 268,1 millones de parámetros en arquitectura transformer decoder-only, especializado en tool calling. El ajuste se realizó sobre el dataset `tobrun/amos-mobile-actions`, cuyo contenido no se detalla; la model card describe el conjunto como peticiones en inglés de telefonía etiquetadas con una de las ocho herramientas o con la etiqueta de delegación `SERVER`.

El entrenamiento no emplea técnicas de RLHF o DPO según la información disponible. Se distinguen cuatro conjuntos de evaluación: `validation` (800 líneas), `unseen` (360 líneas con nombres, títulos, textos y apps distintos de los de entrenamiento), `outside` (1.073 líneas con valores de datos externos y peticiones externas) y `test2` (60 peticiones no generadas desde plantillas). La innovación práctica del autor no es arquitectónica sino de entorno: la comprobación en `copied.py`, escrita en código Java/Kotlin --el modelo no se usa nunca por separado--, que verifica que los argumentos de la llamada aparezcan literalmente en la petición y, en caso contrario, redirige al servidor.

## Capacidades

- Generación de llamadas a función (function calling) restringida a ocho herramientas de Android: `open_app`, `set_alarm`, `create_event`, `share_text`, `get_location`, `get_calendar`, `find_contact`, `get_notifications`.
- Decisión de delegación: devuelve `SERVER` cuando la petición no puede resolverse con esas ocho herramientas.
- Gestión de casos `unclear`, `negation`, `question` y `steps` en las evaluaciones del autor (categorías del dataset, no herramientas).
- Capacidad multilingüe: únicamente inglés.
- No existen habilidades de razonamiento general, matemáticas, código, visión ni audio documentadas más allá del propósito de function calling.

## Casos de uso

- Apertura de aplicaciones por voz o texto en un asistente Android: el modelo emite `open_app` con el identificador de app extraído de la petición; el filtro `copied.py` impide que se invoque una app cuyo nombre no figure literalmente en el texto.
- Creación de recordatorios y alarmas: `set_alarm` convierte peticiones cortas en llamadas con hora y etiqueta; desviar a `SERVER` las variantes ambiguas.
- Gestión de agenda: `create_event` y `get_calendar` cubren creación y consulta de eventos; la comprobación de título literal reduce el riesgo de insertar eventos inventados.
- Compartir texto desde el dispositivo: `share_text` con verificación del contenido compartido, útil en asistentes de accesibilidad o automatización de capturas.
- Consulta de ubicación y notificaciones: `get_location` y `get_notifications` para respuestas rápidas en dispositivo sin llamar a la nube en peticiones simples.
- Búsqueda de contactos: `find_contact` sobre peticiones tipo "busca a X"; las variantes fonéticas ("find Teun" → nombre "Tees") son el caso de fallo documentado y se envían al servidor.
- Enrutado de peticiones complejas: el modelo actúa como clasificador de primera línea en un pipeline de asistente, enviando a un LLM de mayor tamaño todo lo que no coincida con las ocho herramientas.

## Benchmarks y rendimiento

Resultados reportados por el autor de la model card. "Right" significa herramienta esperada con argumentos esperados (o ausencia de llamada para peticiones `SERVER`); "wrong call" es cualquier otra llamada válida, el resultado peligroso porque el teléfono ejecuta una acción equivocada.

| Conjunto | Líneas | Wrong calls, solo modelo | Right, solo modelo | Wrong calls, con check | Right, con check |
|---|---:|---:|---:|---:|---:|
| `validation` | 800 | 1 (0,1 %) | 95,1 % | 1 (0,1 %) | 95,1 % |
| `unseen` | 360 | 8 (2,2 %) | 89,2 % | 2 (0,6 %) | 89,6 % |
| `outside` | 1.073 | 6 (0,6 %) | 90,3 % | 2 (0,2 %) | 90,3 % |
| `test2` | 60 | 2 (3,3 %) | 92,5 % | 1 (1,7 %) | 92,5 % |

Como referencia, el modelo base `google/functiongemma-270m-it` sin ajustar obtiene un 20,1 % de llamadas erróneas y un 40,7 % de aciertos en `validation`.

Desglose de `validation` con check (800 líneas): 774 aciertos, 1 llamada errónea y 25 fallbacks. Por herramienta: `find_contact` 56/0/11, `create_event` 64/1/2, `get_calendar` 60/0/7, `share_text` 63/0/4, `set_alarm` 66/0/1; el resto sin errores ni fallbacks.

Desglose de `test2` con check (60 peticiones): 57 aciertos, 1 llamada errónea y 2 fallbacks. Los tres casos no correctos: `open_app` con "start up my plantpal app"; fallback en `get_location` con "Look up my GPS position, I need the latitude and longitude for a form"; y fallback en `find_contact` con "find Teun in my contacts" ("Tees"). Nota del autor: 6 de las 60 peticiones aparecen en los datos de entrenamiento con otra fecha; sin ellas, el modelo con check tiene 1 llamada errónea en 54.

## Requisitos de hardware

- El modelo tiene 268,1 millones de parámetros y el repositorio ocupa 0,6 GB, por lo que la inferencia en precisión completa necesita menos de 1 GB de VRAM; en cuantizaciones de 4 u 8 bits quedaría por debajo de 0,5 GB, aunque los tipos de cuantización concretos no están documentados en la model card.
- Cabe en cualquier GPU de consumo, incluso en GPU integradas o en CPU; está pensado para ejecutarse en dispositivo (tags `android`).
- GPU recomendadas: no hay recomendaciones publicadas; el tamaño permite ejecución sin GPU en la mayoría de móviles modernos.
- Opciones de despliegue: compatibilidad con `transformers` y con text-generation-inference (tags `endpoints_compatible`), además de vLLM o llama.cpp si se dispone de pesos convertidos, que no se publican en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Función principal | Rendimiento documentado |
|---|---|---|---|---|---|
| `tobrun/functiongemma-270m-it-amos-mobile-actions` | 268 M | no disponible | Gemma | 8 herramientas Android + `SERVER` | 95,1 % aciertos / 0,1 % errores en validación con check |
| `google/functiongemma-270m-it` (base) | 268 M | no disponible | Gemma | Function calling general | 40,7 % aciertos / 20,1 % errores en validación |
| Modelos de tool calling de tamaño medio (p. ej. Gemma 3 4B IT) | varios miles de millones | no disponible para esta comparación | Gemma | Function calling general | no disponible en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo cubre las ocho herramientas listadas; no es un model general de function calling y no se ha probado con otras.
- El autor advierte de que el modelo por sí solo no respeta los límites declarados (2 % máximo de llamadas erróneas en validación y unseen, y un máximo de 1 en test2) y que debe usarse siempre junto con la comprobación de `copied.py`.
- Sesgo y riesgo de alucinación: el fallo típico documentado es la corrupción de argumentos (`find Teun` → `Tees`), que se mitiga con el check literal pero no se elimina.
- Los resultados sin check en `unseen` (2,2 %) y en `test2` (3,3 %) superan los límites que el autor se fijó.
- Sobreestimación de las métricas: el check se añadió tras ver los errores en `unseen`; se compararon muchos modelos sobre `validation` y `unseen` y se añadieron líneas de entrenamiento derivadas de esos errores; `test2` solo tiene 60 líneas, por lo que un error decide el resultado.
- El conjunto `test` original del dataset no es válido como prueba porque un modelo anterior falló en él con 6 llamadas erróneas y el trabajo posterior usó la causa de ese fallo.
- Idiomas: solo inglés; no se documenta comportamiento en castellano.
- Licencia Gemma: existen restricciones y obligaciones de uso comercial, aunque no se detallan en la información disponible.
- Uso en producción: la carga de trabajo asume un servidor de respaldo para todo lo que el modelo marque como `SERVER` o rechace el check.

## Enlaces

- Hugging Face: https://huggingface.co/tobrun/functiongemma-270m-it-amos-mobile-actions
- Dataset: https://huggingface.co/datasets/tobrun/amos-mobile-actions
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Fichero de comprobación mencionado: `copied.py` (mencionado en la model card; no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
