# xz-liu/vision-wormhole

## Resumen

Vision Wormhole es un conjunto de seis checkpoints de PyTorch publicados por el usuario xz-liu que implementan el sistema de comunicacion en espacio latente descrito en el articulo "Vision Wormhole: Latent-Space Communication in Heterogeneous Multi-Agent Systems" (ICLR 2027), disponible en OpenReview y arXiv (2602.15382). El problema que aborda es la coordinacion entre agentes multimodales de distinta familia y tamano (SmolVLM2, Gemma 3, Qwen3-VL y LFM2.5-VL) sin intercambiar texto intermedio: cada rol del pipeline (planner, critic, refiner y judger) emite mensajes latentes que otro modelo distinto interpreta mediante encoders, decoders y mapas de alineacion afin.

Los checkpoints no contienen los modelos base, que se cargan congelados desde sus repositorios originales; los ficheros publicados son unicamente los modulos de codec y alineacion entrenados para cada una de las seis combinaciones de equipos evaluadas en las figuras 4 y 5 del paper. La relevancia actual reside en que propone una alternativa al protocolo de comunicacion basado en lenguaje natural para sistemas multi-agente heterogeneos: los mensajes latentes tienen una forma fija de 1.026 x 512 tokens por rol intermedio, lo que reduce el coste de contexto y evita la perdida de informacion que supone verbalizar representaciones internas. El repositorio ocupa 2,3 GB y no dispone de pipeline declarado ni de licencia explicita en la metadata de Hugging Face.

