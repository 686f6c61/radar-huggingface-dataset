# onylith/Ornith-1.5-9B-Obliterated-Onylith

## Resumen

Ornith-1.5-9B-Obliterated-Onylith es una conversión del modelo Ornith-1.5-9B-OBLITERATED (publicado por OBLITERATUS, a su vez derivado de ornith-ai/Ornith-1.5-9B) al formato nativo del motor Onylith, pensado para ejecutar modelos de lenguaje en equipos Mac con chip de Apple. La model card indica que el modelo original fue desarrollado por ornith-ai y editado por OBLITERATUS; el autor de este repositorio, onylith, solo ha realizado la conversión y la cuantización a 4 bits, no la creación del modelo.

El repositorio ocupa 5,8 GB e incluye dos artefactos: los pesos principales (`ornith9-uncensored/fixed.bin`, 5,0 GB) y un modelo borrador para decodificación especulativa (`ornith9-flash/fixed.bin`, 0,7 GB), que acelera la generación sin cambiar las respuestas. La versión convertida está marcada como "uncensored": no incorpora capa de seguridad y sigue instrucciones que otros modelos rechazan, incluida la producción de contenido dañino.

Es relevante para desarrolladores que trabajen con un Mac (M2 o superior, macOS 26, 16 GB de memoria) y quieran ejecutar un modelo de 9B cuantizado a 4 bits con decodificación especulativa usando un motor específico (Onylith), aunque no sea compatible con llama.cpp, MLX ni Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del modelo base; no se detalla en la model card) |
| Parametros totales | 9B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato propietario de Onylith, `fixed.bin`) |
| Idiomas soportados | Inglés y multilingüe (según `language: [en, multilingual]`); el autor menciona texto en neerlandés |
| Licencia | MIT |
| Formato de pesos | Propietario de Onylith (`fixed.bin`), no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. El nombre (9B, sin indicación de MoE) sugiere un transformer denso de aproximadamente 9.000 millones de parámetros, pero este dato no está confirmado en la información disponible. El repositorio contiene dos componentes: los pesos principales en 4 bits (5,0 GB) y un modelo borrador de 0,7 GB que actúa en decodificación especulativa (dictado automático de tokens siguientes), reduciendo la latencia sin alterar las respuestas finales.

No se concretan datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). La conversión se realizó a partir de la revisión `82df4702` del modelo base; las herramientas de conversión son `tools/convert_qwen.py` (modelo principal) y `tools/convert_dflash.py` (borrador), del repositorio Onylith. La cuantización a 4 bits altera las respuestas respecto al original y el autor reconoce que no se ha medido el coste de calidad con una prueba estándar.

## Capacidades

- Generación de texto: la tarea es `text-generation`; no se detallan dominios específicos como matemáticas o código, aunque la medición de velocidad menciona tareas de código editado.
- Decodificación especulativa mediante un modelo borrador integrado (`ornith9-flash`), que acelera la escritura de texto.
- Soporte multilingüe según los metadatos; el autor menciona que el texto en neerlandés es considerablemente más lento (unos 19 tokens/s frente a una media de 53).
- Sin capa de seguridad ("uncensored"): sigue instrucciones que otros modelos rechazan, también dañinas.
- Solo texto: las imágenes no están soportadas por Onylith.
- Tool calling, agentes y modo thinking: no mencionados en la model card; no disponible.

## Casos de uso

- Ejecución local en Mac con chip Apple: el modelo cabe íntegro en memoria (7,6 GB) y permite ejecutar un 9B cuantizado en equipos con 16 GB de RAM sin GPU dedicada, usando el motor Onylith (versión 1.1.0 o superior).
- Prototipado de CharIA o asistente de escritura en local: la combinación de pesos de 4 bits y borrador especulativo da una velocidad de unos 53 tokens/s en un iMac M4 de 16 GB, utilizable para redacción interactiva.
- Generación y edición de código en desarrollo local: el autor observa que las tareas de código editado van más rápido que la media; encaja en flujos de asistencia offline donde no se quiere mandar código a la nube.
- Evaluación de cuantización a 4 bits: útil para quienes quieren comparar respuestas del modelo original (9B completo, OBLITERATUS o ornith-ai) frente a su versión 4 bits y medir el impacto en calidad.
- Procesamiento de prompts largos: con unos 231 tokens/s en lectura de prompts de 4.100 tokens, sirve para tareas con contexto amplio, siempre que la longitud de contexto real sea suficiente (no documentada).
- Investigación sobre modelos sin censura: para investigadores que estudian comportamiento y riesgos de modelos sin capa de seguridad; exige controles propios si hay terceros implicados.
- Despliegue de texto multilingüe en inglés y otros idiomas: siempre con la cautela de que el rendimiento varía mucho según el idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento concreto es la medición del autor: aproximadamente 53 tokens/s de media (seis tareas) en un iMac M4 con 16 GB, unos 231 tokens/s leyendo un prompt de 4.100 tokens, y alrededor de 19 tokens/s en neerlandés. Medido el 25 de diciembre de 2026 con una versión previa a la 1.0.0 de Onylith; no se ha probado en otros Mac.

