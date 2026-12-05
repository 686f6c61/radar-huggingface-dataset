# PrevonFounder/prevon-pulse-mk8

## Resumen

Prevon Pulse MK8 es un ajuste fino (fine-tune) de FunctionGemma, el modelo de Google especializado en function calling, orientado a la selección de acciones y al relleno de argumentos dentro de la aplicación de notas Prevon. Desarrollado por PrevonFounder, el modelo parte de `google/functiongemma-270m-it` y conserva su escala reducida de aproximadamente 268 millones de parámetros, lo que lo hace apto para inferencia completamente en dispositivo (on-device) en moviles, portatiles y equipos de sobremesa.

Su proposito concreto no es la generacion de texto libre, sino actuar como enrutador de herramientas: recibe un menu de tools (renombradas, enmascaradas y barajadas durante el entrenamiento), decide cual encaja con la peticion del usuario, rellena sus argumentos y se detiene tras una unica llamada. Ademas, esta entrenado para responder `NoMatchingAction` cuando ninguna herramienta encaja, lo que reduce falsos positivos en produccion.

La relevancia actual del modelo reside en su enfoque de despliegue: se distribuye en formato LiteRT-LM (Android, iOS, Apple Silicon y Windows) y GGUF Q8_0 para llama.cpp, con pesos bf16 en safetensors como fuente. Es un ejemplo de fine-tune vertical de un modelo pequeno para una tarea acotada, con evaluacion end-to-end sobre el motor real de inferencia en lugar de metricas teoricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de FunctionGemma 270M) |
| Parametros totales | 268.098.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos bf16 en safetensors; litertlm |
| Idiomas soportados | no disponible |
| Licencia | gemma-prevon-model-terms (license: other) |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0), litertlm |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full fine-tune) de `google/functiongemma-270m-it`, un transformer decoder-only de 270M parametros. No se introduce ninguna modificacion arquitectonica: se reutiliza la estructura del modelo base y se ajustan todos sus pesos. El entrenamiento se realizo sobre 90.613 filas que cubren 79 herramientas, durante 1 epoca, con learning rate de 1.5e-5, 32 filas por paso y calculo de perdida unicamente sobre los tokens de respuesta (loss on answer tokens only). El entrenamiento se ejecuto en chips Tenstorrent Blackhole.

Los pesos publicados son una mezcla de pesos en fp32 (blend 75/25, etiquetado mk69_a25) de dos promedios de tres semillas que comparten el mismo modelo de partida; se trata de un weight averaging sin entrenamiento adicional. El repositorio incluye la carpeta `training/` con los ajustes de ejecucion, el hash de los datos y las curvas de perdida, lo que aporta trazabilidad del proceso. El modelo esta entrenado especificamente para leer el menu de herramientas que se le entrega, tolerar renombrados, enmascarados y barajados, y detenerse tras una sola llamada.

## Capacidades

- Seleccion de herramientas (tool selection) sobre un menu dado, incluyendo herramientas renombradas, enmascaradas y barajadas.
- Relleno de argumentos (argument filling) para la herramienta elegida, con valores concretos.
- Deteccion de peticiones sin herramienta adecuada, respondiendo `NoMatchingAction` en lugar de forzar una llamada.
- Terminacion autonoma tras una unica llamada (single-call stop), sin cadenas de llamadas.
- Function calling orientado a aplicacion de notas: recordatorios, alarmas, ajustes, sugerencias, checklists, carpetas, estadisticas y navegacion.
- Inferencia completamente en dispositivo (on-device), sin dependencia de servidor.
- Capacidades multilingues: no disponible.
- Generacion de texto libre, razonamiento general, codigo o matematicas: no es el objetivo del modelo y no se documentan.

## Casos de uso

- Asistente de voz o texto dentro de la app Prevon: el modelo interpreta la peticion del usuario, elige la accion correcta del menu y rellena sus argumentos, con latencias medianas de entre 0,74 y 8,77 segundos por llamada segun el conjunto de prueba y el menu mostrado.
- Enrutado de comandos en aplicaciones de notas: con un menu oracle alcanza un 99,5% end-to-end y un 99,6% de herramienta correctamente nombrada, lo que lo hace adecuado para desambiguar acciones como abrir una nota, renombrarla o cambiar un ajuste.
- Gestion de recordatorios y alarmas: los conjuntos G2 (recordatorios, alarmas, ajustes, sugerencias y checklists) alcanzan un 91,6% end-to-end, suficiente para flujos de productividad personal en dispositivo.
- Rechazo controlado de peticiones fuera de alcance: el modelo responde `NoMatchingAction` ante peticiones que no encajan, con tasas de rechazo correcto del 81,9% al 98,1% en los conjuntos de near-miss, lo que evita ejecutar acciones erroneas.
- Despliegue movil sin conectividad: al distribuirse en formato litertlm para Android e iOS, permite integrar el enrutado de acciones en apps que deben funcionar offline y sin coste de inferencia en la nube.
- Integracion en pipelines de escritorio: la variante GGUF Q8_0 permite ejecutar el modelo con llama.cpp en Mac Intel y otros entornos de escritorio, util para pruebas, prototipado o herramientas internas.
- Control de calidad y regresion de menus de herramientas: los conjuntos G5 y G10 permiten verificar que el modelo mantiene el rendimiento sobre herramientas ya conocidas (96,7% end-to-end en G5) y sobre herramientas nuevas (85,0% en G10).

## Benchmarks y rendimiento

