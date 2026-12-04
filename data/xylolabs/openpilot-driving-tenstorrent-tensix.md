# Xylolabs/openpilot-driving-Tenstorrent-Tensix

## Resumen

Este repositorio contiene un port del modelo de conduccion de openpilot (version v0.11.2 de comma.ai) al runtime TT-NN de Tenstorrent para hardware Tensix. No es un modelo de lenguaje ni un transformer generativo: es una red neuronal de vision y control diseÃ±ada para conduccion asistida, empaquetada con pesos en formato BF16 emparejado, codigo fuente del interprete y kernels especificos de Tensix, una referencia ONNX en FP32 y casos de paridad sinteticos. Lo publica Xylolabs bajo licencia MIT.

El interes practico es que permite ejecutar el modelo de conduccion de openpilot sobre aceleradores Tenstorrent (arquitectura Tensix) en lugar de GPUs convencionales, con un conjunto de pesos de aproximadamente 156 MB y una fidelidad numerica documentada frente a una referencia ONNX Runtime en FP32. El repositorio omite deliberadamente el modelo ONNX original en FP16 y el runtime de openpilot.

La relevancia es acotada: se trata de un artefacto de portabilidad y validacion numerica para una pila de conduccion concreta, no de un modelo fundacional reutilizable. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaÃ±o total es de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion de openpilot v0.11.2 (vision + control), portada a TT-NN |
| Parametros totales | no disponible (pesos empaquetados: 155.975.728 bytes en bf16x2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision y control, sin contexto textual) |
| Tipos de cuantizacion | BF16 emparejado (tiles alto + residual), sesgos y constantes en FP32; referencia ONNX en FP32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Pesos empaquetados para TT-NN (bf16x2), ONNX de referencia FP32, kernels e interprete en codigo fuente |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo de conduccion de openpilot v0.11.2 de comma.ai, que combina procesamiento de vision por camara con salidas de control de conduccion. El repositorio no documenta la topologia interna, el numero de capas ni la composicion del dataset de entrenamiento original; esa informacion corresponde a la documentacion de openpilot y no se incluye aqui.

La innovacion tecnica del port es el esquema de pesos `bf16x2`: cada peso matricial se representa como un par de tiles BF16 (uno de alta precision y otro de residuo), mientras que sesgos y constantes aplicables se mantienen en FP32. Segun la model card, la paridad frente a la referencia ONNX Runtime CPU FP32 se midio sobre 48 fotogramas sinteticos en Tenstorrent TT-Sim v1.17.0 con tt-metal v0.83.0, obteniendo un PCC minimo de 0,99998263704, un nRMSE maximo de 0,0018883656 y un error absoluto maximo de 0,020904541. No se documenta RLHF, DPO ni detalles del entrenamiento original.

## Capacidades

- Inferencia de un modelo de conduccion de openpilot sobre hardware Tensix mediante TT-NN.
- Procesamiento de entradas de vision por camara segun la interfaz del modelo original de openpilot.
- Generacion de salidas de control de conduccion propias del modelo de comma.ai.
- Ejecucion con pesos en BF16 emparejado y sesgos en FP32, con paridad numerica verificada frente a FP32.
- Soporte de validacion de paridad mediante casos sinteticos incluidos en el repositorio.
- Incluye interprete y kernels fuente especificos para Tensix.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, modo thinking, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Validacion de portabilidad en Tenstorrent: ejecutar el modelo de conduccion de openpilot en TT-Sim o hardware Tensix para comprobar que las salidas coinciden con la referencia ONNX FP32 dentro de las tolerancias documentadas.
- Investigacion en aceleradores alternativos: estudiar el rendimiento y la fidelidad de TT-NN frente a ONNX Runtime CPU en una carga de trabajo de vision y control realista.
- Desarrollo de kernels Tensix: usar el codigo fuente del interprete y los kernels como base para optimizar operadores en cargas de conduccion.
- Pruebas de regresion numerica: emplear los 48 fotogramas sinteticos y las metricas PCC, nRMSE y error absoluto maximo como suite de paridad en integracion continua.
- Evaluacion de esquemas de cuantizacion: comparar el esquema bf16x2 (alto + residual) frente a FP32 en terminos de fidelidad y huella de memoria (155.975.728 bytes de pesos).
- Prototipado de conduccion asistida en entornos simulados: integrar el modelo portado en pipelines de simulacion que ya usen TT-Sim, sin depender del runtime original de openpilot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje. La unica metrica publicada es la paridad numerica frente a ONNX Runtime CPU FP32:

