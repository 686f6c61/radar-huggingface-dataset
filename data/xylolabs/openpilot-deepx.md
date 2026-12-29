# Xylolabs/openpilot-DEEPX

## Resumen

openpilot-DEEPX es un repositorio de builds cuantizados en INT8 (formato DXNN v9) de los modelos de conduccion y monitorizacion del conductor de commaai/openpilot, adaptados para su ejecucion en NPUs DEEPX DX-M1. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX ni a Comma.ai, y cubre las versiones de openpilot desde v0.8.0 hasta Scarab y Super Leicht 2, con 71 archivos repartidos en 63 carpetas identificadas por nombre en clave.

El paquete resuelve un problema de despliegue concreto: permitir que los modelos de openpilot se ejecuten en aceleradores de borde DEEPX DX-M1 con precision INT8 y sin necesidad de reexportar desde los pesos originales. Ademas del modelo de conduccion (que estima trayectoria y velocidad a partir de imagenes de camara), incluye modelos de monitorizacion del conductor (DM), como la version Super Leicht 2.

Es relevante ahora porque la comunidad ha empezado a portar el stack de conduccion asistida de openpilot a NPUs especializados de bajo consumo, y este es uno de los primeros repositorios publicados con artefactos listos para ejecutar, benchmarks medidos y una advertencia explicita sobre un error conocido en la salida de velocidad de las builds de conduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision de extremo a extremo exportado a DXNN v9; arquitectura base de openpilot no detallada en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 (DXNN v9), variantes Int8x2, IQR-300, EMA-300 y MinMax-300 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (artefactos propietarios de DEEPX DX-M1); tamano del repositorio 1,9 GB |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna de los modelos (capas, atencion, numero de parametros o datos de entrenamiento). Los artefactos son exportaciones cuantizadas a INT8 en formato DXNN v9 de los modelos originales de commaai/openpilot, realizadas con scripts de exportacion para DX-M1 firmados por Jiyong Youn (hletrd) y Xylolabs Inc. La cuantizacion emplea distintas estrategias segun el archivo: IQR-300, EMA-300 y MinMax-300, ademas de builds Int8x2 de dos partes.

El repositorio organiza los artefactos en 71 archivos y 63 carpetas por nombre en clave de version (por ejemplo, Scarab, Springbock, Smoked Cheddar, Cheddar, Fairy Tale, Light-speed 2, MD v3, Mountain Dew, Cinque v3 y Super Leicht 2). La model card indica que Scarab, Crumbly Cheddar y Springbock comparten un mismo archivo INT8 de dos partes, y que Cheddar y Fairy Tale comparten otro, recomendando usar estas builds en lugar de los archivos MinMax-300. El 26 de diciembre de 2026 se reemplazaron Cheddar y Fairy Tale: el error de velocidad en cuatro trayectos finales bajo de 1,01 a 0,46 m/s, con un aumento del 17 % del error de accion en uno de ellos.

## Capacidades

- Conduccion asistida de extremo a extremo: los modelos de conduccion estiman trayectoria y velocidad a partir de la entrada de camara, siguiendo el pipeline de openpilot.
- Monitorizacion del conductor (DM): deteccion del estado del conductor mediante el modelo Super Leicht 2 (builds EMA-300).
- Inferencia cuantizada en INT8 sobre NPU DEEPX DX-M1, con ejecucion FK a traves de `dx-open-runtime` y DX-RT.
- Compatibilidad con el runtime de codigo abierto `dx-openpilot` de Xylolabs.
- Soporte de multiples versiones de openpilot (v0.8.0 a Scarab y Super Leicht 2), lo que permite alinear el modelo con la version del software de conduccion desplegada.
- No se han documentado capacidades de tool calling, agentes, razonamiento multi-paso, multilingue ni procesamiento de texto.

## Casos de uso

- Investigacion en conduccion asistida sobre hardware de borde: ejecutar los modelos de openpilot en un DX-M1 M.2 con consumo reducido para experimentar con la salida de trayectoria y velocidad sin depender de GPU.
- Prototipos de monitorizacion del conductor en vehiculos o simuladores: desplegar `dmonitoring_super-leicht-2_ema300.dxnn` para detectar distraccion o fatiga del conductor en tiempo real.
- Integracion con `dx-openpilot`: usar el runtime de Xylolabs para conectar estos artefactos con el pipeline de openpilot y evaluar el rendimiento conjunto.
- Comparativa de estrategias de cuantizacion: repositorio util para analizar el impacto de IQR-300, EMA-300, MinMax-300 e Int8x2 en el error de velocidad y de accion.
- Despliegue de bajo consumo en plataformas embebidas: el DX-M1 M.2 permite ejecutar el modelo de conduccion a mas de 100 FPS con un NPU que ocupa 5-8 ms por inferencia, adecuado para sistemas con restricciones termicas o energeticas.
- Replicacion y auditoria comunitaria: los benchmarks y el changelog permiten a otros equipos reproducir las mediciones y verificar el efecto de los cambios de cuantizacion.

