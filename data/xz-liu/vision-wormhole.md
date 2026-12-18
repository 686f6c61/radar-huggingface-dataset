# xz-liu/vision-wormhole

## Resumen

Vision Wormhole es un conjunto de seis checkpoints de PyTorch que implementan un mecanismo de comunicacion en espacio latente para sistemas multiagente heterogeneos con capacidad de vision y lenguaje. Lo desarrolla el autor xz-liu y acompana al articulo "Vision Wormhole: Latent-Space Communication in Heterogeneous Multi-Agent Systems", aceptado en ICLR 2027 (arXiv 2602.15382). El problema que resuelve es la comunicacion entre modelos de vision-lenguaje de distintos fabricantes y arquitecturas: en lugar de intercambiar texto entre agentes, los checkpoints codifican las representaciones internas de un backbone en un mensaje latente de 1.026 x 512 tokens que otro backbone puede decodificar.

Cada checkpoint contiene los codificadores, decodificadores y mapas de alineacion afines para un equipo concreto de cuatro roles (Planner, Critic, Refiner y Judger), combinando backbones congelados de SmolVLM2-2.2B, LFM2.5-VL-1.6B, Gemma-3-4B y Qwen3-VL-2B. El repositorio pesa 2,3 GB y no incluye los pesos de los backbones, que se cargan por separado desde sus repositorios originales.

