# Xylolabs/openpilot-driving-Tenstorrent-Tensix

## Resumen

`Xylolabs/openpilot-driving-Tenstorrent-Tensix` es un port del modelo de conduccion de openpilot (comma.ai, release v0.11.2) al stack TT-NN de Tenstorrent, es decir, a aceleradores Tensix (Blackhole y, presumiblemente, Wormhole). Lo publica Xylolabs Inc. y no es un modelo de lenguaje: es el checkpoint de conduccion autonoma que openpilot usa para predecir trayectoria, estados y salidas de control a partir de fotogramas de camara, reempaquetado para ejecutarse sobre hardware Tenstorrent en lugar de sobre el runtime original de openpilot.

El repositorio contiene pesos empaquetados en formato "bf16x2" (pares de tiles BF16 alto y residual para cada matriz de pesos, con sesgos y constantes en FP32), codigo fuente del interprete y de los kernels, una referencia ONNX en FP32 y casos sinteticos de paridad. Omite deliberadamente el ONNX FP16 original y el runtime de openpilot. El checkpoint de origen es `6a7d09ad-bcc9-43bc-916d-29287e60cee2/200/a27b3122-733e-4a65-938b-acfebebbe5e8/100`, derivado de CD210, correspondiente al commit de openpilot del 2026-10-14 y a la release v0.11.2 del 2026-10-23.

Su relevancia es de nicho pero concreta: permite ejecutar la pila de percepcion y planificacion de openpilot sobre silicio Tenstorrent con una fidelidad numerica verificada frente a la referencia CPU en FP32 (PCC minimo de 0,9999826 sobre 48 fotogramas sinteticos) y con metricas medidas en silicio real (17,08 FPS y 59,04 ms de latencia mediana en un chip Blackhole p300c). El tamano del repo es de 0,4 GB y los pesos ocupan 155.975.728 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de conduccion de openpilot (checkpoint CD210, release v0.11.2); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible (pesos: 155.975.728 bytes en formato bf16x2) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de vision y control, no de lenguaje) |
| Tipos de cuantizacion | BF16x2 (tiles BF16 alto + residual por matriz de pesos); sesgos y constantes aplicables en FP32; referencia ONNX en FP32 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | Pesos empaquetados para TT-NN (carpeta `bf16x2/`), interprete y kernels fuente, referencia ONNX FP32 y casos de paridad sinteticos |

## Arquitectura y entrenamiento

El modelo subyacente es el checkpoint de conduccion de openpilot v0.11.2 de comma.ai, derivado de CD210. La model card no documenta la arquitectura interna (capas, atencion, cabezas de salida), el dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO; toda esa informacion corresponde al proyecto upstream de comma.ai y no se reproduce aqui.

La innovacion tecnica de este repositorio es el empaquetado `bf16x2`: cada matriz de pesos se almacena como un par de tiles BF16 (parte alta y residual), lo que aproxima la precision de FP32 con el coste de memoria y computo de BF16. Sobre esa representacion se ejecuta un interprete "eager" en tres partes con kernels propios para TT-NN. La paridad se valida contra una referencia ONNX Runtime en CPU FP32: sobre 48 fotogramas sinteticos en TT-Sim v1.17.0 con tt-metal v0.83.0 se obtiene un PCC minimo de 0,99998263704, un nRMSE maximo de 0,0018883656 y un error absoluto maximo de 0,020904541, tomando el extremo entre cabezas. En silicio real (un chip Blackhole p300c) el interprete paso 12 de 12 fotogramas oraculo con nRMSE maximo de 0,000153 y error absoluto maximo de 0,005173.

## Capacidades

- Inferencia de conduccion: el modelo produce las salidas de openpilot (trayectoria y estados de planificacion) a partir de fotogramas de camara, en modo recurrente (el benchmark usa 40 fotogramas recurrentes en caliente tras 5 de calentamiento).
- Ejecucion sobre aceleradores Tenstorrent Tensix mediante TT-NN, con interprete y kernels incluidos en el repositorio.
- Modo de comparacion y depuracion: referencia ONNX FP32 y casos de paridad sinteticos para validar la fidelidad numerica del port.
- No es un modelo de lenguaje: no hay generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues.
- No hay modo "thinking", vision generativa, audio ni ninguna capacidad conversacional.

## Casos de uso

- Validacion de ports a Tenstorrent: usar los casos de paridad sinteticos y la referencia ONNX FP32 para comprobar que una implementacion en TT-NN reproduce el comportamiento del checkpoint original antes de desplegarla en hardware.
- Investigacion sobre conduccion autonoma en hardware no NVIDIA: ejecutar el modelo de openpilot sobre un chip Blackhole p300c (17,08 FPS, 59,04 ms de latencia mediana, 37,3 W con limite de placa de 180 W) como alternativa a GPU para estudiar el consumo energetico y el rendimiento del pipeline.
- Prototipado de sistemas ADAS embebidos: integrar el interprete en un banco de pruebas con camara y comparar las salidas del modelo frente a la referencia para medir el impacto del empaquetado BF16x2 en la precision de la trayectoria.
- Evaluacion de tecnicas de cuantizacion: el esquema BF16x2 (tile alto mas residual) sirve como caso de estudio reproducible para medir el compromiso entre huella de memoria (155.975.728 bytes de pesos) y error numerico (nRMSE maximo de 0,001888 en simulador).
- Simulacion y desarrollo offline: ejecutar el modelo en TT-Sim v1.17.0 con tt-metal v0.83.0 para desarrollar y depurar kernels sin disponer de silicio Tenstorrent.
- Analisis de latencia en tiempo real: con 59,04 ms de latencia mediana y 17,08 FPS en un unico chip, el modelo es adecuado para experimentos de control a frecuencia de camara en laboratorio, no para produccion certificada.
- Base para forks comunitarios de openpilot: al ser MIT y no estar afiliado a Tenstorrent ni a comma.ai, el repositorio sirve como punto de partida para integraciones independientes del runtime de openpilot sobre Tensix.

