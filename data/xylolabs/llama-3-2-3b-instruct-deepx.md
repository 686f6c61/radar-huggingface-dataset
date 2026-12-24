# Xylolabs/Llama-3.2-3B-Instruct-DEEPX

## Resumen

Llama-3.2-3B-Instruct-DEEPX es un empaquetado cuantizado a 8 bits del modelo meta-llama/Llama-3.2-3B-Instruct (commit 0cb88a4f764b) publicado por Xylolabs en formato DXNN v9, pensado para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: es una conversión de pesos y grafos que permite llevar el Llama 3.2 de 3.000 millones de parámetros a un acelerador de borde con un consumo de memoria de 3,03 GiB en NPU y un rendimiento de 11,4 tokens por segundo en decodificación.

La relevancia de esta ficha radica en que ejemplifica la tendencia de despliegue de LLMs en hardware de borde especializado (NPU M.2) fuera del ecosistema CUDA, con un formato propio (dxrt/DXNN) y una degradación de calidad medida frente a FP32: KL de 0,0013 sobre WikiText-2 y 98,6 % de coincidencia top-1. El repositorio ocupa 15,1 GB y se publicó el 14 de diciembre de 2026, con actualización el 23 del mismo mes.

El modelo base resuelve tareas de generación de texto, razonamiento y código en inglés y otros idiomas, y esta variante mantiene la licencia Llama 3.2 Community License con sus restricciones de uso. La información disponible no detalla la longitud de contexto del pack ni los tipos de cuantización más allá de INT8/W8, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B, empaquetado en formato DXNN v9 para NPU) |
| Parametros totales | 3.000 millones (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea --ctx 512) |
| Tipos de cuantizacion | INT8 / W8 (DXNN v9) |
| Idiomas soportados | No disponibles en la ficha de Hugging Face (el modelo base es multilingue) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | DXNN v9 (pack, graphs, prefill_s16); libreria dxrt |
| Tamano del repositorio | 15,1 GB |
| Memoria NPU | 3,03 GiB con grafos de prompt |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct (commit 0cb88a4f764b) |
| Hardware objetivo | DEEPX DX-M1 (M.2), runtime dx-open-runtime v0.5.0 |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer denso de 3.000 millones de parámetros de Meta. Xylolabs no ha reentrenado el modelo: ha realizado una cuantización a 8 bits y una compilación a grafos DXNN v9 para la NPU DX-M1, con grafos de prefill separados (prefill_s16) y un pack de pesos con tokenizador incluido. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO; esos datos pertenecen a la documentación de Meta y no aparecen en esta ficha.

La innovación técnica destacable está en el empaquetado y en la validación de fidelidad: se reportan métricas de divergencia frente a FP32 (KL de 0,0013 en WikiText-2 y 0,0023 en un conjunto de chat, con coincidencia top-1 del 98,6 % y 99,4 % respectivamente) y una comparación de respuestas correctas (26/33 frente a 24/33 en FP32, sin respuestas perdidas). El runtime dx_open_llm está escrito en Rust y se compila con cargo; el autor indica que el runtime propio de DEEPX decodifica más rápido (79,4 ms por token según sus cifras).

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat (la model card indica aplicar el chat template antes de codificar).
- Razonamiento y respuesta a preguntas en el estilo instruct de Llama 3.2 3B.
- Generación de código y matemáticas básicas, heredadas del modelo base.
- Capacidades multilingües del modelo base (la ficha de esta variante no enumera idiomas).
- Ejecución en NPU de borde DEEPX DX-M1 con decodificación de 11,4 tok/s.
- Soporte de prefill separado (grafos prefill_s16) para reducir latencia del primer token.
- No se documenta tool calling, function calling, modo thinking ni capacidades de visión o audio en la información disponible.

## Casos de uso

