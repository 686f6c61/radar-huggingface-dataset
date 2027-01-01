# obuntu-os/obuntu-verifier-v2

## Resumen

OSmund Verifier v2 (publicado bajo el nombre `obuntu-os/obuntu-verifier-v2`) es un verificador post-accion y de objetivo (`goal_done` y `step_worked`) para el agente de escritorio OSmund Pilot. Lo desarrolla el proyecto OSmund (antes Obuntu) y se distribuye como un fichero JSON de 4,6 KB que se ejecuta en CPU en menos de 1 ms sin dependencias de numpy ni ONNX.

No es un modelo de lenguaje: es un clasificador lineal de dos cabezas que puntúa, a partir de diferencias de pantalla enmascaradas y de la descripción del objetivo, si un paso ha funcionado y si la tarea se ha completado. Su relevancia ahora es que demuestra que una pieza de verificación de agentes de interfaz gráfica puede resolverse con estadística convexa exacta, entrenamiento reproducible y despliegue trivial en lugar de con un LLM o un clasificador neuronal pesado.

La versión v2 mejora a v1 en AUC y precisión sobre familias de evaluación no vistas (3 familias, nunca usadas en entrenamiento ni ajuste) y reduce el tamaño del artefacto, manteniendo compatibilidad directa con `verifier-v1.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos cabezas lineales con regularización L2 sobre características de diferencia de pantalla enmascaradas frente al objetivo (`goal_done`: 28 características; `step_worked`: 46 características) |
| Parametros totales | No disponible (no se publica el número de parámetros; el artefacto completo ocupa 4,6 KB en JSON) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; no procesa secuencias de tokens) |
| Tipos de cuantizacion | No aplica; los pesos se almacenan en float64 en el JSON (esquema `obuntu-verifier-model/1`, `version: "v2"`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | JSON (`verifier-v1.json` como nombre de fichero compatible; archivo `obuntu-model-verifier-v2.tar.gz`) |

## Arquitectura y entrenamiento

El modelo consta de dos cabezas lineales regularizadas con L2 resueltas mediante L-BFGS convexo exacto en float64 (`computer/verifier_model.py`). La cabeza `goal_done` usa 28 características y la cabeza `step_worked` usa 46; ambas operan sobre características de diferencia de pantalla enmascaradas y el objetivo de la tarea. No hay redes neuronales, árboles ni componentes no convexos.

La selección de hiperparámetros (fuerza de regularización `l2` y ponderación de muestras equilibrada por familia) se hizo exclusivamente por validación cruzada Leave-One-Family-Out sobre las 14 familias de entrenamiento, con estandarización de características calculada dentro de cada pliegue. La calibración de Platt y los umbrales de decisión se derivan únicamente de las predicciones out-of-fold de LOFO sobre entrenamiento. El conjunto de entrenamiento comprende 209 episodios observables de OSmund Gym repartidos en 14 familias: 1.093 filas y 209 positivos para `goal_done`, y 1.050 filas y 210 positivos para `step_worked`. No se emplearon datos de validación externos ni benchmarks públicos.

## Capacidades

- Clasificación binaria de finalización de objetivo (`goal_done`) con probabilidad calibrada mediante Platt.
- Clasificación binaria de éxito de un paso concreto (`step_worked`) a partir de la transición de pantalla observada.
- Verificación post-acción de bajo coste: menos de 1 ms por inferencia en CPU y sin dependencias de numpy ni ONNX.
- Integración en el bucle del agente de escritorio OSmund Pilot (`computer/verifier.py`): la salida `"no"` con alta confianza de `step_worked` (`p <= 0.17`) añade una nota de aviso `not_progress` y activa `ask_llm = True`; nunca termina una tarea ni omite una comprobación del LLM.
- Compatibilidad directa con `verifier-v1.json` como reemplazo inmediato (esquema `obuntu-verifier-model/1`, versión `v2`).
- No dispone de generación de texto, tool calling, razonamiento multi-paso propio, visión ni capacidades multilingües más allá del inglés.

## Casos de uso

- Control de bucles infinitos en agentes de escritorio: cuando el agente repite acciones sobre la misma ventana, `step_worked` devuelve `"no"` con alta confianza y activa la consulta al LLM para replantear el plan, evitando reintentos ciegos.
- Verificación de transiciones en pipelines de automatización GUI: tras cada clic o envío de formulario se comprueba si la pantalla ha cambiado según lo esperado, con un coste por paso inferior a 1 ms que no penaliza la latencia del bucle.
- Despliegue en máquinas sin GPU ni aceleradores: al ser un JSON de 4,6 KB en Python puro, se instala mediante `obuntu-model-fetch verifier` y funciona en entornos de escritorio modestos o contenedores mínimos.
- Telemetría y monitorización de agentes: las puntuaciones de `goal_done` y `step_worked` pueden registrarse para detectar familias de tareas con tasas de éxito anómalas antes de escalar a revisión humana.
- Ahorro de llamadas al LLM: al filtrar pasos claramente fallidos con la cabeza `step_worked` (precisión del 98,0 % en la nota de "no" confiante), se evitan consultas innecesarias al modelo principal en casos de no progreso evidente.
- Auditoría reproducible de verificadores: al entrenarse con LOFO y almacenarse en JSON con sumas SHA-256 publicadas, el modelo se puede auditar y reproducir en entornos regulados.
- Investigación en agentes de interfaz: sirve como línea base ligera para comparar verificadores neuronales frente a clasificadores lineales calibrados en tareas de computer-use.

## Benchmarks y rendimiento

Evaluación held-out en OSmund Gym (3 familias no vistas, 230 y 235 filas respectivamente, nunca usadas en entrenamiento ni ajuste):

| Metrica | Verifier v1 | Verifier v2 | Delta |
|---|---:|---:|---:|
| Tamano del artefacto | 5,3 KB | 4,6 KB | -0,7 KB |
| `goal_done` AUC (n=230, 43 pos) | 0,9422 | 0,9557 | +0,0135 |
| `goal_done` accuracy @ 0,5 | 89,1 % | 90,9 % | +1,8 pts |
| `goal_done` ECE | 0,070 | 0,066 | -0,004 |
| `step_worked` AUC (n=235, 47 pos) | 0,9281 | 0,9387 | +0,0106 (IC 95 % [+0,0013, +0,0216]) |
| `step_worked` accuracy @ 0,5 | 89,8 % | 93,2 % | +3,4 pts |
| `step_worked` precisión del "no" confiante (cabeza en producción) | 96,3 % (155/161, 6 falsas alarmas) | 98,0 % (150/153, 3 falsas alarmas) | +1,7 pts |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- CPU: cualquier procesador capaz de ejecutar Python; inferencia inferior a 1 ms por paso según el autor.
- GPU: no necesaria ni utilizada.
- Cabe en hardware consumer y en servidores sin acelerador, incluidos contenedores mínimos sin numpy ni ONNX.
- Opciones de despliegue: integración nativa en OSmund mediante `obuntu-model-fetch verifier`; el artefacto JSON puede cargarse directamente desde Python puro (`computer/verifier_model.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: `< 1 ms` en CPU. Throughput no disponible.
- Distribución: `obuntu-model-verifier-v2.tar.gz` (SHA-256 `85f2692a6cd4d593ca72050730140125109bf0fe80cecdf56d4d403b3e3a5cba`).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OSmund Verifier v2 | Clasificador lineal de 2 cabezas (JSON) | 4,6 KB | No aplica | `goal_done` AUC 0,9557; `step_worked` AUC 0,9387 | MIT | Hugging Face + GitHub Release |
| OSmund Verifier v1 | Clasificador lineal de 2 cabezas (JSON) | 5,3 KB | No aplica | `goal_done` AUC 0,9422; `step_worked` AUC 0,9281 | MIT | Hugging Face |
| Verificadores basados en LLM (p. ej. comprobación con un modelo grande) | Modelo generativo general | Millones a miles de millones de parámetros | Depende del modelo | No comparable (no hay evaluación común publicada) | Variable | Variable |