Al estar orientado a investigacion, el artefacto se distribuye como pesos `.pt` que requieren el codigo de evaluacion del repositorio GitHub del autor para ejecutarse; no es un modelo de generacion autocontenido ni esta disponible en formatos GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec latente (encoder, decoder y mapas de alineacion afines) sobre backbones vision-language congelados; sistema multi-agente heterogeneo |
| Parametros totales | No disponible (no se declara el conteo de parametros de los codecs; los backbones congelados van de 1,6 B a 4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de contexto; la longitud de rollout de entrenamiento es 1.024 y cada encoder produce un mensaje de 1.026 x 512, incluidos tokens globales y de estilo |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch `.pt`; no se publican variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`), cargables con `torch.load(..., weights_only=True)`; se incluye `SHA256SUMS` para verificacion |

## Arquitectura y entrenamiento

Cada checkpoint agrupa un encoder, un decoder y mapas de alineacion afines que traducen las representaciones latentes de un modelo base a las de otro. Los backbones permanecen congelados y se cargan por separado: SmolVLM2-2.2B-Instruct, LiquidAI LFM2.5-VL-1.6B, Gemma-3-4B-IT y Qwen3-VL-2B-Thinking. El pipeline tiene cuatro roles encadenados (planner, critic, refiner y judger) y en cada equipo los roles se asignan a dos modelos distintos de forma alterna, por ejemplo Smol → Gemma → Smol → Gemma o Smol → LFM → Gemma → Qwen en el equipo de cuatro modelos. El judger actua como modelo de referencia de cada equipo.

El entrenamiento utiliza anclas de alineacion para fijar la correspondencia entre espacios latentes: 300 anclas en los cinco equipos de dos modelos y 10 anclas compartidas en el equipo de cuatro modelos, con el objetivo declarado de reducir el coste de alineacion. Las pruebas principales emplean 8 pasos latentes por rol intermedio y una longitud de rollout de entrenamiento de 1.024; el ultimo rol es el encargado de generar texto. El articulo remite al apendice B para el detalle de puntuacion, muestreo, batching y limites de generacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Comunicacion latente entre modelos de vision-lenguaje heterogeneos: los roles intermedios intercambian mensajes de 1.026 x 512 en lugar de texto.
- Pipeline multi-agente de cuatro roles con asignacion configurable de modelos a roles mediante `role_model_map`.
- Razonamiento en multiples pasos con 8 pasos latentes por rol intermedio y rollout de hasta 1.024.
- Generacion de texto final por parte del ultimo rol (judger), con `max_new_tokens` configurable (2.048 en el ejemplo de la model card).
- Evaluacion sobre tareas de razonamiento tipo GSM8K, segun el ejemplo de ejecucion incluido.
- Soporte multimodal heredado de los backbones (entradas de imagen y texto en los modelos base congelados).
- Soporte de tool calling y function calling: no disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata (`language: en`).
- Modo de razonamiento explicito (etiquetas think): no disponible como capacidad documentada del codec; el backbone Qwen3-VL-2B-Thinking lo incorpora en origen.

## Casos de uso

- Investigacion en sistemas multi-agente: reproducir las figuras 4 y 5 del articulo ejecutando los checkpoints con el codigo de evaluacion del repositorio, lo que permite comparar comunicacion latente frente a comunicacion textual bajo las mismas condiciones de tarea.
- Orquestacion heterogenea de modelos pequenos: combinar un modelo de 1,6 B y otro de 4 B en un mismo pipeline donde el planner y el refiner usan uno y el critic y el judger usan otro, sin convertir las representaciones intermedias a texto.
- Reduccion de coste de contexto en cadenas de agentes: al fijar los mensajes intermedios en 1.026 x 512 en lugar de texto libre, el presupuesto de tokens por rol es constante y predecible, lo que simplifica el dimensionado de memoria en despliegues por lotes.
- Experimentos de alineacion de espacios latentes: los ficheros incluyen mapas afines y anclas (300 o 10 segun el equipo), utiles para estudiar tecnicas de correspondencia entre espacios de representacion de modelos de distinta familia.
- Evaluacion comparativa de backbones: el repositorio permite intercambiar SmolVLM2, LFM2.5-VL, Gemma 3 y Qwen3-VL manteniendo el codigo de orquestacion, lo que sirve para medir el impacto del backbone congelado en tareas de razonamiento como GSM8K.
- Prototipado de pipelines de razonamiento secuencial multimodal: la configuracion `--prompt sequential` y los argumentos de `latent_steps` y `generate_bs` permiten ajustar profundidad de razonamiento y tamaño de lote en pruebas controladas con `--max_samples`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las figuras 4 y 5 del articulo y al apendice B para la puntuacion, pero no incluye tablas numericas de MMLU, HumanEval, GSM8K u otras tareas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio de checkpoints ocupa 2,3 GB; a ello hay que sumar los backbones congelados en memoria (hasta 2,2 B, 1,6 B, 4 B y 2 B de parametros segun el equipo, aproximadamente 8-10 B en total en el equipo de cuatro modelos) y el estado de inferencia.
- GPU recomendadas: el ejemplo de la model card usa `cuda:0` para dos backbones en el equipo de dos modelos y la lista `cuda:0,cuda:1,cuda:1,cuda:0` para el equipo de cuatro modelos, lo que sugiere un minimo de dos GPU en ese caso.
- Cabe en GPU de consumo: probablemente si, dado que los backbones individuales son de 1,6 B a 4 B y el articulo habla de un proceso con dos GPU en el experimento de cuatro modelos; no se especifica un modelo concreto de GPU de consumo ni el consumo de VRAM medido.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. El unico camino soportado es el codigo de evaluacion del repositorio `xz-liu/heterogeneous-latent-mas` con `run.py --method vision_latent_mas_codec_new` y el script de entrenamiento `train_vision_latent_mas_codec_new.py`.
- Latencia y throughput: no disponible. Se conocen los parametros de ejecucion del ejemplo (`--latent_steps 8`, `--generate_bs 4`, `--max_new_tokens 2048`), pero no mediciones de velocidad.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Vision Wormhole ni de alternativas comparables en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa. A modo de referencia estructural se listan los backbones congelados que el sistema utiliza y sus identificadores:

| Modelo | Rol en el sistema | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| HuggingFaceTB/SmolVLM2-2.2B-Instruct | Backbone "Smol" | 2,2 B | no disponible en esta ficha | Hugging Face |
| LiquidAI/LFM2.5-VL-1.6B | Backbone "LFM" | 1,6 B | no disponible en esta ficha | Hugging Face |
| google/gemma-3-4b-it | Backbone "Gemma" | 4 B | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-VL-2B-Thinking | Backbone "Qwen" | 2 B | no disponible en esta ficha | Hugging Face |

Los checkpoints de Vision Wormhole no son modelos autonomos, sino modulos de comunicacion latente, por lo que su comparacion directa con modelos de generacion de texto o vision-lenguaje no es equivalente.

## Limitaciones y advertencias

- Licencia no declarada: la metadata de Hugging Face no incluye campo de licencia, por lo que no se puede asumir uso comercial ni redistribucion sin consultar al autor y a las licencias de los backbones congelados.
- Dependencia externa: los pesos no son utilizables por si solos; requieren descargar cuatro backbones de terceros y el codigo del repositorio GitHub, con sus propias dependencias por backbone.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el sistema hereda el comportamiento de los backbones congelados y anade un canal latente cuya fidelidad depende del entrenamiento de los codecs y del numero de anclas.
- Idioma: la metadata declara unicamente ingles (`en`), por lo que no hay garantia de funcionamiento en castellano ni en otras lenguas.
- Longitud y forma fija: los mensajes intermedios tienen una forma fija de 1.026 x 512, lo que limita la cantidad de informacion transmitida por paso; el ejemplo usa 8 pasos latentes y un rollout de entrenamiento de 1.024.
- Equipo de cuatro modelos con solo 10 anclas: el autor indica que se reduce el numero de anclas para limitar el coste de alineacion, lo que puede afectar a la calidad de la alineacion frente a los equipos con 300 anclas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni tarjeta de modelo convencional; esta orientado a reproduccion de investigacion y no a produccion.
- Verificacion: se recomienda comprobar la integridad de los ficheros con `SHA256SUMS` antes de cargarlos y usar `weights_only=True` al inspeccionarlos en CPU.
- Restricciones de los backbones: cada backbone (Gemma, Qwen, SmolVLM2, LFM) tiene sus propios terminos de uso que condicionan cualquier despliegue, incluido el comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xz-liu/vision-wormhole
- Articulo en OpenReview: https://openreview.net/forum?id=AGeAHsA41k
- arXiv: 2602.15382
- Codigo de evaluacion y entrenamiento: https://github.com/xz-liu/heterogeneous-latent-mas
- Script de entrenamiento de codecs: https://github.com/xz-liu/heterogeneous-latent-mas/blob/main/train_vision_latent_mas_codec_new.py
- Mapa de equipos y roles: https://huggingface.co/xz-liu/vision-wormhole/blob/main/teams.json
- Checkpoint SmolVLM2 / Gemma: https://huggingface.co/xz-liu/vision-wormhole/resolve/main/codec_gemma_smol_merged.pt
- Checkpoint SmolVLM2 / Qwen: https://huggingface.co/xz-liu/vision-wormhole/resolve/main/codec_qwen3vl2b_smolvlm22b_merged.pt
- Checkpoint Gemma / Qwen: https://huggingface.co/xz-liu/vision-wormhole/resolve/main/codec_qwen_gemma_merged.pt
- Checkpoint LFM / Gemma: https://huggingface.co/xz-liu/vision-wormhole/resolve/main/codec_lfm25_16b_gemma34b_merged.pt
- Checkpoint LFM / Qwen: https://huggingface.co/xz-liu/vision-wormhole/resolve/main/codec_lfm25_16b_qwen3vl2b_merged.pt
- Checkpoint equipo de cuatro modelos: https://huggingface.co/xz-liu/vision-wormhole/resolve/main/codec_lfm25_qwen3vl2b_gemma34b_smolvlm22b_merged_qwenref_a300_b2.pt
- Backbone SmolVLM2-2.2B-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Backbone LFM2.5-VL-1.6B: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Backbone Gemma 3 4B IT: https://huggingface.co/google/gemma-3-4b-it
- Backbone Qwen3-VL-2B-Thinking: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking
