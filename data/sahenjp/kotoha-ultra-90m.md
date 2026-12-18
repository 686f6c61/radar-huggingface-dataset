# sahenjp/kotoha-ultra-90m

## Resumen

Kotoha Ultra 90M es un modelo de lenguaje de 90,45 millones de parámetros desarrollado por sahenjp, diseñado específicamente para la selección de candidatos en la conversión de kana a kanji (かな漢字変換) dentro del motor de entrada japonés Kotoha. A diferencia de un modelo conversacional general, su tarea es puntuar y elegir entre las posibles transcripciones a kanji que genera un diccionario, usando el contexto de la frase para desambiguar. El modelo se ejecuta íntegramente en el dispositivo del usuario (端末内), sin envío de datos a la nube.

Se distribuye únicamente en formato GGUF con dos cuantizaciones (Q8_0 de 94,4 MiB y Q4_K_M de 58,9 MiB), lo que lo hace adecuado para ejecutarse en CPU en equipos de escritorio dentro del flujo de un IME. Su relevancia radica en que demuestra que un modelo de menos de 100 millones de parámetros puede aportar desambiguación contextual a un IME japonés sin depender de servicios externos ni de GPU.

La información pública disponible es limitada: la model card se centra en la instalación y el uso dentro de Kotoha, y no detalla arquitectura, datos de entrenamiento ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 90.450.432 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q4_K_M |
| Idiomas soportados | japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (tipo de transformer, número de capas, dimensión de las representaciones, mecanismo de atención) ni sobre el proceso de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Lo único inferible a partir de los metadatos y de la model card es que se trata de un modelo de 90,45 millones de parámetros orientado a una tarea de puntuación o clasificación de candidatos de conversión kana-kanji, empaquetado en GGUF para inferencia local. El repositorio ocupa 0,2 GB e incluye los dos ficheros cuantizados y un archivo `SHA256SUMS` para verificación de integridad.

## Capacidades

- Selección contextual de candidatos de conversión kana-kanji (かな漢字変換) en japonés.
- Puntuación de hipótesis generadas por un diccionario de conversión, no generación libre de texto.
- Ejecución local en el dispositivo dentro del IME Kotoha, sin conexión a servicios externos.
- Soporte de cuantización Q8_0 (calidad estándar) y Q4_K_M (menor consumo de memoria).
- Integración con el motor Kotoha mediante la opción "ローカル AI 変換" (conversión AI local) en la configuración.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Escritura diaria en japonés con IME: el modelo se integra en Kotoha para elegir entre las lecturas kana-kanji propuestas por el diccionario, mejorando la precisión en frases ambiguas sin salir del equipo del usuario.
- Desambiguación de homófonos en contextos largos: al puntuar candidatos con el contexto de la oración, reduce errores típicos como elegir entre kanji de igual lectura pero distinto significado.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local, es apto para usuarios que no pueden enviar texto tecleado a servicios en la nube, como personal sanitario, jurídico o administrativo.
- Equipos sin GPU: las cuantizaciones de 58,9 MiB y 94,4 MiB permiten inferencia en CPU con un consumo de memoria muy bajo, adecuado para portátiles modestos.
- Distribución dentro de un paquete de IME: el tamaño reducido del GGUF facilita incluirlo como componente opcional en las releases de Kotoha sin inflar el instalador.
- Evaluación de modelos compactos para tareas de desambiguación: sirve como referencia para investigadores que estudian si un modelo de ~90M parámetros basta para tareas lingüísticas acotadas en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los ficheros (58,9 MiB en Q4_K_M y 94,4 MiB en Q8_0), el modelo cabe holgadamente en memoria RAM de cualquier equipo actual y no requiere GPU.
- GPU recomendadas: no se especifican; el caso de uso declarado es la ejecución en el dispositivo dentro de un IME, típicamente en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con más de ~100 MB de VRAM libre, aunque no es el escenario previsto.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y con el propio motor Kotoha, que carga el fichero directamente; no se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de conversión kana-kanji para IME no suelen publicarse con benchmarks comparables, y la model card no cita alternativas.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kotoha Ultra 90M | 90,45 M | no disponible | no disponible | GGUF | Especializado en kana-kanji para el IME Kotoha |
| Alternativas | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la información disponible |

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; antes de un uso comercial o de redistribución es necesario consultar el repositorio del autor.
- El modelo está especializado en japonés y en la tarea de conversión kana-kanji; no es un modelo de propósito general y no debe usarse para generación de texto libre, código o razonamiento.
- No se documentan la longitud de contexto ni el comportamiento fuera de la ventana prevista, lo que limita su uso en frases muy largas.
- No hay datos públicos sobre sesgos, tasa de alucinación ni evaluación cualitativa de la calidad de la conversión.
- Requiere el motor Kotoha y su diccionario de conversión en una versión con soporte de conversión neuronal; el GGUF por sí solo no es funcional fuera de ese entorno.
- Al ser un modelo de puntuación de candidatos, su salida depende de la calidad de las hipótesis que genere el diccionario subyacente.
- No se han publicado benchmarks que permitan comparar su rendimiento con otros IME o modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahenjp/kotoha-ultra-90m
- Repositorio del proyecto Kotoha: https://github.com/sahenjp/kotoha
- Releases de Kotoha (motor y diccionario): https://github.com/sahenjp/kotoha/releases/latest
- Fichero Q8_0: https://huggingface.co/sahenjp/kotoha-ultra-90m/resolve/main/kotoha-ultra-90m-v1-Q8_0.gguf
- Fichero Q4_K_M: https://huggingface.co/sahenjp/kotoha-ultra-90m/resolve/main/kotoha-ultra-90m-v1-Q4_K_M.gguf
- Sumas de verificación SHA256: https://huggingface.co/sahenjp/kotoha-ultra-90m/raw/main/SHA256SUMS
