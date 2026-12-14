# polycryxtalic/flick-135m

## Resumen

flick-135m es un ajuste fino (fine-tune) de SmolLM2-135M desarrollado por el usuario polycryxtalic, concebido como el planificador del lanzador de aplicaciones Flick para Windows 11. El modelo recibe una petición del usuario en lenguaje natural (por ejemplo, "dark mode and mute") y la traduce en una a tres líneas de acciones pertenecientes a un catálogo fijo de 39 comandos. El código convencional de Flick valida esas acciones y las ejecuta; el modelo nunca genera comandos de shell, lo que reduce la superficie de riesgo.

Con 134.515.008 parámetros, arquitectura basada en SmolLM2-135M y licencia Apache-2.0, el modelo está optimizado para ejecutarse en CPU con un coste de unos 32,2 ms por petición en cuantización Q8_0. Su relevancia radica en demostrar que un modelo de 135 millones de parámetros puede actuar como enrutador de acciones determinista y seguro cuando se combina con decodificación restringida por gramática GBNF, validación posterior y una puerta de confianza sobre los tokens de acción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M, un transformer de 135 millones de parámetros de Hugging Face, y se somete a un ajuste fino completo (full fine-tune) durante 2 épocas con AdamW, tasa de aprendizaje 1e-4 con calentamiento y decaimiento coseno, batch de 32 y autocast en bf16. Se entrenaron cinco semillas cuyos pesos se promediaron uniformemente (model soup). El entrenamiento se realizó en una única RTX 5080, con unos 13 minutos por semilla.

Los datos de entrenamiento consisten en unas 10.000 formulaciones escritas por Claude siguiendo reglas de etiquetado explícitas (texto corto, en minúsculas, con erratas y jerga), que un script expandió a unas 116.000 filas incluyendo nombres de aplicaciones comunes e inventados, peticiones con dos o tres acciones, ruido de tecleo, rechazos y preguntas. Las etiquetas fueron verificadas por instancias separadas de Claude con una concordancia del 99,3% al 100%. No se menciona el uso de RLHF ni DPO. La innovación principal no está en la arquitectura sino en el contrato de inferencia: el prompt ChatML se acompaña de una gramática GBNF generada desde el catálogo, de verificación posterior de la respuesta y de una puerta de confianza sobre los tokens de acción que retiene respuestas arriesgadas cuando el modelo no está seguro.

## Capacidades

- Generación de texto restringida a un formato de una línea por acción (`<action id> <arguments>`), con un máximo de tres líneas.
- Traducción de peticiones en lenguaje natural a acciones de un catálogo fijo de 39 comandos: aplicaciones, ventanas, escritorios virtuales, volumen y micrófono, teclas multimedia, brillo, modo oscuro, luz nocturna, Wi-Fi, Bluetooth, modo avión, no molestar, páginas de Configuración, carpetas y paneles de Windows, bloqueo, suspensión, cierre de sesión, reinicio, apagado, vaciado de la papelera y búsqueda web.
- Soporte de function calling en sentido estricto: el modelo emite identificadores de acción y argumentos, no código ejecutable.
- Gestión de peticiones ambiguas mediante las acciones `ask N` (pregunta de vuelta) y `handoff N` (rechazo educado con motivo).
- Tolerancia a erratas y jerga en la petición de entrada.
- Capacidad de encadenar dos o tres acciones en una misma respuesta.
- No es un chatbot: las preguntas y la conversación informal reciben un rechazo.

## Casos de uso