- Asistente local en dispositivos de borde: el pack está dimensionado para 3,03 GiB de memoria NPU, lo que permite desplegar un instruct de 3B en un módulo M.2 sin GPU dedicada, con 11,4 tok/s de decodificación.
- Chat de soporte en kiosco o terminal industrial: con tiempos de primer token de 1,30 s para un prompt de 128 tokens, es viable para consultas cortas y respuestas guiadas en entornos con conectividad limitada.
- Clasificación y extracción de información en flujo continuo: el modelo puede procesar lotes de prompts cortos (contexto de ejemplo 512 tokens) para etiquetar tickets, resúmenes o correos en local.
- Prototipado de pipelines de IA en hardware DEEPX: sirve como referencia para validar el runtime dx-open-runtime y el formato DXNN v9 antes de portar modelos propios.
- Generación de código asistida en estaciones de trabajo aisladas: el modelo base mantiene capacidad de código; el pack permite ejecutarlo en una NPU de bajo consumo para autocompletado o explicación de fragmentos.
- Evaluación de fidelidad de cuantización: los datos de KL y top-1 publicados permiten usar el pack como caso de estudio para comparar INT8 frente a FP32 en tareas de chat y WikiText-2.
- Inferencia en entornos con restricciones de espacio y potencia: al no requerir CUDA ni GPU de consumo, encaja en equipos embebidos con un slot M.2 disponible.

## Benchmarks y rendimiento

Datos publicados en la model card para DEEPX DX-M1 M.2 (firmware 2.8.1, dxm1-open 3.2.2, dx_open_llm v0.5.0), 128 tokens de entrada, 128 tokens greedy de salida, mediana de 2 ejecuciones iniciadas entre 62 y 70 °C:

| Metrica | W8 |
|---|---|
| Decodificacion | 11,4 tok/s (87,56 ms por token) |
| Primer token (prompt de 128 tokens) | 1,30 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0013 / 98,6 % |
| Chat KL / top-1 (483 filas) | 0,0023 / 99,4 % |
| Respuestas correctas (FP32: 24/33) | 26/33, ninguna perdida |
| Memoria NPU con grafos de prompt | 3,03 GiB |

El autor señala que el runtime propio de DEEPX decodifica más rápido (79,4 ms por token según sus cifras). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks académicos en la información disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2, con firmware 2.8.1 y dxm1-open 3.2.2.
- Memoria NPU: 3,03 GiB con grafos de prompt incluidos.
- Runtime: dx-open-runtime v0.5.0, binario dx_open_llm compilado con cargo (Rust, perfil release).
- Almacenamiento: repositorio de 15,1 GB (pack, graphs y prefill_s16).
- Dependencias Python: paquete tokenizers < 1 para generar prompt.ids.
- No requiere GPU CUDA ni A100/H100/RTX 4090; el despliegue es específico para NPU DEEPX.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI para este formato DXNN.
- Latencia y throughput: 87,56 ms por token en decodificación y 1,30 s de primer token en las condiciones medidas; hilos de CPU configurados a 6 en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-DEEPX (esta ficha) | 3B | No disponible (ejemplo con 512) | 11,4 tok/s en DX-M1; KL 0,0013 en WikiText-2 | llama3.2 | Hugging Face, formato DXNN v9 |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible en la informacion | No disponible en la informacion | llama3.2 | Hugging Face, safetensors |
| Otras cuantizaciones INT8/GGUF de Llama 3.2 3B | 3B | No disponible | No disponible | llama3.2 | Hugging Face (comunidad) |
| Modelos de borde comparables en NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- Es un pack de cuantización, no un modelo nuevo: cualquier sesgo o limitación de Llama-3.2-3B-Instruct se hereda.
- Riesgo de alucinación propio de un modelo de 3B; la model card no publica evaluaciones de seguridad ni de toxicidad.
- La cuantización INT8 introduce divergencia frente a FP32 (KL de 0,0013 en WikiText-2), aunque el autor reporta que no se pierden respuestas correctas en su conjunto de 33 preguntas.
- El contexto máximo no está documentado en la ficha; el ejemplo de uso fija --ctx 512, por lo que no debe asumirse la ventana completa del modelo base sin verificar.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); debe revisarse USE_POLICY.md antes de producción.
- El despliegue está atado al hardware DEEPX DX-M1 y al runtime dx-open-runtime v0.5.0; no es portable a GPU sin reconversión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El pipeline no está declarado en la ficha de Hugging Face y los idiomas soportados no se enumeran; no debe asumirse multilingüismo verificado en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/0cb88a4f764b7a12671c53f0838cd831a0843b95
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Política de uso de Llama 3.2: https://www.llama.com/llama3_2/use-policy
