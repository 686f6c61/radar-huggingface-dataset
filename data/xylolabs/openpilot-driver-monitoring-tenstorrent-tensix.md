# Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix

## Resumen

Este repositorio contiene un port del modelo de monitorización de conductor (driver monitoring) de openpilot v0.11.2 —con nombre en clave Super Leicht y desarrollado originalmente por comma.ai— para el acelerador Tensix de Tenstorrent, implementado sobre la pila TT-NN. El paquete incluye pesos empaquetados en formato BF16x2, el intérprete y el código fuente de los kernels, una referencia ONNX en FP32 y casos sintéticos de paridad; se omite el modelo ONNX FP16 original y el runtime de openpilot.

El modelo resuelve una tarea de visión por computador orientada a seguridad en conducción: a partir de fotogramas de la cámara interior del vehículo, estima el estado del conductor (atención, distracción, somnolencia, etc.). Al estar portado a Tenstorrent, permite ejecutar esta inferencia sobre hardware Tensix (Blackhole/Wormhole) en lugar de GPU o CPU, lo que resulta relevante para despliegues embebidos en vehículo con requisitos de consumo y latencia estrictos.

El repositorio es pequeño (0,1 GB) y el peso total del modelo empaquetado es de 24.971.808 bytes. No se proporciona información sobre arquitectura interna, número de parámetros totales ni ventana de contexto, ya que no es un modelo de lenguaje sino un modelo de visión específico de conducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de visión de openpilot v0.11.2, "Super Leicht"; no se detalla la arquitectura interna) |
| Parametros totales | No disponible (peso empaquetado: 24.971.808 bytes en BF16x2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por fotograma) |
| Tipos de cuantizacion | BF16x2 (tiles BF16 alto + residual emparejados); sesgos y tiles constantes en FP32 |
| Idiomas soportados | No aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos empaquetados Tensix/TT-NN (interpretados por TT-NN); referencia ONNX FP32 incluida |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original de comma.ai ni sobre su proceso de entrenamiento (datos, número de tokens, técnicas de ajuste). La model card indica únicamente que se trata del modelo de monitorización de conductor "Super Leicht" de openpilot v0.11.2, que el port incluye un intérprete con tres partes en modo eager y kernels propios de Xylolabs, y que los pesos se almacenan como pares de tiles BF16 (alto + residual) por cada matriz, con sesgos y tiles constantes en FP32.

La innovación técnica destacable es el esquema de cuantización BF16x2 con tiles emparejados y una referencia FP32 de ONNX Runtime para validación de paridad. El repositorio incluye 48 fotogramas sintéticos de paridad y 12 fotogramas "oracle" para verificar la concordancia numérica frente a la referencia CPU FP32, con métricas de PCC, nRMSE y error absoluto máximo.

## Capacidades

- Inferencia de visión por fotograma para monitorización de conductor (estado de atención/distracción/somnolencia según el modelo Super Leicht de openpilot).
- Ejecución sobre aceleradores Tenstorrent Tensix mediante TT-NN (intérprete eager de tres partes).
- Paridad numérica verificada frente a referencia ONNX Runtime CPU FP32 (PCC mínimo 0,99999937 en simulación; 0,99999963 en silicio real).
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo, visión general ni modo de razonamiento; el modelo es específico de la tarea de driver monitoring.

## Casos de uso

- Monitorización de conductor en vehículo: el modelo procesa fotogramas de la cámara interior y estima el estado del conductor; al ejecutarse sobre Tensix con 20,70 FPS y 43,51 ms de latencia mediana en un chip Blackhole p300c, es adecuado para sistemas embebidos con presupuesto de potencia de 36,7 W.
- Sistemas de seguridad ADAS: integración en pipelines de detección de distracción o somnolencia con requisitos de latencia sub-50 ms por fotograma.
- Validación de paridad en simulación: el paquete incluye 48 fotogramas sintéticos y 12 fotogramas oracle para verificar que el port Tensix reproduce la referencia ONNX FP32 antes de desplegar en silicio.
- Prototipado en TT-Sim: permite desarrollar y depurar el pipeline de inferencia en el simulador TT-Sim v1.17.0 con tt-metal v0.83.0 antes de disponer de hardware Blackhole.
- Investigación en cuantización BF16x2: el esquema de tiles emparejados alto+residual sirve como caso de estudio para portar modelos de visión a formatos de baja precisión en aceleradores Tensix.
- Despliegue en plataformas Tenstorrent Wormhole/Blackhole: al ser un port independiente y con licencia MIT, puede integrarse en proyectos comunitarios de conducción autónoma sobre hardware Tenstorrent.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput (Blackhole p300c, 1 chip) | 20,70 FPS |
| Latencia mediana | 43,51 ms |
| Potencia | 36,7 W (límite de placa 180 W) |
| PCC mínimo en silicio real | 0,99999963 |
| PCC mínimo en simulación (TT-Sim v1.17.0) | 0,999999370519 |
| nRMSE máximo en simulación | 0,000686355206 |
| Error absoluto máximo en simulación | 0,00190830231 |
| nRMSE máximo en silicio (12 oracle frames) | 0,000631 |
| Error absoluto máximo en silicio | 0,001637 |

Mediciones realizadas en un chip Blackhole p300c con TT-NN 0.83.0, batch 1 síncrono (1 in-flight), sobre 60 fotogramas en caliente tras 5 de calentamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c; se menciona TT-QuietBox 2). No se documenta soporte para Wormhole ni para GPU/CPU.
- VRAM: no aplica; el modelo ocupa 24.971.808 bytes de pesos empaquetados (aproximadamente 25 MB), por lo que cabe holgadamente en la memoria on-chip de un chip Tensix.
- GPU recomendadas: no aplica (no es un modelo para GPU). La referencia de paridad se ejecuta en CPU con ONNX Runtime FP32.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: TT-NN 0.83.0 sobre tt-metal; simulador TT-Sim v1.17.0 para desarrollo sin hardware. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43,51 ms de latencia mediana y 20,70 FPS en un Blackhole p300c con 36,7 W.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información suministrada.

## Limitaciones y advertencias

- El repositorio omite el modelo ONNX FP16 original y el runtime de openpilot; solo incluye el port Tensix, la referencia ONNX FP32 y los casos sintéticos de paridad.
- El modelo está diseñado exclusivamente para la tarea de driver monitoring de openpilot v0.11.2; no es un modelo de propósito general y no debe usarse fuera de ese dominio.
- Los resultados de rendimiento se han medido en un único chip Blackhole p300c con configuración batch 1 síncrona; no se documenta escalado a múltiples chips ni a otros modelos de Tensix.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento fuera de distribución del modelo original de comma.ai.
- La licencia MIT cubre tanto el modelo original de comma.ai como el intérprete y los kernels de Xylolabs; se permite uso comercial, pero se recomienda revisar los términos de openpilot para el uso del modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix
- Repositorio de kernels e intérprete (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- openpilot v0.11.2 (commit): https://github.com/commaai/openpilot/commit/6939d172e85e3b91f16d90cc8de72e8f938cc196
- openpilot Super Leicht (commit): https://github.com/commaai/openpilot/commit/5ae0da0e465a21cb32b07eac0a987c24b2b7945e
- Licencia MIT: https://github.com/commaai/openpilot/blob/master/LICENSE.md