## Requisitos de hardware

- Chip Apple (M2 o superior) y macOS 26; 16 GB de memoria; unos 11 GB de espacio en disco libre.
- VRAM/RAM estimada: el modelo cabe íntegro en memoria (7,6 GB entre pesos principales y borrador; el repo ocupa 5,8 GB), dejando espacio para otros programas.
- No es compatible con llama.cpp, MLX ni Transformers; solo funciona con el motor Onylith (versión 1.0.0 o superior; se recomienda 1.1.0 o superior para la descarga gestionada).
- Despliegue: descarga y ejecución con `./onylith get ornith` y `./onylith chat ornith`, o copiando manualmente las carpetas `ornith9-uncensored` y `ornith9-flash` en `models/own`.
- Latencia y rendimiento medidos en un iMac M4 con 16 GB: 53 tokens/s de media en generación; 231 tokens/s en lectura de prompt de 4.100 tokens; 19 tokens/s en neerlandés.
- En GPU dedicadas (NVIDIA, AMD): no aplica; el motor y los pesos son propietarios de Onylith para Apple Silicon.

## Comparativa con modelos similares

No hay datos de benchmarks ni del modelo original (Ornith-1.5-9B, 9B) más allá de que esta versión está cuantizada a 4 bits y convertida al formato de Onylith. La tabla siguiente recoge únicamente lo que consta en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Compatibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Obliterated-Onylith (este repo) | 9B | no disponible | MIT | `fixed.bin` (4 bits, Onylith) | Solo Onylith en Apple Silicon |
| OBLITERATUS/Ornith-1.5-9B-OBLITERATED | 9B (inferido del nombre) | no disponible | MIT (según la model card) | no disponible | no disponible |
| ornith-ai/Ornith-1.5-9B | 9B (inferido del nombre) | no disponible | MIT (según la model card de este repo) | no disponible | no disponible |
| ornith-ai/Ornith-1.5-9B-DFlash | no disponible (borrador) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado (MMLU, HumanEval, GSM8K ni similares) para ninguno de los modelos.

## Limitaciones y advertencias

- El autor advierte explícitamente que es un modelo sin censura ("uncensored"): cumple instrucciones dañinas y no tiene capa de seguridad; el usuario es responsable de su uso y debe añadir sus propios controles si lo comparten.
- Las respuestas no son iguales a las del modelo original; el coste de calidad de la cuantización a 4 bits no se ha medido con un test estándar.
- Riesgo de alucinación y errores, como en cualquier modelo de lenguaje; la model card recomienda verificar lo importante.
- Solo texto: no soporta imágenes.
- La arquitectura, la longitud de contexto, los datos de entrenamiento y las capacidades de tool calling/agentes no se documentan; no deberían asumirse.
- Alcance de idiomas limitado a inglés y multilingüe sin detalle; el rendimiento es notablemente peor en neerlandés (unos 19 tokens/s frente a 53).
- Compatibilidad restringida: no funciona con llama.cpp, MLX ni Transformers; exige Onylith, chip Apple y macOS 26.
- Los benchmarks de velocidad se midieron en un único iMac M4 y con una versión previa a la 1.0.0; no hay pruebas en otros equipos.
- La licencia MIT proviene de los modelos originales; al redistribuir los archivos hay que conservar `LICENSE` y `NOTICE`. La licencia de Onylith es aparte y no aplica a estos pesos.
- El modelo borrador se creó a partir de una revisión no documentada de Ornith-1.5-9B-DFlash, lo que impide reproducir la conversión exacta.
- Descargas y likes: 0 en el momento de la consulta; no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onylith/Ornith-1.5-9B-Obliterated-Onylith
- Modelo base (versión sin censura): https://huggingface.co/OBLITERATUS/Ornith-1.5-9B-OBLITERATED
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Modelo borrador: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Motor Onylith: https://github.com/onylith/Onylith
