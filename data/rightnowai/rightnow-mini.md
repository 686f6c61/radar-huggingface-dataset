# RightNowAI/RightNow-Mini

## Resumen

RightNow Mini es un paquete de inferencia y evaluación construido sobre el modelo abierto Inkling 2 Mini de Thinking Machines Lab. No introduce pesos nuevos: los pesos son exactamente los originales de Inkling 2 Mini (20,19 GB), y todo el trabajo se concentra en el motor de servicio y en una estrategia de uso denominada "deep mode". El repositorio, publicado bajo licencia Apache-2.0, incluye el script del motor, los scripts de preparación del modelo borrador y los resultados en bruto de cada medición.

El modelo base es un transformer de arquitectura MoE (según las etiquetas del repositorio) orientado a generación de texto y tareas de agente de programación, con soporte únicamente para inglés. La aportación principal de RightNow Mini es de rendimiento: sirve el modelo a 729,6 tokens por segundo en un solo stream y una sola GPU, frente a 257,7 tokens por segundo de vLLM sin decodificación especulativa, es decir, 2,83 veces más rápido. En modo deep, con 32 intentos por tarea, resuelve 92 de 100 tareas de SWE-bench Verified, frente a 75 con un único intento.

Es relevante ahora porque demuestra que buena parte del margen de mejora en modelos abiertos de código está en el sistema que los rodea (motor de decodificación especulativa y agregación de intentos) y no solo en los pesos, y lo publica de forma reproducible con scripts y resultados crudos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiquetas del repositorio; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos de referencia ocupan 20,19 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos originales de Inkling 2 Mini, 20,19 GB) |

## Arquitectura y entrenamiento

RightNow Mini no entrena ni afina pesos: reutiliza el archivo de pesos original de Inkling 2 Mini de Thinking Machines Lab, de 20,19 GB. El autor probó además una copia afinada y dos copias más pequeñas del modelo, y ninguna superó al original, por lo que la versión publicada ejecuta los pesos sin modificar; esos experimentos están documentados en `results/train.md` y `results/size.md`.

