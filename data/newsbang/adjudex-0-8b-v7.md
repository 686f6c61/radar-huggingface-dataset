# newsbang/adjudex-0.8b-v7

## Resumen

Adjudex 0.8B v7 es un modelo de decisión tipado ("decision engine") desarrollado por newsbang, un fine-tune de Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`). Su función no es la generación de texto libre, sino recibir un estado (`state`) y un conjunto de preguntas tipadas de opción múltiple (hasta 255 opciones) y devolver una distribución de probabilidad sobre cada opción. Se enmarca en la categoría de modelos "decider", orientados a la selección entre alternativas discretas en pipelines de agentes.

El modelo cuenta con 852.985.920 parámetros (aproximadamente 0,85B) y un repositorio de 1,7 GB en formato safetensors y PyTorch. Está publicado bajo licencia Apache 2.0 y su código de servicio deriva de perplexity-ai/pplx-decider-v1.1-27b, también Apache 2.0, con una máscara de atención bidireccional añadida.

Su relevancia radica en la especialización: en lugar de competir en benchmarks generativos, ofrece una interfaz de decisión probabilística con un índice propio (Decision Index 0.3) que evalúa habilidades como conocimiento, lenguaje, recuperación, herramientas y artes. El checkpoint fue entrenado y evaluado con una máscara de atención concreta (`block_bidirectional`), lo que lo hace dependiente de su propio servidor para reproducir resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3_5Model) con atención `block_bidirectional` en capas de atención completa y causal en capas de atención lineal |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 tokens (límite del servidor; las peticiones que lo exceden se rechazan con HTTP 422) |
| Tipos de cuantizacion | BF16 (entrenamiento y evaluación); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), PyTorch; incluye `readout.safetensors` y `decision_config.json` |

## Arquitectura y entrenamiento

El backbone es `Qwen3_5Model` con un modo de atención denominado `block_bidirectional`, definido en `decision_config.json`. En las capas de atención completa, el prefijo (system prompt más sección `State:`) y el sufijo (pregunta, opciones y línea de respuesta) son bidireccionales internamente, pero el prefijo nunca atiende al sufijo y el sufijo atiende a todo. Las capas de atención lineal permanecen causales. El pooling es de último token.

La cabeza de decisión es un tensor BF16 de forma `[255, hidden]` almacenado en `readout.safetensors`, que produce una probabilidad por cada una de las hasta 255 opciones. El archivo `decision_config.json` incluye los códigos de opción, la temperatura de calibración y hashes de procedencia. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; solo se indica que es un fine-tune del modelo base Qwen3.5-0.8B.

El código de servicio proviene de Perplexity Decider v1.1 (perplexity-ai/pplx-decider-v1.1-27b), con la máscara de atención añadida en `source/src/autojev/model.py`. El checkpoint se entrenó y evaluó con esa máscara concreta, por lo que el servidor incluido (`/v1/systemone`) es necesario para reproducir el comportamiento.

## Capacidades

- Decisión tipada: recibe un estado y preguntas de opción múltiple (hasta 255 opciones) y devuelve una probabilidad por opción.
- Clasificación de texto: la pipeline declarada es `text-classification`, orientada a selección entre alternativas.
- Recuperación y selección: la evaluación incluye un área de Retrieval con puntuación de 67,94.
- Uso de herramientas: área Tools con 76,04 en el Decision Index, lo que sugiere capacidad para decidir invocaciones de herramientas.
- Razonamiento sobre conocimiento: área Knowledge con 30,88, la más baja del suite.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.
- Tool calling y agentes multi-paso: no se documentan como capacidades generativas; el modelo decide opciones, no genera llamadas.

## Casos de uso

- Enrutamiento de consultas en agentes: dado un estado de conversación y un conjunto de posibles rutas o herramientas, el modelo devuelve la probabilidad de cada una, permitiendo seleccionar la acción con mayor confianza y umbral de calibración.
- Selección de documentos en pipelines RAG: con un estado de consulta y opciones candidatas, se usa la probabilidad por opción para ordenar o filtrar documentos antes de la generación, aprovechando el área de Retrieval (67,94).
- Clasificación de intenciones en atención al cliente: el modelo asigna probabilidad a cada intención predefinida (hasta 255), lo que permite umbrales de derivación a humano cuando la confianza es baja.
- Decisión de invocación de herramientas: en un orquestador, el modelo evalúa qué herramienta de un catálogo debe activarse según el estado, con la ventaja de devolver distribución completa en lugar de una única etiqueta.
- Control de calidad y adjudicación: dado un estado con varias respuestas candidatas, el modelo puntúa cada una como opción, sirviendo como adjudicador en pipelines de evaluación.
- Filtrado previo en sistemas de moderación: con categorías tipadas como opciones, se obtiene una probabilidad por categoría para decidir la acción, aunque con cautela por el bajo rendimiento en Knowledge.

## Benchmarks y rendimiento

Resultados del Decision Index 0.3 (suite pública), ejecución completa con 140.620 peticiones:

| Area | Skill |
|---|---:|
| Knowledge | 30,88 |
| Language | 55,37 |
| Retrieval | 67,94 |
| Tools | 76,04 |
| Arts | 49,76 |
| **Decision Index 0.3** | **54,77** (raw 66,09) |

Nota: 345 peticiones (311 ToolRet, 25 POP909-CL, 6 BRIGHT, 2 API-Bank, 1 HLE) tenían una rama de pregunta por encima del límite de 8.192 tokens; el servidor las rechaza con HTTP 422 sin truncar y cuentan como incorrectas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB de pesos más overhead de activaciones y servidor; el repo ocupa 1,7 GB.
- GPU recomendadas para evaluación: una A800 80GB por proceso de servidor, según la model card.
- GPU de consumo: por tamaño (0,85B) cabe previsiblemente en GPUs de consumo con 8 GB o más en BF16, aunque no se documenta oficialmente.
- Despliegue: servidor incluido `/v1/systemone` (`python -m autojev.server`), con variables `AUTOJEV_CHECKPOINT`, `AUTOJEV_HOST` y `PORT`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. El modelo base Qwen/Qwen3.5-0.8B es el referente directo, pero no se aportan sus métricas ni las de otros "deciders" para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Adjudex 0.8B v7 | 852.985.920 | 8.192 | Apache 2.0 | Decision Index 0.3: 54,77 |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | no disponible | Modelo base del fine-tune |
| perplexity-ai/pplx-decider-v1.1-27b | no disponible | no disponible | Apache 2.0 | Origen del código de servicio |

## Limitaciones y advertencias

- El límite de contexto es de 8.192 tokens y las peticiones que lo exceden se rechazan con HTTP 422 sin truncar, contabilizándose como incorrectas (345 casos en la evaluación).
- El rendimiento en Knowledge es bajo (30,88), lo que desaconseja su uso para decisiones que dependan de conocimiento factual.
- El modelo requiere su servidor y la máscara `block_bidirectional` para reproducir el comportamiento entrenado; otros runners pueden alterar los resultados.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación; al ser un modelo de clasificación probabilística, el riesgo se traslada a la calibración de las probabilidades.
- La licencia Apache 2.0 permite uso comercial, pero el código de servicio deriva de un proyecto de terceros con su propio NOTICE, que debe respetarse.
- El número de descargas (78) y likes (0) indica adopción muy limitada; no hay validación comunitaria independiente.
- No se especifican cuantizaciones alternativas ni soporte en herramientas de despliegue estándar.

## Enlaces

- Hugging Face: https://huggingface.co/newsbang/adjudex-0.8b-v7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Código de servicio de origen: https://github.com/perplexity-ai/pplx-decider-v1.1-27b
- Paper, blog o demo: no disponibles en la información proporcionada.