Los resultados se obtuvieron sobre el archivo `.litertlm` exportado, con el motor real LiteRT-LM en CPU, sobre conjuntos de prueba escritos por el modelo y nunca usados en entrenamiento.

| Test | Filas | End-to-end | Herramienta correcta | Rechazo incorrecto | Rechazo correcto | Median s/call |
|---|---|---|---|---|---|---|
| G1 real3, menu oracle | 600 | 99,5% | 99,6% | 0,4% | 98,1% | 1,17 |
| G1 real3, una herramienta | 600 | 95,2% | 99,8% | 0,2% | 88,5% | 1,42 |
| G1 real3, tres herramientas | 600 | 97,3% | 98,0% | 0,2% | 94,2% | 5,84 |
| G1 real3, bucket menus | 600 | 98,8% | 98,9% | 0,2% | 98,1% | 5,29 |
| G2 real4 (bucket) | 521 | 91,6% | 95,0% | 2,8% | 63,2% | 1,6 |
| G3 real7 (bucket) | 214 | 90,7% | 97,8% | 0,0% | 51,5% | 4,14 |
| G4 real8 (bucket) | 194 | 89,7% | 93,5% | 1,8% | 62,5% | 4,08 |
| G5 real8b regresion (bucket) | 270 | 96,7% | 96,7% | 1,1% | 0,0% | 1,4 |
| G6 real3 completo, una herramienta | 3359 | 95,3% | 99,7% | 0,3% | 93,8% | 0,75 |
| G7 real3 completo, politica de menu | 3352 | 95,9% | 99,0% | 0,4% | 94,4% | 0,74 |
| G8 real9 (bucket) | 121 | 99,2% | 99,2% | 0,8% | 0,0% | 5,94 |
| G9 near-miss (bucket) | 364 | 87,9% | 94,0% | 4,4% | 81,9% | 8,72 |
| G9 near-miss (una herramienta) | 364 | 90,7% | 96,2% | 3,8% | 85,2% | 5,24 |
| G9b near-miss dificil (bucket) | 600 | 75,3% | 90,0% | 5,3% | 60,7% | 8,77 |
| G9b near-miss dificil (una herramienta) | 600 | 81,0% | 92,3% | 7,7% | 69,7% | 4,93 |
| G10 herramientas nuevas MK7 (bucket) | 293 | 85,0% | 85,0% | 5,8% | 0,0% | 7,1 |

Calidad de argumentos en real8b (porcentaje sobre filas con herramienta correctamente nombrada): destacan AddEvent con 82,8% exactos, ChangeSetting con 82,6%, GetNoteStats con 96,0%, GetWritingStats con 88,2% y SetChecklistItem con solo 33,3% exactos (50,0% cercanos). No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 268M parametros, en bf16 requiere aproximadamente 0,54 GB solo para pesos; en Q8_0 ronda los 0,27 GB. Con overhead de runtime, cabe holgadamente en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; el modelo esta pensado para CPU en moviles y escritorio. En servidor, cualquier GPU moderna (RTX 3060 en adelante, A100, H100) lo ejecuta sin problema, aunque es sobredimensionada para esta carga.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en GPUs integradas.
- Opciones de despliegue: LiteRT-LM (Android, iOS, Apple Silicon Mac, Windows) y llama.cpp (Intel Mac) mediante el GGUF Q8_0; los pesos safetensors permiten cargarlo con transformers.
- Latencia y throughput: la model card reporta latencias medianas por llamada de 0,74 a 8,77 segundos en CPU con LiteRT-LM, dependiendo del tamano del menu y del conjunto de prueba. No se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prevon Pulse MK8 | 268M | no disponible | Function calling vertical para app de notas | gemma-prevon-model-terms | Hugging Face (safetensors, GGUF, litertlm) |
| google/functiongemma-270m-it | 270M | no disponible | Function calling general | Gemma Terms of Use | Hugging Face |
| Modelos de function calling de mayor escala | no disponible | no disponible | Function calling general | variable | variable |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. El modelo base FunctionGemma 270M es el referente directo; Prevon Pulse MK8 lo especializa en un dominio concreto y anade formatos de despliegue en dispositivo.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para el enrutado de acciones de la app Prevon; su uso fuera de ese dominio no esta validado y probablemente produzca resultados pobres.
- El rendimiento cae de forma notable en conjuntos de near-miss dificiles: G9b alcanza un 75,3% end-to-end en bucket menus, con un 60,7% de rechazo correcto.
- La calidad de argumentos es irregular: SetChecklistItem solo logra un 33,3% de valores exactos y SetAlarm un 50,0%, lo que puede requerir validacion posterior en produccion.
- Los conjuntos de evaluacion fueron escritos por el modelo y sus frases no se publican, lo que limita la reproducibilidad externa de las cifras.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue; se desconoce su rendimiento fuera del ingles.
- Riesgo de alucinacion: al ser un modelo de 270M, puede generar argumentos plausibles pero incorrectos; se recomienda validar los argumentos antes de ejecutar acciones destructivas.
- La licencia `gemma-prevon-model-terms` es de tipo "other" y remite a los terminos de Prevon y a los Gemma Terms of Use; es necesario revisar ambas antes de cualquier uso comercial.
- El modelo se detiene tras una unica llamada, por lo que no soporta razonamiento multi-paso ni cadenas de herramientas.
- La fecha de creacion del repositorio (2026-12-05) y el hecho de no tener descargas ni likes indican que es un lanzamiento muy reciente y sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrevonFounder/prevon-pulse-mk8
- Terminos de licencia de Prevon: https://prevon.ai/model-terms
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
