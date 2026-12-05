# YoadRXO/SmarkV-Gemma4-E4B-GGUF

## Resumen

SmarkV-Gemma4-E4B-GGUF es un ajuste fino del modelo Gemma 4 E4B (en su variante "uncensored" publicada por llmfan46) desarrollado por YoadRXO como componente de inferencia local del asistente SmarkV. Se distribuye unicamente en formato GGUF cuantizado Q4_K_M, pensado para ejecutarse con llama.cpp, LM Studio u Ollama en hardware de consumo. El modelo parte de la arquitectura Gemma 4 con 7.463.013.674 parametros totales segun los pesos en safetensors del modelo base.

El ajuste se realizo mediante QLoRA (rango 16, capas de atencion y MLP, dejando intactas las torres de vision y audio) durante una epoca con un conjunto de 188 ejemplos filtrados de unos 430 candidatos. El objetivo declarado es mejorar la claridad de respuestas en hebreo e ingles, el razonamiento matematico cuidadoso y las tareas cortas de codigo. El resultado es un modelo de texto (las capacidades de vision y audio del modelo base no se incluyen en el GGUF) con modo de razonamiento activado por defecto.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeno, con licencia Apache 2.0, sin censura de rechazos y con un benchmark propio de 96 preguntas que muestra una mejora marginal pero consistente (93,4 % frente a 92,4 % del base). Su interes principal reside en el despliegue local en castellano-tecnico de asistentes sin restricciones de contenido y en el soporte de hebreo, un idioma poco cubierto en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B), ajuste QLoRA sobre capas de atencion y MLP |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor de ejemplo en llama-server; no se especifica el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, ~5 GB) |
| Idiomas soportados | he (hebreo), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B, un transformer de 7.463.013.674 parametros totales. Sobre el se aplico un adaptador LoRA con rango 16 en las capas de atencion y MLP, excluyendo las torres de vision y audio, con QLoRA, una epoca y tasa de aprendizaje 2e-4. El adaptador se fusiono en bf16 y posteriormente se cuantizo a Q4_K_M.

El conjunto de entrenamiento consta de 188 ejemplos seleccionados de aproximadamente 430 candidatos. Cada respuesta fue generada por un modelo mayor (Gemma 4 26B-A4B) y solo se conservo si superaba todos los filtros: las respuestas a preguntas de lectura del dataset HeQ (CC BY 4.0) debian contener la respuesta marcada por anotadores humanos; las respuestas matematicas debian coincidir con un calculo en Python; el codigo debia pasar tests escritos y ejecutados de forma independiente; y toda respuesta debia superar una comprobacion ortografica contra palabras hebreas reales, coincidir con una segunda respuesta independiente y pasar una revision escrita. Se descartaron las preguntas que el modelo pequeno ya respondia correctamente. No se incluyen datos personales en el conjunto de entrenamiento.

## Capacidades

- Generacion de texto conversacional en hebreo e ingles.
- Razonamiento paso a paso con modo de pensamiento activado por defecto (etiquetas think), recomendado con al menos 2000 tokens de presupuesto; desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Razonamiento matematico basico, entrenado contra verificacion con Python.
- Generacion de codigo corto, validado con tests ejecutados.
- Comprension lectora de pasajes (entrenado con el dataset HeQ).
- Sin capacidades de vision ni audio en este archivo GGUF (eliminadas respecto al base).
- Sin censura de rechazos: responde a peticiones que otros modelos rechazan.
- No se documenta soporte de tool calling ni de function calling en la model card.
- No se documenta soporte de agentes multi-paso.

## Casos de uso

- Asistente personal local sin conexion: el modelo cabe en un archivo de ~5 GB y se ejecuta con llama.cpp, LM Studio u Ollama en un equipo de escritorio, lo que permite un asistente privado sin enviar datos a la nube.
- Procesamiento de texto en hebreo: es uno de los pocos modelos abiertos de este tamano con entrenamiento especifico en hebreo, util para resumir, responder preguntas o redactar en ese idioma.
- Respuestas a preguntas sobre documentos: con 8192 tokens de contexto configurados en llama-server, puede ingerir pasajes y responder preguntas de comprension lectora, tarea para la que fue entrenado con HeQ.
- Calculo matematico asistido: las respuestas matematicas fueron filtradas contra verificacion en Python, lo que lo hace adecuado para resolver problemas aritmeticos y algebraicos de dificultad media en un entorno educativo o de prototipado.
- Generacion de fragmentos de codigo cortos: util para snippets, funciones unitarias o scripts pequenos en pipelines de desarrollo local, dado que el entrenamiento exigio que el codigo pasara tests reales.
- Experimentacion con modelos sin censura: investigadores que estudian el comportamiento de modelos sin rechazos pueden desplegarlo localmente con control total sobre la inferencia.
- Base para ajustes adicionales: al ser Apache 2.0 y estar en GGUF, sirve como punto de partida para fine-tuning o para integrarlo en aplicaciones que requieran un modelo pequeno y permisivo.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 96 preguntas de texto (hechos en hebreo e ingles, lectura, razonamiento, matematicas y codigo), ejecutado 3 veces por modelo:

| Modelo | Ejecucion 1 | Ejecucion 2 | Ejecucion 3 | Media |
|---|---|---|---|---|
| Modelo base (sin ajuste) | 90,6 % | 93,8 % | 92,7 % | 92,4 % |
| Este modelo | 93,8 % | 93,8 % | 92,7 % | 93,4 % |

Una reejecucion posterior confirmo el resultado (93,4 % frente a 91,7 %). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M, mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: llama.cpp (`llama-server -m SmarkV-Gemma4-E4B-Q4_K_M.gguf -c 8192 --jinja`), LM Studio, Ollama mediante Modelfile, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmarkV-Gemma4-E4B-GGUF | 7.463 M | 8192 (config.) | Apache 2.0 | GGUF Q4_K_M | Hebreo e ingles, sin censura, modo pensamiento |
| Gemma 4 E4B (base) | 7.463 M | no disponible | Apache 2.0 | safetensors | Modelo original de Google, con vision y audio |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic | 7.463 M | no disponible | Apache 2.0 | safetensors | Base sin censura sobre la que se ajusta este modelo |

No se dispone de datos de benchmarks estandar para comparar con alternativas de otros fabricantes; la comparativa se limita a la familia Gemma 4 y sus derivados.

## Limitaciones y advertencias

- Modelo pequeno (7.463 M de parametros): el propio autor advierte que para razonamiento dificil conviene usar un modelo mayor.
- La mejora sobre el modelo base es marginal (93,4 % frente a 92,4 % en el benchmark propio) y se basa en un conjunto de evaluacion de solo 96 preguntas, lo que limita la significancia estadistica.
- El conjunto de entrenamiento es muy pequeno (188 ejemplos), lo que puede provocar sobreajuste a los estilos y temas concretos de esos datos.
- Sin censura: el modelo responde a peticiones que otros rechazan; el autor declara que la responsabilidad del uso recae en el usuario. No es apto para despliegues publicos sin moderacion externa.
- Solo texto: las capacidades de vision y audio del base no estan disponibles en este GGUF.
- Idiomas limitados a hebreo e ingles; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de conocimiento factual fuera del dominio de entrenamiento.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- La fecha de creacion del repositorio (2026-12-05) y el hecho de tener 0 descargas y 0 likes indican que es un modelo muy reciente y sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/YoadRXO/SmarkV-Gemma4-E4B-GGUF
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Repositorio SmarkV: https://github.com/YoadRXO/SmarkV
- Dataset HeQ: https://github.com/NNLP-IL/Hebrew-Question-Answering-Dataset
