# Xylolabs/MiniCPM5-1B-QCS6490

## Resumen

MiniCPM5-1B-QCS6490 es una cuantizacion especifica de openbmb/MiniCPM5-1B, un modelo de lenguaje de 1.000 millones de parametros, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El repositorio lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su objetivo es ejecutar inferencia de un LLM en hardware movil y de borde con aceleracion NPU, en lugar de en CPU o GPU.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una compilacion optimizada para un SoC concreto: el QCS6490 DragonWing, con Hexagon HTP v68. Los pesos estan cuantizados en W4A16 con cabeza LM de 8 bits y cache KV de 8 bits, con una longitud de contexto de 1024 tokens. En el hardware de referencia se reportan 611,27 tokens/s en prefill (pp128) y 22,04 tokens/s en generacion (tg32), con un consumo de memoria RSS de 176 MB.

Es un ejemplo representativo de la tendencia a portar modelos open source de tamano reducido a NPUs de Qualcomm mediante onnxruntime-qnn, un nicho en crecimiento para asistentes on-device, aplicaciones de privacidad y despliegue sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tag `llama`; detalles internos del modelo base no disponibles) |
| Parametros totales | 1.000 millones (modelo base MiniCPM5-1B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en el binario QNN) |
| Tipos de cuantizacion | W4A16 para pesos, LM head de 8 bits, cache KV UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (compilados para Hexagon HTP v68); libreria `onnxruntime` |

## Arquitectura y entrenamiento

El modelo subyacente es openbmb/MiniCPM5-1B, un transformer denso de 1.000 millones de parametros. La model card del repositorio cuantizado no detalla la arquitectura interna del modelo base mas alla del tag `llama`, ni datos de entrenamiento como numero de tokens, composicion del dataset o metodos de alineacion (RLHF, DPO). Toda esa informacion debe consultarse en la ficha del modelo original.

La contribucion tecnica de esta version es la cadena de cuantizacion y compilacion: pesos en W4A16, cabeza de salida en 8 bits y cache KV en UINT8, compilados a binarios de contexto QNN que se ejecutan sobre la NPU Hexagon HTP v68 del QCS6490 en modo `burst`. Se proporcionan dos variantes de binario segun el tamano de batch autoregresivo: `AR=1` (549,6 MB) y `AR=64` (350,4 MB). El flujo de ejecucion se realiza con `onnxruntime-qnn`, y el repositorio incluye un script `run_qnn_llm.py` para lanzar la inferencia.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante onnxruntime-qnn.
- Ejecucion con cache KV de 8 bits y contexto de 1024 tokens.
- Soporte de dos configuraciones de batch autoregresivo (AR=1 y AR=64) para equilibrar latencia y throughput.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada (dependen del modelo base y no se documentan aqui).

## Casos de uso

- Asistentes on-device en dispositivos con QCS6490: el modelo se ejecuta integramente en la NPU Hexagon, con un RSS de 176 MB, lo que permite mantener el asistente activo en segundo plano sin cargar la CPU ni la GPU y con datos que no salen del dispositivo.
- Generacion de texto en aplicaciones de borde con conectividad intermitente: al ser un binario QNN autocontenido de ~350-550 MB, puede empaquetarse en imagenes de firmware para dispositivos industriales o IoT que no tienen acceso a la nube.
- Dictado y resumen local en ingles, chino o coreano: con 22 tokens/s en generacion y 611 tokens/s en prefill, es viable transcribir y resumir entradas cortas en un dispositivo movil sin latencia de red.
- Clasificacion y enrutado de consultas en pipelines de atencion al cliente en el borde: el modelo actua como primera capa que decide si una peticion se resuelve localmente o se escala a un LLM mayor en servidor.
- Pruebas de concepto de despliegue NPU para desarrolladores: el repositorio sirve como referencia reproducible para compilar y ejecutar modelos Llama-like en Hexagon HTP con onnxruntime-qnn, y para medir el impacto de W4A16 y KV de 8 bits en rendimiento y memoria.
- Generacion de texto en entornos con requisitos de privacidad (sanitario, legal, industrial): al no requerir salida a red, el modelo puede procesar notas o registros locales de hasta 1024 tokens sin exponerlos a terceros.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 549,6 MB / 350,4 MB | 611,27 | 22,04 | 176 MB / 59,8 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68; el binario esta compilado para esa arquitectura concreta.
- Memoria: RSS medido de 176 MB en ejecucion; el binario ocupa 549,6 MB (AR=1) o 350,4 MB (AR=64) en disco.
- Temperatura observada en la prueba de referencia: 59,8 °C.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el artefacto es un binario QNN para NPU Hexagon, no un checkpoint en safetensors o GGUF.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 611,27 tokens/s en prefill (pp128) y 22,04 tokens/s en generacion (tg32) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-QCS6490 | 1B | 1024 | Binario QNN para Hexagon HTP v68 | Apache-2.0 | Hugging Face (129 descargas) |
| openbmb/MiniCPM5-1B | 1B | No disponible en esta ficha | Pesos originales del modelo base | Apache-2.0 | Hugging Face |
| Alternativas cuantizadas para NPU Qualcomm de otros modelos 1B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otras compilaciones QNN para QCS6490 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El binario esta compilado especificamente para Hexagon HTP v68 (QCS6490); no es portable a otras NPUs Hexagon ni a CPU/GPU sin recompilacion.
- La longitud de contexto efectiva es de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- La cuantizacion W4A16 con KV de 8 bits introduce perdida de precision frente al modelo base; no se han publicado evaluaciones de calidad que cuantifiquen esa degradacion.
- Solo se declaran capacidades en ingles, chino y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a un modelo de 1B parametros; no se documentan tecnicas de mitigacion ni datos de alineacion.
- Licencia Apache-2.0 heredada del modelo base; el repositorio incluye un fichero NOTICE que debe revisarse para el cumplimiento de atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento extendido en este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Revision del modelo base referenciada: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Repositorio del autor (recursos graficos y proyecto tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del repositorio: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
