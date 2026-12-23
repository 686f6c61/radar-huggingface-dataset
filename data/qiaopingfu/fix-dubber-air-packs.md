# qiaopingfu/fix-dubber-air-packs

## Resumen

Fix-Dubber Air Packs (`qiaopingfu/fix-dubber-air-packs`) es el repositorio oficial de distribucion en Hugging Face de los paquetes de recursos del programa de escritorio Fix-Dubber Air (v1.7.1.4+), un estudio de doblaje con IA para Windows x64 orientado al idioma jemer (khmer). El nucleo del repositorio es OmniVoice, un modelo de sintesis de voz (text-to-speech) en formato ONNX cuantizado a INT8 que se ejecuta integramente en CPU, sin necesidad de GPU ni de CUDA, y que incluye un decodificador acustico (`higgs_decoder.onnx`) y un tokenizador unificado.

El modelo resuelve un caso de uso muy concreto: generar voz sintetica en jemer de forma offline en equipos de gama media, con 25 perfiles de voz predefinidos (16 femeninos, 8 masculinos y un slot de diseno de voz personalizada). El repositorio tambien empaqueta recursos auxiliares como fuentes tipograficas jemer (350+ fuentes Moul, Battambang, Kantumruy y caligraficas) y material multimedia (musica de fondo, avatares y logotipos).

Su relevancia es limitada fuera del ecosistema Fix-Dubber Air: se trata de un paquete de distribucion propietario, no de un modelo de proposito general con model card tecnica completa. La licencia es `fix-apps-proprietary`, por lo que su uso esta restringido al software del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS en ONNX con decodificador acustico `higgs_decoder`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (QINT8) |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | `fix-apps-proprietary` (etiquetada como `other`) |
| Formato de pesos | ONNX (`.onnx` + `.onnx_data`), tokenizador JSON |
| Tamano del repo | 0,9 GB (modelo OmniVoice ~680 MB + packs auxiliares) |
| Libreria | onnxruntime |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo OmniVoice en la documentacion disponible. Los ficheros indican un diseno en dos componentes ONNX: un modelo principal cuantizado (`omnivoice.qint8.onnx` de 2,08 MB mas `omnivoice.qint8.onnx_data` de 584,39 MB) y un decodificador acustico (`higgs_decoder.onnx` de 82,49 MB), acompanados de un tokenizador unificado (`tokenizer.json`, 10,89 MB) y un manifiesto (`omnivoice_manifest.json`). El nombre del decodificador sugiere la familia Higgs Audio, pero no se confirma en la informacion proporcionada.

No hay datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas. La cuantizacion INT8 y la ejecucion en CPU mediante ONNX Runtime son los unicos detalles tecnicos verificables.

## Capacidades

- Sintesis de voz (text-to-speech) offline en jemer, con soporte declarado de ingles.
- 25 perfiles de voz predefinidos: 16 femeninos (incluyendo voces infantiles, de anciana, actriz, madre), 8 masculinos (narrador, hombre mayor, amigo, nino) y un slot de diseno de voz personalizada (`omni-default`).
- Inferencia 100% en CPU con ONNX Runtime, sin GPU ni CUDA.
- Integracion con la aplicacion Fix-Dubber Air para doblaje y generacion de audio.
- Paquetes auxiliares: fuentes tipograficas jemer para subtitulos y portadas 3D, y recursos multimedia (musica de fondo, avatares, logotipos).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni modo de pensamiento.

## Casos de uso

- Doblaje de video en jemer: el modelo permite generar pistas de voz en jemer dentro de Fix-Dubber Air para sustituir audio original, con 25 perfiles para asignar voces distintas a personajes.
- Creacion de contenido para YouTube o redes en jemer: narracion de videos con voces masculinas o femeninas predefinidas sin depender de servicios en la nube.
- Localizacion de material formativo: conversion de guiones en jemer a audio para cursos, tutoriales o audiolibros en equipos sin GPU.
- Produccion de audiolibros: uso de los perfiles de narrador (`default-story-teller-man2`) y voces de personaje para lecturas dramatizadas.
- Generacion de subtitulos y portadas: los packs de fuentes jemer permiten renderizar subtitulos y portadas 3D con tipografia correcta.
- Despliegue en entornos con hardware limitado: al ejecutarse en CPU con 8 GB de RAM, es adecuado para aulas, oficinas o equipos de gama media sin tarjeta grafica.
- Prototipado de aplicaciones de accesibilidad: sintesis de voz jemer offline para lectores de pantalla o avisos en aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es 100% CPU mediante ONNX Runtime (no requiere GPU).
- RAM: minimo 8 GB, recomendado 16 GB.
- CPU: minimo dual-core x64 con AVX2; recomendado quad-core Intel i5 o Ryzen 5 o superior.
- GPU: no requerida; opcional segun la documentacion.
- Sistema operativo: Windows 10 de 64 bits (minimo), Windows 10/11 de 64 bits (recomendado).
- Despliegue: aplicacion de escritorio Fix-Dubber Air (descarga integrada desde Ajustes) o descarga manual via `huggingface_hub.snapshot_download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Ejecucion | Disponibilidad |
|---|---|---|---|---|---|
| Fix-Dubber Air Packs (OmniVoice QINT8) | TTS ONNX INT8 | jemer, ingles | propietaria (`fix-apps-proprietary`) | CPU (ONNX Runtime) | Hugging Face, integrado en Fix-Dubber Air |
| Piper TTS | TTS ONNX | multiples (incluye jemer en algunos modelos) | MIT / GPL segun modelo | CPU | Hugging Face, proyecto open source |
| Coqui XTTS v2 | TTS neuronal | 17 idiomas (no jemer confirmado) | Coqui Public Model License (no comercial) | GPU recomendada | Hugging Face, GitHub |
| Meta MMS-TTS | TTS neuronal | 1.100+ idiomas (incluye jemer) | CC-BY-NC 4.0 | CPU/GPU | Hugging Face |

La comparativa se basa en caracteristicas generales conocidas de estos modelos; no se dispone de datos de rendimiento comparativo para Fix-Dubber Air Packs.

## Limitaciones y advertencias

- Licencia propietaria (`fix-apps-proprietary`): el uso esta restringido al software Fix-Dubber Air del autor; no se permite reutilizacion comercial independiente sin autorizacion.
- Modelo orientado exclusivamente a Windows x64; no se documenta soporte para Linux ni macOS.
- Solo cubre jemer e ingles; no hay evidencia de calidad en otros idiomas.
- No se publican datos de arquitectura, entrenamiento ni benchmarks, lo que impide evaluar calidad objetiva de la sintesis.
- El repositorio mezcla el modelo con recursos auxiliares (fuentes, multimedia) de licencia no especificada individualmente; conviene revisar los terminos de cada pack.
- El autor no ha publicado informacion sobre sesgos, riesgo de alucinacion acustica ni limitaciones de contexto del tokenizador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte tecnico publico mas alla de Telegram.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qiaopingfu/fix-dubber-air-packs
- Portal oficial Fix Apps: https://fixapps-store.pages.dev
- HF Space Fix Apps Hub: https://huggingface.co/spaces/qiaopingfu/fix-apps-hub
- Telegram de soporte: https://t.me/fixappstore
