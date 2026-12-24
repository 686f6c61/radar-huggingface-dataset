# Renesas/RWKV7-G1l-2.9B-GGUF

## Resumen

RWKV7-G1l-2.9B-GGUF es la distribucion en formato GGUF del modelo RWKV7-G1l-2.9B-20261031-FLA, publicada por Renesas para ejecutarse sobre la NPU NPX6 del SoC R-Car X5H mediante NPX_Toolkit, un SDK basado en llama.cpp con backend de NPU. Se trata de un modelo de lenguajes de 2.948.229.120 parametros (unos 2,9B) con arquitectura RWKV7, un modelo de espacio de estados recurrentes que permite inferencia con memoria y computo constantes por token, lo que lo hace idoneo para entornos embebidos.

El problema que resuelve esta ficha es doble: por un lado, pone un LLM de ~3B al alcance de hardware automotive/embebido sin GPU; por otro, proporciona artefactos de pesos verificables (FP16 GGUF con SHA-256 publicado) y cifras medidas de rendimiento en la placa X5H, tanto en FP16 como en W8A8 cuantizado al vuelo por el toolkit. El repositorio incluye ademas los ficheros NOTICE y LICENSE, y la licencia declarada es Apache 2.0, heredada del modelo base.

El contexto recomendado en las instrucciones de ejecucion es de 4096 tokens (`-c 4096`), y el modelo se expone en la pipeline `text-generation` con endpoints compatibles. La relevancia actual radica en que Renesas no publica un LLM generalista desde un fabricante de semiconductores con SDK propio y benchmark reproducible en NPU, compitiendo con las opciones de despliegue en edge como llama.cpp sobre CPU/RISC-V o modelos de 1B-3B en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7 (modelo de espacio de estados, base RWKV7-G1l-2.9B-20261031-FLA) |
| Parametros totales | 2.948.229.120 (~2,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en ejemplos); longitud maxima nativa no disponible |
| Tipos de cuantizacion | FP16 GGUF y W8A8 (cuantizacion al cargar, `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16) |
| Tamano del repositorio | 5.9 GB |
| Pipeline | text-generation |
| Tags | gguf, llm, llama.cpp, renesas, x5h, NPX_Toolkit, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura es RWKV7, una familia de redes recurrentes lineales con estado constante. A diferencia de un transformer, el coste de cada paso de decodificacion no crece con la longitud de la secuencia, y la KV cache se sustituye por un estado recurrente. El modelo base es `shoumenchougou/RWKV7-G1l-2.9B-20261031-FLA`, que incluye la variante FLA (Fast Linear Attention). El convertidor empleado fue `convert_hf_to_gguf.py` de llama.cpp, sin modificaciones adicionales a los pesos. Este repositorio no ha realizado entrenamiento ni ajuste fino: es una conversion de pesos.

No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO) en la informacion proporcionada. La model card destaca la ejecucion sobre la NPU NPX6 (una instancia de 12 nucleos a 1066 MHz) y la API compatible con OpenAI de `llama-server`, no la arquitectura de entrenamiento. El modelo se etiqueta como `conversational`, lo que sugiere que ha sido instruido, pero sin detalles disponibles.

## Capacidades

- Generacion de texto autoregresiva mediante llama.cpp/NPX_Toolkit.
- Capacidad conversacional (tag `conversational`).
- Inferencia on-device en la NPU NPX6 del SoC R-Car X5H.
- Servidor HTTP con API compatible con OpenAI (`llama-server`), util para integrar con clientes existentes.
- Memoria y computo por token constantes gracias a la arquitectura RWKV, favorable para contextos largos en hardware limitado.
- Cuantizacion W8A8 al cargar con `NPX_W8A8=1`, con precision medida frente a CPU F32.
- Soporte de tool calling, vision, audio, matematica y razonamiento avanzado: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional a bordo (automotive): el R-Car X5H es un SoC de Renesas orientado a cabina digital; con ~7-10 tok/s en NPU se pueden atender turnos cortos de voz/texto con contexto de 4K tokens sin GPU.
- Servidor de inferencia local con API OpenAI en vehiculo o gateway: `llama-server` con `-c 4096` permite que aplicaciones ya escritas contra la API OpenAI apunten a la NPU sin cambios de codigo.
- Procesado de comandos y resumen de logs/trazas en sistemas embebidos: la ventana de 4096 tokens permite resumir registros medianos en un unico prompt, sin coste de KV cache creciente.
- Preprocesado semantico en el borde antes de subir a nube: clasificacion o generacion de etiquetas para reducir ancho de banda saliente en flotas.
- Evaluacion de factibilidad de LLM en hardware Renesas: el SDK permite comparar FP16 y W8A8 con `llama-bench` y `llama-perplexity --kl-divergence` antes de decidir despliegue.
- Generacion asistida en entornos sin GPU (laboratorio, prototipado): se puede ejecutar el GGUF con llama.cpp en CPU de escritorio y migrar despues al SDK de NPU.
- Documentacion in-vehicle y ayuda a mantenedores: resumir manuales de servicio de hasta ~4000 tokens en el propio vehículo.

## Benchmarks y rendimiento

Rendimiento medido por Renesas en R-Car X5H, una instancia NPX6 (12 nucleos, 1066 MHz), batch 1, con el FP16 GGUF del repositorio:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL divergence vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 7,42 | 76,5 | 0,00098 | 99,3% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 10,7 | 79,9 | 0,057 | 91,9% |

Con 2048 tokens ya en cache: FP16 prefill 77,4 tok/s y decode 7,47 tok/s; W8A8 prefill 81,0 tok/s y decode 10,6 tok/s. Mediciones con `llama-bench pp512` y `tg64`, y `llama-perplexity --kl-divergence` frente a CPU F32 sobre 6x256 tokens.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Ejecucion nominal: NPU NPX6 del SoC R-Car X5H (12 nucleos, 1066 MHz), una instancia.
- Memoria: el ejemplo del SDK usa `NPX_MEMORY_MB=18432`, es decir, unos 18 GB de presupuesto de memoria del NPU para la carga. Esa cifra es el cupo configurado, no el peso real del modelo.
- Peso en disco: el repositorio ocupa 5,9 GB y contiene el FP16 GGUF; el peso en FP16 de 2,95B parametros ronda los ~5,9 GB.
- El modelo no esta pensado para GPU de consumo; no hay requisitos de GPU publicados.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`) sobre xOS v4.32; llama.cpp generico sobre el GGUF FP16 para escritorio/CPU.
- Rendimiento: 7,42 tok/s decode y 76,5 tok/s prefill en FP16; 10,7 tok/s decode y 79,9 tok/s prefill en W8A8, con 12 nucleos de NPU a 1066 MHz.
- Latencia: prefill de 512 tokens ~6,7 s en FP16 (512/76,5). No se publica latencia p95 ni throughput con batch > 1.
- El repositorio no incluye artefactos para GPU (no hay Q4_K_M, Q8_0, etc., enumerados); solo FP16 GGUF y cuantizacion W8A8 via toolkit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| RWKV7-G1l-2.9B-GGUF (este) | 2,948B | 4K (ejemplo) | RWKV7 (FLA) | Apache 2.0 | GGUF FP16, SDK NPX_Toolkit |
| Modelos 1B-3B de llama.cpp en GPU/CPU | no disponible | no disponible | Transformer | variable | amplia |
| Modelos edge de fabricantes de SoC | no disponible | no disponible | no disponible | var. | no disponible |

