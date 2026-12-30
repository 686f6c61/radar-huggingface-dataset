# Xylolabs/MiniCPM5-1B-QCS6490

## Resumen

MiniCPM5-1B-QCS6490 es una version cuantizada de openbmb/MiniCPM5-1B preparada por Xylolabs para ejecutar inferencia de texto sobre la NPU Hexagon de Qualcomm, en concreto el chipset QCS6490 (HTP v68). El paquete distribuye binarios de contexto QNN para ONNX Runtime QNN, con pesos en W8A16, cabezal LM de 8 bits y cache KV de 8 bits limitada a una longitud de contexto de 1024 tokens. El modelo base es un modelo de lenguaje de 1B parametros con licencia Apache-2.0, orientado a generacion de texto en ingles, chino y coreano.

El modelo resuelve un problema muy concreto: llevar un LLM pequeno a hardware embebido con NPU Qualcomm, evitando el coste de convertir y calibrar los pesos desde cero. Frente a la version anterior de este mismo pack (pesos de 4 bits, 70 respuestas correctas de 96 en la bateria de pruebas del autor), la actualizacion de diciembre de 2026 sube a 77 de 96 a cambio de ocupar mas espacio (890,6 MB en un unico archivo) y bajar el throughput de decodificacion de 22,04 a 14,61 tokens por segundo.

Es relevante ahora porque demuestra que un modelo de 1B con contexto de 1024 puede correr en un SoC de gama industrial con 184 MB de RSS y temperaturas en torno a 50 °C, con 515,60 tokens/s en prefill de 128 tokens y ~14,6 tokens/s en generacion de 32 tokens en modo burst. El repositorio ha registrado 521 descargas desde su creacion el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), modelo base MiniCPM5-1B; formato ONNX/QNN para Hexagon NPU |
| Parametros totales | 1B (modelo base); el pack cuantizado ocupa 890,6 MB (W8A16 + UINT8 KV + W8 head) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16, cabezal LM de 8 bits y cache KV UINT8; version anterior del pack era de 4 bits |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, binarios de contexto QNN; un unico archivo de 890,6 MB para AR=1 y AR=64 |

## Arquitectura y entrenamiento

Se trata de la cuantizacion para NPU Qualcomm de openbmb/MiniCPM5-1B (commit `ac83f813ba7d`). El autor no detalla la arquitectura interna del modelo base en la informacion disponible, por lo que se asume transformer decoder-only estandar de ~1B parametros. La innovacion tecnica de esta ficha es la pipeline de cuantizacion: binarios de contexto QNN con activaciones a 16 bits y pesos a 8 bits (W8A16), mas un cabezal LM de 8 bits y cache KV en UINT8, calibrados con "mas texto" y con las propias respuestas del modelo segun el changelog del 29 de diciembre de 2026.

El pack ofrece dos variantes del binario (AR=1 y AR=64) encapsuladas en un unico archivo, lo que simplifica el despliegue. No se reportan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. El aviso legal aclara que es un proyecto comunitario independiente no afiliado ni respaldado por Qualcomm.

## Capacidades

- Generacion de texto en `en`, `zh` y `ko`; el resto de idiomas no esta declarado.
- Razonamiento conversacional y de conocimiento general hasta una ventana de 1024 tokens.
- Inferencia de baja latencia en NPU: prefill de 128 tokens a 515,60 tokens/s y decodificacion a 14,61 tokens/s en modo burst.
- Ejecucion local en dispositivo (on-device) sin depender de la nube: 184 MB de RSS y 49,6 °C en QCS6490.
- Soporte de dos modos de atencion/autoregresion (AR=1 y AR=64) con un solo archivo de pesos.
- Capacidad multilingue: el autor reporta 77 de 96 respuestas correctas en su bateria de preguntas de prueba.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo thinking.

## Casos de uso

- Asistentes conversacionales en dispositivos embebidos: el modelo cabe en un unico archivo de 890,6 MB y corre en la NPU Hexagon del QCS6490 con 184 MB de RSS, lo que lo hace apto para kioscos, paneles industriales o robots sin conexion a la nube.
- Preguntas y respuestas de dominio corto en ingles, chino o coreano: las respuestas muestran 77/96 correctas en la bateria del autor, suficiente para FAQs, comandos y respuestas guiadas de hasta 1024 tokens de contexto.
- Generacion de texto en el borde para dispositivos IoT: la memoria reducida (184 MB de RSS) permite ejecutar el modelo junto al resto del firmware en el mismo SoC sin sobrecargar la RAM.
- Prototipos de inferencia local con ONNX Runtime QNN: el repo incluye `run_qnn_llm.py` y un quickstart de tres comandos (`pip install ...`, `hf download ...`, `python3 run_qnn_llm.py --prompt ...`), lo que acelera la validacion en placa.
- Validacion de despliegue en QCS6490 DragonWing: el benchmark publicado cubre prefill/tokens y temperatura, sirviendo como referencia para comparar con otros modelos cuantizados en el mismo SoC.
- Automatizaciones embebidas interactivas (consolas de voz/texto, etiquetado corto, resumenes breves): el throughput de 14,61 tokens/s en modo burst es suficiente para respuesta en tiempo real en turnos cortos.
- Aplicaciones de bajo consumo y temperatura controlada: 49,6 °C en `burst` con 1024 de contexto lo hace viable en carcasas cerradas sin refrigeracion activa.

