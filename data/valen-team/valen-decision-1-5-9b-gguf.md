# Valen-Team/Valen-Decision-1.5-9B-GGUF

## Resumen

Valen-Decision-1.5-9B-GGUF es la conversion a formato GGUF del modelo Valen-Decision-1.5-9B, desarrollado por Valen-Team y construido sobre el modelo base Qwen/Qwen3.5-9B. Se trata de un modelo de decision multimodal (texto e imagen) disenado para tareas de clasificacion estructurada: evaluar mensajes de clientes, comprobar si imagenes cumplen requisitos y localizar acciones en videos mediante preguntas de tipo eleccion, puntuacion, predicado y deteccion de cajas delimitadoras (bbox). A diferencia de un LLM generativo convencional, el modelo devuelve probabilidades sobre candidatos y cajas en una sola pasada de inferencia.

El modelo cuenta con 7.948.259.117 parametros y se distribuye en cuantizaciones F32 y Q8_0 para el runtime propio de Valen basado en llama.cpp (version 0.2.0), con un archivo de vision separado que se empareja con ambos archivos de texto. Su relevancia actual radica en que ofrece una alternativa orientada a la toma de decisiones determinista y estructurada frente a la generacion libre de texto, con licencia Apache 2.0 y soporte para despliegue en CPU x86-64.

La model card indica que los datos de entrenamiento de Valen-Decision-1.5 no son publicos y que existe una familia completa en cinco tamanos (0.8B, 2B, 4B, 9B y 27B), cada uno en tres formatos: pesos nativos, ONNX y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5, con atencion bidireccional por bloques y cabeza de grounding para bbox |
| Parametros totales | 7.948.259.117 (7,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servidor usa `-c 4096`) |
| Tipos de cuantizacion | F32 y Q8_0 (texto) + vision-native-limits-F32 (vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere runtime Valen custom llama.cpp 0.2.0) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 59,0 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (con codigo personalizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y anade dos modificaciones tecnicas destacadas: atencion bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding para cajas delimitadoras (bbox grounding head). Gracias a ello, una unica pasada hacia adelante devuelve probabilidades para preguntas de tipo predicado, eleccion y puntuacion, ademas de una caja para cada pregunta de tipo bbox. El repositorio GGUF requiere un runtime personalizado de llama.cpp (Valen runtime 0.2.0) que expone los endpoints `/v1/systemone` y `/v1/decisions` para servir peticiones de texto e imagen con preguntas de tipo `choice`, `score`, `noul` y `bbox`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card indica explicitamente que los datos de entrenamiento no son publicos. El codigo de entrenamiento si esta disponible en el repositorio de GitHub de Valen-Team, lo que permite ajustar el modelo con datos propios. La conversion a GGUF se valida frente al modelo nativo en FP32 con un umbral de diferencia de probabilidad de 0,08; las diferencias maximas observadas son de 0,00025 (probabilidad) para F32 y de 0,00862 para Q8_0.

## Capacidades

- Clasificacion de sentimiento y mensajes de clientes mediante preguntas de tipo `choice` con candidatos y probabilidades.
- Evaluacion de imagenes frente a requisitos (screening de producto) y preguntas de tipo `score`.
- Deteccion y localizacion de acciones en videos mediante preguntas de tipo `bbox` y salida de cajas delimitadoras.
- Salida estructurada y tipada (structured output / image-text-to-typed-output) con probabilidades por candidato.
- Evaluacion de la peticion completa en una sola pasada de inferencia.
- Soporte multimodal texto-imagen a traves del archivo de vision emparejado.
- Soporte de conversaciones multi-turno mediante el campo `state.messages`.
- API compatible con endpoints (`/v1/systemone`, `/v1/decisions`).
- Capacidad de ajuste fino con datos propios gracias al codigo de entrenamiento publico.

## Casos de uso

- Enrutado de tickets de soporte: el modelo clasifica el mensaje del cliente entre categorias predefinidas (por ejemplo, facturacion, incidencia tecnica, reclamacion) devolviendo probabilidades por candidato, lo que permite aplicar umbrales de confianza y derivar a revision humana los casos ambiguos.
- Analisis de sentimiento en atencion al cliente: con preguntas de tipo `choice` sobre polaridad positiva/negativa, el modelo evalua conversaciones multi-turno en una sola pasada, adecuado para sistemas de monitorizacion de calidad.
- Screening de imagenes de producto: el modelo comprueba si las imagenes cumplen requisitos (fondo, encuadre, presencia de elementos) mediante preguntas de tipo `score` y `bbox`, integrándose en pipelines de moderacion de catalogos.
- Etiquetado de acciones en video: las preguntas de tipo `bbox` devuelven cajas delimitadoras por accion detectada, util para anotacion automatica de clips y generacion de metadatos.
- Moderacion de contenido multimodal: combinando texto e imagen en una misma peticion, el modelo puede clasificar publicaciones que incluyan ambos tipos de contenido antes de su publicacion.
- Extraccion estructurada para formularios: el modelo puede responder preguntas tipadas sobre un mensaje o imagen y devolver valores con probabilidad asociada, util para prellenar formularios con control de incertidumbre.
- Despliegue en entornos sin GPU: al disponer de runtime CPU x86-64 (AVX2/FMA/F16C/BMI2) y cuantizacion Q8_0 de 7,91 GiB, es viable servir el modelo en servidores sin acelerador grafico.

## Benchmarks y rendimiento

La model card menciona un "Decision Index" como metrica de evaluacion, indicando que los tamanos mayores obtienen puntuaciones superiores, pero no se han publicado valores numericos concretos de benchmarks en la informacion disponible.

Si se documentan las diferencias de fidelidad de la conversion GGUF frente al modelo nativo en FP32 (seis peticiones: texto, imagen y cuatro bbox, en CPU Linux x86-64):

| Archivo | Diferencia maxima de probabilidad | Diferencia maxima de caja | Diferencia maxima de confianza bbox |
|---|---:|---:|---:|
| F32 | 0,00025 | 0,0031 | 0,0021 |
| Q8_0 | 0,00862 | 0,0032 | 0,0071 |

El umbral de aceptacion de la release es de 0,08 de diferencia de probabilidad.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q8_0 requiere aproximadamente 7,91 GiB para el archivo de texto mas 1,70 GiB del archivo de vision; F32 requiere 29,62 GiB para el texto mas 1,70 GiB de vision.
- GPU recomendadas: no se especifican en la informacion proporcionada; el runtime documentado es para CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2).
- Cabe en GPU de consumo: no disponible (el ejemplo de despliegue usa `-ngl 0`, es decir, sin offload a GPU).
- Opciones de despliegue: runtime Valen custom llama.cpp 0.2.0 (`serve`), con endpoints `/v1/systemone` y `/v1/decisions`; pesos nativos para Transformers y fine-tuning; version ONNX disponible en repositorio separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para comparar directamente con alternativas. La comparativa posible dentro de la propia familia es:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-0.8B | 0,8 B | no disponible | Apache 2.0 | nativo, ONNX, GGUF | Menor puntuacion en Decision Index; servido en API gratuita |
| Valen-Decision-1.5-2B | 2 B | no disponible | Apache 2.0 | nativo, ONNX, GGUF | Servido en API gratuita |
| Valen-Decision-1.5-4B | 4 B | no disponible | Apache 2.0 | nativo, ONNX, GGUF | Servido en API gratuita |
| Valen-Decision-1.5-9B | 7,95 B | no disponible | Apache 2.0 | nativo, ONNX, GGUF | Este modelo; mayor puntuacion que los anteriores |
| Valen-Decision-1.5-27B | no disponible | no disponible | Apache 2.0 | nativo, ONNX, GGUF | Mayor puntuacion en Decision Index; mayor memoria y computo |

