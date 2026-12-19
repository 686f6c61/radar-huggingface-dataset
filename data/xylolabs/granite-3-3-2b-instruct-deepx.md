# Xylolabs/granite-3.3-2b-instruct-DEEPX

## Resumen
Granite-3.3-2b-instruct-DEEPX es una exportación cuantizada a 8 bits del modelo IBM Granite-3.3-2B-Instruct, empaquetada por Xylolabs en formato DXNN v9 para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. El modelo base es un transformer decoder-only de 2.000 millones de parámetros con ventana de contexto de 128K, afinado para instrucciones, razonamiento, código y matemáticas, y publicado bajo licencia Apache 2.0.

El paquete contiene 48 grafos DXNN (`l00_qkv`, 40 bloques transformer fusionados con los multiplicadores muP plegados offline y 7 shards de LM-head) que permanecen residentes en 2,38 GiB de DRAM de la NPU sin intercambio de bancos. Es relevante porque demuestra la viabilidad de ejecutar un LLM de 2B en hardware de borde especializado con aceleración de NPU, manteniendo una fidelidad numérica alta frente a la referencia en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Granite-3.3-2B-Instruct), exportado como 48 grafos DXNN v9 |
| Parametros totales | 2B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K en el modelo base; en esta exportacion se usa `--ctx 512` en el ejemplo de ejecucion |
| Tipos de cuantizacion | Pesos en 8 bits (DXNN v9); KV cache configurable en FP32 o int8 (`--kv-dtype int8`) |
| Idiomas soportados | 12 idiomas en el modelo base: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN v9 (`graphs/`) y tokenizer (`pack/tokenizer.json`), no safetensors ni GGUF |
| Tamano del repo | 2,8 GB |
| Libreria | `dxrt` |
| Modelo base | `ibm-granite/granite-3.3-2b-instruct` (revision `707f574c6205`) |
| Requisitos de ejecucion | NPU DEEPX DX-M1 con `dx-open-runtime` (`d4af7ab3` o superior) y driver `dxm1-open` |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer decoder-only de 2.000 millones de parámetros desarrollado por el equipo Granite de IBM, publicado el 16 de abril de 2025 y afinado sobre Granite-3.3-2B-Base con una combinacion equilibrada de datos con licencias permisivas y tareas sinteticas curadas. El ajuste de instrucciones mejora el rendimiento en AlpacaEval-2.0 y Arena-Hard, asi como en matematicas, codigo y seguimiento de instrucciones. Soporta razonamiento estructurado mediante etiquetas think y de respuesta, separando el razonamiento interno de la salida final.

La exportacion de Xylolabs no modifica la arquitectura, sino que recompila el modelo en grafos DXNN v9 de 8 bits: el grafo `l00_qkv`, 40 bloques transformer fusionados con los multiplicadores muP plegados offline y 7 shards de LM-head. Los 48 grafos suman 2,38 GiB y se cargan en 1,72-1,81 s, permaneciendo residentes en la DRAM de la NPU. El paquete incluye un tokenizer con la plantilla de chat de Granite y se ejecuta con el binario `dx_open_llm` del runtime abierto.

## Capacidades
- Generacion de texto y seguimiento de instrucciones generales.
- Razonamiento estructurado mediante etiquetas think y de respuesta.
- Matematicas y tareas de codigo.
- Resumen de documentos y reuniones, y respuesta a preguntas sobre documentos largos.
- Clasificacion y extraccion de texto.
- Generacion aumentada por recuperacion (RAG).
- Llamada a funciones (function calling).
- Dialogo multilingue en los 12 idiomas soportados por el modelo base.
- Ejecucion en NPU de borde con KV cache en FP32 o int8 y decodificacion con `--async-reap` (bit-exacta frente a KV FP32) o `--kv-dtype int8`.

## Casos de uso
- **Asistentes de borde en tiempo real**: el modelo cabe en 2,38 GiB de DRAM de la NPU DX-M1, por lo que puede integrarse en dispositivos empotrados o pasarelas industriales para generar respuestas sin depender de la nube.
- **Procesamiento local de documentos**: con el contexto de 128K del modelo base y las capacidades de resumen y QA, puede usarse en aplicaciones de resumen de actas o informes ejecutadas en hardware de borde.
- **Automatizacion de atencion al cliente multilingue**: soporta dialogo en 12 idiomas y function calling, adecuado para agentes que consultan sistemas internos mediante herramientas.
- **Generacion de codigo asistida en entornos aislados**: el modelo base rinde en tareas de codigo y el paquete de 8 bits permite ejecutarlo en equipos sin GPU, con latencia de ~76 ms por token.
- **Pipelines de RAG en el borde**: combinado con un indice local, puede responder preguntas sobre documentacion tecnica sin salir del dispositivo, gracias a la capacidad de extraccion y QA.
- **Clasificacion y extraccion de texto en produccion**: util para enrutar tickets, extraer campos estructurados de facturas o clasificar correos directamente en la NPU.
- **Prototipado de agentes multi-paso**: las etiquetas think permiten trazar el razonamiento intermedio, util para depurar agentes antes de desplegarlos en produccion.