La innovación técnica está en el motor: un script que levanta un servidor compatible con la API de OpenAI sobre vLLM con decodificación especulativa. Un modelo borrador pequeño, Inkling 2 Mini DFlash2 de incoai, propone los siguientes tokens y el modelo principal acepta o rechaza cada uno. El script `engine/build_drafter.py` prepara el borrador en tres pasos: le asigna los embeddings normalizados de Inkling 2 Mini, fija la lista de capas que el borrador lee y desactiva el límite de logits del borrador. No se entrena nada. La segunda pieza, el deep mode, ejecuta el agente de programación varias veces a temperatura 0,8 y conserva el parche en el que coinciden la mayoría de las ejecuciones, sin necesidad de suite de tests ni de un segundo modelo.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation`.
- Programación y tareas de agente de código: el benchmark se ejecuta con mini-swe-agent 2.4.6, que proporciona al modelo una única herramienta, una shell de bash.
- Razonamiento multi-paso dentro de bucles de agente (editar, ejecutar, corregir) en tareas de reparación de código.
- Deep mode: agregación por consenso de hasta 32 intentos por tarea para aumentar la tasa de acierto.
- Decodificación especulativa integrada en el servidor, con opción `DRAFT=0` para desactivarla y recuperar la salida exacta del motor plano.
- Servidor compatible con la API de OpenAI, lo que facilita integrarlo en clientes y frameworks existentes.
- Capacidades multilingües: solo inglés declarado.
- No se documentan tool calling genérico, visión, audio ni modo de razonamiento explícito más allá del deep mode.

## Casos de uso

- Reparación automática de bugs en repositorios: ejecutar el agente con deep mode sobre un issue concreto y quedarse con el parche consensuado; con 32 intentos la tasa de resolución medida es del 92 % en el subconjunto de SWE-bench Verified, lo que lo hace adecuado para colas de tareas donde el coste de reintentos es aceptable.
- Generación de parches en pipelines de CI: el servidor compatible con OpenAI permite conectar el agente a un flujo que abra pull requests automáticas y valide con los tests del propio repositorio.
- Asistentes de código interactivos de baja latencia: con 729,6 tokens por segundo en un solo stream, la espera percibida en autocompletado y edición asistida se reduce frente a los 257,7 tokens por segundo del motor plano.
- Servicio multi-cliente con 64 streams concurrentes: el motor sostiene 10.323 tokens por segundo en total, un 56 % más que vLLM sin borrador, útil para equipos que comparten una única GPU.
- Evaluación reproducible de sistemas de agentes: el repositorio incluye `eval/subset.json`, los scripts y los resultados crudos, por lo que sirve como banco de pruebas para comparar motores de inferencia con las mismas 100 tareas.
- Sustitución de motor de inferencia sin cambiar de modelo: al mantener los pesos originales, un equipo que ya usa Inkling 2 Mini puede adoptar el servidor de RightNow Mini y medir la mejora de throughput sin revalidar el modelo en sí.
- Tareas de código con presupuesto de cómputo variable: el deep mode permite escalar de 1 a 32 intentos según la criticidad de la tarea, pasando de 75 a 92 tareas resueltas sobre 100.

## Benchmarks y rendimiento

Rendimiento del motor (una GPU, 64 prompts de código, 512 tokens nuevos por prompt, decodificación greedy):

| Configuración del motor | Un stream (tokens/s) | 64 streams (tokens/s totales) |
|---|---|---|
| vLLM sin drafting | 257,7 | 6.579 |
| SGLang sin drafting | 224,9 | 4.983 |
| SGLang con la cabeza borradora del modelo | 422,5 | 5.888 |
| vLLM con la cabeza borradora del modelo | 548,0 | 8.437 |
| Motor RightNow Mini | 729,6 | 10.323 |

Codificación (100 tareas de SWE-bench Verified elegidas al azar, agente mini-swe-agent 2.4.6, temperatura 0,8):

| Configuración | Intentos por tarea | Tareas resueltas de 100 |
|---|---|---|
| Un intento | 1 | 75 (mediana de 32 ejecuciones, rango 70-83) |
| Deep mode | 2 | 81 |
| Deep mode | 4 | 86 |
| Deep mode | 8 | 90 |
| Deep mode | 16 | 90 |
| Deep mode | 32 | 92 |
| Opus 5.5 (referencia) | 1 | 94 |

## Requisitos de hardware

- Los pesos originales ocupan 20,19 GB en disco, por lo que la inferencia requiere una GPU con al menos ese orden de VRAM; el tamaño exacto en VRAM no está publicado.
- Las mediciones se realizaron en una sola GPU, sin especificar el modelo; no hay datos de VRAM pico ni de GPU concretas recomendadas.
- No se indica si cabe en GPU de consumo; con 20,19 GB de pesos, las tarjetas de 24 GB quedarían muy justas y no hay confirmación del autor.
- Despliegue: servidor propio basado en vLLM con decodificación especulativa y API compatible con OpenAI; el script de preparación del borrador es `engine/build_drafter.py`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia del primer token: 47,8 ms con drafting frente a 42,0 ms del motor plano, es decir, 5,8 ms adicionales.
- Throughput: 729,6 tokens/s en un stream y 10.323 tokens/s agregados en 64 streams.

## Comparativa con modelos similares

| Modelo | Pesos | Motor y rendimiento | SWE-bench Verified (100 tareas) | Licencia |
|---|---|---|---|---|
| Inkling 2 Mini (Thinking Machines Lab) | 20,19 GB | vLLM plano: 257,7 tokens/s; receta rápida propia: 548,0 tokens/s | 75 con un intento; sin deep mode | no disponible en la información |
| RightNow Mini | Los mismos 20,19 GB | Motor propio: 729,6 tokens/s | 75 con un intento; 92 con 32 intentos | Apache-2.0 |
| Opus 5.5 (referencia del autor) | no disponible | no disponible | 94 con un intento | propietaria |

La comparación con Opus 5.5 es solo de referencia en la tarea de código; no hay datos de parámetros, contexto ni licencia. Frente a Inkling 2 Mini, la diferencia es exclusivamente de motor y metodología, no de pesos.

## Limitaciones y advertencias

- El drafting altera el texto exacto: en 200 prompts de prueba solo 6 coincidieron token a token con el motor plano, el mismo resultado que la receta de cabeza borradora de vLLM. Para reproducir la salida exacta hay que arrancar con `DRAFT=0`.
- El deep mode multiplica el coste de inferencia hasta 32 veces por tarea; la ganancia de 75 a 92 tareas resueltas debe valorarse frente a ese coste.
- El resultado de 92/100 corresponde a un subconjunto de 100 tareas de SWE-bench Verified elegido al azar, no al conjunto completo; la mediana de un intento es 75 con un rango de 70 a 83, lo que indica variabilidad apreciable.
- El modelo solo declara inglés; no hay soporte multilingüe documentado.
- No hay información sobre sesgos, riesgo de alucinación, longitud de contexto ni comportamiento fuera de tareas de código.
- La licencia Apache-2.0 del repositorio cubre los scripts y resultados; los pesos provienen de Inkling 2 Mini y su licencia no se detalla en la información disponible, por lo que conviene verificarla antes de uso comercial.
- El agente evaluado dispone solo de una shell de bash; no se han medido capacidades de tool calling estructurado ni de otros dominios.
- No se especifica la GPU empleada en las mediciones, por lo que los números de throughput no son directamente extrapolables a otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RightNowAI/RightNow-Mini
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo borrador Inkling 2 Mini DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
