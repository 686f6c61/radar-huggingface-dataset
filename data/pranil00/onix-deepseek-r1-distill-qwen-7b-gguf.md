# pranil00/ONIX-DeepSeek-R1-Distill-Qwen-7B-GGUF

## Resumen

ONIX-DeepSeek-R1-Distill-Qwen-7B-GGUF es una cuantizacion en formato GGUF, concreta­mente en Q5_K_M, del modelo DeepSeek-R1-Distill-Qwen-7B publicado por DeepSeek. El autor de la conversion es el usuario pranil00 bajo la etiqueta "ONIX Community", que declara haber realizado la conversion de tensores con llama.cpp sobre hardware Apple Silicon (Metal). No se trata por tanto de un modelo entrenado desde cero, sino de una redistribucion empaquetada de los pesos originales en un formato optimizado para inferencia local.

El modelo base es un transformer denso de aproximadamente 7.615 millones de parametros, destilado por DeepSeek a partir de su familia Razonadora R1 y construido sobre la arquitectura Qwen-2.5 de 7B. Su proposito es ofrecer razonamiento paso a paso (cadena de pensamiento) y generacion de codigo y matematicas en un tamano que quepa en GPU de consumo, con la ventaja anadida de la cuantizacion Q5_K_M que reduce el peso de los pesos a unos 5,07 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 7B en equipos modestos mediante Ollama o llama.cpp, manteniendo la licencia Apache 2.0 del modelo original. Conviene senalar que la model card es extremadamente escueta y no aporta informacion sobre datos de entrenamiento, contexto o idiomas, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen-2.5 7B, destilado de DeepSeek-R1) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen-2.5 soporta 32.768 tokens nativos, ampliable, pero no confirmado en esta ficha) |
| Tipos de cuantizacion | Q5_K_M (unico publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano de pesos de 5,07 GB; repo de 5,4 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de tipo decoder-only con aproximadamente 7.615 millones de parametros, heredado de la arquitectura Qwen-2.5-7B. DeepSeek lo obtuvo mediante destilacion a partir de su modelo R1, es decir, entrenando al alumno de 7B para imitar las trayectorias de razonamiento del modelo profesor de mayor tamano. El resultado es un modelo que genera cadenas de pensamiento largas antes de emitir la respuesta final, usando etiquetas think para delimitar ese bloque de razonamiento.

La model card de este repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica informacion tecnica concreta que aporta el autor es el proceso de cuantizacion: conversion de tensores verificada con llama.cpp y cuantizacion realizada en Apple Silicon con Metal, dando como resultado un fichero GGUF de 5,07 GB en formato Q5_K_M. No se describen innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y de proposito general en formato chat.
- Razonamiento paso a paso mediante cadena de pensamiento (etiquetas think), heredado de la destilacion de DeepSeek-R1.
- Resolucion de problemas matematicos y de logica de varios pasos.
- Generacion y explicacion de codigo en lenguajes habituales.
- Capacidad multilingue: no confirmada en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en esta ficha.
- Soporte de agentes y razonamiento multi-paso: parcial, gracias al modo de pensamiento, aunque sin integracion de herramientas documentada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Asistente de razonamiento local en portatiles: al ocupar unos 5,07 GB en Q5_K_M, el modelo puede cargarse en equipos con 8-16 GB de RAM unificada y ejecutarse con Ollama mediante `ollama run pranil00/ONIX-DeepSeek-R1-Distill-Qwen-7B-GGUF`, ofreciendo respuestas razonadas sin conexion a la nube.
- Tutoria de matematicas y fisica: su entrenamiento por destilacion de R1 lo hace adecuado para explicar la resolucion de problemas paso a paso, mostrando el desarrollo antes de la respuesta final.
- Generacion de codigo en entornos de desarrollo sin GPU dedicada: integrable en editores o scripts mediante llama.cpp, con latencia aceptable en CPU para tareas de autocompletado y explicacion de fragmentos.
- Prototipado de agentes conversacionales: sirve como motor de chat multi-turno en demos y pruebas de concepto donde no se requiere tool calling nativo.
- Procesamiento por lotes de documentos de texto: al ser un modelo GGUF ligero, puede ejecutarse en pipelines de resumen o clasificacion de texto en servidores sin acelerador.
- Educacion e investigacion sobre cuantizacion: util como caso de estudio para comparar la calidad de Q5_K_M frente a los pesos originales en tareas de razonamiento.
- Despliegue en dispositivos Apple Silicon: el autor documenta la cuantizacion en Metal, por lo que es una opcion natural para Mac con chip M-series.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,5-6 GB para el fichero Q5_K_M de 5,07 GB mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100) puede ejecutarlo con holgura; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM, y en Mac con memoria unificada de 8 GB o superior.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-DeepSeek-R1-Distill-Qwen-7B-GGUF`), llama.cpp (`llama-cli -m DeepSeek-R1-Distill-Qwen-7B-Q5_K_M.gguf`), y otros runners compatibles con GGUF como llama-cpp-python o LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ONIX-DeepSeek-R1-Distill-Qwen-7B-GGUF (este) | 7,6B | no disponible | GGUF Q5_K_M | Apache 2.0 | Cuantizacion comunitaria de R1-Distill-Qwen-7B |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible en esta ficha | safetensors | Apache 2.0 | Modelo original de DeepSeek, precision completa |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 (nativo) | safetensors, GGUF | Apache 2.0 | Base arquitectonica; sin modo de razonamiento largo |
| DeepSeek-R1-Distill-Llama-8B | 8B | no disponible | safetensors, GGUF | Licencia Llama | Variante destilada sobre Llama-3.1-8B, algo mayor |

## Limitaciones y advertencias

- La model card es minima: no documenta idiomas, contexto, datos de entrenamiento ni evaluaciones, lo que dificulta validar su calidad frente al modelo original.
- Al ser una cuantizacion Q5_K_M, puede haber una ligera perdida de precision respecto a los pesos safetensors originales, especialmente en tareas de razonamiento largo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en un modelo destilado de 7B que tiende a generar cadenas de pensamiento extensas.
- El modo de razonamiento con etiquetas think puede producir respuestas mas lentas y verbosas; conviene filtrar el bloque de pensamiento en produccion.
- No hay evidencia documentada de soporte de tool calling ni de capacidades de agente con herramientas.
- Sesgos conocidos: no documentados en esta ficha; se heredan los del modelo base y su dataset, no publicados aqui.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base DeepSeek-R1-Distill-Qwen-7B, que tambien es Apache 2.0 segun los tags.
- Repositorio comunitario con muy pocas descargas (552) y un solo like: no hay garantia de mantenimiento ni de verificacion independiente de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-DeepSeek-R1-Distill-Qwen-7B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de DeepSeek-R1 (familia): https://huggingface.co/deepseek-ai/DeepSeek-R1
- llama.cpp (motor de inferencia GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