Su relevancia radica en que propone una alternativa al paso de mensajes en texto plano entre agentes, reduciendo la perdida de informacion en tareas de razonamiento multimodal y permitiendo orquestar modelos de distintos proveedores en un mismo pipeline. No es un modelo generativo autonomo, sino un componente de infraestructura para sistemas multiagente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec de comunicacion latente (encoder, decoder y mapas de alineacion afines) sobre backbones VLM congelados |
| Parametros totales | No disponible (depende del backbone; los backbones van de 1,6B a 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (rollout de entrenamiento de 1.024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt), con SHA256SUMS para verificacion |

## Arquitectura y entrenamiento

El sistema se compone de seis checkpoints que cubren seis equipos de cuatro roles. Cada equipo combina dos backbones VLM congelados en un patron Planner -> Critic -> Refiner -> Judger, donde el Judger actua como modelo de referencia. Los backbones soportados son SmolVLM2-2.2B-Instruct, LFM2.5-VL-1.6B, Gemma-3-4B-it y Qwen3-VL-2B-Thinking. Los pesos por backbone del codec se reutilizan entre equipos.

La innovacion tecnica es el "wormhole" latente: cada encoder produce un mensaje de 1.026 x 512, incluyendo tokens globales y de estilo, que el siguiente agente decodifica sin pasar por texto. Los experimentos principales usan 8 pasos latentes por rol intermedio y una longitud de rollout de entrenamiento de 1.024. Los checkpoints de dos modelos se alinean con 300 textos; el checkpoint de cuatro modelos usa 10 textos de anclaje (`merge_info.anchor_text_count = 10`, pese al `a300` en el nombre). El rol final genera texto. Los detalles de puntuacion, muestreo, batching y limites de generacion estan en el apendice B del articulo. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Comunicacion latente entre modelos de vision-lenguaje heterogeneos sin intercambio de texto intermedio.
- Orquestacion multiagente con cuatro roles diferenciados: Planner, Critic, Refiner y Judger.
- Razonamiento multimodal (vision y lenguaje) heredado de los backbones congelados.
- Evaluacion en tareas de razonamiento como GSM8K (ejemplo de ejecucion incluido en la model card).
- Soporte de multiples combinaciones de backbones: Smol/Gemma, Smol/Qwen, Gemma/Qwen, LFM/Gemma, LFM/Qwen y una configuracion de cuatro modelos (Smol/LFM/Gemma/Qwen).
- Compatibilidad con el codigo de evaluacion del repositorio `heterogeneous-latent-mas`.
- No se documentan tool calling, function calling ni modo thinking propio (Qwen3-VL-2B-Thinking aporta su modo thinking como backbone).

## Casos de uso

- Orquestacion multiagente multimodal: usar los checkpoints para conectar un planner y un critic de distintos proveedores (por ejemplo, Qwen y SmolVLM) en tareas de razonamiento visual, evitando la serializacion a texto entre pasos.
- Investigacion en comunicacion latente: reproducir los experimentos de las figuras 4 y 5 del articulo ICLR 2027 con el codigo de evaluacion y los seis equipos publicados.
- Evaluacion comparativa de backbones VLM: medir el rendimiento de GSM8K y otras tareas con distintas combinaciones de modelos congelados usando el mismo codec.
- Sistemas de verificacion y refinamiento: emplear el rol Critic y Refiner para revisar y corregir respuestas de un modelo generador en pipelines de QA multimodal.
- Prototipado de arquitecturas heterogeneas: integrar modelos de distintos tamanos (1,6B a 4B) en un mismo flujo sin reentrenar los backbones, gracias a los mapas de alineacion afines.
- Docencia y divulgacion: demostrar con un ejemplo de una muestra de GSM8K como funciona la comunicacion latente entre agentes, usando el comando `run.py` documentado.
- Benchmarking de eficiencia de comunicacion: comparar el coste y la fidelidad del paso de mensajes latentes frente al paso de mensajes en texto en un sistema multiagente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo pesa 2,3 GB en checkpoints, pero la inferencia requiere cargar ademas los backbones congelados (1,6B a 4B parametros cada uno), lo que eleva el consumo segun la combinacion elegida.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `cuda:0` para dos backbones y `cuda:0,cuda:1,cuda:1,cuda:0` para el experimento de cuatro modelos, lo que indica que se necesitan al menos dos GPU para la configuracion de cuatro agentes.
- Cabe en GPU consumer: no confirmado; los backbones de 1,6B a 4B son compatibles con GPU consumer de gama alta en cuantizacion, pero no se documenta.
- Opciones de despliegue: el codigo de evaluacion (`run.py` del repo `heterogeneous-latent-mas`) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `--latent_steps 8 --generate_bs 4 --max_new_tokens 2048`.

## Comparativa con modelos similares

No disponible. Vision Wormhole no es un modelo generativo comparable a LLM o VLM convencionales, sino un componente de comunicacion latente entre backbones; no se han identificado alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial permitido; hay que consultar el repositorio y el articulo antes de usarlo en produccion.
- Solo soporta ingles segun los metadatos del modelo.
- Requiere cargar backbones congelados por separado desde sus repositorios originales, con las licencias propias de cada uno (Gemma, Qwen, SmolVLM, LFM).
- El checkpoint de cuatro modelos usa solo 10 textos de anclaje frente a los 300 de los checkpoints de dos modelos, lo que puede afectar a la calidad de alineacion.
- No es un modelo autonomo: necesita el codigo de evaluacion y la configuracion de roles (`teams.json`) para funcionar.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; dependera de los backbones subyacentes.
- Los checkpoints preservan los tensores originales y las rutas de origen en los metadatos se reducen a nombres de fichero; conviene verificar con `SHA256SUMS`.
- La fecha de creacion (2026-12-18) y la referencia a ICLR 2027 indican que el material puede ser preliminar o no revisado en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/xz-liu/vision-wormhole
- Articulo (OpenReview): https://openreview.net/forum?id=AGeAHsA41k
- arXiv: 2602.15382
- Repositorio de codigo: https://github.com/xz-liu/heterogeneous-latent-mas
- Backbone Smol: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Backbone LFM: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Backbone Gemma: https://huggingface.co/google/gemma-3-4b-it
- Backbone Qwen: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking
- `teams.json`: https://huggingface.co/xz-liu/vision-wormhole/blob/main/teams.json