No se han identificado en la información disponible otros verificadores de agentes de escritorio con métricas comparables.

## Limitaciones y advertencias

- La evaluación held-out solo cubre 3 familias no vistas y 47 pasos positivos, con transiciones negativas sintéticas; la tasa real de falsas alarmas en GUI depende de la riqueza del árbol de accesibilidad de cada aplicación.
- La cabeza `goal_done` no está conectada a la lógica de producción: ningún umbral alcanza el 99 % de precisión en entrenamiento, por lo que su uso debe considerarse informativo o experimental.
- La cabeza `step_worked` solo actúa como aviso (`not_progress` y `ask_llm = True`); no puede terminar tareas ni saltarse comprobaciones, lo que limita su utilidad como verificador autónomo.
- Entrenamiento pequeño (209 episodios, 14 familias) y sin datos externos: el riesgo de sobreajuste a las familias observadas y de generalización pobre a nuevas aplicaciones es real.
- Riesgo de clasificación errónea en pasos ambiguos o en aplicaciones con poca información de accesibilidad; la probabilidad de cola puede estar mal calibrada fuera de la distribución de entrenamiento.
- Idioma: solo inglés (`en`). La documentación y las etiquetas del agente están en inglés.
- Licencia MIT sin restricciones para uso comercial según la model card; conviene revisar `LICENSE.txt` y `LICENSE-NOTES.txt` en el archivo distribuido.
- Nombre heredado: los ficheros conservan el prefijo `obuntu-` por compatibilidad de descargas aunque el proyecto se denomine OSmund; no debe confundirse con el proyecto Ubuntu.
- Reputación y adopción: 0 descargas y 0 likes en Hugging Face en la fecha de actualización, sin validación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/obuntu-os/obuntu-verifier-v2
- Web del proyecto OSmund: https://osmund.uk
- GitHub Release `model-verifier-v2`: https://github.com/osmund-os/obuntu/releases/tag/model-verifier-v2
- Code runner del proyecto: `computer/verifier_model.py` y `computer/verifier.py` (referenciados en la model card)
- Checksums de ficheros: `verifier-v1.json` (`18f99ec1d564206de20190278cf1054e2f5df0383fe852471f2c11c8bf8fe269`), `LICENSE.txt` (`65d9335fb8eea41060e6ab0da8f7303c4d76c72568b0c6c6ca061bd312e373f7`), `LICENSE-NOTES.txt` (`a799fd8328e1ddb25f6d4772e2382fb838baf781a4d80e5a6580b7cced1c2423`), `MODEL-CARD.md` (`4c6cf3f83feae8d15399a93e610a533695c42d11d21f52814231a04bbc384bd9`), `obuntu-model-verifier-v2.tar.gz` (`85f2692a6cd4d593ca72050730140125109bf0fe80cecdf56d4d403b3e3a5cba`)
