# ounasah/microduck-sprint-mdopt-remix

## Resumen

`ounasah/microduck-sprint-mdopt-remix` es un artefacto ONNX para robótica de simulación, publicado por el usuario ounasah como fine-tune del modelo `HlibPlakhtii/microduck-sprint-quicksilver-v5`. No es un modelo de lenguaje: es una política de control entrenada para la prueba de sprint de 2 metros de la Microduck Arena, una competición de simulación organizada en torno al robot MicroDuck de Pollen Robotics. El pipeline declarado en Hugging Face es `robotics` y la etiqueta principal es `microduck-policy`.

El autor reconoce explícitamente que el modelo no mejora a su base: obtiene el mismo tiempo medio de 0,816 s sobre las cinco salidas oficiales, a 0,2 m/s. La modificación consiste en añadir una capa adicional de búsqueda exacta por observación (lookup) sobre el `policy.onnx` original, con secuencias de acción rebuscadas para las salidas 2 a 5 a partir de los pasos de control 26-28. Las diferencias de tiempo de cruce de línea son de microsegundos, por lo que los tiempos oficiales quedan idénticos.

Se trata, por tanto, de un artefacto de investigación orientado a la competición y al estudio de técnicas de búsqueda de caja negra (sep-CMA-ES, ES, PGPE, SPSA, hill climbing, basin hopping con successive halving), no de un componente apto para despliegue en un robot físico. El propio autor advierte que es un resultado in-sample y que no debe cargarse en un MicroDuck real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política exportada a ONNX (operadores e inicializadores del `policy.onnx` base, más una capa de lookup exacto por observación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la "entrada" es la observación del simulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx` con inicializadores adicionales `mdopt_*`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la red de política de quicksilver-v5 exportada a ONNX, conservando todos los operadores e inicializadores originales. Sobre ella se añade una capa de lookup de observación exacta con inicializadores prefijados `mdopt_*`, siguiendo el mismo patrón que las capas upstream: comando enmascarado y tolerancia L-inf de 1e-7. Esta capa contiene secuencias de acción rebuscadas para las salidas 2, 3, 4 y 5, con 40, 39, 38 y 40 filas respectivamente, activas desde los pasos de control 26-28. La salida 1 permanece intacta respecto a quicksilver-v5.

El proceso de búsqueda se ejecutó en CPU mediante optimización de caja negra con múltiples algoritmos (sep-CMA-ES, ES, PGPE, SPSA, hill climbing y basin hopping con successive halving), evaluando cada candidato en el runner no modificado de la Arena (versión 5). El modelo se validó con el evaluador propio de la Arena (barrido completo) tanto en Windows x86-64 como en Linux x86-64 antes de su publicación. No hay información sobre número de tokens, composición de dataset ni fases de RLHF/DPO, ya que no es un modelo de lenguaje. El autor indica que un asistente de IA (Claude) ayudó a construir la búsqueda y a redactar la model card.

## Capacidades

- Control de política para la prueba de sprint de 2 metros de la Microduck Arena, a 0,2 m/s.
- Reproducción exacta de las cinco salidas oficiales de la competición mediante lookup por observación bit a bit.
- Ejecución de inferencia ONNX en Windows x86-64 y Linux x86-64, validada con el evaluador de la Arena.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- Sin capacidades multilingües (no aplica).
- Sin modo thinking, visión ni audio.
- Capacidad especial: capa de lookup exacto con tolerancia L-inf de 1e-7 y comando enmascarado.

## Casos de uso

- Estudio de técnicas de búsqueda de caja negra en políticas de control: sirve como referencia reproducible de cómo sep-CMA-ES, ES, PGPE, SPSA, hill climbing y basin hopping con successive halving pueden ajustar secuencias de acción sobre una política ya entrenada sin modificar sus operadores.
- Reproducción de resultados de la Microduck Arena: permite replicar los tiempos oficiales (0,810, 0,815, 0,825, 0,815 y 0,815 s) en el runner versión 5 sobre Windows y Linux x86-64.
- Análisis de sensibilidad de lookups exactos: útil para medir cuánto margen aporta una capa de lookup por observación sobre una política base en tareas de simulación con observaciones deterministas.
- Docencia en robótica de simulación: ejemplo didáctico de cómo se compone una política ONNX con capas adicionales de inicializadores y de cómo se valida contra un evaluador oficial.
- Comparación de pipelines de exportación ONNX: permite contrastar el mantenimiento de operadores e inicializadores entre distintos artefactos derivados de quicksilver-v5.
- Investigación sobre sobreajuste in-sample: caso explícito de un artefacto que solo funciona con las observaciones exactas de las cinco salidas oficiales, útil para estudiar el fenómeno del lookup memorístico frente a la generalización.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, sobre las cinco salidas oficiales de la Microduck Arena 2 m Sprint a 0,2 m/s:

| Salida | quicksilver-v5 (s) | este modelo (s) |
|---|---:|---:|
| 1 | 0,810 | 0,810 (sin cambios) |
| 2 | 0,815 | 0,815 |
| 3 | 0,825 | 0,825 |
| 4 | 0,815 | 0,815 |
| 5 | 0,815 | 0,815 |
| Media | 0,816 | 0,816 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es una política ONNX de tamaño de repo 0,0 GB, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles; el autor valida en CPU sobre Windows x86-64 y Linux x86-64.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se especifican requisitos concretos.
- Opciones de despliegue: ONNX Runtime en el runner de la Microduck Arena (versión 5); no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; el único dato de rendimiento es el tiempo de la prueba (0,816 s de media), no la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ounasah/microduck-sprint-mdopt-remix | Política ONNX con lookup | no disponible | no aplica | 0,816 s de media (5 salidas) | Apache-2.0 | Hugging Face |
| HlibPlakhtii/microduck-sprint-quicksilver-v5 | Política ONNX base | no disponible | no aplica | 0,816 s de media (5 salidas) | Apache-2.0 (según upstream) | Hugging Face |
| jrubiosainz game-sprinter remixes (incl. remix14) | Políticas de sprint | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| nikghodki/sprint-lookup-v1 | Política de sprint con lookup | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los remixes de jrubiosainz ni de sprint-lookup-v1 en la información proporcionada.

## Limitaciones y advertencias

- No mejora al modelo base: los tiempos oficiales son idénticos a quicksilver-v5 (0,816 s de media).
- Resultado in-sample: los lookups solo reproducen las cinco salidas oficiales y requieren coincidencia bit a bit de la observación.
- Solo simulación: el autor prohíbe explícitamente cargarlo en un MicroDuck físico.
- No generaliza a otras condiciones, posiciones iniciales ni variaciones del entorno.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas, ya que no aplica a este tipo de artefacto.
- Licencia Apache-2.0, igual que el upstream, sin restricciones comerciales adicionales documentadas en la información disponible.
- El modelo se apoya en la versión 5 del runner de la Arena; cambios en el runner o en el evaluador pueden invalidar los resultados.
- La capa de lookup está activa solo a partir de los pasos de control 26-28 según la salida, lo que limita su aplicabilidad fuera de ese régimen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ounasah/microduck-sprint-mdopt-remix
- Modelo base: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Perfil del autor: https://huggingface.co/ounasah
- Perfil de HlibPlakhtii: https://huggingface.co/HlibPlakhtii
- Perfil de jrubiosainz: https://huggingface.co/jrubiosainz
- Perfil de nikghodki: https://huggingface.co/nikghodki
- Perfil de rumezhak: https://huggingface.co/rumezhak
- Perfil de a1rb4Ck: https://huggingface.co/a1rb4Ck
- Pollen Robotics: https://huggingface.co/pollen-robotics
- Microduck Arena: no disponible como enlace directo en la información proporcionada
