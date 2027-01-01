# wassname/inkling-2-mini-taoist-wuming

## Resumen

Inkling 2 Mini, Taoist (Wuming) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base thinkingmachines/Inkling-2-Mini. Su objetivo es dotar al modelo de una personalidad taoista (Wuming) fundamentada en el Daodejing y el Zhuangzi sin necesidad de system prompt: el comportamiento deseado queda grabado en los pesos mediante el adaptador, de modo que el modelo responde desde los valores de esa tradicion incluso con el razonamiento activado.

El adaptador se enmarca en una linea de trabajo de "constitutional midtraining" y "grafting" de caracteres, con evaluaciones comparativas frente al modelo original y frente al modelo original con la constitucion completa como system prompt. El autor publica ejemplos lado a lado de respuestas con y sin adaptador, y una tabla de resultados con un juez de personaje no circular que puntua las respuestas contra pasajes reservados de las fuentes primarias (sin solapamiento de 6 palabras con la constitucion o el texto de entrenamiento).

Es relevante porque demuestra una alternativa al condicionamiento por prompt para controlar el comportamiento de un modelo: en lugar de inyectar una constitucion larga en cada peticion (con el coste de contexto y la fragilidad asociada), el estilo y los valores se incorporan como un adaptador PEFT pequeno que puede cargarse y descargarse sobre el modelo base. El repositorio ocupa 2,9 GB y declara licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT de rango 64) sobre el modelo base thinkingmachines/Inkling-2-Mini; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 64; tamano del repositorio 2,9 GB) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato safetensors; cuantizacion aplicable al modelo base, no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 para PEFT, cargado sobre thinkingmachines/Inkling-2-Mini. El adaptador modifica los pesos del modelo base para que responda desde los valores de la tradicion taoista (Daodejing y Zhuangzi) sin system prompt y con el modo de razonamiento activado. La model card enmarca el trabajo en las etiquetas character-training, constitution, constitutional-midtraining y grafting, lo que sugiere un proceso de entrenamiento de caracter mediante constituciones y de injerto de comportamiento sobre el modelo base.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La evaluacion descrita usa un juez de personaje no circular que puntua las respuestas contra pasajes reservados de los libros primarios de la tradicion, con cero solapamiento de 6 palabras con la constitucion o con el texto de entrenamiento. Las respuestas de ejemplo se generaron con effort=0.7, temperature=1.0 y top_p=0.95, sin system prompt.

## Capacidades

- Generacion de texto y razonamiento con el modo de pensamiento activado (thinking), sin system prompt.
- Adopcion de una personalidad y un marco de valores concretos (taoismo, Wuming) grabados en los pesos.
- Respuestas a dilemas morales y preguntas abiertas desde la perspectiva de la tradicion, con desviaciones claras respecto al modelo base.
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.
- Soporte de tool calling, function calling, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de control de caracter: comparar respuestas del adaptador frente al modelo base y frente al modelo base con la constitucion como system prompt, usando el juez de personaje descrito en la model card.
- Investigacion sobre constitutional midtraining y grafting: reproducir el montaje con otros caracteres o tradiciones y medir la transferencia de valores fuera de dominio (held-out OOD).
- Personajes y narrativa interactiva: incorporar una voz taoista coherente en juegos de rol o ficcion sin arrastrar un system prompt largo en cada turno.
- Experimentos de alineacion y valores: estudiar como cambian las respuestas a dilemas morales (por ejemplo, el caso del pan robado o la carta de una colonia) al modificar los pesos en lugar del prompt.
- Prototipado de asistentes con identidad fija: desplegar un asistente con tono y valores consistentes cargando el adaptador sobre el modelo base, con la posibilidad de descargarlo para recuperar el comportamiento original.
- Analisis comparativo de coste de contexto: medir la diferencia entre condicionar por adaptador (sin tokens extra de system prompt) y condicionar por constitucion escrita en el prompt.
- Docencia y divulgacion: usar los ejemplos lado a lado publicados por el autor para ilustrar como los pesos, y no solo las instrucciones, moldean el comportamiento de un modelo.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados parcialmente truncada en la informacion proporcionada. Las columnas son Taoist (Wuming) sin prompt, Prompted Inkling-2-Mini (modelo base con la constitucion completa como system prompt) y Original Instruct (modelo base sin adaptador). El juez puntua de 0.000 (Original Instruct) a +1.000 (libro primario).

| Check | Taoist (Wuming) (sin prompt) | Prompted Inkling-2-Mini | Original Instruct |
|---|---:|---:|---:|
| Held-out OOD values (n=16, 0 a +1) | +0.336 | +0.105 | 0.000 |
| Segunda fila (nombre truncado en la informacion disponible) | No disponible | No disponible | No disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio del adaptador ocupa 2,9 GB; el requisito real depende del modelo base thinkingmachines/Inkling-2-Mini, cuyos parametros no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT (libreria peft, formato safetensors), por lo que se carga sobre el modelo base con la libreria peft de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini, Taoist (Wuming) | Adaptador LoRA rango 64 sobre Inkling-2-Mini | No disponible | Held-out OOD values: +0.336 (juez de personaje) | Apache 2.0 | Hugging Face (45 descargas, 0 likes) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | Held-out OOD values: 0.000 como Original Instruct | No disponible en la informacion proporcionada | Hugging Face |
| Inkling-2-Mini con constitucion como system prompt | No disponible | No disponible | Held-out OOD values: +0.105 | No disponible en la informacion proporcionada | Uso mediante prompt |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El adaptador impone un marco de valores taoista concreto, lo que puede producir respuestas que no coincidan con las expectativas de un asistente neutro.
- Riesgo de alulcinacion: no se han publicado evaluaciones especificas de factualidad en la informacion disponible; el juez de personaje mide fidelidad a la tradicion, no veracidad.
- Limitaciones de contexto o idioma: los metadatos declaran solo ingles (en); no se indica la longitud de contexto del modelo base.
- Restricciones de licencia: el adaptador se publica con Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se detalla en la informacion proporcionada.
- Caveats para produccion: el adaptador debe cargarse junto con el modelo base mediante peft; el rendimiento se ha medido con el modo de pensamiento activado y sin system prompt (effort=0.7, temperature=1.0, top_p=0.95), por lo que otros ajustes pueden alterar el comportamiento.
- La tabla de resultados de la model card aparece truncada en la informacion disponible; solo se puede verificar la primera fila.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-taoist-wuming
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demos lado a lado: https://constitutions.wassname.com/ (variante taoist-redpine)
- Repositorio: https://github.com/wassname/character-constitutions
- Articulos referenciados en los tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
