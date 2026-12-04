# Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix

## Resumen

Este repositorio contiene un port del modelo de monitorización de conductor (driver monitoring) de openpilot v0.11.2 de comma.ai al hardware Tenstorrent Tensix, implementado mediante la librería TT-NN. No es un modelo entrenado desde cero ni un modelo de lenguaje: es una adaptación de inferencia de una red neuronal concreta de visión por computador, empaquetada con pesos, intérprete y código de kernels para ejecutarse sobre aceleradores Tenstorrent. Lo publica Xylolabs bajo licencia MIT.

El modelo original de openpilot se encarga de la percepción del estado del conductor en el sistema de asistencia a la conducción de comma.ai: a partir de imágenes de la cámara interior, estima la atención y la posición de la cabeza y los ojos del conductor. Este port conserva esa funcionalidad pero la reorienta a un backend de hardware distinto, con pesos empaquetados en formato bf16x2 (dos mosaicos BF16, uno de alta y otro residual, por cada peso de matriz) y verificados frente a una referencia ONNX en FP32.

La relevancia es acotada pero clara para quien trabaja con Tenstorrent: demuestra un flujo de portado de un modelo de producción de comma.ai a TT-NN con métricas de paridad reproducibles (PCC mínimo de 0,99999937, nRMSE máximo de 0,000686 y error absoluto máximo de 0,0019 sobre 48 fotogramas sintéticos). El repositorio ocupa aproximadamente 0,1 GB e incluye pesos, intérprete, kernels, la referencia ONNX FP32 y casos sintéticos de paridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de visión de openpilot v0.11.2 (arquitectura concreta no detallada en la información disponible) |
| Parametros totales | no disponible (pesos empaquetados: 24.971.808 bytes en formato bf16x2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | bf16x2 (BF16 alto + BF16 residual por peso); sesgos y constantes en FP32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | TT-NN empaquetado (bf16x2); referencia ONNX FP32 incluida; ONNX FP16 original omitido |

## Arquitectura y entrenamiento

El modelo subyacente es el de monitorización de conductor de openpilot v0.11.2 de comma.ai, una red de visión que procesa imágenes de la cámara interior del vehículo para inferir el estado de atención del conductor. La model card no detalla la topología interna (capas, atención, etc.) ni el proceso de entrenamiento original; esos datos corresponden al proyecto openpilot y no se reproducen aquí.

La innovación de este repositorio es el portado a Tenstorrent Tensix mediante TT-NN. Cada peso de matriz se representa como un par de mosaicos BF16 (alta y residual), lo que aproxima la precisión FP32 con coste de memoria contenido; sesgos y constantes aplicables se mantienen en FP32. Se incluyen intérprete y código fuente de kernels, y la validación se realizó en Tenstorrent TT-Sim v1.17.0 con tt-metal v0.83.0 frente a una referencia ONNX Runtime CPU en FP32 sobre 48 fotogramas sintéticos.

## Capacidades

- Inferencia de monitorización de conductor: estimación del estado de atención a partir de imágenes de cámara interior, heredada del modelo de openpilot v0.11.2.
- Ejecución sobre hardware Tenstorrent Tensix mediante TT-NN.
- Paridad numérica verificada frente a referencia ONNX FP32 (PCC, nRMSE y error absoluto documentados).
- Incluye casos sintéticos de paridad reproducibles.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Validación de portado a Tenstorrent: usar los casos sintéticos y las métricas de paridad para comprobar que una implementación TT-NN reproduce la referencia ONNX FP32 antes de desplegar en silicio.
- Investigación en aceleradores Tensix: estudiar el esquema de empaquetado bf16x2 y los kernels incluidos como base para portar otras redes de visión a TT-NN.
- Prototipado de sistemas de monitorización de conductor: integrar la red en un pipeline de percepción de cámara interior para experimentación, siempre que se respete la licencia MIT y se aporte el runtime de openpilot (omitido en este repositorio).
- Benchmarking de precisión mixta: comparar el error introducido por bf16x2 frente a FP32 en una red de visión real de producción.
- Docencia y formación: analizar un ejemplo completo de portado de modelo con pesos empaquetados, intérprete y kernels en un repositorio pequeño (0,1 GB).
- Reproducibilidad de resultados: replicar las métricas de paridad publicadas en TT-Sim v1.17.0 con tt-metal v0.83.0 como referencia para futuras versiones del toolchain.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PCC minimo (extremo entre cabezas) | 0,999999370519 |
| nRMSE maximo | 0,000686355206 |
| Error absoluto maximo | 0,00190830231 |
| Conjunto de validacion | 48 fotogramas sinteticos |
| Entorno | Tenstorrent TT-Sim v1.17.0, tt-metal v0.83.0 |
| Referencia | ONNX Runtime CPU FP32 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (no GPU convencional).
- VRAM estimada: no aplica; el consumo de memoria en el acelerador depende de los pesos empaquetados (24.971.808 bytes) más activaciones y buffers del intérprete.
- GPU recomendadas: no disponible; el modelo está portado específicamente a Tensix y no se documenta ejecución en A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? No se documenta soporte para GPU de consumo; el artefacto es específico de TT-NN.
- Opciones de despliegue: TT-NN con tt-metal v0.83.0 y simulación en TT-Sim v1.17.0; el runtime de openpilot no se incluye.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Hardware objetivo | Formato de pesos | Licencia | Paridad documentada |
|---|---|---|---|---|
| Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix | Tenstorrent Tensix (TT-NN) | bf16x2 empaquetado + ONNX FP32 de referencia | MIT | Sí (PCC, nRMSE, error absoluto) |
| Modelo original openpilot v0.11.2 (comma.ai) | Runtime de openpilot (CPU/GPU según plataforma) | ONNX (FP16 original, no incluido aquí) | MIT | No aplica en este repositorio |
| Otros ports de openpilot a aceleradores alternativos | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros ports comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El repositorio omite el modelo ONNX FP16 original y el runtime de openpilot; para uso real hay que obtenerlos del proyecto openpilot.
- La validación se realizó únicamente en simulador (TT-Sim v1.17.0) sobre 48 fotogramas sintéticos; no se documentan pruebas en silicio ni con datos reales de cámara.
- El esquema bf16x2 introduce un error acotado pero no nulo (error absoluto máximo de 0,0019); en aplicaciones de seguridad puede requerir umbrales de tolerancia.
- Licencia MIT permite uso comercial, pero el modelo original es Copyright (c) 2018 Comma.ai, Inc.; conviene conservar los avisos de atribución.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de red, pero tampoco se aporta información sobre sesgos demográficos en la monitorización de conductores.
- El intérprete y los kernels son Copyright (c) 2026 Xylolabs Inc. bajo MIT; verificar compatibilidad con versiones de tt-metal distintas de v0.83.0.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix
- Repositorio openpilot v0.11.2 (commit referenciado): https://github.com/commaai/openpilot/tree/6939d172e85e3b91f16d90cc8de72e8f938cc196
- Documentación de desarrollo del port: DEVELOPMENT.md (incluido en el repositorio)
- Instrucciones de ejecución y paridad: bf16x2/README.md (incluido en el repositorio)
