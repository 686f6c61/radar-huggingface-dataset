# ThinkMorph/ThinkMorph-SSL-Instruct

## Resumen

ThinkMorph-SSL-Instruct es un modelo multimodal any-to-any desarrollado por ThinkMorph que razona de forma intercalada con texto e imágenes. Ante una pregunta visual, el modelo piensa en texto, genera imágenes intermedias cuando resultan útiles (un recorte ampliado, un mapa de profundidad, una vista aérea, la vista desde otra posición) y después responde. Está construido sobre BAGEL-7B-MoT de ByteDance-Seed, del que hereda la arquitectura y el layout del checkpoint.

El modelo se entrena en dos etapas: primero una etapa de razonamiento pretext auto-supervisado sobre el dataset Pretext-270K, que da lugar a ThinkMorph-SSL-Base, y después un ajuste por instrucciones sobre Instruct-180K, que produce este checkpoint. La innovación central es el uso de tareas pretext para escalar el razonamiento multimodal intercalado, es decir, enseñar al modelo a generar imágenes intermedias como parte del proceso de razonamiento y no solo como salida final.

Es relevante porque aborda el razonamiento espacial y de modelado del mundo mental, donde los modelos que razonan únicamente en texto obtienen resultados notablemente peores. Según la model card, mejora a BAGEL-7B-MoT con razonamiento textual en 11,33 puntos de media sobre doce benchmarks, con una ganancia especialmente marcada de 17,92 puntos en modelado del mundo mental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BAGEL-7B-MoT (multimodal any-to-any, Mixture of Transformers) |
| Parametros totales | 7B (heredados de BAGEL-7B-MoT; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint con layout BAGEL, incluye VAE y tokenizer) |

## Arquitectura y entrenamiento

El modelo parte de BAGEL-7B-MoT, un transformer multimodal de tipo Mixture of Transformers (MoT) con unos 7000 millones de parametros, capaz de procesar y generar tanto texto como imágenes. ThinkMorph mantiene el mismo layout del checkpoint y se carga con el codigo de BAGEL, conservando los ficheros de VAE y tokenizer incluidos en el repositorio.

El entrenamiento se divide en dos fases. La primera es un razonamiento pretext auto-supervisado sobre Pretext-270K, que da lugar a ThinkMorph-SSL-Base. La segunda es un ajuste por instrucciones sobre Instruct-180K, que produce este checkpoint. El modelo se entrena con un system prompt especifico que define etiquetas think para el razonamiento intermedio, la etiqueta gen_image con declaracion de tamano de imagen para generar imagenes intermedias que pasan a formar parte del contexto, y la etiqueta answer para la respuesta textual final. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta de los datasets ni si se emplearon RLHF o DPO.

## Capacidades

- Razonamiento multimodal intercalado: alterna texto e imagenes generadas dentro del mismo proceso de razonamiento.
- Generacion de imagenes intermedias con proposito cognitivo: recortes ampliados, mapas de profundidad, vistas aereas o vistas desde otra posicion.
- Generacion de imagenes finales como salida, con control de tamano mediante la declaracion de dimensiones.
- Razonamiento espacial estatico y modelado del mundo mental (prediccion de estados, transformaciones y perspectivas).
- Percepcion visual basica: reconocimiento y descripcion de contenido visual.
- Generacion de texto y respuesta final estructurada mediante etiquetas answer.
- Capacidad any-to-any: entrada y salida en multiples modalidades (texto e imagen).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el propio esquema de razonamiento intercalado habilita cadenas de pasos con generacion de imagenes, aunque no se documenta integracion con frameworks de agentes.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Razonamiento espacial en robotica y navegacion: el modelo puede generar una vista aerea o la vista desde otra posicion para razonar sobre la geometria de un entorno antes de responder, lo que resulta util para planificacion de trayectorias asistida por un modelo multimodal.
- Analisis de imagenes medicas o tecnicas con ampliacion: ante una imagen de detalle, el modelo genera un recorte ampliado de la region relevante y razona sobre el, util para inspeccion visual asistida.
- Estimacion de profundidad y comprension 3D: la generacion de mapas de profundidad intermedios permite abordar tareas de percepcion 3D y comprension de escenas a partir de una unica imagen.
- Educacion y tutoria visual: el modelo puede descomponer un problema de geometria o fisica generando diagramas intermedios y explicando el razonamiento paso a paso.
- Modelado del mundo mental para agentes: tareas que requieren inferir estados o perspectivas (que ve otro observador, como cambia una escena tras una accion) se benefician de la ganancia de 17,92 puntos en el nivel L3.
- Generacion de material visual explicativo: produccion de imagenes intermedias que ilustran un razonamiento, aprovechables en documentacion tecnica o contenido divulgativo.
- Investigacion en razonamiento multimodal: base para experimentos sobre razonamiento intercalado texto-imagen gracias a su licencia Apache 2.0 y a la disponibilidad de los datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a BAGEL-7B-MoT con razonamiento en texto, sobre los doce benchmarks del paper:

