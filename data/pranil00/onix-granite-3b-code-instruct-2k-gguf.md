# pranil00/ONIX-granite-3b-code-instruct-2k-GGUF

## Resumen

ONIX-granite-3b-code-instruct-2k-GGUF es una cuantizacion en formato GGUF (tipo Q5_K_M) del modelo ibm-granite/granite-3b-code-instruct-2k, publicado por el usuario pranil00 bajo la etiqueta de comunidad "ONIX". No se trata de un modelo entrenado desde cero, sino de una conversion de pesos del modelo original de IBM Granite orientada a la inferencia local mediante llama.cpp y Ollama. El modelo base es un transformer decoder-only de aproximadamente 3.480 millones de parametros, especializado en generacion de codigo y conversacion tecnica.

La relevancia de esta publicacion es practica: ofrece los pesos del modelo Granite Code Instruct en un formato cuantizado de 2,32 GB, lo que permite ejecutarlo en hardware de consumo sin necesidad de GPU de datacenter. El modelo base de IBM esta disenado para tareas de codigo (generacion, explicacion, correccion) y sigue una licencia Apache 2.0, lo que facilita su uso comercial.

Cabe senalar que esta ficha describe principalmente las caracteristicas heredadas del modelo base de IBM, ya que la model card del repositorio cuantizado es minima y no aporta informacion adicional sobre entrenamiento, idiomas o evaluacion. La cuantizacion Q5_K_M introduce una perdida de precision respecto a los pesos originales que conviene tener en cuenta en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base; no detallada en la model card) |
| Parametros totales | 3.482.503.680 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (segun el sufijo "2k" del nombre del modelo base; no confirmado en la model card) |
| Tipos de cuantizacion | Q5_K_M (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tamano del peso de trabajo: 2,32 GB; repo: 2,5 GB) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no aporta informacion sobre la arquitectura ni el proceso de entrenamiento. Por el nombre y la procedencia del modelo base (ibm-granite/granite-3b-code-instruct-2k), se trata de un transformer decoder-only de la familia Granite de IBM, ajustado para instrucciones y orientado a codigo, con una ventana de contexto de 2.048 tokens indicada en el propio identificador del modelo. No se dispone de datos verificados sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: conversion autentica de tensores mediante llama.cpp, realizada en Apple Silicon con Metal, y verificada por el autor. El resultado es un fichero GGUF Q5_K_M de 2,32 GB que preserva la estructura del modelo base con cuantizacion de 5 bits en la mayoria de tensores y mezcla de precisiones en capas seleccionadas.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct (etiqueta pipeline: text-generation, tag conversational).
- Generacion y asistencia de codigo, heredada del modelo base Granite Code Instruct.
- Explicacion y posible correccion de fragmentos de codigo (capacidad tipica del modelo base; no verificada en esta cuantizacion).
- Respuesta a instrucciones en formato chat.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Ejecucion local mediante Ollama y llama.cpp.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: ejecutable con Ollama en un portatil o estacion de trabajo, permite autocompletar y explicar fragmentos de codigo sin enviar datos a la nube, gracias a sus 2,32 GB de pesos cuantizados.
- Prototipado rapido de aplicaciones de generacion de texto: al ser un GGUF compatible con llama.cpp, se integra en scripts de prueba con pocos requisitos de infraestructura.
- Entornos con recursos limitados: el tamano reducido permite desplegarlo en maquinas sin GPU dedicada o con GPU de gama media, cubriendo tareas de generacion de codigo de baja complejidad.
- Educacion y aprendizaje: util como modelo de referencia para experimentar con cuantizacion, formatos GGUF y despliegue local de modelos de codigo.
- Automatizacion de tareas de documentacion tecnica: generar borradores de comentarios, docstrings o explicaciones de funciones en un pipeline local.
- Evaluacion comparativa de cuantizaciones: sirve como punto de partida para medir la degradacion de calidad de Q5_K_M frente a los pesos originales en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q5_K_M (peso de 2,32 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en Apple Silicon con Metal.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-granite-3b-code-instruct-2k-GGUF`) y llama.cpp (`llama-cli`). Compatible con endpoints segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-granite-3b-code-instruct-2k-GGUF (esta ficha) | ~3,48 B | 2.048 (segun nombre) | Apache 2.0 | GGUF Q5_K_M | Hugging Face |
| ibm-granite/granite-3b-code-instruct-2k (base) | ~3,48 B | 2.048 (segun nombre) | Apache 2.0 | safetensors | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| CodeLlama-3B | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo verificados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion Q5_K_M introduce perdida de precision respecto a los pesos originales; la calidad en tareas de codigo puede degradarse frente al modelo base en safetensors.
- Ventana de contexto limitada a 2.048 tokens (segun el identificador del modelo base), insuficiente para tareas que requieran contexto largo.
- No se documentan los idiomas soportados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en generacion de codigo con APIs poco comunes.
- Sesgos conocidos: no documentados en la informacion disponible.
- Repositorio de comunidad con 0 descargas y 0 likes en el momento de la consulta; no es una publicacion oficial de IBM. Conviene verificar la integridad de los pesos antes de usarlos en produccion.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el autor de la cuantizacion no aporta garantias adicionales.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en disenos de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-granite-3b-code-instruct-2k-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3b-code-instruct-2k