| Metrica | Valor |
|---|---|
| PCC minimo (extremo entre cabezas, 48 fotogramas) | 0,99998263704 |
| nRMSE maximo | 0,0018883656 |
| Error absoluto maximo | 0,020904541 |
| Entorno de medida | TT-Sim v1.17.0, tt-metal v0.83.0 |
| Referencia | ONNX Runtime CPU FP32 |

No se proporcionan datos de latencia ni de throughput.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix; el repositorio esta construido sobre TT-NN y tt-metal v0.83.0.
- VRAM estimada: no disponible; los pesos empaquetados ocupan 155.975.728 bytes (aproximadamente 156 MB), a lo que hay que sumar activaciones y buffers del runtime.
- GPU recomendadas: no aplica; el port esta orientado a Tensix, no a CUDA. Para la referencia ONNX FP32 se puede usar CPU.
- Compatibilidad con GPU de consumo: no disponible para el port Tensix; la referencia ONNX FP32 podria ejecutarse en CPU o GPU convencional, pero no se documentan requisitos.
- Opciones de despliegue: TT-NN sobre TT-Sim o hardware Tensix; ONNX Runtime para la referencia FP32. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openpilot-driving-Tenstorrent-Tensix (este) | Port de conduccion a TT-NN | 155.975.728 bytes (bf16x2) | no aplica | MIT | Hugging Face, 0 descargas |
| Modelo original openpilot v0.11.2 (comma.ai) | Modelo de conduccion | no disponible | no aplica | MIT | Repositorio de GitHub de comma.ai |
| Referencia ONNX FP32 incluida | Referencia numerica | no disponible | no aplica | MIT | Incluida en el repo |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas de paridad frente a la referencia FP32.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, contexto textual, tool calling ni generacion de codigo.
- El repositorio omite el modelo ONNX original en FP16 y el runtime de openpilot, por lo que no es autosuficiente para reproducir la pila completa de conduccion.
- Las metricas de paridad se obtuvieron sobre 48 fotogramas sinteticos en simulador (TT-Sim), no sobre datos reales de conduccion ni en hardware fisico.
- El error absoluto maximo documentado (0,020904541) puede ser relevante en salidas de control sensibles; debe evaluarse por caso de uso.
- Sin datos publicados de latencia, throughput ni comportamiento en produccion.
- Sin descargas ni validacion por parte de la comunidad en el momento de la consulta (0 descargas, 0 likes).
- Licencia MIT permite uso comercial, pero el modelo original es Copyright (c) 2018 Comma.ai, Inc. y el interprete y kernels son Copyright (c) 2026 Xylolabs Inc.; conviene conservar los avisos de atribucion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque el modelo no procesa lenguaje.
- Uso en conduccion real: el modelo es una red de asistencia, no un sistema autonomo certificado; cualquier despliegue requiere validacion independiente y cumplimiento normativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/openpilot-driving-Tenstorrent-Tensix
- Modelo original openpilot v0.11.2 (commit referenciado): https://github.com/commaai/openpilot/tree/6939d172e85e3b91f16d90cc8de72e8f938cc196
- Documentacion de desarrollo del port: DEVELOPMENT.md (dentro del repositorio)
- Instrucciones de simulador e inferencia: bf16x2/README.md (dentro del repositorio)
