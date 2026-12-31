# ragrawal36/relay-lm-sft

## Resumen

ReLay-LM SFT es un checkpoint intermedio de un proyecto de investigacion sobre capas de recuperacion (retrieval layers) construido sobre Qwen3-4B y Qwen3-Embedding-0.6B. Lo publica el usuario ragrawal36 y corresponde a los pesos nativos de un proceso de ajuste supervisado (SFT) en el paso 100.000, pensados como inicializacion para un entrenamiento posterior de refuerzo (RL) con codificador conjunto o congelado en el repositorio Retrieval Layers.

El modelo resuelve el problema de incorporar mecanismos de recuperacion dentro del propio proceso de generacion, de modo que el modelo aprenda cuando consultar informacion externa en lugar de depender de una ventana de contexto fija. Se entrena sobre cuatro datasets de QA (ScienceQA, DiverseQA, misc-QA y multihop sintetico) y se exporta como checkpoint Orbax de JAX, no como safetensors ni GGUF, lo que condiciona por completo su despliegue.

Es relevante ahora como material reproducible para investigadores que quieran partir de un SFT ya entrenado y continuar con RL. No es un modelo listo para produccion: su model card remite a otra variante (ReLay-LM RL300) para inferencia con vLLM y no especifica licencia, idiomas ni tipo de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de Qwen3 con capas de recuperacion adicionales (según el proyecto Retrieval Layers); detalles exactos no disponibles |
| Parametros totales | No disponible (modelo base Qwen3-4B; el repo de 17,2 GB incluye pesos en precision original) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica que todos los arrays conservan su precision original) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Checkpoint Orbax de JAX; todas las matrices en su precision original |
| Modelo base | Qwen/Qwen3-4B y Qwen/Qwen3-Embedding-0.6B |
| Paso de entrenamiento | 100.000 (SFT) |
| Datasets de entrenamiento | ragrawal36/relay-lm-sft-scienceqa, ragrawal36/relay-lm-sft-diverseqa, ragrawal36/relay-lm-sft-misc-qa, ragrawal36/relay-lm-sft-synthetic-multihop |
| Descargas / likes | 0 descargas, 3 likes |
| Fecha de creacion y actualizacion | 28 de diciembre de 2026 |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-4B como modelo generador y de Qwen3-Embedding-0.6B como codificador de recuperacion. El proyecto Retrieval Layers anade capas de recuperacion al proceso de entrenamiento; la model card unicamente documenta que este repositorio contiene los pesos nativos resultantes del ajuste supervisado en el paso 100.000 y que el checkpoint Orbax se ubica en `qwen3_mem_embed/100000/`, con el archivo `.hydra/config.yaml` en la raiz del repositorio. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si hubo tecnicas concretas de alineacion como RLHF o DPO en esta fase.

Los datos de entrenamiento son cuatro conjuntos de preguntas y respuestas orientados a recuperacion: ScienceQA, DiverseQA, misc-QA y multihop sintetico, lo que apunta a un entrenamiento mixto de razonamiento sobre conocimiento cientifico, dominios variados y preguntas que requieren saltos multiples de recuperacion. El checkpoint se elimina el estado del optimizador y el cursor de datos, de modo que solo sirve como inicializacion (joint o frozen-encoder) para la fase de RL, cuyo receta se lanza con `uv sync` y `uv run python -m train.rl rl300`.

## Capacidades

