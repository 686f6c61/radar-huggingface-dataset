# OpensourceWTF/Hy4-flash-exl3

## Resumen

Hy4-flash-exl3 es un repositorio de cuantizaciones EXL3 del modelo Hy4-flash de Tencent, publicado por el usuario OpensourceWTF. Las cuantizaciones emplean el codebook MCG y estaban disponibles en cuatro tamanos: 2,08, 2,25, 3,08 y 4,08 bits por peso. El modelo base, tencent/Hy4-flash, es un modelo de generacion de texto desarrollado por Tencent, del que esta ficha no dispone de detalles arquitectonicos adicionales mas alla de los indicados en la informacion proporcionada.

El repositorio tiene relevancia unicamente como artefacto de cuantizacion: no introduce un modelo nuevo, sino una conversion del modelo base a un formato de pesos de baja precision para inferencia eficiente con la libreria exllamav3. La model card indica explicitamente que el repositorio esta retirado ("retired") y que sus ramas han sido eliminadas, por lo que ya no contiene los pesos que originalmente albergaba.

Para uso practico, el autor redirige a dos alternativas: OpensourceWTF/Hy4-Flash-streaming-repack-exl3 (cuantizaciones de turboderp reempaquetadas para mlx-serve, una rama por tamano) y turboderp/Hy4-flash-exl3 (cuantizaciones EXL3 para exllamav3). El modelo base esta sujeto a la licencia Tencent Hy License, Version 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy4-flash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook MCG a 2,08, 2,25, 3,08 y 4,08 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (tencent-hy-license) |
| Formato de pesos | EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base tencent/Hy4-flash en la informacion proporcionada. El repositorio documenta unicamente el proceso de cuantizacion: conversion de los pesos del modelo base a formato EXL3 mediante el codebook MCG, con cuatro niveles de precision (2,08, 2,25, 3,08 y 4,08 bits por peso). No se detallan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

La unica innovacion tecnica documentada es el propio esquema de cuantizacion EXL3, orientado a reducir el peso en memoria y acelerar la inferencia en GPUs de consumo mediante la libreria exllamav3. El repositorio esta marcado como retirado y sus ramas eliminadas, por lo que los pesos cuantizados ya no estan accesibles desde este identificador.

## Capacidades

- Generacion de texto: heredadas del modelo base tencent/Hy4-flash, sin detalle disponible en la informacion proporcionada.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones EXL3 a 3,08 y 4,08 bits por peso permiten ejecutar el modelo base en GPUs con VRAM limitada mediante exllamav3, reduciendo el espacio ocupado frente a los pesos en precision completa.
- Despliegue de maxima compresion: las variantes a 2,08 y 2,25 bits por peso estan pensadas para entornos con restricciones severas de memoria, a costa de una mayor perdida de calidad respecto a los pesos originales.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad del modelo base a distintos niveles de bits por peso antes de elegir una variante para produccion.
- Prototipado rapido con exllamav3: integracion en pipelines de generacion de texto que ya utilizan esta libreria, sin necesidad de convertir pesos manualmente.
- Migracion a mlx-serve: el autor redirige a Hy4-Flash-streaming-repack-exl3 para entornos Apple Silicon, con una rama por tamano de cuantizacion.
- Referencia de empaquetado: el repositorio sirve como ejemplo de como se estructuran las cuantizaciones EXL3 con codebook MCG para el modelo base de Tencent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el numero de parametros del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin los datos de tamano del modelo base.
- Opciones de despliegue: exllamav3 (formato nativo de este repositorio); mlx-serve mediante el repack OpensourceWTF/Hy4-Flash-streaming-repack-exl3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| OpensourceWTF/Hy4-flash-exl3 | no disponible | no disponible | EXL3 | Tencent Hy License 1.0 | Retirado, ramas eliminadas |
| turboderp/Hy4-flash-exl3 | no disponible | no disponible | EXL3 | Tencent Hy License 1.0 | Disponible |
| OpensourceWTF/Hy4-Flash-streaming-repack-exl3 | no disponible | no disponible | EXL3 reempaquetado para mlx-serve | Tencent Hy License 1.0 | Disponible |

## Limitaciones y advertencias

- Repositorio retirado: la model card confirma que el repositorio esta retirado y que sus ramas han sido eliminadas, por lo que los pesos no estan disponibles desde este identificador.
- Perdida de calidad por cuantizacion: las variantes a 2,08 y 2,25 bits por peso implican una degradacion notable respecto a los pesos originales; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Restricciones de licencia: el modelo base se distribuye bajo la Tencent Hy License, Version 1.0, que puede imponer condiciones adicionales para uso comercial; es necesario revisar el archivo LICENSE antes de desplegarlo en produccion.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingue del modelo base.
- Sesgos y alucinaciones: no documentados en la informacion proporcionada; se heredan los del modelo base tencent/Hy4-flash.
- Dependencia de la libreria exllamav3: el formato EXL3 requiere esta libreria para la inferencia, lo que limita la portabilidad a otros motores de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Hy4-flash-exl3
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantizaciones para mlx-serve: https://huggingface.co/OpensourceWTF/Hy4-Flash-streaming-repack-exl3
- Cuantizaciones EXL3 para exllamav3: https://huggingface.co/turboderp/Hy4-flash-exl3