## Benchmarks y rendimiento
Mediciones publicadas por el autor en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open` (`d4af7ab3`), prompt WikiText-2 de 128 tokens y 128 tokens greedy (`--fast --spin-us 2000`, mediana de 3 ejecuciones en placa fria a 57-63 C). La precision se mide frente a PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decodificacion (`--fast --spin-us 2000`, KV FP32) | 13,06 tok/s (76,6 ms/tok) |
| Decodificacion (`--async-reap`, bit-exacta frente a KV FP32) | 13,13 tok/s (76,2 ms/tok) |
| Decodificacion (`--kv-dtype int8`) | 13,31 tok/s (75,1 ms/tok) |
| Huella en NPU | 2,38 GiB (48 grafos, carga en 1,72-1,81 s) |
| KL / coseno / top-1 en silicio con 8 prompts | 0,00024 / 0,9992 / 8/8 |
| Verificacion de respuestas (33 items, EN/KO) | 22/33 (igual que FP32: 22/33) |
| KL fuera de dispositivo en WikiText-2 (512 tokens) | 0,0116 (top-1 91,4 %, top-5 100,0 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta exportacion.

## Requisitos de hardware
- **VRAM / memoria**: 2,38 GiB de DRAM de la NPU DX-M1 para los 48 grafos; no requiere GPU en el host.
- **Acelerador**: NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4). No es ejecutable en GPU consumer ni en CPU con este paquete.
- **Host**: Linux con driver `dxm1-open` y `dx-open-runtime` (`d4af7ab3` o superior). El ejemplo publicado usa un Ryzen 5 9600X.
- **Despliegue**: binario `dx_open_llm` compilado con Cargo (`runtime/Cargo.toml`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI en esta exportacion.
- **Latencia y throughput**: ~76 ms por token (13,06-13,31 tok/s segun configuracion de KV cache), con carga de 1,72-1,81 s.
- **Contexto en ejecucion**: el ejemplo usa `--ctx 512` y `--max-new 160`; no se documenta el limite maximo practico en la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| granite-3.3-2b-instruct-DEEPX | 2B | 128K (base); 512 en ejemplo | Apache 2.0 | DXNN v9, NPU DX-M1 |
| ibm-granite/granite-3.3-2b-instruct | 2B | 128K | Apache 2.0 | safetensors, GPU/CPU |
| Modelos 2B tipo Llama 3.2 1B/3B o Qwen2.5-1.5B/3B | 1-3B | 128K (Qwen2.5) / 128K (Llama 3.2) | Licencias variables (Llama Community, Apache 2.0 en Qwen) | safetensors / GGUF |

Frente al modelo base de IBM, esta exportacion sacrifica portabilidad (solo DX-M1) a cambio de ejecucion en NPU de borde con 8 bits y fidelidad numerica cercana a FP32. Frente a alternativas de 1-3B en GGUF, no hay comparativa directa de rendimiento publicada en la informacion disponible.

## Limitaciones y advertencias
- **Dependencia de hardware**: solo se ejecuta en NPU DEEPX DX-M1 con `dx-open-runtime`; no hay pesos en safetensors ni GGUF en este repositorio.
- **Contexto practico**: aunque el modelo base soporta 128K, el ejemplo de ejecucion usa `--ctx 512`; no se documenta el maximo real en la NPU.
- **Riesgo de alucinacion**: como todo LLM de 2B, puede generar contenido incorrecto; la verificacion de respuestas en el benchmark fue 22/33, igual que FP32.
- **Idiomas**: el modelo base cubre 12 idiomas, pero el benchmark de verificacion solo incluyo EN/KO; el rendimiento en otros idiomas no esta medido en esta exportacion.
- **Licencia**: Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a DEEPX Co., Ltd.
- **Mantenimiento**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la revision del runtime (`d4af7ab3`) debe fijarse para reproducibilidad.
- **Cuantizacion**: los pesos en 8 bits introducen una degradacion medida (KL 0,0116 en WikiText-2 fuera de dispositivo); en tareas sensibles a precision conviene validar frente a FP32.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-2b-instruct-DEEPX
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-2b-instruct
- Repositorio del modelo base: https://github.com/ibm-granite/granite-3.3-language-models
- Documentacion Granite: https://www.ibm.com/granite/docs/
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (en el repositorio de Hugging Face)