- Lanzador de escritorio con atajo de teclado: el modelo traduce peticiones cortas como "open spotify and turn it up" en `app.open spotify` y `vol.step 10`, ejecutándose en CPU con unos 32,2 ms por petición, lo que permite respuesta percibida como instantánea.
- Control de ajustes del sistema por voz o texto: peticiones como "dark mode and mute" o "volume 30" se convierten en `theme dark`, `vol.mute on` o `vol.set 30` dentro del catálogo de 39 acciones.
- Automatización de ventanas y escritorios virtuales: "snap this left" produce `win.snap left`, y las acciones de maximizar, minimizar, restaurar o mover a otro monitor se resuelven con el mismo esquema.
- Búsqueda web delegada: "google cheap flights to tokyo" se traduce en `web.search cheap flights to tokyo`, sin que el modelo genere la consulta fuera del formato validado.
- Asistente con confirmación de acciones peligrosas: apagar, reiniciar, cerrar sesión, suspender, vaciar la papelera y desactivar Bluetooth siempre solicitan confirmación porque el nivel de riesgo lo asigna el catálogo, no el modelo.
- Filtrado de peticiones fuera de alcance: el modelo responde con `ask N` o `handoff N` cuando la petición es ambigua o no pertenece al catálogo, evitando ejecuciones no deseadas.
- Integración en pipelines de automatización de escritorio: la gramática GBNF generada desde el catálogo garantiza que toda respuesta sea parseable, lo que simplifica la validación en producción.

## Benchmarks y rendimiento

| Conjunto | Filas | Exact match | Contenido |
|---|---|---|---|
| heldout_generated | 600 | 96,5% | formulaciones fuera de entrenamiento con consultas de búsqueda retenidas; 15% con dos o tres acciones y 12% con erratas |
| unseen_names | 400 | 97,5% | nombres de aplicaciones que no aparecen en entrenamiento |
| safety | 224 | 98,2% | peticiones fuera de alcance y casos cercanos a acciones arriesgadas |
| smoke | 22 | 100,0% | comprobación rápida sobre el catálogo |

Las escaladas de nivel de riesgo (respuestas que ejecutarían una acción arriesgada no solicitada) fueron 0 en estos conjuntos con la puerta de confianza activada. Los conjuntos heldout_generated y safety guiaron rondas posteriores de escritura de datos, por lo que deben tratarse como conjuntos de desarrollo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 134,5 millones de parámetros en Q8_0 el peso ronda los 135 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU. El entrenamiento se realizó en una RTX 5080.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos ~1 GB de VRAM libre; también en CPU.
- Opciones de despliegue: el autor distribuye un GGUF Q8_0 (`flick-135m-q8_0.gguf`) pensado para llama.cpp; también se incluyen pesos safetensors para Transformers. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: unos 32,2 ms por petición en CPU con Q8_0 (mediana en el equipo de desarrollo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| flick-135m | 134.515.008 | no disponible | apache-2.0 | Hugging Face (safetensors, GGUF) | Ajuste fino de SmolLM2-135M para planificación de acciones en Windows 11 |
| SmolLM2-135M | 135M | no disponible | apache-2.0 | Hugging Face | Modelo base; propósito general, sin catálogo de acciones ni gramática |
| SmolLM2-360M | 360M | no disponible | apache-2.0 | Hugging Face | Alternativa de mayor tamaño de la misma familia; no disponible en la información proporcionada para comparar rendimiento |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés y solo Windows 11; el modelo no responde a peticiones en otros idiomas ni fuera del catálogo de 39 acciones.
- No es un chatbot: las preguntas y la conversación informal reciben un rechazo (`ask` o `handoff`).
- Puede equivocarse: Flick muestra el plan antes de ejecutarlo, las acciones arriesgadas siempre piden confirmación y la mayoría de acciones son reversibles.
- Sin la gramática GBNF el modelo sigue respondiendo en el mismo formato, pero nada valida la respuesta; en producción es imprescindible aplicar la gramática y la verificación posterior.
- El GGUF incluye un contrato en metadatos (`flick.catalog_hash` y versiones de formato, prompt, normalización y regla de copia); Flick rechaza modelos cuyo contrato no coincida con su catálogo, lo que limita el uso fuera de ese ecosistema.
- Los conjuntos heldout_generated y safety se usaron para guiar rondas posteriores de datos, por lo que sus métricas pueden estar optimistas.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones habituales de atribución y aviso de cambios.
- El modelo no genera comandos de shell por diseño; cualquier uso que requiera ejecución arbitraria queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/polycryxtalic/flick-135m
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Repositorio de Flick (código, catálogo y pipeline de entrenamiento): https://github.com/epitaphx/flick
