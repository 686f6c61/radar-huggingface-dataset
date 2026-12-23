# zhouxzh/Ascend310B-Models

## Resumen

`zhouxzh/Ascend310B-Models` no es un unico modelo, sino un repositorio de 48 GB que agrupa el material didactico de un curso sobre el acelerador Ascend 310B de Huawei: 612 ficheros de pesos y configuraciones organizados en nueve casos de uso (reconocimiento de asistencia, seguimiento de objetivos, piano electronico, reconocimiento de palma, analizador de datos, coche inteligente, album inteligente, reconocimiento de gestos y chatbot) mas directorios de experimentos. El autor, zhouxzh, lo mantiene como complemento del curso online 310b.cn y del repositorio de ejemplos en GitHub.

El interes practico esta en que ofrece los mismos modelos en varios formatos de despliegue: ONNX para practicar conversiones con ATC, y ficheros `.om` ya compilados para dos perfiles de memoria del chip (8T y 20T). Tambien incluye algunos pesos en safetensors, principalmente en el caso 9 (chatbot), donde se distribuyen modelos de lenguaje como TinyLlama en variante 20T.

Es relevante ahora porque documenta un flujo completo de despliegue en el borde (edge) sobre Ascend 310B, con verificacion por SHA-256, scripts de descarga selectiva y una indexacion por contenido que permite bajar solo los ficheros necesarios. No es un modelo generativo unico con arquitectura publicada, sino una coleccion heterogenea de modelos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion de modelos heterogeneos: vision, deteccion, seguimiento, LLM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuyen artefactos ONNX, `.om` (8T y 20T) y algunos safetensors |
| Idiomas soportados | zh (chino) |
| Licencia | other (cada modelo mantiene la licencia de su autor original; algunos solo permiten investigacion no comercial) |
| Formato de pesos | ONNX, OM (Ascend), safetensors, TFLite, PaddlePaddle, MindSpore |
| Tamano del repositorio | 48,0 GB |
| Libreria | mindspore |
| Descargas / likes | 148 / 0 |

## Arquitectura y entrenamiento

No hay una arquitectura unica: el repositorio recopila modelos de distintos origenes y familias, cada uno con su propia arquitectura. Los casos 1 a 8 son predominantemente modelos de vision por computador (deteccion, seguimiento, reconocimiento de palma, gestos, clasificacion), mientras que el caso 9 incorpora modelos de lenguaje (se menciona TinyLlama en la variante 20T) con pesos en safetensors y tokenizadores asociados.

No se documentan datos de entrenamiento, numero de tokens, composicion de datasets ni procesos de RLHF/DPO. La aportacion tecnica no es de entrenamiento sino de empaquetado y despliegue: conversion a `.om` mediante ATC para dos perfiles de memoria (8T y 20T), verificacion de integridad por SHA-256, un indice de experimentos deduplicado por contenido (312 ficheros en rutas originales y 300 en directorios `experiments/`) y scripts de descarga selectiva por grupo, formato y tier.

## Capacidades

- Vision por computador: deteccion de objetivos, seguimiento, reconocimiento de palma, reconocimiento de gestos en tiempo real y clasificacion en album de fotos.
- Modelos de lenguaje en el caso 9: generacion de texto y conversacion basica con modelos tipo TinyLlama; se distribuyen tokenizadores junto a los pesos.
- Procesamiento de senal: el caso 5 incluye un modelo de espectro Hantek y una extension TorchSig YOLO11s.
- Despliegue en Ascend 310B: artefactos `.om` listos para ejecutar en 8T o 20T, y ONNX para practicar conversiones ATC.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino (`zh`) segun los metadatos.
- Capacidades especiales: modo thinking, vision o audio no documentadas de forma general; la vision aplica solo a los casos de imagen.

## Casos de uso

