# Xylolabs/MiniCPM5-2B-QCS6490

## Resumen

MiniCPM5-2B-QCS6490 (publicado tambien como MiniCPM5-2B-QC) es una compilacion cuantizada del modelo base openbmb/MiniCPM5-2B, distribuida por Xylolabs en forma de context binaries QNN de ONNX Runtime para la NPU Hexagon de Qualcomm. El paquete resuelve la ejecucion local de un LLM de 2B de parametros sobre el SoC QCS6490 (Hexagon HTP v68) mediante la libreria onnxruntime-qnn, evitando la dependencia de una GPU dedicada.

La cuantizacion emplea pesos W4A16 con cabecera LM en 8 bits y cache KV en UINT8 con `ctx_len=1024`. El repositorio ocupa 2,8 GB e incluye un runner en Python (`run_qnn_llm.py`) que ejecuta la inferencia directamente sobre la NPU, con los grafos precompilados para el backend QNN. La licencia es Apache-2.0, heredada del modelo base, y admite generacion de texto en ingles, chino y coreano.

Es relevante ahora porque los compilados QNN especificos de hardware son el paso que convierte un modelo abierto en un artefacto desplegable en dispositivos embebidos con NPU; este ejemplo concreto sirve de plantilla para llevarlo a placas con QCS6490 y documenta metricas reales de rendimiento (287 tokens/s en prefill y 10,54 tokens/s en generacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (ONNX compilado para QNN/Hexagon) |
| Parametros totales | ~2B (modelo base MiniCPM5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 en pesos, W8 en LM head, UINT8 en cache KV |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / context binaries QNN para Qualcomm Hexagon NPU |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: es un contexto QNN generado a partir del checkpoint `openbmb/MiniCPM5-2B` (revision `42433e90dad9`). El backend QNN compila los grafos ONNX en binarios especificos para el acelerador Hexagon HTP v68, con pesos cuantizados a 4 bits y activaciones en 16 bits (W4A16). La cabecera de lenguaje se mantiene en precision de 8 bits y la cache KV tambien se almacena en UINT8, lo que reduce la huella en memoria a costa de algo de fidelidad numerica.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO o ajuste posterior; esos detalles corresponden a la model card de openbmb/MiniCPM5-2B, que no se ha facilitado. El unico dato de entrenamiento/cuantizacion implicito es que la conversion es externa (Xylolabs) y no altera los pesos originales salvo la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva con plantilla tipo chat (pipeline text-generation).
- Inferencia offline sobre NPU Hexagon mediante `onnxruntime-qnn`.
- Ejecucion con dos variantes de batch/autoregresion: `AR=1` y `AR=64` (segun la tabla de benchmarks).
- Soporte multilingue limitado a ingles, chino y coreano, segun los metadatos del repo.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio, thinking mode ni razonamiento multi-paso.

## Casos de uso

- Asistentes offline en dispositivos con QCS6490: el modelo puede atender conversaciones cortas (hasta 1024 tokens de contexto) sin red, aprovechando la NPU Hexagon para liberar a la CPU.
- Prototipado de aplicaciones embebidas con IA: el paquete incluye `run_qnn_llm.py` y guia de instalacion, lo que permite validar la NPU y el flujo ONNX Runtime QNN antes de integrarlo en una aplicacion mayor.
- Clasificacion y generacion de texto en tareas de asistencia interna (resumenes breves, reescritura de frases, preguntas frecuentes) donde el idioma sea ingles, chino o coreano.
- Referencia para benchmarking de NPU en placas Qualcomm: el repo enlaza `XylolabsInc/npu-benchmarks` y publica cifras de `pp128`, `tg32`, RSS y temperatura, utiles para comparar configuraciones.
- Evaluacion comparativa de cuantizaciones: los ficheros de pesos (`AR=1` y `AR=64`) permiten medir el impacto de la cuantizacion W4A16 y del cache KV en UINT8 frente al modelo en precision completa.
- Automatizacion de tareas de CI con agentes de codigo: el prompt de "quickstart" permite a un agente instalar y lanzar la inferencia en un dispositivo con la NPU disponible, sirviendo como prueba de integracion end-to-end.

## Benchmarks y rendimiento

Medido por el autor sobre QCS6490 DragonWing, Hexagon HTP v68, modo `burst`, `ctx_len=1024`.

| Parametro | Valor |
|---|---|
| Precision de pesos | W4A16 + UINT8 KV + W8 head |
| Tamano del binario (AR=1 / AR=64) | 1.288,2 MB / 1.025,2 MB |
| `pp128` (tokens/s) | 287,00 |
| `tg32` (tokens/s) | 10,54 |
| RSS / temperatura | 181 MB / 58,3 °C |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion concreta ni para el modelo base.

## Requisitos de hardware

- NPU Hexagon HTP v68 (SoC QCS6490 DragonWing) como plataforma objetivo documentada.
- Se ejecuta sobre el acelerador Qualcomm, no sobre GPU CUDA; el uso de CPU/GPU no esta soportado por este paquete.
- Tamano de los binarios QNN: 1.288,2 MB (AR=1) y 1.025,2 MB (AR=64) en disco, con 181 MB de RSS en ejecucion.
- No cabe en GPU consumer en el sentido habitual: no es un formato CUDA/Vulkan, requiere QNN y fastrpc en la placa.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` y `fastrpc` (version 1.0.7 y `fastrpc-dev` segun el README).
- Latencia y throughput medidos: 287 tokens/s en `pp128` y 10,54 tokens/s en `tg32` en QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| MiniCPM5-2B-QCS6490 (este) | ~2B | 1024 | W4A16 + W8 head + UINT8 KV | Apache-2.0 | Empaquetado QNN para Hexagon v68 |
| openbmb/MiniCPM5-2B (base) | ~2B | no disponible | Sin cuantizar (formato original) | Apache-2.0 | Hugging Face |
| Alternativas de 2B para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros paquetes QNN del mismo tamano para comparar de forma fiable; las cifras del modelo base sin cuantizar tampoco se han facilitado.

## Limitaciones y advertencias

- El modelo base tiene 2B de parametros: la calidad en razonamiento complejo, codigo y matematicas es limitada frente a modelos mayores; el fichero no publica metricas de calidad que lo respalden.
- Contexto maximo efectivo de 1024 tokens, lo que impide tareas de ventana larga.
- Solo ingles, chino y coreano; no se garantiza cobertura en castellano.
- La cuantizacion a 4 bits y el cache KV en 8 bits pueden introducir degradacion adicional respecto al modelo original; no se documenta la magnitud de esa perdida.
- Riesgo de alucinacion: al ser un modelo de 2B y sin datos de evaluacion de fidelidad, conviene no usarlo como fuente de verdad sin verificacion.
- Requiere hardware Qualcomm (QCS6490 con Hexagon HTP v68) y la libreria `onnxruntime-qnn`; no es portable a GPU consumer ni a CPU fuera de ese entorno.
- El modelo es un proyecto comunitario independiente de Xylolabs y no esta afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 permisiva para uso comercial, pero sujeta a las condiciones de la licencia del modelo base; no se detallan restricciones adicionales.
- La model card advierte de un error corregido el 2026-12-29: si la NPU rechazaba un fichero de pesos, la version anterior podia colgar la placa. Verificar la version actual del runner `run_qnn_llm.py`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/minicpm5-2b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