- Generacion de texto con recuperacion integrada: la arquitectura incorpora capas de retrieval que permiten condicionar la respuesta a informacion recuperada en lugar de solo a parametros.
- Razonamiento multi-salto: los datasets de entrenamiento incluyen un conjunto sintetico multihop, orientado a encadenar varias consultas de recuperacion.
- Preguntas y respuestas sobre conocimiento cientifico y de dominio general (ScienceQA, DiverseQA, misc-QA).
- Capacidad de codificacion de consultas mediante el codificador Qwen3-Embedding-0.6B asociado al proyecto.
- Punto de partida para RL con codificador conjunto o congelado en el repositorio Retrieval Layers.
- No consta soporte explicito de tool calling, function calling, agentes, vision o audio en la informacion disponible.
- Idiomas y capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en recuperacion y generacion: el checkpoint sirve como inicializacion del SFT para reproducir la fase RL del proyecto Retrieval Layers y comparar codificador conjunto frente a congelado sobre los mismos cuatro datasets.
- Desarrollo de sistemas de QA abierto: un modelo entrenado sobre ScienceQA y DiverseQA puede responder preguntas de dominio cientifico y general apoyandose en documentos recuperados, reduciendo la dependencia de conocimiento parametrico.
- Razonamiento multi-salto en pipelines internos: el conjunto synthetic-multihop permite entrenar y evaluar consultas encadenadas del tipo pregunta descompuesta en subconsultas, adecuado para buscadores corporativos.
- Experimentos de eficiencia en recuperacion: el modelo permitiria estudiar si las capas de retrieval reducen el numero de tokens de contexto necesarios frente a un RAG clasico con Qwen3-4B.
- Base para destilacion o adaptacion a dominio: al estar en formato Orbax con pesos en precision original, es material util para convertir a safetensors y afinar sobre corpus propios.
- Reproducibilidad academica: el checkpoint, junto con los cuatro datasets y la receta de RL, permite reproducir un pipeline completo en JAX y publicar ablaciones sobre el paso 100.000 frente a la variante RL300.
- Inferencia experimental con vLLM: aunque la model card recomienda ReLay-LM RL300 para vLLM, esta variante permite validar si el checkpoint intermedio genera respuestas utiles tras un proceso de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano del repo (17,2 GB en precision original para un base de 4B y un codificador de 0,6B, con posibles duplicaciones), se espera un consumo de al menos 8 GB en FP16/BF16 para el generador, sin contar el codificador.
- GPU recomendadas: no disponibles en la documentacion. Para un base de 4B con recuperacion integrada se necesitaria al menos una GPU con 16 GB (RTX 4090, A10, L4) para inferencia experimental; A100/H100 si se entrena o se ejecuta la fase RL.
- Encaje en GPU de consumo: probable en RTX 4090 con precision reducida para el generador, aunque el checkpoint Orbax no esta cuantizado ni empaquetado para llama.cpp u Ollama.
- Opciones de despliegue: peso nativo en JAX/Orbax; la model card indica usar ReLay-LM RL300 para vLLM. No se mencionan soportes de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La inferencia con recuperacion integrada anade coste por codificacion y consulta, que no esta cuantificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ragrawal36/relay-lm-sft | base Qwen3-4B + Qwen3-Embedding-0.6B (detalle no disponible) | no disponible | no disponible | Orbax en HF; 0 descargas |
| Qwen/Qwen3-4B | 4B | no disponible en la informacion | Apache 2.0 (segun el modelo base; no verificado en la pagina de este checkpoint) | pesos en HF, ampliamente soportado |
| ragrawal36/relay-lm (RL300) | base Qwen3-4B + codificador | no disponible | no disponible | inferencia con vLLM recomendada |
| ragrawal36/relay-lm-sft | 4B + 0.6B | no disponible | no disponible | Repositorio de coleccion Retrieval Layers |

No se dispone de otras alternativas especificas del mismo proyecto o categoria con datos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (SFT en el paso 100.000) y no un modelo final listo para produccion; la model card envia a ReLay-LM RL300 para inferencia.
- No contiene estado del optimizador ni cursor de datos, por lo que no permite reanudar el SFT exactamente desde donde se dejo.
- Formato Orbax/JAX: no es compatible con los formatos habituales de despliegue (safetensors, GGUF) sin conversion previa; requiere instalar el entorno del proyecto (`uv sync`).
- Licencia no disponible: no se puede confirmar que el uso comercial este permitido.
- Idiomas no disponibles: el soporte multilingue no esta documentado.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a Qwen3-4B.
- Al ser un SFT sobre datasets de QA, el riesgos de alucinacion persiste si la recuperacion falla o devuelve pasajes irrelevantes; no se documenta ningun filtro de seguridad.
- La arquita de recuperacion del codificador depende de Qwen3-Embedding-0.6B; cualquier despliegue debe reproducir la configuracion exacta de `.hydra/config.yaml` y la carpeta `qwen3_mem_embed/` para obtener resultados validos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragrawal36/relay-lm-sft
- Variante RL300 para vLLM: https://huggingface.co/ragrawal36/relay-lm
- Coleccion Retrieval Layers: https://huggingface.co/collections/ragrawal36/retrieval-layers-6b31f5552edbba71149e3e41
- Repositorio Retrieval Layers: https://github.com/rohunagrawal/retrieval-layers
- Receta de RL: https://github.com/rohunagrawal/retrieval-layers/tree/main/train/rl
- Datasets:
  - https://huggingface.co/datasets/ragrawal36/relay-lm-sft-scienceqa
  - https://huggingface.co/datasets/ragrawal36/relay-lm-sft-diverseqa
  - https://huggingface.co/datasets/ragrawal36/relay-lm-sft-misc-qa
  - https://huggingface.co/datasets/ragrawal36/relay-lm-sft-synthetic-multihop
- Modelos base: https://huggingface.co/Qwen/Qwen3-4B y https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
