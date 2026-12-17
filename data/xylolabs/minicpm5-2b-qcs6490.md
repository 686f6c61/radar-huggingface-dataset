# Xylolabs/MiniCPM5-2B-QCS6490

## Resumen

MiniCPM5-2B-QCS6490 es una distribucion cuantizada y empaquetada para NPU de Qualcomm del modelo openbmb/MiniCPM5-2B, publicada por Xylolabs. No es un modelo entrenado desde cero, sino una conversion a binarios de contexto QNN (Qualcomm AI Engine Direct) destinados al Hexagon NPU del SoC QCS6490 (DragonWing), con pesos en W4A16, cabeza LM en 8 bits y cache KV en UINT8 con longitud de contexto de 1024 tokens.

El problema que resuelve es la ejecucion local de un LLM de 2B en hardware Qualcomm embebido: el repositorio incluye los binarios QNN y un script de inferencia (`run_qnn_llm.py`) que se apoya en `onnxruntime-qnn`. Segun la model card, el modelo alcanza 287 tokens/s en prefill (`pp128`) y 10,54 tokens/s en generacion (`tg32`) sobre QCS6490, con un consumo de memoria RSS de 181 MB y una temperatura de 58,3 C.

Su relevancia actual radica en que demuestra el despliegue de un LLM de 2B en un SoC de gama IoT/edge con NPU dedicada, manteniendo la licencia Apache-2.0 del modelo base y soportando ingles, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (formato ONNX / QNN; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 2B (segun el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len de los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cabeza LM en 8 bits, cache KV en UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN (context binaries) para Hexagon NPU; ejecucion via onnxruntime-qnn |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base openbmb/MiniCPM5-2B ni su proceso de entrenamiento; los tags indican `llama` y `onnxruntime`, por lo que el grafo exportado sigue el esquema de un transformer tipo Llama. Lo que si se detalla es el pipeline de cuantizacion aplicado por Xylolabs: pesos en W4A16, cabeza de salida en 8 bits y cache KV en UINT8, con un contexto fijado en 1024 tokens y binarios de contexto QNN compilados para el HTP v68 del Hexagon presente en el QCS6490.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco hay datos sobre innovaciones tecnicas del modelo base en la informacion proporcionada. El valor tecnico anadido de esta publicacion es la conversion a QNN con cuantizacion mixta y la inclusion de un runner de inferencia funcional.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Inferencia local en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn.
- Ejecucion con contexto de hasta 1024 tokens.
- Modo de ejecucion `burst` en el HTP, con variantes de binario para `AR=1` y `AR=64` (autoregresivo token a token y en bloques de 64).
- Script de inferencia incluido (`run_qnn_llm.py`) con descarga via `huggingface-hub` y tokenizacion con `tokenizers`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistentes de voz o texto en dispositivos IoT con QCS6490: el modelo cabe en 181 MB de RSS y genera a 10,54 tokens/s, suficiente para respuestas cortas en un asistente embebido sin conexion a la nube.
- Clasificacion y resumen de texto en el borde: con 1024 tokens de contexto se pueden procesar notas, mensajes o registros cortos localmente, evitando enviar datos sensibles fuera del dispositivo.
- Generacion de respuestas en aplicaciones de kiosco o panel industrial: el prefill de 287 tokens/s permite absorber prompts de sistema y preguntas del usuario con baja latencia inicial.
- Prototipado de pipelines LLM sobre NPU Qualcomm: el repositorio sirve como referencia reproducible para convertir y ejecutar modelos Llama-like en Hexagon con onnxruntime-qnn.
- Traduccion o asistencia multilingue basica entre ingles, chino y coreano en dispositivos empotrados, aprovechando el soporte de los tres idiomas declarados.
- Evaluacion de cuantizacion W4A16 con cache KV en UINT8: util para investigadores que quieran medir el impacto de precision mixta en calidad y throughput sobre hardware Qualcomm.
- Inferencia por lotes en modo `AR=64`: el binario de 1.025,2 MB permite procesar bloques de 64 tokens, adecuado para tareas de generacion por lotes en entornos con memoria limitada.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.288,2 MB / 1.025,2 MB | 287,00 | 10,54 | 181 MB / 58,3 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68 (plataforma DragonWing). No es un modelo ejecutable en GPU convencional sin reconversion.
- Memoria: RSS de 181 MB en ejecucion segun la model card; el repositorio ocupa 2,8 GB en disco.
- Binarios: 1.288,2 MB para `AR=1` y 1.025,2 MB para `AR=64`.
- No cabe en GPU consumer (RTX 4090, etc.) en su formato actual: los pesos son binarios QNN especificos de Hexagon, no safetensors ni GGUF.
- Despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers + huggingface-hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 287 tokens/s en prefill (`pp128`) y 10,54 tokens/s en generacion (`tg32`) sobre QCS6490.
- Temperatura reportada en carga: 58,3 C.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base openbmb/MiniCPM5-2B seria el punto de comparacion natural en precision completa, pero no se han facilitado sus especificaciones ni resultados de benchmarks en esta ficha.

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-QCS6490 | 2B | 1024 | QNN (W4A16 + UINT8 KV) | Apache-2.0 | Qualcomm QCS6490 (Hexagon HTP v68) |
| openbmb/MiniCPM5-2B | 2B | no disponible | no disponible | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens: insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Hardware especifico: los binarios QNN solo funcionan en el Hexagon HTP v68 del QCS6490; no son portables a otras NPU, GPU o CPU sin reconversion.
- Cuantizacion agresiva (W4A16 con cache KV en UINT8): puede degradar la calidad respecto al modelo base en tareas de razonamiento o generacion larga; no se han publicado evaluaciones de calidad.
- Idiomas limitados a ingles, chino y coreano; no se declara soporte de castellano.
- Riesgo de alucinacion inherente a un modelo de 2B, agravado por la cuantizacion.
- No se documentan capacidades de tool calling ni de agentes, lo que restringe su uso en pipelines automatizados complejos.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE del modelo base.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repositorio no incluye informacion sobre sesgos del modelo base.
- La fecha de creacion del repositorio (diciembre de 2026) y el bajo numero de descargas (126) sugieren un proyecto reciente con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Repositorio de assets y utilidades (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia (referenciado en la model card): LICENSE y NOTICE dentro del repositorio de Hugging Face