- Control de asistencia: el caso 1 incluye modelos de reconocimiento facial para un sistema de fichaje; se ejecuta localmente en el Ascend 310B sin enviar imagenes a la nube.
- Seguimiento de objetivos en video: el caso 2 aporta 20 modelos ONNX y `.om` para pipelines de deteccion y tracking en tiempo real sobre camaras de vigilancia o robotica.
- Reconocimiento de palma: el caso 4 (55 ONNX y 50/55 `.om`) sirve para acceso biometrico sin contacto, con un modelo de investigacion adicional para juicio de palma en 8T.
- Chatbot local en el borde: el caso 9 permite desplegar un asistente conversacional en chino sobre el chip, con TinyLlama en 20T y tokenizador incluido.
- Album inteligente: el caso 7 (5 ONNX y 5 `.om`) se usa para clasificacion y etiquetado automatico de fotos en dispositivos con recursos limitados.
- Reconocimiento de gestos: el caso 8 (4 ONNX y 4 `.om`) habilita interfaces sin contacto en quioscos o paneles interactivos.
- Analisis de espectro: el caso 5 incorpora el modelo Hantek y el YOLO11s de TorchSig para clasificacion de senales de radiofrecuencia.
- Docencia y practica de ATC: los ONNX del repositorio permiten entrenar el flujo de conversion a `.om` sin depender de modelos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de precision, latencia ni throughput; solo cifras de conteo de ficheros y tamanos por caso.

## Requisitos de hardware

- VRAM estimada: no disponible para el conjunto; depende de cada modelo. El caso 9 ocupa 24.181,3 MB con ficheros de apoyo, y el caso 4 unos 3.606,2 MB.
- GPU recomendadas: no aplica directamente; el destino es el acelerador Ascend 310B con perfiles de 8T y 20T de memoria.
- Cabe en GPU de consumo: no disponible; los artefactos estan orientados a Ascend, aunque los ONNX pueden ejecutarse en otras plataformas con ONNX Runtime.
- Opciones de despliegue: ejecucion nativa de `.om` en Ascend 310B, conversion ATC desde ONNX, y uso de ONNX Runtime para los ficheros ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El README advierte que los conteos de ficheros no indican si un modelo ha sido validado en placa.

## Comparativa con modelos similares

| Aspecto | Ascend310B-Models | Repositorio de modelos ONNX genericos | Coleccion de modelos TinyLlama |
|---|---|---|---|
| Tipo | Coleccion didactica para Ascend 310B | Conjunto de modelos convertidos | LLM pequeno |
| Formatos | ONNX, OM (8T/20T), safetensors | ONNX | safetensors, GGUF |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | other (por modelo) | variable | Apache 2.0 (TinyLlama) |
| Validacion en hardware | parcial, segun el autor | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other`: cada modelo conserva la licencia de su autor original y algunos solo permiten investigacion no comercial; hay que revisar el README de cada caso antes de usar en produccion.
- El repositorio mezcla modelos de distintos origenes y calidades; el propio autor advierte que el conteo de ficheros no refleja validacion en placa.
- Los directorios `experiments/` incluyen versiones historicas, distintas precisiones y resultados marcados como `failed`; no deben usarse para reproducir las practicas del curso.
- Los modelos de lenguaje del caso 9 son pequenos (TinyLlama) y estan orientados a chino; el rendimiento en otros idiomas no esta documentado.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El despliegue esta atado al ecosistema Ascend/ATC; fuera de ese hardware solo son utilizables los ONNX.
- El tamano total (48 GB) obliga a descargas selectivas; el script fija una revision concreta y requiere Python 3.9 o superior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhouxzh/Ascend310B-Models
- Curso online: https://310b.cn/
- Repositorio de ejemplos: https://github.com/zhouxzh/Ascend310B
- Dataset complementario: https://huggingface.co/datasets/zhouxzh/Ascend310B-Datasets/tree/338d9fbd7f458b31bb1933eb292330b9aa1199b3
- Caso 5 (README): https://huggingface.co/zhouxzh/Ascend310B-Models/blob/main/case5/README.md
- Caso 4, experimentos: https://huggingface.co/zhouxzh/Ascend310B-Models/blob/main/case4/experiments/README.md
- Caso 9, experimentos: https://huggingface.co/zhouxzh/Ascend310B-Models/blob/main/case9/experiments/README.md
