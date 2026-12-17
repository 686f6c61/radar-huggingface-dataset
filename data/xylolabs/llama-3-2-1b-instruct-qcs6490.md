# Xylolabs/Llama-3.2-1B-Instruct-QCS6490

## Resumen

Llama-3.2-1B-Instruct-QCS6490 es una distribucion cuantizada del modelo meta-llama/Llama-3.2-1B-Instruct preparada por Xylolabs para ejecutarse en la NPU Hexagon de los SoC Qualcomm, en concreto sobre la plataforma QCS6490 DragonWing (Hexagon HTP v68). No es un modelo nuevo: es el checkpoint oficial de Meta de 1.230 millones de parametros, convertido a binarios de contexto QNN y empaquetado con un runner en Python sobre onnxruntime-qnn.

El interes practico esta en el despliegue en el borde: los pesos se almacenan en W4A16 (pesos de 4 bits, activaciones de 16 bits) con cabeza LM en 8 bits y cache KV en UINT8, con una longitud de contexto de 1024 tokens. El binario resultante ocupa entre 764,1 MB (AR=1) y 504,8 MB (AR=64) y consume unos 228 MB de RSS en ejecucion, lo que permite inferencia local en hardware embebido sin GPU dedicada.

El repositorio tiene un tamano de 1,8 GB y una adopcion muy baja (130 descargas, 0 likes en el momento de la consulta), por lo que debe tratarse como un artefacto experimental de comunidad mas que como una distribucion mantenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base meta-llama/Llama-3.2-1B-Instruct) |
| Parametros totales | 1,23 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16, cabeza LM en 8 bits, cache KV en UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) para Hexagon NPU; runner en ONNX Runtime con onnxruntime-qnn |
| Tamano del repo | 1,8 GB |
| Tamano de binario en ejecucion | 764,1 MB (AR=1) / 504,8 MB (AR=64) |
| Hardware objetivo | Qualcomm QCS6490 DragonWing, Hexagon HTP v68 |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct de Meta: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activaciones SwiGLU, entrenado originalmente por Meta con datos de texto multilingues y ajustado con instrucciones. Xylolabs no ha entrenado el modelo; su aportacion es la cadena de cuantizacion y compilacion a binarios QNN.

La cuantizacion aplicada es de tipo peso-cuatro-bits con activaciones de 16 bits (W4A16), complementada con una cabeza de lenguaje en 8 bits y una cache KV en UINT8 de 1024 posiciones. Los binarios se compilan para el Hexagon Tensor Processor v68 en modo `burst`, lo que permite descargar el grafo completo a la NPU y evitar la orquestacion por CPU en cada token. No se documenta en la informacion disponible si hubo calibracion especifica, dataset de calibracion, ni tecnicas de recuperacion de precision como GPTQ o AWQ, aunque el nombre del repositorio de origen (`tensix-bfp-gptq`) sugiere el uso de GPTQ.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada del ajuste de Llama 3.2 1B Instruct.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas breves.
- Capacidades multilingues declaradas para ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion completamente local en NPU Hexagon, sin dependencia de nube.
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni razonamiento multi-paso en la informacion disponible.
- No se documenta soporte de agentes ni de decodificacion especulativa.

## Casos de uso