No se dispone de comparativas publicadas en la informacion proporcionada (incluida la del Renesas AI Dashboard, que se menciona pero no se detalla). El unico dato numerico propio es el rendimiento en X5H frente a CPU F32, sin cifras de modelos similares.

## Limitaciones y advertencias

- Es una conversion de pesos del modelo base `shoumenchougou/RWKV7-G1l-2.9B-20261031-FLA`; el rendimiento real depende del modelo original. La licencia Apache 2.0 aplica, pero conviene revisar `NOTICE` y `LICENSE` en el repo.
- La ejecucion requiere descarga previa del SDK `npx-llm-b001-1.0-rc5.tgz` desde el portal seguro de Renesas con login myRenesas: no es de acceso publico anonimo.
- Requiere cargar el driver de la NPU y una placa R-Car X5H con xOS v4.32. No hay build probado para otras plataformas de Renesas (RZ, etc.) en la documentacion.
- El repositorio indica `region: us` y ha sido creado en diciembre de 2026; el modelo no ha acumulado evaluaciones externas ni feedback de la comunidad.
- El modelo RWKV no usa attention y no implementa KV cache clasica; las herramientas basadas en transformers (p.ej. `vLLM`, TGI) no estan soportadas de forma nativa para RWKV7 y ninguna opcion de despliegue con GPU se documenta.
- Riesgo de alucinacion no cuantificado; no hay resultados de benchmarks academicos publicados.
- Idiomas soportados no disponibles: no hay dato sobre castellano. Conviene evaluar antes de produccion.
- W8A8 reduce la fidelidad respecto a CPU F32 (KL divergence 0,057 y 91,9% de coincidencia en el top token frente a 0,00098 y 99,3% en FP16); si la precision importa, usar FP16.
- El modelo es de ~3B: no esperar capacidades avanzadas de razonamiento, matematica simbolica o agentes multi-paso.
- `NPX_MEMORY_MB=18432` no garantiza que el modelo quepa si se anaden planos de audio/video o batching; monitorizar memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/RWKV7-G1l-2.9B-GGUF
- Modelo base: https://huggingface.co/shoumenchougou/RWKV7-G1l-2.9B-20261031-FLA
- Renesas AI Dashboard (comparador): https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal de descarga del SDK (myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Revision de referencia con SHA-256: `7933c4458252db72ee1683abf86f1ab7240caf0a`
- SHA-256 del FP16 GGUF: `c0f4d975a591c15dc0d35daf910ad026ff092ead0b3f0a78f76aaf27f6f4bf37`
- SHA-256 del SDK `npx-llm-b001-1.0-rc5.tgz`: `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`
- Web corporativa de Renesas: https://www.renesas.com/en