## Benchmarks y rendimiento

Paridad numerica frente a la referencia ONNX Runtime CPU FP32 (48 fotogramas sinteticos, TT-Sim v1.17.0, tt-metal v0.83.0):

| Metrica | Valor |
|---|---|
| PCC minimo (extremo entre cabezas) | 0,99998263704 |
| nRMSE maximo | 0,0018883656 |
| Error absoluto maximo | 0,020904541 |

Rendimiento en silicio real (un chip Blackhole p300c, limite de placa 180 W, TT-NN 0.83.0, batch 1 sincrono 1-in-flight, 40 fotogramas recurrentes en caliente tras 5 de calentamiento):

| Metrica | Valor |
|---|---|
| Throughput | 17,08 FPS |
| Latencia mediana | 59,04 ms |
| Consumo | 37,3 W |
| PCC minimo en silicio real | 0,99999994 |
| Fotogramas oraculo superados | 12/12 |
| nRMSE maximo (silicio real) | 0,000153 |
| Error absoluto maximo (silicio real) | 0,005173 |

No se han publicado resultados de benchmarks de conduccion (por ejemplo, metricas de openpilot o de conjuntos de datos de conduccion) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria de dispositivo: los pesos ocupan 155.975.728 bytes (unos 149 MiB); el repositorio completo es de 0,4 GB. No se indica el pico de memoria de activaciones.
- Hardware objetivo: aceleradores Tenstorrent Tensix. Las mediciones publicadas corresponden a un chip Blackhole p300c (TT-QuietBox 2), con limite de placa de 180 W y consumo medido de 37,3 W.
- Simulador: TT-Sim v1.17.0 con tt-metal v0.83.0, para ejecucion sin silicio.
- GPU consumer: no aplica; no hay soporte documentado para CUDA, ROCm ni Metal. La referencia ONNX FP32 se ejecuta en CPU con ONNX Runtime.
- Opciones de despliegue: interprete TT-NN incluido en el repositorio (`bf16x2/`), con instrucciones de descarga via `hf download Xylolabs/openpilot-driving-Tenstorrent-Tensix --include "bf16x2/*"`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 59,04 ms de latencia mediana y 17,08 FPS en un Blackhole p300c con batch 1 sincrono; no se publican datos para otros chips ni para configuraciones en paralelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / pesos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/openpilot-driving-Tenstorrent-Tensix | Port del modelo de conduccion de openpilot a TT-NN | 155.975.728 bytes en bf16x2 | no aplica | 17,08 FPS / 59,04 ms en Blackhole p300c; PCC 0,99999994 en silicio | MIT | Hugging Face (repo de 0,4 GB) |
| openpilot v0.11.2 (checkpoint original de comma.ai) | Modelo de conduccion original en ONNX FP16 | no disponible en la informacion proporcionada | no aplica | no disponible en la informacion proporcionada | MIT | GitHub de comma.ai |
| Referencia ONNX FP32 incluida en el repo | Referencia numerica en CPU | no disponible | no aplica | no disponible (referencia de paridad, no de rendimiento) | MIT | Incluida en el repositorio |

No se dispone de datos de otros ports de openpilot a aceleradores alternativos (GPU, NPU) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo reproduce las salidas de conduccion de openpilot v0.11.2; no genera texto ni responde a instrucciones.
- El repositorio omite el ONNX FP16 original y el runtime de openpilot, por lo que no es autocontenido para ejecutar el pipeline completo de conduccion.
- Las metricas de paridad publicadas se basan en 48 fotogramas sinteticos y 12 fotogramas oraculo en silicio; no hay evaluacion sobre datos reales de conduccion en la informacion disponible.
- El rendimiento medido (17,08 FPS, 59,04 ms) corresponde a un unico chip Blackhole p300c con batch 1 sincrono; no hay datos de escalado multi-chip ni de otras configuraciones.
- El empaquetado BF16x2 introduce error numerico acotado pero no nulo (error absoluto maximo de 0,0209 en simulador frente a FP32); en aplicaciones de seguridad critica debe validarse el efecto sobre la trayectoria.
- Licencia MIT para el modelo (Copyright comma.ai) y para el interprete y kernels (Copyright Xylolabs Inc.); no se indican restricciones adicionales, pero el uso en vehiculos reales queda fuera del alcance de esta ficha.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan sesgos, idiomas ni riesgos de alucinacion porque el modelo no es linguistico; no aplica.
- No hay informacion sobre soporte de otros chips Tenstorrent (por ejemplo Wormhole) en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driving-Tenstorrent-Tensix
- README de la carpeta bf16x2: https://huggingface.co/Xylolabs/openpilot-driving-Tenstorrent-Tensix/blob/main/bf16x2/README.md
- Repositorio de kernels e interprete: https://github.com/XylolabsInc/tensix-bfp-gptq
- openpilot v0.11.2 (commit de release): https://github.com/commaai/openpilot/commit/6939d172e85e3b91f16d90cc8de72e8f938cc196
- openpilot (commit del checkpoint): https://github.com/commaai/openpilot/commit/64f9b47b6ea7b622967acd7042148e7a92f0ccc4
- Licencia MIT: https://huggingface.co/Xylolabs/openpilot-driving-Tenstorrent-Tensix/blob/main/LICENSE
