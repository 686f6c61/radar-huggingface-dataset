# VoDa-Techno/VoDa-AI4-Lite-0.8b

## Resumen

VoDa-AI4-Lite-0.8b es un modelo de lenguaje de tipo instruct para generacion de texto, desarrollado por VoDa-Techno como parte de la familia VoDa AI4. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3, orientado especificamente a mejorar el seguimiento de instrucciones y el rendimiento en ruso, manteniendo capacidades en ingles. Con 100.592.896 parametros totales (aproximadamente 0,1 mil millones), se posiciona como la variante de minimos requisitos de hardware dentro de una linea que abarca desde 0.3b hasta 27b.

El modelo resuelve el problema de la verbosidad y la imprecision en el cumplimiento de instrucciones: segun la model card, responde de forma literal a lo solicitado (formato, longitud, tono, estructura), evita preambulos innecesarios y produce JSON valido sin explicaciones adicionales. Esta disenado para despliegue en entornos con recursos limitados, como telefonos, sistemas embebidos o maquinas de gama baja, y se distribuye principalmente en formato GGUF para su uso con Ollama.

Su relevancia actual radica en la combinacion de un tamano muy reducido con un enfoque explicito en la calidad del ruso conversacional y la honestidad factual (no inventar datos ni referencias). La licencia Apache 2.0 facilita su adopcion comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3; detalles especificos de la variante 0.8b no disponibles) |
| Parametros totales | 100.592.896 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repo: 1.0 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de Qwen/Qwen3 y ha sido sometido a un proceso de ajuste fino orientado a un perfil de chat, con un system prompt propio, una plantilla de chat especifica y parametros de generacion preconfigurados (temperature 0.7, top_p 0.95, repeat_penalty 1.08). No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La model card menciona un enfasis en el seguimiento literal de instrucciones (longitud exacta, formato JSON valido, tono y estructura solicitados), la calidad del ruso conversacional (comprension de formulaciones coloquiales y erratas) y la concision (ausencia de preambulos como "el usuario solicita..."). Tambien se declara una orientacion a la honestidad, evitando la invencion de hechos y referencias. No se detallan innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con enfasis en ruso natural sin calcos del ingles.
- Seguimiento estricto de instrucciones: formato, longitud, tono y estructura solicitados de forma literal.
- Generacion de codigo (Python, SQL) y su presentacion en bloques de codigo.
- Generacion de JSON valido sin texto adicional, segun los resultados reportados en la model card.
- Explicacion de conceptos y resumen o reduccion de textos.
- Comprension de formulaciones coloquiales y tolerancia a erratas en ruso.
- Modo de razonamiento configurable: la model card referencia el parametro think (etiquetas think) para activar o desactivar el razonamiento previo; las mediciones se realizaron con think:false.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistente de chat en ruso para atencion al cliente: el modelo responde de forma concisa y literal a las peticiones, lo que reduce respuestas divagatorias en conversaciones de soporte de primer nivel.
- Generacion de JSON en pipelines de datos: al producir JSON valido sin explicaciones adicionales, puede integrarse en flujos automatizados de extraccion o transformacion de datos donde se requiera salida estructurada.
- Despliegue en dispositivos con recursos limitados: con unos 100 millones de parametros y pesos GGUF, es adecuado para telefonos, sistemas embebidos o maquinas sin GPU dedicada, segun la propia linea de producto.
- Generacion de fragmentos de codigo (Python, SQL) en entornos de desarrollo ligero o como asistente local de bajo consumo.
- Resumen y reduccion de textos en ruso: la model card lo incluye entre las tareas evaluadas, con enfasis en la concision.
- Correccion o reescritura de textos en ruso coloquial: su tolerancia a erratas y formulaciones informales lo hace util para normalizar o reformular contenido.
- Prototipado rapido y pruebas de concepto: al ejecutarse via Ollama con un unico comando, permite validar flujos conversacionales antes de escalar a modelos mayores de la misma familia.

## Benchmarks y rendimiento

La model card reporta mediciones propias (no benchmarks estandar como MMLU o HumanEval) sobre 6 tareas con think:false. Se presentan a continuacion los datos disponibles:

| Modelo | Tiempo medio | Codigo en bloque | Respuesta en ruso | JSON valido |
|---|---|---|---|---|
| Base 4b | 2152 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite 4b | 1523 ms | 2/2 | 5/5 | 1/1 |
| Base 9b | 7076 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite 9b | 5067 ms | 2/2 | 4/5 | 1/1 |

Ademas, en la prueba "VoDa AI Test" de 17 tareas con autoverificacion (think:false, temperature 0.1):

| Modelo | Programacion | Matematicas / ruso / cultura | Total |
|---|---|---|---|
| qwen3.8:27b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Coder 9b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Lite 9b | 3/5 | 5/12 | 8/17 |

Nota: estos resultados corresponden a las variantes 4b y 9b de la familia, no a la variante 0.8b objeto de esta ficha. No se han publicado resultados de benchmarks especificos para el modelo de 0.8b en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 100,6 millones de parametros, los pesos en cuantizacion de 8 bits ocuparian aproximadamente 100 MB y en 4 bits unos 50 MB, a lo que se suma el overhead de contexto y runtime.
- GPU recomendadas: no se especifican; por tamano, el modelo puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en CPU. La model card lo situa como la variante de "minimos requisitos de hardware".
- Opciones de despliegue: Ollama (comando documentado: `ollama run beebosofficial/VoDa-AI4-Lite:0.8b`); al distribuirse en GGUF, es compatible con llama.cpp y otros runners que soporten dicho formato. No se documenta soporte especifico de vLLM o TGI.
- Latencia y throughput: no disponibles para la variante 0.8b; las mediciones de la model card corresponden a las variantes 4b y 9b.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoDa-AI4-Lite-0.8b | 100,6 M | no disponible | ru, en | Apache 2.0 | GGUF |
| Qwen/Qwen3 (base) | no disponible para la variante concreta | no disponible | no disponible | no disponible | no disponible |
| Otras variantes VoDa-AI4-Lite (0.3b, 2b, 4b, 9b, 27b) | 0,3b a 27b | no disponible | ru, en | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento de la variante 0.8b que permitan una comparacion cuantitativa con modelos de tamano similar de otros desarrolladores. La comparacion con la familia propia se limita a la tabla de la model card para las variantes 4b y 9b.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante; las mediciones disponibles son internas y corresponden a otras variantes de la familia.
- Riesgo de alucinacion: la model card declara un enfasis en la honestidad y en no inventar hechos, pero no se aportan metricas de fidelidad factual que lo respalden.
- Sesgos conocidos: no documentados; al derivar de Qwen/Qwen3 y entrenarse con enfasis en ruso e ingles, puede heredar sesgos del modelo base y del dataset de ajuste.
- Limitaciones de idioma: solo se declaran ruso e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Capacidades avanzadas: no se documenta soporte de tool calling, agentes, vision ni audio.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales significativas, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.
- El modelo se distribuye principalmente en GGUF; la disponibilidad de pesos en otros formatos (safetensors, etc.) no esta confirmada en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4-Lite-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3
- Ejecucion via Ollama: `ollama run beebosofficial/VoDa-AI4-Lite:0.8b`
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
