# SciTools/OnBoard

## Resumen

SciTools/OnBoard no es un modelo entrenado por SciTools, sino un repositorio espejo que aloja las cuantizaciones GGUF de 4 bits que el instalador de OnBoard y su herramienta Understand ofrecen para servir con llama.cpp (distribuido como `ullama`). El repositorio agrupa siete modelos de terceros de distintos tamanos y familias —gpt-oss-120b de OpenAI, Qwen3.6-35B-A3B, Qwen3.5 9B y 2B de Alibaba, y Gemma 4 12B, E4B y E2B de Google—, todos bajo licencia Apache-2.0 y espejados sin modificaciones desde los repositorios originales de Unsloth.

El proposito es practico: dar alojamiento estable a los pesos que el instalador descarga automaticamente y ofrecer una guia de seleccion basada en pruebas propias de cualificacion sobre datos reales de proyectos de Understand, con un test de chat que mide la calidad de respuesta sobre un codigo base y un benchmark de resumenes de codigo que evalua la precision de las visiones generales generadas frente al fuente.

La relevancia es doble. Por un lado, documenta una politica de cuantizacion coherente (Q4_K_M para modelos de 12B o menos, Unsloth Dynamic UD-Q4_K_XL para el MoE grande, y QAT para Gemma 4 E4B). Por otro, el dato de parametros de safetensors del repositorio (11.907.350.576) no corresponde a ningun modelo individual, sino al agregado de los pesos alojados, por lo que no debe interpretarse como el tamano de un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio espejo; agrupa modelos transformer y MoE de terceros) |
| Parametros totales | 11.907.350.576 (agregado de safetensors del repositorio, no de un modelo unico) |
| Parametros activos | no disponible (Qwen3.6-35B-A3B es MoE; el resto no consta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4 bits: Q4_K_M, UD-Q4_K_XL (Unsloth Dynamic) y QAT UD-Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

Relacion de ficheros alojados:

| Fichero | Modelo | Empresa (pais) | Licencia | Origen |
|---|---|---|---|---|
| gpt-oss-120b-Q4_K_M-0000?-of-00002.gguf | gpt-oss-120b | OpenAI (EE. UU.) | Apache-2.0 | unsloth/gpt-oss-120b-GGUF |
| Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf | Qwen3.6-35B-A3B | Alibaba (China) | Apache-2.0 | unsloth/Qwen3.6-35B-A3B-GGUF |
| gemma-4-12b-it-Q4_K_M.gguf | Gemma 4 12B | Google (EE. UU.) | Apache-2.0 | unsloth/gemma-4-12b-it-GGUF |
| Qwen3.5-9B-Q4_K_M.gguf | Qwen3.5 9B | Alibaba (China) | Apache-2.0 | unsloth/Qwen3.5-9B-GGUF |
| gemma-4-E4B-it-qat-UD-Q4_K_XL.gguf | Gemma 4 E4B | Google (EE. UU.) | Apache-2.0 | unsloth/gemma-4-E4B-it-qat-GGUF |
| gemma-4-E2B-it-Q4_K_M.gguf | Gemma 4 E2B | Google (EE. UU.) | Apache-2.0 | unsloth/gemma-4-E2B-it-GGUF |
| Qwen3.5-2B-Q4_K_M.gguf | Qwen3.5 2B | Alibaba (China) | Apache-2.0 | unsloth/Qwen3.5-2B-GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo ni documenta arquitecturas propias: es un espejo de ficheros GGUF ya cuantizados por Unsloth a partir de los pesos originales de OpenAI, Alibaba y Google. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO para ningun miembro del conjunto, y esa informacion debe consultarse en las model cards de los repositorios de origen.

La unica innovacion tecnica documentada es la politica de cuantizacion. Se usa Q4_K_M para modelos de hasta 12B por su equilibrio entre tamano y fidelidad; para el MoE grande (Qwen3.6-35B-A3B) se emplea Unsloth Dynamic UD-Q4_K_XL, donde la ventaja de calidad de la cuantizacion dinamica es mas determinante; y Gemma 4 E4B es la excepcion, con la build QAT de Google en UD-Q4_K_XL, que supero el test de chat en 3 de 3 ejecuciones y ocupa menos que el Q4_K_M equivalente. El fichero anterior `gemma-4-E4B-it-Q4_K_M.gguf` se mantiene por compatibilidad con instalaciones existentes. gpt-oss-120b se distribuye en dos partes que deben descargarse en el mismo directorio, apuntando el servidor a la parte 1, ya que llama.cpp localiza la segunda automaticamente.

## Capacidades

- Generacion de texto conversacional en espanol y otros idiomas (los idiomas concretos no estan documentados en el repositorio).
- Comprension y analisis de codigo base: respuesta a preguntas sobre un proyecto usando las herramientas de analisis de OnBoard.
- Generacion de resumenes de codigo (overviews) evaluados por precision frente al fuente.
- Razonamiento multi-paso orientado a tareas de ingenieria de software, en la medida en que lo permitan los modelos subyacentes.
- Soporte de tool calling y function calling: no documentado explicitamente en este repositorio; depende del modelo subyacente y de la plantilla de chat configurada en llama.cpp.
- Ejecucion local sin conexion mediante llama.cpp y el binario `ullama` incluido en OnBoard y Understand.
- Seleccion automatica de modelo segun la memoria de la maquina mediante `ullama-recommend`.
- Capacidades multimodales, de audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia al desarrollador sobre un codigo base concreto: el modelo responde preguntas sobre clases, dependencias y flujos de control usando las herramientas de analisis de OnBoard, lo que resulta adecuado porque el instalador ya integra el modelo y el contexto del proyecto sin salir de la maquina.
- Generacion de documentacion de arquitectura: a partir del analisis de Understand, el modelo produce resumenes de alto nivel del codigo, tarea en la que gpt-oss-120b y Qwen3.6-35B-A3B obtuvieron los mejores resultados segun las pruebas del autor.
- Revision de codigo en local para entornos con requisitos de confidencialidad: al ejecutarse con llama.cpp y pesos Apache-2.0, el codigo no abandona la maquina, lo que encaja en auditorias internas y proyectos bajo NDA.
- Incorporacion de nuevos miembros al equipo: un modelo de 12B o menos sirve para conversaciones multi-turno sobre el codigo, explicando modulos y respondiendo dudas de onboarding sin coste por token.
- Despliegue en estaciones de trabajo modestas: Gemma 4 E2B (3,1 GB) y Qwen3.5 2B (1,3 GB) permiten disponer de asistencia de codigo en equipos con poca memoria, con la contrapartida de menor calidad en chat.
- Servicio de chat tecnico en equipos pequenos: Gemma 4 12B (7,1 GB) fue el modelo con mejores respuestas de chat en las pruebas del autor, adecuado para un uso diario en portatiles con GPU consumer.
- Evaluacion comparativa de modelos locales: el repositorio y sus notas de cualificacion permiten reproducir el test de chat y el benchmark de resumenes sobre datos propios antes de fijar un modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo aporta resultados cualitativos de sus propias pruebas de cualificacion:

| Modelo | Tamano de descarga | Resultado en pruebas del autor |
|---|---|---|
| gpt-oss-120b | 63 GB (2 partes) | Resumenes de codigo mas precisos y rapido para su tamano; requiere unos 128 GB de maquina |
| Qwen3.6-35B-A3B | 22,4 GB | Resumenes de codigo muy precisos y mucho mas rapido que otros modelos de su talla |
| Gemma 4 12B | 7,1 GB | Mejores respuestas de chat de todos los modelos probados |
| Qwen3.5 9B | 5,7 GB | Buen resultado en chat y analisis algo mas profundo del codigo antes de responder |
| Gemma 4 E4B | 4,2 GB | Buen resultado en el test de chat; 3 de 3 ejecuciones superadas con la build QAT |
| Gemma 4 E2B | 3,1 GB | Modelo por defecto de OnBoard; bueno en chat y en resumenes de codigo |
| Qwen3.5 2B | 1,3 GB | Resumenes de codigo buenos y muy rapidos, pero con dificultades en el test de chat |

## Requisitos de hardware

- VRAM y memoria estimadas por tamano de descarga: Qwen3.5 2B unos 1,3 GB; Gemma 4 E2B unos 3,1 GB; Gemma 4 E4B unos 4,2 GB; Qwen3.5 9B unos 5,7 GB; Gemma 4 12B unos 7,1 GB; Qwen3.6-35B-A3B unos 22,4 GB; gpt-oss-120b unos 63 GB repartidos en dos ficheros.
- gpt-oss-120b requiere aproximadamente una maquina de 128 GB de memoria segun el autor; el resto cabe en equipos de consumo con suficiente RAM o VRAM.
- GPU recomendadas: no disponibles de forma explicita. Por tamano, los modelos de 1,3 a 7,1 GB caben en GPUs consumer tipo RTX 3060, 4060 o 4090; Qwen3.6-35B-A3B y gpt-oss-120b requieren configuraciones de mayor memoria (A100, H100 o descompresion parcial en CPU).
- Despliegue: llama.cpp a traves del binario `ullama` incluido en OnBoard y Understand; tambien es posible servir los GGUF con llama.cpp estandar u Ollama, aunque esto ultimo no esta documentado por el autor.
- Latencia y throughput: no disponibles como cifras. El autor solo indica comparaciones relativas (Qwen3.6-35B-A3B "mucho mas rapido" que otros modelos de su talla y Qwen3.5 2B "muy rapido" generando resumenes).

## Comparativa con modelos similares

La comparativa natural es entre los propios miembros del repositorio, ya que todos comparten licencia Apache-2.0 y formato GGUF:

| Modelo | Tamano | Tipo | Contexto | Calidad chat (autor) | Calidad resumen (autor) |
|---|---|---|---|---|---|
| gpt-oss-120b | 63 GB | no disponible | no disponible | no evaluado | La mas alta |
| Qwen3.6-35B-A3B | 22,4 GB | MoE | no disponible | no evaluado | Muy alta, muy rapido |
| Gemma 4 12B | 7,1 GB | no disponible | no disponible | La mas alta | no evaluado |
| Qwen3.5 9B | 5,7 GB | no disponible | no disponible | Buena | no evaluado |
| Gemma 4 E4B | 4,2 GB | no disponible | no disponible | Buena | no evaluado |
| Gemma 4 E2B | 3,1 GB | no disponible | no disponible | Buena | Buena |
| Qwen3.5 2B | 1,3 GB | no disponible | no disponible | Baja | Buena y muy rapida |

Frente a alternativas externas de la misma categoria (asistentes de codigo locales empaquetados con su herramienta), no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no contiene un modelo propio: es un espejo. Cualquier limitacion de sesgo, alucinacion o idioma depende del modelo subyacente y debe consultarse en su model card original.
- El autor advierte explicitamente de que todos los modelos se equivocan y que cualquier respuesta debe tratarse como punto de partida, no como verdad establecida.
- Las cuantizaciones de 4 bits introducen perdida de calidad respecto a los pesos originales; la eleccion de Q4_K_M, UD-Q4_K_XL y QAT responde a minimizarla, pero no la elimina.
- El dato de parametros de safetensors (11.907.350.576) es un agregado del repositorio y no describe ningun modelo individual; usarlo como referencia de tamano seria un error.
- La longitud de contexto y los idiomas soportados no estan documentados; no deben asumirse valores concretos sin consultar los repositorios de origen.
- gpt-oss-120b necesita descargar las dos partes en el mismo directorio y apuntar el servidor a la parte 1; un manejo incorrecto provoca fallo de carga.
- El fichero `gemma-4-E4B-it-Q4_K_M.gguf` se mantiene solo por compatibilidad; las instalaciones nuevas deberian usar la build QAT UD-Q4_K_XL.
- Licencia Apache-2.0 en todos los ficheros, sin modificaciones respecto al origen, lo que permite uso comercial; conviene verificar igualmente las condiciones de los repositorios originales de cada modelo.
- El rendimiento medido por el autor corresponde a sus pruebas de cualificacion sobre datos de Understand, no a benchmarks academicos estandar, por lo que no es directamente comparable con resultados publicados de MMLU o HumanEval.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SciTools/OnBoard
- Documentacion de Understand sobre eleccion de modelo local: https://docs.scitools.com/help/ai/choose-a-local-llm.html
- Repositorio espejo de gpt-oss-20b: https://huggingface.co/SciTools/gpt-oss
- Origen gpt-oss-120b GGUF: https://huggingface.co/unsloth/gpt-oss-120b-GGUF
- Origen Qwen3.6-35B-A3B GGUF: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Origen Gemma 4 12B GGUF: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Origen Qwen3.5 9B GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Origen Gemma 4 E4B QAT GGUF: https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Origen Gemma 4 E2B GGUF: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Origen Qwen3.5 2B GGUF: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
