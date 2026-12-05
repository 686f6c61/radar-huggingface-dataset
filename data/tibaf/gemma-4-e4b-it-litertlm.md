# tibaf/gemma-4-E4B-it-litertlm

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un espejo de distribucion de los ficheros oficiales de Gemma 4 en formato LiteRT-LM. El autor, tibaf, aloja copias sin modificar de `gemma-4-E4B-it.litertlm` y `gemma-4-E2B-it.litertlm` para garantizar una fuente de descarga estable a la aplicacion Memoyad, que selecciona uno u otro segun la capacidad del dispositivo movil. Los pesos originales proceden de los repositorios de litert-community (Google AI Edge) y el modelo fue desarrollado por Google DeepMind.

Gemma 4 es la cuarta generacion de la familia Gemma de modelos abiertos de Google. En este caso se distribuyen dos variantes orientadas a inferencia en dispositivo: E4B (la mayor, destinada a telefonos capaces de ejecutarla) y E2B (la ligera, para telefonos mas lentos). El formato LiteRT-LM es el runtime de Google AI Edge para ejecucion local en Android, iOS y otros entornos edge, lo que implica que estos ficheros no son pesos safetensors ni GGUF convencionales, sino artefactos empaquetados para ese runtime.

La relevancia de este repositorio es practica: ofrece integridad verificable (hashes SHA-256 y commits fijados) para despliegues en produccion de aplicaciones moviles que necesitan una fuente de descarga reproducible. No aporta innovacion tecnica propia ni datos de entrenamiento adicionales; es un canal de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers, familia Gemma 4; detalles no incluidos en la informacion) |
| Parametros totales | no disponible (variantes E4B y E2B; el numero exacto no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ficheros LiteRT-LM preempaquetados; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); no safetensors ni GGUF |

Datos adicionales del repositorio: tamano total 6,2 GB; fichero E4B de 3.659.530.240 bytes (SHA-256 `0b2a8980...bd52e0`); fichero E2B de 2.588.147.712 bytes (SHA-256 `18193810...a63c`); 143 descargas; creado el 2026-09-27 y actualizado el 2026-10-12.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de Gemma 4 ni los detalles de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO). Lo unico documentado es que se trata de la familia Gemma 4 de Google DeepMind y que los ficheros han sido convertidos al formato LiteRT-LM por la comunidad LiteRT de Google AI Edge. La model card del espejo afirma explicitamente que no se han modificado pesos, grafos ni datos del tokenizador respecto a los originales.

La innovacion relevante en este repositorio no es arquitectonica sino de empaquetado y distribucion: los artefactos `.litertlm` estan pensados para ejecucion on-device con el runtime LiteRT-LM, con verificacion de integridad mediante SHA-256 y fijacion a commits concretos de los repositorios de origen. Esto permite que una aplicacion instalada descargue siempre exactamente el mismo binario.

## Capacidades

- Generacion de texto e instrucciones conversacionales (sufijo `-it` en ambas variantes).
- Ejecucion on-device en dispositivos moviles mediante LiteRT-LM.
- Seleccion adaptativa por capacidad de dispositivo: E4B para telefonos capaces, E2B para telefonos mas lentos.
- Capacidades adicionales (codigo, matematicas, vision, tool calling, agentes, multilingueismo, modo de razonamiento) no estan documentadas en la informacion proporcionada y deben consultarse en las model cards de los repositorios de origen.

## Casos de uso

- Aplicaciones moviles con asistente integrado: Memoyad utiliza estos ficheros para ofrecer inferencia local sin depender de la nube, eligiendo E4B o E2B segun el dispositivo.
- Distribucion reproducible en produccion: el pin a commits y la verificacion SHA-256 permiten integrar la descarga en un pipeline de release con garantias de integridad.
- Funcionalidad offline: al ejecutarse on-device, el modelo permite funciones de texto en dispositivos sin conectividad o con privacidad estricta de datos.
- Prototipado rapido en Android/iOS: usar LiteRT-LM para validar experiencias de IA generativa local antes de comprometerse con una infraestructura de servidor.
- Espejo de respaldo ante caidas o cambios en los repositorios de origen: mantener una copia estable que no se vea afectada por actualizaciones upstream.
- Evaluacion de modelos Gemma 4 en edge: comparar el comportamiento de E4B frente a E2B en hardware real para decidir que variante desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia on-device: los ficheros estan disenados para el runtime LiteRT-LM en dispositivos moviles; no se especifican requisitos minimos de RAM o SoC.
- VRAM estimada: no disponible. El tamano de fichero (3,66 GB para E4B, 2,59 GB para E2B) da una cota inferior orientativa del espacio necesario en almacenamiento y memoria, pero no se confirma el consumo real en ejecucion.
- GPU recomendadas: no disponible para escritorio o servidor; el objetivo declarado es movil/edge.
- Cabe en GPU de consumo: no confirmado; el formato `.litertlm` no es directamente compatible con llama.cpp, vLLM, Ollama ni TGI.
- Opciones de despliegue: runtime LiteRT-LM (Google AI Edge). Otros backends no estan soportados por estos artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tibaf/gemma-4-E4B-it-litertlm (este repo) | no disponible (variantes E4B/E2B) | no disponible | LiteRT-LM | Apache 2.0 | Espejo sin modificar de artefactos oficiales |
| litert-community/gemma-4-E4B-it-litert-lm | no disponible | no disponible | LiteRT-LM | Apache 2.0 | Fuente original de la variante E4B |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible | no disponible | LiteRT-LM | Apache 2.0 | Fuente original de la variante E2B |
| Otras alternativas on-device (p. ej. familias Phi, Qwen o Llama en GGUF) | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo original: cualquier dato de arquitectura, entrenamiento o rendimiento debe verificarse en los repositorios de litert-community o en la documentacion de Google DeepMind.
- El autor declara no estar afiliado ni respaldado por Google; el uso de la marca Gemma queda sujeto a los terminos de Google ademas de la licencia Apache 2.0 indicada en el repositorio.
- Formato propietario de runtime: los `.litertlm` no son intercambiables con ecosistemas como llama.cpp, vLLM u Ollama, lo que limita el despliegue a LiteRT-LM.
- Idiomas soportados no documentados; riesgo de comportamiento degradado en castellano si la variante no los cubre.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.
- El repositorio puede quedar desactualizado respecto a los originales; la app fija commits concretos, por lo que no recibira mejoras automaticamente.
- La licencia Apache 2.0 se aplica al repositorio, pero conviene revisar las condiciones de uso de Gemma 4 de Google para uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tibaf/gemma-4-E4B-it-litertlm
- Fuente original E4B: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Fuente original E2B: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Aplicacion Memoyad: https://memoyad.com
- Licencia en el repositorio: https://huggingface.co/tibaf/gemma/blob/main/LICENSE
- Modelo base E4B: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base E2B: https://huggingface.co/google/gemma-4-E2B-it