## Benchmarks y rendimiento

Mediciones del autor en una tarjeta M.2 DX-M1 con un AMD Ryzen 5 9600X (condiciones detalladas en `BENCHMARKS.md`):

| Modelo | Tarea | DXNN | DX-RT FPS | dx-open-runtime FPS | NPU (ms) | EV6 Cosine |
|---|---|---|---:|---:|---:|---:|
| Crumbly Cheddar (= Springbock, Scarab), error de velocidad hasta 7,2 m/s | Driving | INT8, dos partes | - | 105,54 | 7,662 | 0,999410 |
| Smoked Cheddar, error de velocidad hasta 7,2 m/s | Driving | INT8, dos partes | - | 105,66 | 7,665 | 0,999417 |
| Cheddar (= Fairy Tale), error de velocidad hasta 4,6 m/s | Driving | INT8, dos partes | - | 105,46 | 7,693 | 0,999450 |
| v0.11.2, error de velocidad hasta 8,4 m/s (= Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3) | Driving | INT8, dos partes | - | 134,07 | 5,685 | 0,996608 |
| Super Leicht 2 (ultima DM) | Driver monitoring | EMA-300 | 76,76 | 98,46 | 1,31 | 0,991424 |

No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (tarjeta M.2) es el unico acelerador documentado; los artefactos DXNN v9 no se ejecutan en GPU generica.
- CPU de acompanamiento en las mediciones: AMD Ryzen 5 9600X.
- VRAM: no disponible; el despliegue se realiza en memoria del NPU, no en VRAM de GPU.
- GPU consumer: no procede; el formato DXNN es especifico del NPU DEEPX.
- Opciones de despliegue: `dx-open-runtime` (runtime de Xylolabs), DX-RT y el proyecto `dx-openpilot`; la libreria declarada en el repositorio es `dxrt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 105-134 FPS y 5,7-7,7 ms de NPU en los modelos de conduccion; 76,8-98,5 FPS y 1,31 ms de NPU en el modelo de monitorizacion del conductor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros repositorios de builds DXNN para DX-M1 ni comparaciones con alternativas como los modelos originales de openpilot ejecutados en GPU.

## Limitaciones y advertencias

- Problema conocido (2026-12-24): la salida de velocidad de las builds de conduccion no es fiable. El error llega a 8,4 m/s con v0.11.2, 7,2 m/s con Springbock y Smoked Cheddar, 4,6 m/s con Cheddar y 15 m/s con los archivos MinMax-300. La similitud coseno EV6 enmascara el error, por lo que una metrica alta no garantiza correccion en velocidad.
- Se recomienda evitar los archivos MinMax-300 y usar las builds IQR-300 de dos partes.
- Las builds Cheddar y Fairy Tale se sustituyeron el 26 de diciembre de 2026; descargas anteriores pueden estar desactualizadas.
- Compatibilidad limitada a NPUs DEEPX DX-M1 y al formato DXNN v9: no se puede ejecutar en GPU, CPU ni otros NPU sin reexportar.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd. ni, segun la model card, por Comma.ai mas alla de la licencia MIT de los modelos originales.
- Modelos de vision especializados en conduccion y monitorizacion del conductor; no son modelos de lenguaje ni soportan tareas genericas de texto.
- Uso en produccion: dada la magnitud del error de velocidad documentado, las builds de conduccion no deberian emplearse en sistemas de control de vehiculo real sin validacion adicional.
- Licencia MIT para los modelos originales de Comma.ai y para los scripts de exportacion (Copyright 2026 Jiyong Youn y Xylolabs Inc.); no se detallan restricciones adicionales de DEEPX sobre el formato DXNN.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-DEEPX
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-deepx/
- Repositorio de modelos originales: https://github.com/commaai/openpilot
- Runtime dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- Repositorio relacionado de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks y condiciones: `BENCHMARKS.md` (incluido en el repositorio de Hugging Face)