| Nivel | ThinkMorph-SSL-Instruct | BAGEL-7B-MoT (texto) | Ganancia |
|---|---:|---:|---:|
| L1 · Percepcion visual basica | 61,24 | 51,40 | +9,84 |
| L2 · Comprension espacial estatica | 68,89 | 64,67 | +4,22 |
| L3 · Modelado del mundo mental | 43,32 | 25,40 | +17,92 |
| Global | 56,19 | 44,86 | +11,33 |

El global es la media sobre los doce benchmarks, contando CV-Bench 2D y 3D una sola vez. Las puntuaciones por benchmark y el resto de baselines estan en el paper y en la pagina del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 29,5 GB, lo que incluye pesos, VAE y tokenizer; en precision completa (fp16/bf16) se requiere aproximadamente 15-16 GB solo para los pesos de 7B, mas el overhead de VAE y del pipeline de generacion de imagenes.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue comodo en precision completa con generacion de imagenes; GPU con 24 GB (RTX 3090/4090) podrian ser suficientes con cuantizacion, aunque no se documentan opciones de cuantizacion.
- Cabe en GPU consumer: probablemente en RTX 3090/4090 (24 GB) en bf16 para los pesos, aunque el pipeline completo con VAE y generacion de imagenes puede exceder esa cifra; no confirmado en la informacion disponible.
- Opciones de despliegue: el modelo se carga con el codigo de BAGEL (github.com/ByteDance-Seed/Bagel). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkMorph-SSL-Instruct | 7B | no disponible | Razonamiento intercalado texto-imagen | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT | 7B | no disponible | Multimodal any-to-any, razonamiento en texto | Apache 2.0 | Hugging Face |
| ThinkMorph-SSL-Base | 7B | no disponible | Etapa pretext auto-supervisada del mismo linaje | Apache 2.0 | Hugging Face |

La comparativa directa con BAGEL-7B-MoT es la mas relevante: mismo checkpoint de partida y misma arquitectura, con una mejora media de 11,33 puntos gracias al razonamiento intercalado con imagenes. No se dispone de datos de otros modelos comparables de razonamiento multimodal intercalado en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar de BAGEL-7B-MoT puede arrastrar los sesgos de su dataset de entrenamiento.
- Riesgo de alucinacion: presente tanto en la respuesta textual como en las imagenes intermedias generadas, que pueden no corresponder fielmente a la escena real y contaminar el razonamiento posterior.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets Pretext-270K e Instruct-180K y del modelo base BAGEL-7B-MoT.
- Dependencia del system prompt: el modelo esta entrenado con un formato especifico de etiquetas think, gen_image y answer; usarlo fuera de ese esquema puede degradar el comportamiento.
- Madurez: el modelo es reciente (noviembre de 2026), con 164 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- Despliegue: requiere el codigo de BAGEL y los ficheros de VAE y tokenizer del repositorio; no hay soporte documentado para runtimes de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThinkMorph/ThinkMorph-SSL-Instruct
- Modelo base: https://huggingface.co/ThinkMorph/ThinkMorph-SSL-Base
- Modelo de partida (BAGEL-7B-MoT): https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Paper: https://arxiv.org/abs/2611.32183
- Codigo: https://github.com/ThinkMorph/ThinkMorph-SSL
- Pagina del proyecto: https://thinkmorph.github.io/ssl/
- Resultados: https://thinkmorph.github.io/ssl/#results
- Dataset Pretext-270K: https://huggingface.co/datasets/ThinkMorph/Pretext-270K
- Dataset Instruct-180K: https://huggingface.co/datasets/ThinkMorph/Instruct-180K
- Codigo de BAGEL: https://github.com/ByteDance-Seed/Bagel
