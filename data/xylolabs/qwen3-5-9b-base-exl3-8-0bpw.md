# Xylolabs/Qwen3.5-9B-Base-EXL3-8.0bpw

## Resumen

Qwen3.5-9B-Base-EXL3-8.0bpw es una version cuantizada en formato EXL3 (ExLlamaV3) del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs. Se distribuye como dos ficheros safetensors con un peso medio de 8,0 bits por parametro (bpw) y un tamano total de repositorio de 10,4 GB, lo que permite ejecutar un modelo nominal de 9B en GPUs con aproximadamente 10-11 GB de VRAM util reservada a pesos.

El modelo conserva la arquitectura, el tokenizador y el conocimiento del checkpoint base de Qwen (compromiso `68c46c4b34`), incluyendo las capas de vision del modelo original, que en esta cuantizacion se almacenan a 6 bpw. Es relevante ahora porque el ecosistema ExLlamaV3 permite servir modelos cuantizados con decodificacion especulativa y kernels especializados, y esta ficha publica metricas de divergencia KL frente a BF16 medidas en una H200, algo poco habitual en cuantizaciones de terceros.

El objetivo practico es doble: reducir la huella de memoria de un modelo de 9B a la mitad aproximadamente mientras se mantiene una fidelidad respecto a BF16 del 99,04% en top-1, y ofrecer un checkpoint listo para TabbyAPI, un servidor de inferencia con API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5; detalles de capas y atencion: no disponible) |
| Parametros totales | 9B nominales segun el nombre del modelo; 5.208.984.960 parametros segun los metadatos de pesos del Hub (dato contradictorio, no disponible el recuento exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 8,0 bpw media; capas de vision elegibles a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3), 2 ficheros: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors` |

## Arquitectura y entrenamiento

Este checkpoint no incorpora un entrenamiento nuevo: es una cuantizacion post-entrenamiento (PTQ) del modelo Qwen/Qwen3.5-9B-Base en la revision `68c46c4b34`. La cuantizacion se realiza con el formato EXL3 de ExLlamaV3, que emplea cuantizacion vectorial con codigos de libro y escalas por grupo, y que en esta publicacion usa una tasa media de 8,0 bpw, con 6 bpw aplicados de forma selectiva a las capas de vision del modelo base.

La model card documenta una evaluacion de fidelidad ejecutada con ExLlamaV3 1.7.5 sobre una NVIDIA H200, con 80 ventanas de WikiText-2, 40 de chat y 40 ventanas reservadas (held-out), midiendo divergencia KL y acuerdo top-1 frente al modelo en BF16. El resultado es una KL media de 0,000246678 y un acuerdo top-1 medio del 99,0405%. No se documentan datos de entrenamiento del modelo base, ni si hubo RLHF o DPO, ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva en modo conversacional, segun el pipeline declarado (`text-generation`) y las etiquetas del Hub.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5-9B-Base, aunque la ficha no documenta evaluaciones especificas de estas tareas.
- Procesamiento de imagenes: el modelo base incluye capas de vision y la model card menciona explicitamente "capas de vision elegibles" cuantizadas a 6 bpw, por lo que se espera soporte multimodal en el modelo base; las capacidades exactas de vision no estan detalladas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Capacidades especiales (modo pensamiento, audio, etc.): no disponibles.

## Casos de uso

- Servicio de chat autohospedado con TabbyAPI: el checkpoint esta pensado para cargarse en el directorio `models` de TabbyAPI y exponerse mediante una API compatible con OpenAI. Al ocupar 10,4 GB en disco, permite desplegar un modelo de 9B en una unica GPU de gama alta de consumo.
- Asistente de codigo en estaciones de trabajo locales: con un peso de 8,0 bpw y un acuerdo top-1 del 99,04% frente a BF16, es adecuado para autocompletado y generacion de codigo en entornos donde no se puede usar un modelo de mayor precision por falta de VRAM.
- Inferencia multimodal en escenarios con presupuesto de memoria limitado: las capas de vision se cuantizan a 6 bpw, de modo que el modelo puede usarse en tareas de descripcion de imagenes o preguntas sobre imagenes en hardware de 12-16 GB.
- Evaluacion comparativa de cuantizaciones: los datos de KL por ventana (WikiText-2, chat, held-out) permiten a un equipo de investigacion integrar este checkpoint como linea base de fidelidad en estudios sobre BPW y calidad de generacion.
- Generacion de contenido en lote para procesamiento de documentos: el pipeline `text-generation` y el formato safetensors se integran sin conversion previa en ExLlamaV3, simplificando procesos batch de resumen o clasificacion de textos.
- Punto de partida para fine-tuning o destilacion: al ser una cuantizacion con licencia Apache-2.0 sobre un modelo base, puede servir como referencia de comportamiento del modelo original al comparar, o como modelo de inferencia final tras un ajuste del modelo base en BF16.
- Prototipado de agentes y aplicaciones conversacionales: el tag `conversational` y la compatibilidad con la API de TabbyAPI permiten montar rapidamente un backend de chat para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion publicada es la de fidelidad de la cuantizacion frente a BF16, medida por diversa KL y acuerdo top-1:

| Metrica | Valor |
|---|---|
| WikiText-2 KL (80 ventanas) | 0,000208478 |
| Chat KL (40 ventanas) | 0,000264178 |
| Held-out KL (40 ventanas) | 0,000267377 |
| Media KL | 0,000246678 |
| Media top-1 | 99,0405% |
| Tamano de pesos | 10,418224 GB |
| Entorno de medida | ExLlamaV3 1.7.5, NVIDIA H200 |

## Requisitos de hardware

- VRAM estimada para pesos: 10,4 GB en disco y aproximadamente 10,5 GB en memoria; con el cache KV y el overhead de runtime se recomienda reservar entre 12 y 16 GB de VRAM para el caso base, y mas si la longitud de contexto es grande (la longitud de contexto no esta documentada).
- GPUs recomendadas: NVIDIA H200 (entorno de medida oficial), H100, A100 40/80 GB; para uso de un solo consumidor, RTX 4090, RTX 5090 u otras GPUs con 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4080, RTX 4090, RTX 5070 Ti, RTX 5080). En GPUs de 12 GB puede ser ajustado por el cache KV y las capas de vision; no hay datos oficiales de consumo.
- Opciones de despliegue: TabbyAPI con `./start.sh --model-name Qwen3.5-9B-Base-EXL3-8.0bpw`; el checkpoint se descarga con `hf download Xylolabs/Qwen3.5-9B-Base-EXL3-8.0bpw --local-dir models/Qwen3.5-9B-Base-EXL3-8.0bpw`. No es compatible con llama.cpp, Ollama ni vLLM sin conversion previa, porque el formato de pesos es EXL3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-EXL3-8.0bpw | 9B nominales (5.208.984.960 segun metadatos del Hub) | no disponible | EXL3, 8,0 bpw media (6 bpw en vision) | Apache-2.0 | safetensors EXL3, ExLlamaV3 / TabbyAPI |
| Qwen/Qwen3.5-9B-Base (BF16) | 9B nominales | no disponible | sin cuantizar | no disponible en la informacion proporcionada (el checkpoint cuantizado declara Apache-2.0) | safetensors BF16, transformers |
| Otras cuantizaciones de Qwen3.5-9B-Base (GGUF, GPTQ, AWQ) | 9B nominales | no disponible | 4-8 bits | depende del publicador | GGUF, safetensors GPTQ/AWQ |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a aspectos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Datos incompletos: el campo de idiomas del Hub esta vacio, la longitud de contexto no se publica y no hay benchmarks academicos del modelo base en esta ficha.
- Contradiccion de parametros: el nombre del modelo indica 9B, pero los metadatos de pesos del Hub indican 5.208.984.960 parametros. Debe comprobarse antes de dimensionar el despliegue.
- Fidelidad de la cuantizacion: aunque el acuerdo top-1 medio es del 99,04%, la cuantizacion introduce divergencia acumulada (KL media de 0,000246678), que puede afectar a tareas de razonamiento largo o generacion de codigo sensible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos; la model card no documenta mitigaciones.
- Sesgos: no hay informacion sobre sesgos del modelo base ni del proceso de cuantizacion.
- Restricciones de licencia: la model card declara Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; se recomienda revisar el fichero `NOTICE` y la licencia del modelo base antes de un uso comercial en produccion.
- Compatibilidad restringida: los pesos EXL3 solo se cargan en ExLlamaV3 y TabbyAPI; no hay versiones GGUF ni soporte directo en vLLM o llama.cpp.
- Capas de vision cuantizadas a 6 bpw: la precision reducida en vision puede degradar tareas de percepcion fina; no hay evaluaciones especificas de vision publicadas.
- Reputacion del repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base/tree/68c46c4b3498877f3ef123c856ecfde50c39f404
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-8.0bpw/blob/main/BENCHMARKS.md
- Datos CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-8.0bpw/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-8.0bpw/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-8.0bpw/blob/main/NOTICE
