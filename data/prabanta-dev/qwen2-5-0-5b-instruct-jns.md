# prabanta-dev/Qwen2.5-0.5B-Instruct-JNS

## Resumen

Qwen2.5-0.5B-Instruct-JNS es una conversion de formato del modelo Qwen2.5-0.5B-Instruct de Alibaba Cloud (equipo Qwen) a JNS, el formato de pesos del motor de inferencia en C Janas-LLM, desarrollado por el proyecto Janas. No se ha reentrenado ni podado ningun peso: el archivo es el GGUF q4_k_m publicado por Qwen, reescrito por la herramienta `gguf2jns` en el orden en que Janas lo lee, con los metadatos conservados.

El valor de esta publicacion no esta en el modelo en si, sino en el motor: proporciona un peso cuantizado de 0,49 GB que puede ejecutarse en CPU, GPU Arc integrada o NPU en un equipo Intel Core Ultra 9 185H, con logits que el autor declara muy proximos a los de llama.cpp sobre el mismo archivo GGUF. Es un artefacto de validacion para Janas-LLM, no un modelo nuevo.

Es relevante ahora porque el autor afirma que el modelo aun no es compatible con la version actual de Janas y Brebus (2026-12-28) ni con anteriores: la arquitectura se lee a partir de la siguiente version, o bien desde la rama `develop` del repositorio. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (anchura 896; el autor indica que no es multiplo de 256) |
| Parametros totales | No disponible en la model card (el modelo base Qwen2.5-0.5B-Instruct es de 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4_k_m (heredada del GGUF original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM), 1 archivo de 0,49 GB, SHA-256 `52a96a34da1ce69eea1f016362f68495e968ea270943b34d913dce30769a5631` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer tipo Qwen2 con anchura de 896 canales. El autor especifica que el pipeline de conversaciones (plantilla de chat) se escribe con el mismo codigo que el de Qwen2.5-1.5B-Instruct, que fue verificado token a token contra la plantilla oficial de ese modelo. No hay datos en la model card sobre numero de tokens de entrenamiento, composicion del corpus ni uso de RLHF o DPO; esos datos pertenecen al modelo original de Qwen y no se reproducen aqui.

No hubo entrenamiento ni poda. El unico cambio es el reformateo del GGUF `qwen2.5-0.5b-instruct-q4_k_m.gguf` (revision `9217f5db`, SHA-256 `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`) al orden de lectura de Janas-LLM. El autor publica una comparacion numerica contra llama.cpp sobre 200 posiciones de un texto: el token mas probable coincide en 190 de 200 posiciones en CPU (diferencia media de logits 0,097), 192 en GPU Arc (0,097) y 190 en NPU con capas en FP16 (0,141). Con `JANAS_GPU_FAST_PROMPT=0` (teselas exactas) el pase completo de la GPU reproduce los logits de la CPU bit a bit en las 200 posiciones. No se midieron cifras de velocidad.

## Capacidades

- Generacion de texto en un modelo de 0,5B parametros, con la calidad propia de ese tamano.
- Conversacion multiturno mediante la plantilla de chat de Qwen2.5, verificada token a token frente a la de Qwen2.5-1.5B-Instruct.
- Inferencia local en CPU, GPU integrada (Intel Arc) y NPU (AI Boost), segun las mediciones del autor.
- Ejecucion en equipos sin GPU dedicada: el motor es C puro y el archivo pesa 0,49 GB.
- Capacidades derivadas del modelo base (codigo, matematicas, tool calling, multilingue): no se detallan en la model card de esta conversion. No disponible como datos verificados en la informacion proporcionada.

## Casos de uso

- Validacion de motores de inferencia: comparar los logits de Janas-LLM contra llama.cpp sobre un GGUF identico. El autor documenta exactamente este caso con `llm_eval` en 200 posiciones, lo que sirve como prueba de regresion para nuevas versiones del motor.
- Pruebas de soporte de NPU en portatiles: verificar que las capas se ejecutan en AI Boost en FP16 y que la salida coincide con la de CPU en 190 de 200 posiciones, util para validar portabilidad de kernels.
- Generacion de texto offline en portatiles Intel con grafica integrada: con 0,49 GB de pesos, el modelo cabe en memoria en cualquier equipo actual y no depende de CUDA.
- Prototipado de asistentes conversacionales de bajo coste: el modelo base de 0,5B permite iterar plantillas de chat y prompts en local antes de subir a un modelo mayor, con la garantia de que la plantilla coincide con la de la familia Qwen2.5.
- Evaluacion de la rama `develop` de Janas: el modelo es la pieza con la que el proyecto prueba la lectura de arquitectura `qwen2` con anchuras no multiplos de 256, caso que el autor cita explicitamente como novedad del siguiente release.
- Pipeline de CI de un motor de inferencia: integrar el archivo JNS como fixture de 0,49 GB y comprobar en cada commit que los tokens mas probables sobre un texto fijo siguen coincidiendo con la referencia de llama.cpp.
- Demonstraciones en CPU sin aceleracion: ejecutar generacion de texto en un servidor o contenedor sin GPU usando unicamente el motor en C, con un consumo de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla numerica de la model card es una comparacion de coincidencia de logits frente a llama.cpp, no un benchmark de calidad:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token mas probable igual que llama.cpp, de 200 | Diferencia media de logits |
|---|---:|---:|
| CPU | 190 | 0,097 |
| GPU (productos o pase completo) | 192 | 0,097 |
| NPU (capas completas, FP16) | 190 | 0,141 |

El autor indica que no se midieron cifras de velocidad para este modelo.

## Requisitos de hardware

- VRAM/RAM: 0,49 GB de pesos en q4_k_m; el consumo total depende del runtime y de la longitud de contexto, no cuantificados en la model card.
- GPU: el autor probo el modelo en la GPU Arc integrada de un Intel Core Ultra 9 185H; no hay datos para A100, H100 ni RTX 4090.
- Consumer: cabe en cualquier portatil actual por tamano; en el equipo de prueba se ejecuto en CPU, GPU integrada y NPU.
- NPU: funciona con las capas completas en FP16 en AI Boost, con 190/200 de coincidencia de tokens mas probables frente a llama.cpp.
- Despliegue: solo Janas-LLM. Requiere una version posterior a la 0.2 que lea la arquitectura `qwen2` y anchuras no multiplas de 256, o una compilacion de la rama `develop` del repositorio de Janas. No es un GGUF, por lo que no se usa con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible; no se midieron.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Licencia | Motor compatible |
|---|---|---|---|---|---|
| prabanta-dev/Qwen2.5-0.5B-Instruct-JNS | JNS (q4_k_m) | 0,5B (base) | No disponible | Apache 2.0 | Janas-LLM (rama `develop` o release posterior a 0.2) |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF | GGUF | 0,5B | 32 768 en la familia Qwen2.5, no confirmado aqui | Apache 2.0 | llama.cpp, Ollama, motores GGUF |
| Qwen/Qwen2.5-0.5B-Instruct | safetensors | 0,5B | No disponible aqui | Apache 2.0 | Transformers, vLLM, TGI |

Los tres comparten pesos: la diferencia es el contenedor y el motor que los lee.

## Limitaciones y advertencias

- Modelo de 0,5B parametros: la calidad de razonamiento, codigo y conocimiento factual del base es limitada comparada con modelos de 7B o superiores; no hay evaluaciones publicadas en esta publicacion.
- Riesgo de alucinacion alto por tamano del modelo y por cuantizacion q4_k_m; conviene verificar hechos y codigo generados.
- Compatibilidad rota con las versiones actuales: el autor declara que el modelo no funciona con la version de Janas y Brebus del 2026-12-28 ni con anteriores, y requiere la rama `develop` hasta el siguiente release.
- No esta disponible la longitud de contexto soportada; no se debe asumir el contexto del modelo original sin verificarlo en el motor.
- No se publican idiomas soportados en la model card.
- Solo puede ejecutarse con Janas-LLM; no es utilizable en ecosistemas GGUF o safetensors sin reconvertir.
- Licencia Apache 2.0 aplica a los pesos, heredada del modelo original y exigida por esta. La licencia GPL-3.0-or-later de Janas-LLM es del motor y, segun el autor, no se aplica a estos archivos.
- Reputacion del artefacto: 0 descargas y 0 likes; es una publicacion personal sin verificacion de terceros.
- No hay cifras de rendimiento ni de latencia; las mediciones presentadas son de coincidencia numerica de logits, no de calidad ni de velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabanta-dev/Qwen2.5-0.5B-Instruct-JNS
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- GGUF de origen: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
- Rama de desarrollo de Janas: https://github.com/prabanta-dev/janas/tree/develop