## Limitaciones y advertencias

- Los datos de entrenamiento no son publicos, lo que dificulta auditar sesgos y composicion del dataset.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de un modelo de clasificacion con salida probabilistica, el riesgo se traslada a la calibracion de las probabilidades y a la eleccion de umbrales.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del ingles sin evaluacion propia.
- La longitud de contexto maxima no se documenta; los ejemplos de servidor usan 4096 tokens, y la model card indica que deben subirse `-c`, `-b` y `-ub` conjuntamente para peticiones mayores.
- El formato GGUF requiere el runtime personalizado de Valen (version 0.2.0), no un llama.cpp estandar; esto limita la portabilidad a otros servidores de inferencia.
- El archivo de vision es necesario para peticiones de imagen y bbox; el despliegue solo texto funciona unicamente con el archivo de texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B.
- Al ser un modelo de decision y no generativo, no es adecuado para tareas de generacion de texto libre, resumen o dialogo abierto.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-GGUF
- Modelo nativo (Transformers y fine-tuning): https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Version ONNX: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-ONNX
- Repositorio GitHub (codigo de entrenamiento y runtime): https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- API gratuita y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Guia GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook oficial: https://valen-team.github.io/cookbook/
- Paper de referencia: arxiv:2612.19976 (referenciado en los tags del modelo)
