# Xylolabs/Llama-3.2-3B-Instruct-DX-M1

## Resumen

Llama-3.2-3B-Instruct-DX-M1 es un pack cuantizado a 8 bits del modelo meta-llama/Llama-3.2-3B-Instruct, empaquetado por Xylolabs en formato DXNN v9 para su ejecución en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No se trata de un modelo entrenado desde cero, sino de un port optimizado del transformer de Llama 3.2 de 3.000 millones de parámetros a un acelerador de borde con interfaz M.2, con el objetivo de habilitar inferencia local de un LLM de talla media en hardware de bajo consumo.

El interés del proyecto radica en que demuestra que un modelo Instruct de 3B puede ejecutarse íntegramente en una NPU de borde con cuantización INT8, manteniendo una fidelidad alta respecto al modelo FP32 original (KL de 0,0013 en WikiText-2 y 98,6 % de coincidencia top-1). El pack se distribuye con grafos precompilados, tokenizer y scripts de prefill, e incluye benchmarks reproducibles sobre hardware real.

El modelo base Llama 3.2 3B Instruct es un transformer denso con ventana de contexto de 128.000 tokens, entrenado por Meta para tareas de conversación, razonamiento y generación de código. La versión DX-M1 hereda la licencia Llama 3.2 Community License y está pensada para despliegues en dispositivos edge con NPU DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), empaquetado DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; el ejemplo de ejecución del pack usa ctx 512 |
| Tipos de cuantizacion | INT8 (W8) |
| Idiomas soportados | no disponibles |
| Licencia | Llama 3.2 Community License + Llama 3.2 Acceptable Use Policy |
| Formato de pesos | Pack DXNN v9 (grafos precompilados + tokenizer.json), librería dxrt |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado por Meta con ajuste por instrucciones y preferencias. Xylolabs no reentrena el modelo: aplica un pipeline de cuantización a 8 bits (los tags del repo apuntan a tensix-bfp-gptq) y compila los grafos para la NPU DEEPX DX-M1 en formato DXNN v9.

El pack incluye grafos de decodificación, grafos de prefill (prefill_s16), tokenizer y un manifiesto (MANIFEST.json) con detalles del empaquetado. La ejecución se realiza con el runtime dx-open-runtime (binario dx_open_llm, versión v0.5.0) sobre firmware DX-M1 2.8.1. La cuantización W8 se valida frente al modelo FP32 mediante métricas de divergencia KL y coincidencia top-1 sobre WikiText-2 y un conjunto de chat.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas del modelo base (los idiomas concretos del pack no están listados).
- Razonamiento de varios pasos y seguimiento de instrucciones, heredados de Llama 3.2 Instruct.
- Generación de código y resolución de problemas matemáticos básicos, según las capacidades del modelo base.
- Soporte de plantilla de chat (chat template) del modelo Llama 3.2; el pack incluye tokenizer.json para aplicar la plantilla.
- Ejecución en NPU de borde con grafos precompilados para prefill y decode.
- No se documentan capacidades de visión, audio ni tool calling específicas en la información disponible del pack.

## Casos de uso

- Asistente conversacional local en dispositivos edge: el pack permite ejecutar un LLM Instruct de 3B en una NPU DX-M1 M.2 con 3,03 GiB de memoria NPU, adecuado para asistentes embebidos sin conexión a la nube.
- Generación de texto en tiempo real en hardware embebido: con 11,4 tokens/s de decode y 1,30 s de primer token para un prompt de 128 tokens, es viable para interfaces de chat de baja latencia en dispositivos industriales.
- Procesamiento de documentos con contexto moderado: aunque el modelo base soporta 128K tokens, el ejemplo de ejecución usa ctx 512; sirve para resúmenes y preguntas sobre fragmentos cortos en local.
- Automatización de atención al cliente en kioscos o terminales: el modelo puede gestionar conversaciones multi-turno aplicando la plantilla de chat antes de la codificación.
- Prototipado de pipelines de IA en borde: el repositorio dx-open-suite y el runtime dx-open-runtime permiten integrar el pack en aplicaciones C/Rust con grafos precompilados.
- Evaluación de cuantización INT8: los benchmarks incluidos (KL, top-1, respuestas correctas) sirven para validar la pérdida de calidad frente a FP32 antes de desplegar en producción.
- Investigación en aceleradores NPU: el pack es un caso reproducible para estudiar el rendimiento de LLMs en NPUs de borde con firmware y runtime concretos.

