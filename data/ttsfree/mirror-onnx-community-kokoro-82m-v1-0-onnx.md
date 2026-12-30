# ttsfree/mirror-onnx-community-kokoro-82m-v1.0-onnx

## Resumen

Este repositorio es un espejo sin modificaciones de los ficheros de ejecución en formato ONNX del modelo Kokoro-82M v1.0, publicados originalmente por la organizacion onnx-community a partir del modelo base hexgrad/Kokoro-82M. Lo mantiene el usuario ttsfree para que el servicio TTSFree4U (https://ttsfree4u.vercel.app) siga disponiendo de las voces si el repositorio de origen cambia de ubicacion o desaparece. No aporta pesos nuevos ni licencia adicional: los derechos siguen siendo de los autores originales bajo Apache 2.0.

Kokoro-82M es un modelo de sintesis de voz (text-to-speech) de 82 millones de parametros, pensado para generar audio hablado de calidad razonable con un coste computacional muy bajo. Esta variante ONNX incluye dos grafos: uno en precision completa (unos 325 MB) y otro cuantizado (unos 92 MB), acompanados de 54 ficheros de voz en formato binario de 522 KB cada uno, que codifican los estilos de voz disponibles para distintos idiomas e identificadores (af, am, bf, bm, ef, em, ff, hf, hm, if, im, pf, pm, zf, zm).

Su relevancia practica radica en que permite inferencia local o en servidor sin GPU dedicada, con ficheros ligeros y compatibles con runtimes ONNX y con la libreria kokoro-js. El repositorio ocupa 0,4 GB en total y solo registra 52 descargas y 0 likes en el momento de la consulta, lo que refleja su naturaleza de espejo de infraestructura y no de publicacion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal de 82M parametros (arquitectura concreta no disponible en la informacion proporcionada) |
| Parametros totales | 82 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (model.onnx, 325.532.232 bytes) y cuantizada (model_quantized.onnx, 92.361.116 bytes); esquema de cuantizacion no detallado |
| Idiomas soportados | no disponibles de forma explicita; los prefijos de voz sugieren ingles (a), britanico (b), espanol (e), frances (f), italiano (i), portugues (p) y chino (z), con voces masculinas y femeninas |
| Licencia | apache-2.0 (heredada del repositorio de origen) |
| Formato de pesos | ONNX (.onnx), tokenizer.json, tokenizer_config.json y voces en .bin |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card del espejo solo documenta los ficheros y sus sumas SHA-256 verificadas contra la revision fijada `1939ad2a8e416c0acfeecc08a694d14ef25f2231` del repositorio original onnx-community/Kokoro-82M-v1.0-ONNX. Se sabe que el modelo base es hexgrad/Kokoro-82M con 82 millones de parametros, y que la conversion a ONNX la realizo onnx-community. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. No hay datos sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si documenta el espejo es el mecanismo de control de estilo: cada fichero `voices/*.bin` ocupa 522.240 bytes y actua como vector de estilo o voz que condiciona la sintesis. Los nombres siguen el patron `<idioma><genero>_<nombre>`, por ejemplo `af_heart`, `bf_emma`, `ef_dora`, `ff_siwis`, `zf_xiaoxiao` o `zm_yunjian`. El README cita tambien modelos derivados o destilados de Kokoro-82M con licencia Apache 2.0 (Chotu-TTS v0.3, mesm-tts, kale-tts-1-nano), lo que confirma que Kokoro se usa como profesor en pipelines de destilacion, aunque esos datos pertenecen a las notas de licencia de TTSFree4U y no a este repositorio.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con seleccion de voz mediante ficheros de estilo.
- 54 voces incluidas en el repositorio, con prefijos que cubren varios idiomas y generos.
- Ejecucion en runtime ONNX, lo que permite inferencia en CPU, en navegador o en servidor sin dependencias de GPU.
- Version cuantizada de 92 MB para entornos con memoria limitada.
- Integracion con kokoro-js segun las notas de licencia del autor del espejo (mencion a kokoro-js en el texto truncado).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada, razonamiento multi-paso ni modo de pensamiento; son capacidades ajenas a un modelo TTS.

## Casos de uso

- Locucion de articulos y boletines en web: el modelo convierte texto en audio con voces seleccionables, y el grafo cuantizado de 92 MB permite generar MP3 en un servidor pequeno o incluso en el cliente mediante ONNX Runtime Web.
- Accesibilidad en aplicaciones: lectura en voz alta de contenido dinamico para usuarios con discapacidad visual, aprovechando que las voces son ficheros de 522 KB intercambiables en tiempo de ejecucion.
- Generacion de audiolibros o podcast automatizados: procesar capitulos por lotes con una voz fija (`af_heart`, `bf_emma`, etc.) para mantener consistencia de timbre en toda la obra.
- Avisos y notificaciones por voz en sistemas internos: integrar el grafo ONNX en un microservicio que reciba texto y devuelva audio, con latencia baja al no requerir GPU.
- Prototipado de asistentes conversacionales: usar Kokoro como capa TTS en pipelines de agentes LLM, emparejando la salida de texto del LLM con una voz concreta segun el personaje.
- Doblaje o localizacion ligera de contenidos: seleccionar voces por prefijo de idioma (ingles, espanol, frances, italiano, portugues, chino) para generar pistas de voz en varios idiomas a partir del mismo texto.
- Espejo de respaldo en produccion: mantener este repositorio como copia con hashes verificados para garantizar que un servicio de TTS sigue operativo si el repositorio de origen se mueve, que es exactamente el proposito declarado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 82 millones de parametros y ficheros ONNX de 325 MB (preciso) y 92 MB (cuantizado), la huella de memoria es del orden de cientos de MB; no se proporcionan cifras oficiales de pico de memoria.
- GPU recomendadas: no se especifican; el formato ONNX permite ejecucion en CPU y en GPU generica mediante ONNX Runtime.
- Cabida en GPU de consumo: por tamano (menos de 0,5 GB de pesos), cabe en cualquier GPU de consumo e incluso en CPU; no hay datos de rendimiento que lo confirmen.
- Opciones de despliegue: ONNX Runtime (Python, JS/Web, C++), kokoro-js; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS en ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kokoro-82M v1.0 ONNX (este espejo) | 82M | ONNX (FP32 y cuantizado) | Apache 2.0 | Hugging Face, 52 descargas | Espejo de onnx-community/Kokoro-82M-v1.0-ONNX |
| hexgrad/Kokoro-82M | 82M | safetensors (original) | Apache 2.0 | Hugging Face | Repositorio base del que deriva este espejo |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82M | ONNX | Apache 2.0 | Hugging Face | Origen directo de los ficheros replicados |
| mesm-tts | no disponible | no disponible | Apache 2.0 | Hugging Face | Citado en las notas de licencia como derivado/alternativa Apache 2.0 |
| kale-tts-1-nano | no disponible | no disponible | Apache 2.0 | Hugging Face | Citado en las notas de licencia; entrenado con Kokoro como profesor |

## Limitaciones y advertencias

- Es un espejo sin cambios: no hay garantia de mantenimiento ni de actualizacion si el repositorio de origen evoluciona; la revision fijada es `1939ad2a8e416c0acfeecc08a694d14ef25f2231`.
- La model card no documenta sesgos, calidad por idioma, tasas de error ni evaluaciones subjetivas de naturalidad.
- No se especifica la arquitectura ni los datos de entrenamiento, por lo que no es posible auditar el origen de los datos de voz.
- Riesgo de alucinacion o artefactos de audio: no evaluado en la informacion disponible; en modelos TTS suelen aparecer pronuciaciones erroneas en siglas y numeros.
- Los idiomas soportados no estan declarados formalmente; los prefijos de voz sugieren una cobertura multilingue, pero no se garantiza calidad uniforme.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la atribucion a los autores originales (hexgrad y onnx-community) debe mantenerse; el espejo no anade licencia propia.
- El README esta truncado en la seccion de notas de licencia, de modo que faltan detalles sobre kokoro-js y otros componentes citados.
- El repositorio tiene un historial minimo (52 descargas, 0 likes) y no cuenta con pipeline declarado en Hugging Face, lo que limita su uso como dependencia directa frente al repositorio de origen.

## Enlaces

- Repositorio de este espejo: https://huggingface.co/ttsfree/mirror-onnx-community-kokoro-82m-v1.0-onnx
- Repositorio de origen: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Servicio del autor del espejo: https://ttsfree4u.vercel.app
- Referencias de proyectos relacionados citados en el README: https://huggingface.co/KingNish/Chotu-TTS-v0.3, https://huggingface.co/mesmertech/mesm-tts, https://huggingface.co/KaleComputer/kale-tts-1-nano
- Resultados de busqueda sobre servicios TTSFree (no relacionados con este repositorio concreto): https://ttsfree.com/, https://ttsfree.net/en