- Asistente conversacional embebido en dispositivos IoT y equipos industriales: el modelo cabe en 504,8 MB de binario en modo AR=64 y consume 228 MB de RSS, por lo que puede ejecutarse en un SoC QCS6490 sin GPU y responder a consultas de operador en local.
- Clasificacion y enrutado de tickets en el borde: con 1024 tokens de contexto se pueden procesar descripciones cortas de incidencias y asignar categoria o prioridad antes de enviarlas a un backend, reduciendo trafico de red.
- Generacion de respuestas en pantallas de atencion al cliente sin conexion: el soporte de espanol, frances, italiano, portugues y aleman permite atender usuarios en varios idiomas en terminales de punto de venta o kioscos.
- Resumen de notas y transcripciones cortas en dispositivos de campo: con 1024 tokens de ventana encaja en resumenes de partes de trabajo o mensajes de radio transcritos.
- Prototipado de pipelines de IA en el borde para evaluacion de latencia: el rendimiento medido de 294,65 tokens/s en prefill (pp128) y 14,52 tokens/s en generacion (tg32) sirve como referencia para dimensionar aplicaciones de voz o texto en tiempo casi real.
- Educacion y demostraciones de inferencia en NPU: el runner `run_qnn_llm.py` y la instalacion via `onnxruntime-qnn` facilitan talleres y pruebas de concepto sobre hardware Qualcomm.
- Filtrado y moderacion local de texto generado por otros sistemas: al ser un modelo instruct pequeno, puede actuar como primera capa de revision en dispositivos sin conectividad.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 764,1 MB / 504,8 MB | 294,65 | 14,52 | 228 MB / 47,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de rendimiento de inferencia, no de exactitud.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68 (plataforma DragonWing).
- Memoria: 228 MB de RSS en ejecucion segun la medicion del autor; el binario en disco ocupa 764,1 MB en configuracion AR=1 y 504,8 MB en AR=64.
- No se ha disenado para GPU convencionales (NVIDIA A100, H100, RTX 4090): los pesos son binarios QNN especificos de Hexagon, no safetensors ni GGUF.
- Opciones de despliegue: ONNX Runtime con el execution provider `onnxruntime-qnn`, mediante el script `run_qnn_llm.py` incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 294,65 tokens/s en prefill de 128 tokens y 14,52 tokens/s en generacion de 32 tokens.
- Temperatura reportada en ejecucion: 47,3 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-1B-Instruct-QCS6490 | 1,23 B | 1024 tokens | Binarios QNN, Hexagon NPU | Llama 3.2 Community | Hugging Face, 130 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1,23 B | 128 000 tokens (original) | Safetensors, GPU/CPU | Llama 3.2 Community | Hugging Face, oficial |
| Llama-3.2-1B-Instruct en GGUF (p. ej. Q4_K_M) | 1,23 B | 128 000 tokens (original) | GGUF, llama.cpp en CPU/GPU | Llama 3.2 Community | Multiples repos de comunidad |

La diferencia clave frente al modelo original y a las versiones GGUF es el hardware objetivo y la ventana de contexto: esta variante sacrifica contexto (1024 frente a 128 000 tokens) para ejecutarse en la NPU de un SoC Qualcomm. No se dispone de datos de calidad comparativos entre esta cuantizacion y el modelo original.

## Limitaciones y advertencias

- La ventana de contexto esta limitada a 1024 tokens, muy por debajo de los 128 000 tokens del Llama 3.2 1B Instruct original; no es apta para documentos largos ni conversaciones extensas.
- Al ser un modelo de 1B parametros, la tasa de alucinacion en conocimiento factual es alta y el razonamiento complejo es limitado.
- La cuantizacion W4A16 con cache KV en UINT8 puede degradar la calidad respecto al modelo en precision completa; no se publican evaluaciones de exactitud que lo cuantifiquen.
- El modelo esta acoplado a un SoC concreto (QCS6490, Hexagon HTP v68); no es portable a otras NPU ni a GPU sin reconvertir los pesos.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); es necesario revisar USE_POLICY.md y NOTICE antes de un despliegue en produccion.
- El proyecto es independiente y no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La adopcion es muy baja (130 descargas, 0 likes) y el repositorio se actualizo por ultima vez en diciembre de 2026 segun los metadatos; no hay garantia de mantenimiento.
- No se documentan mitigaciones de sesgo ni evaluaciones de seguridad del modelo cuantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QCS6490
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio de origen de la cadena de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio
- Licencia: LICENSE.txt y USE_POLICY.md dentro del repositorio
