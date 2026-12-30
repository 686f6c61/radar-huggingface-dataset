# ShUnYA200/ShunyaHD-v1

## Resumen

ShunyaHD-v1 es un modelo compacto de superresolucion de audio neuronal (extension de ancho de banda) desarrollado por ShUnYA200, enmarcado dentro del stack offline Shunya Studio (Shunya-Suite). Su proposito es reconstruir voz limpia a 24 kHz a partir de grabaciones degradadas de 4 kHz, 8 kHz o 12 kHz, tipicas de llamadas telefonicas o microfonos de baja calidad, sintetizando las frecuencias altas ausentes sin alterar la voz de banda base.

Con 1.260.034 parametros y un peso ONNX FP32 de 5,06 MB, esta disenado para ejecutarse en CPU con NumPy, SciPy y ONNX Runtime, sin dependencia de PyTorch. El autor reporta 32,5x tiempo real sobre MacBook Air M4 CPU (10 s de audio procesados en 307,6 ms). Su relevancia radica en su huella minima y despliegue puramente CPU, orientado a pipelines de voz offline en entornos con recursos muy limitados.

Se entrena sobre grabaciones de estudio nativas a 48 kHz (AI4Bharat Rasa, hindi y marathi), degradadas a 4, 6, 8 y 12 kHz como entrada, con el objetivo de restaurar 24 kHz. La licencia Apache 2.0 cubre tanto codigo como pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Residual Complex STFT U-Net de 5 etapas (n_fft=1024, hop=256) + bottleneck GRU de 2 capas |
| Parametros totales | 1.260.034 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio; tramas de STFT con n_fft=1024, hop=256) |
| Tipos de cuantizacion | FP32 ONNX (5,06 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | en, hi, mr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

El modelo emplea una U-Net residual sobre la representacion STFT compleja de la senal, con 5 etapas de downsampling/upsampling, n_fft=1024 y hop=256, y compresion magnitudespectral |X|^0.3. A la salida del codificador se inserta un cuello de botella temporal basado en una GRU de 2 capas que modela dependencias temporales para predecir un residuo espectral complejo aprendido (X + ΔX). El modelo reconstruye asi las bandas altas perdidas manteniendo intacta la componente de baja frecuencia de la voz original.

El entrenamiento utiliza grabaciones nativas a 48 kHz del corpus AI4Bharat Rasa (hindi y marathi), reducidas a 24 kHz como verdad de referencia y degradadas a 4, 6, 8 y 12 kHz como entradas. No se documentan en la informacion disponible detalles sobre numero de tokens/epochs, composicion exacta del dataset, ni tecnicas de RLHF/DPO (no aplicables en un modelo de audio).

## Capacidades

- Superresolucion de audio de 4 kHz a 24 kHz (mejora de LSD de 47,59 dB a 8,26 dB).
- Superresolucion de 8 kHz a 24 kHz (38,13 dB a 7,13 dB).
- Superresolucion de 12 kHz a 24 kHz (31,63 dB a 6,11 dB).
- Extension de ancho de banda con preservacion de bandas bajas mediante residuo espectral complejo.
- Ejecucion en CPU pura mediante NumPy + SciPy + ONNX Runtime, sin PyTorch.
- Soporte de procesamiento de ficheros WAV via CLI y API Python.
- Cobertura de idiomas de voz: ingles, hindi y marathi.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada adicional.

## Casos de uso

- Restauracion de llamadas telefonicas: convertir grabaciones de 8 kHz procedentes de telefonia IP a 24 kHz para su uso en transcripcion, locucion o archivado, aprovechando la mejora de 31,00 dB en LSD.
- Limpieza de grabaciones de microfonos economicos: instalaciones de podcast o video con microfonos de 12 kHz o menos pueden elevarse a 24 kHz antes de la edicion final.
- Preprocesado para ASR: mejorar la banda alta antes de pasar el audio a modelos de reconocimiento de voz mejora la calidad de entrada sin necesidad de GPU.
- Pipelines de voz offline en dispositivos sin GPU: el modelo corre en CPU a 32,5x tiempo real, apto para RASPs, portatiles o servidores sin acelerador.
- Restauracion de archivo historico o grabaciones de campo degradadas: procesamiento batch en CPU de colecciones de audio de bajo ancho de banda.
- Integracion en aplicaciones de edicion de audio: reconstruccion de bandas altas perdidas durante la compresion o conversiones de formato.

## Benchmarks y rendimiento

| Tarea | Input LSD | Output LSD | Mejora |
|---|---|---|---|
| 4 kHz → 24 kHz | 47,59 dB | 8,26 dB | -39,33 dB |
| 8 kHz → 24 kHz | 38,13 dB | 7,13 dB | -31,00 dB |
| 12 kHz → 24 kHz | 31,63 dB | 6,11 dB | -25,52 dB |

No se han publicado otros resultados de benchmarks en la informacion disponible.

Datos de eficiencia reportados: 307,6 ms para 10 s de audio en MacBook Air M4 CPU (32,5x tiempo real); diferencia maxima PyTorch vs ONNX de 2,38e-07.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabida en GPU consumer: irrelevante; no necesita GPU.
- Opciones de despliegue: ONNX Runtime CPU con NumPy + SciPy (modo documentado); CLI mediante `shunya_hd.py` y API Python `ShunyaHD`.
- Latencia y throughput reportados: 307,6 ms por cada 10 s de audio en MacBook Air M4 CPU (32,5x tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada→Salida | Licencia | Ejecucion CPU |
|---|---|---|---|---|
| ShunyaHD-v1 | 1.260.034 | 4/8/12 kHz → 24 kHz | Apache 2.0 | Si (ONNX Runtime + NumPy) |
| Alternativas de superresolucion de audio | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion limitada a datos derivados de AI4Bharat Rasa (hindi y marathi); el rendimiento sobre otros dominios o lenguas no esta documentado.
- Recomendado evaluar sobre el idioma y el tipo de grabacion concreto antes de llevarlo a produccion.
- No se documentan sesgos especificos, pero un modelo entrenado sobre un corpus restringido puede generalizar peor en acentos o condiciones acusticas alejadas del dominio de entrenamiento.
- Riesgo de artefactos: la reconstruccion de bandas altas es generativa y puede introducir artefactos espectrales.
- Aunque la licencia es Apache 2.0, no hay garantia ni soporte documentado del autor.
- No se documentan protocolos de evaluacion subjetivos (MOS) ni comparativas frente a otros modelos de superresolucion.
- Tamanos de entrada distintos a 4, 6, 8 o 12 kHz no estan cubiertos explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/ShUnYA200/ShunyaHD-v1
- Repositorio Shunya-Suite: https://github.com/Shunya2003/Shunya-Suite