## Benchmarks y rendimiento

Valores publicados por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp | Respuestas correctas / original |
| --- | --- | --- | ---: | ---: | --- | ---: |
| QCS6490 DragonWing | W8A16 + UINT8 KV + W8 head | 890,6 MB, uno para AR=1 y AR=64 | 515,60 | 14,61 | 184 MB / 49,6 °C | 77 of 96 / 78 of 96 |

Notas del changelog (2026-12-29): los pesos nuevos pasan de 4 bits a 8 bits, se calibran con mas texto y respuestas del propio modelo, y mejoran de 70 a 77 respuestas correctas sobre 96. El coste es mayor tamano de archivo y menor velocidad de decodificacion (de 22,04 a 14,61 tokens/s). La capa de salida ahora ocupa dos archivos.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). El pack esta orientado a binarios de contexto QNN para esa NPU.
- Memoria: 184 MB de RSS en ejecucion segun el autor.
- Peso en disco: 890,6 MB (W8A16 + UINT8 KV + W8 head, archivo unico para AR=1 y AR=64). Repo total: 1,3 GB.
- GPU recomendadas: no disponible; el enfoque es NPU, no GPU.
- Cabe en consumer GPU: no disponible; no se documenta soporte CUDA/ROCm para este paquete.
- Despliegue: ONNX Runtime y ONNX Runtime QNN, con `tokenizers<1`, `numpy` y `huggingface-hub`. En placa con `fastrpc` 1.0.7 se requiere `sudo apt install fastrpc-dev`.
- Throughput medido: 515,60 tokens/s en prefill de 128 tokens y 14,61 tokens/s en generacion de 32 tokens en modo `burst`.
- Latencia en generacion: no se reporta de forma explicita mas alla de los tokens/s.
- Temperatura: 49,6 °C en modo `burst` con arquitectura de 1024 de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-QCS6490 (esta ficha) | 1B | 1024 | W8A16 + UINT8 KV + W8 head, ONNX/QNN | 515,60 tokens/s prefill; 14,61 tokens/s decode en QCS6490 | Apache-2.0 | Hugging Face (521 descargas) |
| Xylolabs/MiniCPM5-1B-QCS6490 (version previa, 4 bits) | 1B | 1024 | 4 bits, ONNX/QNN | 22,04 tokens/s decode; 70/96 correctas | Apache-2.0 | misma ficha/repo |
| openbmb/MiniCPM5-1B (base) | 1B | no disponible | pesos completos | no disponible para QCS6490 | Apache-2.0 | Hugging Face |
| Alternativas cuantizadas para Hexagon NPU | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables (llama.cpp en Adreno, otros packs QNN como Qwen2.5-1.5B-Instruct-QNN) en la informacion proporcionada; la comparacion se limita al modelo base y a la version anterior del propio pack.

## Limitaciones y advertencias

- Ventana de contexto de solo 1024 tokens: inviable para documentos largos, historiales extensos o tareas multi-paso que requieran contexto amplio.
- Idiomas limitados a en, zh, ko; no se declara castellano ni otros idiomas.
- La cuantizacion W8A16 introduce perdida de calidad: 77 de 96 respuestas correctas frente a 78 de 96 del modelo original en la misma bateria del autor.
- El paquete no incluye tool calling, function calling, vision ni modo thinking segun la informacion disponible.
- Dependencia estricta de hardware: ONNX Runtime QNN y Hexagon HTP v68; no es portable fuera de NPUs Qualcomm del perfil QCS6490 sin reconvertir.
- Licencia Apache-2.0: uso comercial permitido, pero el autor recuerda que es un proyecto comunitario independiente y no esta afiliado, respaldado ni patrocinado por Qualcomm; las marcas are propiedad de Qualcomm.
- Riesgo de alucinacion estandar en LLMs de 1B: no se documenta mitigacion adicional en la bateria de pruebas del autor.
- La release del 29/12/2026 cambio el formato (dos archivos en la capa de salida) y empeoro el throughput (14,61 frente a 22,04 tokens/s): si el despliegue es sensible a latencia, conviene reevaluar la version anterior.
- En placa con `fastrpc` 1.0.7 es obligatorio instalar `fastrpc-dev`; la omision provoca fallo de ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks detallados: BENCHMARKS.md (incluido en el repositorio del modelo)
- Licencia: LICENSE (incluido en el repositorio del modelo)
- Aviso de marcas: NOTICE (incluido en el repositorio del modelo)
