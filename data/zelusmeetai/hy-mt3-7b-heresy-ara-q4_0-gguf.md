# zelusmeetai/Hy-MT3-7B-heresy-ara-Q4_0-GGUF

## Resumen

Hy-MT3-7B-heresy-ara-Q4_0-GGUF es una cuantizacion pura en Q4_0, en formato GGUF, del modelo Hy-MT3-7B-heresy-ara, publicada por el usuario zelusmeetai a partir del repositorio kalle07/Hy-MT3-7B-heresy-ara-GGUF. El modelo base tiene 7.504.568.320 parametros (aproximadamente 7,5 mil millones) y esta orientado a inferencia en dispositivo (on-device) mediante llama.cpp.

El motivo principal de esta publicacion es tecnico: el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas de autoverificacion en GPU exigen pesos en bloques Q4_0, y los GGUF publicados originalmente mezclan otros tipos de cuantizacion. Esta version mantiene todos los pesos cuantizables en Q4_0, lo que la hace compatible con esos backends.

La ficha se completa con la informacion disponible en el Hub y en la model card; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el formato GGUF; detalles no publicados) |
| Parametros totales | 7.504.568.320 (segun metadatos del Hub) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los bloques cuantizables en Q4_0) |
| Idiomas soportados | no disponibles (el sufijo "ara" sugiere arabe, sin confirmar en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un unico archivo `Hy-MT3-7B-heresy-ara-Q4_0.gguf`, 4.229.788.800 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente documenta el proceso de cuantizacion.

El proceso de generacion de esta variante es el siguiente: se parte de `Hy-MT3-7B-heresy-ara-Q6_K.gguf` del repositorio kalle07/Hy-MT3-7B-heresy-ara-GGUF (commit `b7cff1dd47356c26e568c1563b455dd75b821e8a`, SHA-256 `13dfb8228e7d35a668ee389844d944042c72bb65344b4452567d07aeea92caf8`) y se recuantiza con la herramienta `llama-quantize` de llama.cpp release b13368 mediante el comando `llama-quantize --allow-requantize --pure Hy-MT3-7B-heresy-ara-Q6_K.gguf Hy-MT3-7B-heresy-ara-Q4_0.gguf Q4_0`. El flag `--pure` fuerza que todos los bloques cuantizables queden en Q4_0, lo que permite ejecutar el modelo en el backend Qualcomm Hexagon (NPU) de llama.cpp y en pruebas de autoverificacion en GPU.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub indica uso orientado a dialogo.
- Inferencia en dispositivo mediante llama.cpp, con compatibilidad con el backend Qualcomm Hexagon (NPU) y con GPU al mantener pesos Q4_0 puros.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el sufijo "ara" del nombre sugiere arabe, pero no esta confirmado en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion en dispositivos con NPU Qualcomm Hexagon: al ser un GGUF Q4_0 puro, es adecuado para desplegar el modelo en moviles o portatiles con NPU mediante el backend Hexagon de llama.cpp, donde otros GGUF con tipos mixtos no son compatibles.
- Inferencia local en GPU de consumo: el archivo de 4,2 GB cabe en GPUs con 6-8 GB de VRAM y permite ejecutar un modelo de 7,5B en equipos de escritorio con llama.cpp.
- Prototipos de asistentes conversacionales en local: la etiqueta `conversational` y el formato GGUF facilitan montar un chatbot en local sin depender de APIs externas.
- Pruebas de autoverificacion en GPU: la model card menciona que el archivo se creo para las pruebas de autoverificacion en GPU del autor, por lo que sirve como referencia para validar backends de llama.cpp.
- Evaluacion comparativa de cuantizaciones: al derivarse de un Q6_K, permite medir la perdida de calidad entre Q6_K y Q4_0 en el mismo modelo base.
- Despliegue con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere su uso en infraestructuras que sirven modelos GGUF mediante endpoints estandar.
- Traduccion o procesamiento de arabe (uso probable, no confirmado): el sufijo "ara" del nombre apunta a un modelo especializado en arabe, pero la model card no lo documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q4_0, dado que el archivo de pesos ocupa 4.229.788.800 bytes (unos 3,94 GiB) y hay que sumar la cache KV y overhead de llama.cpp.
- GPU recomendadas: no hay recomendaciones publicadas; por tamano, cualquier GPU con 6 GB o mas de VRAM puede ejecutarlo (por ejemplo RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en GPUs con 6-8 GB de VRAM o mas.
- Opciones de despliegue: llama.cpp (incluido el backend Qualcomm Hexagon NPU), y cualquier runtime compatible con GGUF; Ollama, vLLM o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-7B-heresy-ara-Q4_0-GGUF (este) | 7,5B | no disponible | Q4_0 puro | apache-2.0 | GGUF en Hub |
| kalle07/Hy-MT3-7B-heresy-ara-GGUF | 7,5B (mismo base) | no disponible | Q6_K y mixtas | apache-2.0 (segun fuente) | GGUF en Hub |
| Otros modelos de 7B en GGUF Q4_0 | ~7B | no disponible | Q4_0 | variable | no disponible |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada; la unica referencia directa es el repositorio fuente kalle07/Hy-MT3-7B-heresy-ara-GGUF, del que este modelo es una recuantizacion pura Q4_0.

## Limitaciones y advertencias

- La recuantizacion de Q6_K a Q4_0 introduce perdida de precision respecto al modelo fuente; no se han publicado evaluaciones de esa perdida.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles; el soporte de arabe es probable por el nombre pero no esta confirmado.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; el archivo `LICENSE` del repositorio es el texto canonico de Apache-2.0.
- El modelo tiene 0 descargas y 0 likes en el Hub, y fue creado y actualizado el mismo dia (18 de diciembre de 2026), por lo que no cuenta con validacion de la comunidad.
- La model card no documenta la arquitectura, el contexto ni los idiomas; antes de usarlo en produccion conviene verificar el repositorio fuente kalle07/Hy-MT3-7B-heresy-ara-GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zelusmeetai/Hy-MT3-7B-heresy-ara-Q4_0-GGUF
- Modelo fuente (GGUF original): https://huggingface.co/kalle07/Hy-MT3-7B-heresy-ara-GGUF
- llama.cpp (herramienta de cuantizacion y runtime): https://github.com/ggml-org/llama.cpp