## Benchmarks y rendimiento

Datos publicados por el autor sobre DEEPX DX-M1 M.2 (firmware 2.8.1, dxm1-open 3.2.2, dx_open_llm v0.5.0), 128 tokens de entrada, 128 tokens greedy de salida, mediana de 2 ejecuciones a 62-70 °C:

| Metrica | W8 |
|---|---:|
| Decode | 11,4 tok/s (87,56 ms) |
| Primer token (prompt de 128 tokens) | 1,30 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0013 / 98,6 % |
| Chat KL / top-1 (483 filas) | 0,0023 / 99,4 % |
| Respuestas correctas (FP32: 24/33) | 26/33, ninguna perdida |
| Memoria NPU con grafos de prompt | 3,03 GiB |

El runtime propio de DEEPX decodifica más rápido según sus cifras (79,4 ms por token). No hay comparación con modelos similares en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2, con firmware 2.8.1 y runtime dx-open-runtime v0.5.0 (dxm1-open 3.2.2).
- Memoria NPU estimada: 3,03 GiB con grafos de prompt incluidos.
- No es ejecutable en GPU consumer (RTX 4090, etc.) sin reconvertir el pack: los grafos DXNN son específicos de la NPU DX-M1.
- Tamaño del repositorio: 15,1 GB (incluye grafos, tokenizer y artefactos de empaquetado).
- Opciones de despliegue: dx_open_llm del repositorio dx-open-runtime (compilación con cargo build --release), o el flujo del Model Zoo de Xylolabs.
- Rendimiento: 11,4 tok/s de decode y 1,30 s de primer token en las condiciones de benchmark; latencia dependiente de firmware y temperatura.
- No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-DX-M1 | 3B (INT8) | 128K en base; 512 en ejemplo del pack | 11,4 tok/s decode en DX-M1; top-1 98,6 % vs FP32 | Llama 3.2 Community | Hugging Face (pack DXNN) |
| meta-llama/Llama-3.2-3B-Instruct | 3B (FP16/BF16) | 128K | Referencia FP32; requiere GPU o CPU | Llama 3.2 Community | Hugging Face |
| Otros packs NPU de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- El pack está acoplado al hardware DEEPX DX-M1 y al runtime dx-open-runtime; no es portable a GPU o CPU sin reconversión.
- La cuantización INT8 introduce divergencias: KL de 0,0013 en WikiText-2 y 0,0023 en chat, con 26/33 respuestas correctas frente a 24/33 en FP32 (el pack acierta más en ese conjunto, pero no garantiza paridad general).
- El ejemplo de ejecución limita el contexto a 512 tokens, muy por debajo de los 128K del modelo base; el soporte real de contexto largo en el pack no está documentado.
- Riesgo de alucinación inherente al modelo base Llama 3.2 3B, agravado por la cuantización.
- Restricciones de licencia: Llama 3.2 Community License y Acceptable Use Policy; el uso comercial está sujeto a sus términos.
- Los idiomas soportados por el pack no están listados; el modelo base está orientado principalmente al inglés.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte limitados.
- No se documentan capacidades de tool calling, visión ni agentes en el pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-DX-M1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/0cb88a4f764b7a12671c53f0838cd831a0843b95
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Pipeline tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: LICENSE (en el repositorio)
- Política de uso aceptable: https://www.llama.com/llama3_2/use-policy
