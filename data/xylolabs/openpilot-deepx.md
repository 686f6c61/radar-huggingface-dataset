# Xylolabs/openpilot-DEEPX

## Resumen

openpilot-DEEPX es un paquete de modelos convertidos a formato DXNN v9 (INT8) para las NPU DEEPX DX-M1, derivados de los modelos de conduccion y monitorizacion del conductor de commaai/openpilot. Lo publica Xylolabs y abarca las versiones de openpilot desde v0.8.0 hasta Scarab y Super Leicht 2, con 71 ficheros distribuidos en 63 carpetas identificadas por nombre en clave. Su proposito es permitir la ejecucion de los modelos de openpilot sobre aceleradores NPU de bajo consumo en lugar de GPU.

La relevancia actual radica en que lleva modelos de asistencia a la conduccion a hardware edge: las mediciones publicadas por el autor con una tarjeta DX-M1 M.2 y un AMD Ryzen 5 9600X alcanzan 105-134 FPS en el modelo de conduccion y 76-98 FPS en el de monitorizacion del conductor, con latencias NPU de 5,7-7,7 ms y 1,31 ms respectivamente. El repo ocupa 1,9 GB y la licencia es MIT.

El autor publica una advertencia importante: en las builds de conduccion la salida de velocidad presenta errores de hasta 8,4 m/s (v0.11.2), 7,2 m/s (Springbock y Smoked Cheddar), 4,6 m/s (Cheddar) y 15 m/s (ficheros MinMax-300), por lo que recomienda no fiarse de esa salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (exportacion DXNN v9 de los modelos de commaai/openpilot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (variantes two-part, int8x2, EMA-300, iqr300 y MinMax-300) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (paquetes .dxnn para NPU DEEPX DX-M1); tamano de repo 1,9 GB |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de los modelos en la informacion disponible. Se trata de conversiones a DXNN v9 en INT8 de los modelos de conduccion y monitorizacion del conductor de commaai/openpilot, empaquetados para el runtime dxrt sobre NPU DEEPX DX-M1. La model card distingue variantes de compilacion: "two-part" (ficheros INT8 de dos partes), "int8x2", "EMA-300", "iqr300" y "MinMax-300". Algunos modelos comparten fichero: Scarab, Crumbly Cheddar y Springbock usan un unico INT8 de dos partes, y Cheddar y Fairy Tale comparten otro.

No se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO; el entrenamiento corresponde al proyecto upstream commaai/openpilot. Los scripts de exportacion a DX-M1 y el empaquetado son de Jiyong Youn (hletrd) y Xylolabs Inc. La model card documenta un cambio el 2026-12-26 en el que se reemplazaron Cheddar y Fairy Tale: el error de velocidad en cuatro drives finales bajo de 1,01 a 0,46 m/s, mientras que el error de accion subio un 17 % en uno de ellos.

## Capacidades

- Conduccion asistida: modelos de prediccion de trayectoria y velocidad derivados de openpilot, ejecutables sobre NPU DX-M1.
- Monitorizacion del conductor (driver monitoring): deteccion de estado del conductor en la variante Super Leicht 2.
- Inferencia en tiempo real sobre NPU edge: 105-134 FPS en conduccion y 76-98 FPS en monitorizacion segun las mediciones del autor.
- Ejecucion con el runtime dxrt y DX-RT sobre DEEPX DX-M1.
- Compatibilidad con el proyecto dx-openpilot de Xylolabs.
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento multilingue ni vision generativa: los modelos son especificos de conduccion y monitorizacion.

## Casos de uso

- Asistente de carretera sobre hardware edge: desplegar el modelo de conduccion en una placa DX-M1 M.2 integrada en un vehiculo o prototipo, aprovechando los 105-134 FPS medidos para mantener latencia por debajo de 10 ms por inferencia.
- Monitorizacion de fatiga o distraccion del conductor: usar Super Leicht 2 sobre DX-M1 con latencia NPU de 1,31 ms y 76-98 FPS, adecuado para analisis continuo de camara interior en tiempo real.
- Prototipado academico de conduccion autonoma: sustituir una GPU por una NPU de bajo consumo para ejecutar el modelo de openpilot en bancos de pruebas con Ryzen 5 9600X.
- Integracion en dx-openpilot: usar el paquete como fuente de pesos para el runtime del proyecto de Xylolabs en lugar de compilar los DXNN uno mismo.
- Reproduccion y comparacion de versiones: disponer de builds de v0.8.0 a Scarab y Super Leicht 2 en 63 carpetas permite evaluar diferencias entre versiones de openpilot sobre el mismo hardware.
- Analisis offline de drives: procesar grabaciones de camara y telemetria en un PC con NPU DX-M1 para comparar la salida del modelo con la velocidad real del vehiculo (teniendo en cuenta el error documentado de hasta 8,4-15 m/s).
- Evaluacion de cuantizacion INT8 en NPU: comparar variantes iqr300, int8x2, EMA-300 y MinMax-300 midiendo su impacto en la similitud coseno (0,991-0,999) y en el error de velocidad.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una tarjeta DX-M1 M.2 con un AMD Ryzen 5 9600X:

| Modelo | Tarea | DXNN | dx-open-runtime FPS | NPU (ms) | EV6 Cosine | Error de velocidad |
|---|---|---|---:|---:|---:|---|
| Crumbly Cheddar (= Springbock, Scarab) | Conduccion | INT8, two-part | 105,54 | 7,662 | 0,999410 | hasta 7,2 m/s |
| Smoked Cheddar | Conduccion | INT8, two-part | 105,66 | 7,665 | 0,999417 | hasta 7,2 m/s |
| Cheddar (= Fairy Tale) | Conduccion | INT8, two-part | 105,46 | 7,693 | 0,999450 | hasta 4,6 m/s |
| v0.11.2 (= Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3) | Conduccion | INT8, two-part (int8x2) | 134,07 | 5,685 | 0,996608 | hasta 8,4 m/s |
| Super Leicht 2 (ultimo DM) | Monitorizacion del conductor | EMA-300 | 76,76 DX-RT / 98,46 dx-open-runtime | 1,31 | 0,991424 | no aplica |

La columna DX-RT FPS solo tiene valor para Super Leicht 2 (76,76 FPS); para los modelos de conduccion figura como no disponible. La similitud coseno EV6 se emplea como metrica de fidelidad frente al modelo original, pero el autor advierte de que "oculta" el error de velocidad.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (tarjeta M.2), con runtime dxrt / DX-RT o dx-open-runtime.
- VRAM: no aplica en inferencia sobre NPU; no se indica memoria del sistema necesaria. El repo completo ocupa 1,9 GB, aunque cada despliegue solo requiere los ficheros .dxnn de la variante elegida.
- CPU de pruebas del autor: AMD Ryzen 5 9600X.
- No se documenta ejecucion en GPU consumer (RTX 4090, etc.) ni en A100/H100: los ficheros .dxnn son binarios para la NPU DX-M1.
- Opciones de despliegue: dxrt / DX-RT y dx-open-runtime sobre DX-M1, integrados en dx-openpilot. No se mencionan vLLM, llama.cpp, Ollama o TGI.
- Latencia: 5,685-7,693 ms por inferencia NPU en conduccion y 1,31 ms en monitorizacion del conductor.
- Throughput: 105,46-134,07 FPS en conduccion y 76,76-98,46 FPS en monitorizacion, segun variante y runtime.

## Comparativa con modelos similares

No se dispone de datos publicados para comparar con otros modelos de la misma categoria en un formato equivalente. Referencia upstream: los modelos originales de commaai/openpilot (misma arquitectura, licencia MIT), de los que esta coleccion es una conversion a DXNN v9 INT8.

| Aspecto | openpilot-DEEPX | commaai/openpilot (upstream) | Otros exports DXNN de la comunidad |
|---|---|---|---|
| Hardware objetivo | NPU DEEPX DX-M1 | GPU / dispositivo de comma | no disponible |
| Formato | DXNN v9 INT8 | PyTorch / formato propio | no disponible |
| Licencia | MIT (herencia de Comma.ai Inc. y MIT del empaquetado) | MIT | no disponible |
| Contexto y parametros | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Error de velocidad confirmado por el autor: hasta 8,4 m/s con v0.11.2, 7,2 m/s con Springbock y Smoked Cheddar, 4,6 m/s con Cheddar y 15 m/s con los ficheros MinMax-300. No hay que fiarse de la salida de velocidad en las builds de conduccion; la similitud coseno EV6 no refleja este error.
- Recomendacion expresa de usar los ficheros INT8 de dos partes (Scarab/Crumbly Cheddar/Springbock y Cheddar/Fairy Tale) y evitar los MinMax-300.
- Derivados de openpilot: heredan los riesgos de seguridad de sus funciones de asistencia a la conduccion; no se indica validacion funcional de seguridad.
- El modelo de conduccion no tiene datos publicados de arquitectura, parametros ni contexto, lo que dificulta evaluar su robustez fuera de las condiciones medidas.
- Restricciones de licencia: MIT con atribucion a Comma.ai Inc. y a Jiyong Youn / Xylolabs Inc.; permitida la reutilizacion comercial siempre que se conserve el aviso de copyright, sin garantias.
- Marcas: proyecto independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.
- Idiomas: no disponibles (los modelos son especificos de vision/conduccion, no de texto).
- Cambios recientes: Cheddar y Fairy Tale fueron reemplazados el 2026-12-26 con cambio de comportamiento medido; conviene fijar versiones del fichero descargado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-DEEPX
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-deepx/
- Upstream openpilot: https://github.com/commaai/openpilot
- Proyecto dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- Repositorio tensix-bfp-gptq (recursos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Index de benchmarks: BENCHMARKS.md dentro del repositorio de Hugging Face.
