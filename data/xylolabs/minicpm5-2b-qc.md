# Xylolabs/MiniCPM5-2B-QC

## Resumen

MiniCPM5-2B-QC es una version cuantizada del modelo openbmb/MiniCPM5-2B, publicada por Xylolabs para su ejecucion sobre la NPU Hexagon de Qualcomm. No se trata de un modelo entrenado desde cero, sino de una conversion empaquetada como binarios de contexto QNN (archivos ONNX para el runtime onnxruntime-qnn) que permiten ejecutar inferencia en aceleradores HTP v68 de Qualcomm sin GPU dedicada. El repositorio pesa 2,8 GB e incluye los pesos en formato ONNX junto con un script de ejecucion (`run_qnn_llm.py`) para probar la generacion de texto.

El modelo resuelve un problema concreto de despliegue: llevar un LLM de 2B de parametros a hardware embebido y a SoCs de Qualcomm (como el QCS6490 DragonWing) con un presupuesto de memoria muy reducido. La cuantizacion utilizada es W4A16 con una cabeza LM en 8 bits y KV cache en 8 bits (UINT8) con una longitud de contexto limitada a 1024 tokens, lo que permite un consumo de RSS de 181 MB y un rendimiento reportado de 10,54 tokens/s en generacion en modo burst.

La relevancia actual radica en el creciente interes por la inferencia local en dispositivos (edge, IoT, movilidad) y por el ecosistema Qualcomm-QNN como alternativa a las pilas CUDA/ROCm. Este paquete es un ejemplo de cuantizacion agresiva orientada a NPU, con licencia Apache-2.0 heredada del modelo base y soporte de tres idiomas (ingles, chino y coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B, no se detalla variante) |
| Parametros totales | ~2B (heredado del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); LM head W8; KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN / ONNX (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base es openbmb/MiniCPM5-2B, un transformer de aproximadamente 2B de parametros. Este repositorio no incluye informacion sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni procesos de alineacion como RLHF o DPO. Lo que se conoce es el proceso de conversion: los pesos se cuantizan a W4A16 con una cabeza LM en 8 bits y una KV cache en 8 bits (UINT8), y se compilan a binarios de contexto QNN especificos para la NPU Hexagon.

La innovacion tecnica principal del paquete es la compilacion para Hexagon HTP v68 en modo `burst` con un contexto fijo de 1024 tokens, un compromiso que prioriza velocidad y memoria reducida frente a ventanas de contexto largas. No se mencionan tecnicas adicionales como decodificacion especulativa o atencion lineal en esta ficha.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Inferencia acelerada sobre NPU Hexagon (QNN) en SoCs Qualcomm.
- Funcionamiento en modo burst con bajo consumo de memoria (RSS ~181 MB).
- Ejecucion de prompts cortos mediante el script incluido (`run_qnn_llm.py`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento de un solo paso.
- No se menciona ningun modo especial think ni etiquetas think.

## Casos de uso

- Asistentes locales embebidos en dispositivos con SoC Qualcomm: el modelo puede ejecutarse en la NPU sin GPU y con 181 MB de RSS, adecuado para electrodomesticos, termostatos o paneles industriales.
- Generacion de texto offline en movilidad: aplicaciones Android o Linux que necesiten completar frases o generar resumenes cortos sin conectividad, dado soporte de tres idiomas.
- Prototipado de pipelines edge con QNN: prueba de la pila onnxruntime-qnn para validar la velocidad de generacion (10,54 tok/s) en el hardware objetivo antes de invertir en un modelo mayor.
- Clasificacion y etiquetado por lotes en dispositivo: tareas de extraccion de entidades o generacion de respuestas cortas para logs y telemetria local.
- Sustitucion de servicios en la nube en escenarios de privacidad: procesamiento de texto en el propio dispositivo sin enviar datos a servidores externos, factible con un contexto de 1024 tokens.
- Evaluacion de calidad de cuantizacion: comparar la salida de esta version W4A16 frente al modelo base openbmb/MiniCPM5-2B para decidir si la degradacion es aceptable en una aplicacion concreta.

## Benchmarks y rendimiento

| Hardware | Precision | Tamano binario (AR=1 / AR=64) | pp128 (tok/s) | tg32 (tok/s) | RSS / Temp |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing (HTP v68, burst, ctx_len=1024) | W4A16 + UINT8 KV + W8 head | 1.288,2 MB / 1.025,2 MB | 287,00 | 10,54 | 181 MB / 58,3 °C |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm (QCS6490 DragonWing u otros SoCs compatibles).
- Memoria: RSS reportado de 181 MB en inferencia con contexto de 1024.
- Tamano de binarios: 1.288 MB con AR=1 y 1.025 MB con AR=64.
- No es un modelo para GPU consumer: la conversion es especifica para onnxruntime-qnn y no se publican variantes GGUF o safetensors.
- Despliegue: pila onnxruntime + onnxruntime-qnn + numpy + tokenizers<1 + huggingface-hub, con el script `run_qnn_llm.py`.
- Rendimiento: 287 tok/s en prompt processing (pp128) y 10,54 tok/s en generacion (tg32) en QCS6490 DragonWing en modo burst.
- No cabe en GPU: el paquete no ofrece pesos alternativos para CUDA/ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / destino |
|---|---|---|---|---|
| MiniCPM5-2B-QC (este) | ~2B | 1024 | Apache-2.0 | ONNX/QNN para NPU Hexagon |
| openbmb/MiniCPM5-2B (base) | ~2B | no disponible en esta ficha | Apache-2.0 | safetensors, orientado a GPU/CPU |
| Otras cuantizaciones W4A16 para NPU Qualcomm | no disponible | variable | variable | QNN binaries |

No se dispone de datos comparativos de benchmarks frente a otros modelos cuantizados para NPU Qualcomm en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado (1024 tokens): inadecuado para tareas que requieran ventanas largas, RAG masivo o conversaciones extendidas.
- La cuantizacion W4A16 y la KV cache en 8 bits introducen perdida de precision respecto al modelo base; no se reporta la degradacion en tareas reales.
- Solo se validan tres idiomas (en, zh, ko); el castellano no aparece entre los idiomas soportados.
- El repositorio no documenta sesgos conocidos ni tasas de alucinacion especificas, pero al tratarse de un modelo de 2B cuantizado el riesgo de alucinacion en tareas factuales es relevante.
- Restriccion de hardware fuerte: los binarios QNN solo se ejecutan en NPU Hexagon con version de HTP compatible; no hay soporte directo para GPU o CPU de uso general.
- Licencia Apache-2.0 con NOTICE heredado del modelo base; es necesario conservar las atribuciones.
- El autor declara no estar afiliado a Qualcomm; el uso de las marcas Qualcomm, Dragonwing y Hexagon esta sujeto a las condiciones de la compania.
- No hay informacion sobre mantenimiento a largo plazo, actualizaciones ni soporte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-2b-qc/
- Benchmarks del autor: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix/BFP-GPTQ (recursos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
