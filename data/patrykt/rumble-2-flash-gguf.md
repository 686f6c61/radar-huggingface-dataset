# PatrykT/Rumble-2-Flash-GGUF

## Resumen

Rumble-2-Flash es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Reson8 y publicado bajo licencia Apache 2.0. Esta ficha cubre la conversion no oficial a formato GGUF realizada por PatrykT para su uso con llama.cpp, pensada originalmente para Local Scribe, una aplicacion Android de transcripcion en el dispositivo. El modelo base emplea una arquitectura derivada de Qwen3-ASR, con un decodificador de aproximadamente 322 millones de parametros y un encoder de audio acoplado mediante un proyector multimodal.

La relevancia de esta publicacion radica en que permite ejecutar un modelo ASR moderno en hardware modesto, incluidos telefonos moviles, gracias a la cuantizacion Q5_K_M del decodificador y Q8_0 del encoder de audio. El repositorio incluye dos ficheros: el modelo de lenguaje cuantizado (283 MB) y el proyector y encoder de audio (214 MB), con un total aproximado de 0,5 GB. La conversion preserva la licencia original y documenta de forma transparente el proceso, incluyendo los puentes necesarios para adaptar el layout de Transformers de Qwen3-ASR al conversor de llama.cpp.

Se trata de un modelo especializado en transcripcion, no de un modelo generativo de proposito general. Su utilidad principal es la transcripcion de audio de hasta unos 30 segundos por peticion, con opciones de control sobre idioma, digitos, muletillas y modo verbatim. La ausencia de datos publicos sobre idiomas soportados y de benchmarks oficiales en la informacion disponible limita la evaluacion, aunque el autor de la conversion aporta una comparacion empirica sobre un fragmento de reunion en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-ASR (decodificador de lenguaje mas encoder de audio y proyector multimodal) |
| Parametros totales | 322.255.360 (decodificador, segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de hasta aproximadamente 30 segundos por peticion) |
| Tipos de cuantizacion | Decodificador Q5_K_M (mezcla con Q8_0 en atencion y Q6_K en ffn_down y primer/ultimo bloque); encoder y proyector Q8_0; convoluciones F16; normas y sesgos F32 |
| Idiomas soportados | no disponible (la plantilla de chat acepta un parametro `language` con nombre en ingles, por ejemplo "Polish") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Reson8/Rumble-2-Flash sigue la arquitectura de Qwen3-ASR, compuesta por un encoder de audio, un proyector multimodal que alinea las representaciones acusticas con el espacio del decodificador, y un decodificador de lenguaje de aproximadamente 322 millones de parametros. La conversion a GGUF mapea el vocabulario podado de 99.630 tokens al pre-tokenizador `qwen2` de llama.cpp, escribe las secciones rotatorias `[24, 20, 20, 0]` propias de Qwen3-ASR-0.6B y traslada el proyector `model.multi_modal_projector.linear_1/2` a `audio_tower.proj1/proj2`. No se ha reentrenado ni ajustado el modelo: solo se han convertido y cuantizado los pesos.

El proceso de conversion se realizo con llama.cpp en el commit `b9073e5483713f370755b3180d94c1f22c1ba740`, mediante tres puentes necesarios porque el conversor no lee aun el layout de Transformers de Qwen3-ASR. La cuantizacion se hizo con `llama-quantize` sin matriz de importancia, usando la mezcla Q5_K_M que AtomicChat publico para este modelo. La plantilla de chat es la de Reson8 con dos modificaciones: se preserva el texto de un turno de usuario dado como cadena para que el marcador de audio llegue al prompt, y se eliminan las etiquetas `{% generation %}` exclusivas de Transformers. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio de hasta aproximadamente 30 segundos por peticion.
- Transcripcion con control de idioma mediante el parametro `language` (nombre en ingles, por ejemplo "English" o "Polish").
- Control de digitos mediante el parametro `digits`.
- Control de muletillas mediante el parametro `filler` (por ejemplo, `filler: false` para eliminarlas).
- Modo verbatim mediante el parametro `verbatim`.
- Refinamiento de transcripciones tras la grabacion, uso previsto en la aplicacion Local Scribe.
- Integracion con llama.cpp mediante `llama-server` y el flag `--mmproj` para cargar el encoder de audio.
- Entrada de audio en formato WAV codificado en base64 dentro del mensaje de usuario.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones en el dispositivo: el modelo puede procesar fragmentos de audio de hasta 30 segundos y encadenarse para cubrir una reunion completa, con la ventaja de ejecutarse localmente en un telefono Android mediante Local Scribe y sin enviar audio a la nube.
- Notas de voz y dictado personal: integrado en una aplicacion movil, permite convertir grabaciones cortas en texto con control de muletillas y digitos, adecuado para usuarios que priorizan privacidad.
- Subtitulado de fragmentos cortos: para clips de menos de 30 segundos, el modelo genera transcripciones que pueden revisarse o refinarse posteriormente, gracias al modo verbatim y al control de idioma.
- Refinamiento de transcripciones existentes: la aplicacion Local Scribe lo ofrece como modelo experimental para pulir una transcripcion despues de grabar, aprovechando los parametros `filler` y `verbatim`.
- Procesamiento por lotes en servidor modesto: con llama.cpp y `llama-server`, se pueden encolar segmentos de audio de 30 segundos en hardware sin GPU dedicada, como demuestra la prueba del autor en un Apple M2 Pro con CPU y 4 hilos.
- Prototipado de pipelines ASR en investigacion: al ser GGUF y Apache 2.0, sirve para experimentar con cuantizacion y despliegue en entornos con recursos limitados antes de escalar a modelos mayores.
- Transcripcion multilingue experimental: el parametro `language` permite indicar el idioma, aunque la lista oficial de idiomas soportados no esta disponible y debe validarse empiricamente.

## Benchmarks y rendimiento

El autor de la conversion publica una comparacion de tasa de error de palabra (WER) sobre un fragmento de 180 segundos de una reunion en ingles en campo lejano (AMI ES2004a, 9:00-12:00), ejecutada en un Apple M2 Pro con CPU, 4 hilos, decodificacion greedy, `language: English` y `filler: false`:

| Ficheros | Microfono de mesa | Mezcla de auricular |
|---|---|---|
| Estos ficheros, fragmentos de 30 s | 23,2% | 17,6% |
| `AD-Q5_K_M` + `mmproj-Q8_0` de AtomicChat, mismos fragmentos | 23,2% | 17,6% |
| Estos ficheros, cortes en pausas de habla | 25,1% | 18,4% |
| Ficheros de AtomicChat, mismos cortes en pausas | 24,8% | 18,4% |

El autor advierte que se trata de una unica grabacion corta en ingles y no de una afirmacion general de precision; remite a la model card de Reson8 para la evaluacion propia del modelo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y al ser un modelo ASR esos benchmarks no serian directamente aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los dos ficheros GGUF en disco; en memoria, el decodificador Q5_K_M (283 MB) mas el encoder y proyector Q8_0 (214 MB), con overhead adicional de llama.cpp.
- GPU recomendadas: no se especifican; el autor valido la conversion en CPU (Apple M2 Pro, 4 hilos). Cualquier GPU con al menos 1-2 GB de VRAM libre deberia poder alojar el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090, entre otras) e incluso en telefonos Android mediante Local Scribe.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), y por extension cualquier frontend compatible con GGUF y audio multimodal; no se documentan opciones para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma sistematica; la unica referencia es la ejecucion en CPU con 4 hilos sobre fragmentos de 30 segundos, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2-Flash (esta conversion GGUF) | 322 M (decodificador) | no disponible (audio ~30 s por peticion) | GGUF | Apache 2.0 | Hugging Face (PatrykT/Rumble-2-Flash-GGUF) |
| Rumble-2-Flash (original, Reson8) | 322 M (decodificador) | no disponible | safetensors (Transformers) | Apache 2.0 | Hugging Face (Reson8/Rumble-2-Flash) |
| AtomicChat AD-Q5_K_M + mmproj-Q8_0 | misma base | no disponible | GGUF | Apache 2.0 (presumible) | Hugging Face (AtomicChat) |
| Qwen3-ASR-0.6B | ~0,6 B (referencia de arquitectura) | no disponible | safetensors | no disponible en la informacion | Hugging Face |

La comparacion se limita a variantes de la misma familia y a la arquitectura de referencia Qwen3-ASR-0.6B; no se dispone de datos de rendimiento de alternativas independientes en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: Reson8 no ha revisado ni respaldado estos ficheros; los problemas derivados de la conversion son responsabilidad del autor de la misma.
- Ventana de audio limitada: se recomienda pasar audio de hasta aproximadamente 30 segundos por peticion; fragmentos mas largos deben trocearse.
- Evaluacion empirica muy limitada: los datos de WER proceden de una unica grabacion de 180 segundos en ingles, por lo que no constituyen una garantia de precision general.
- Idiomas soportados no documentados: aunque la plantilla acepta un parametro `language`, no se publica la lista oficial de idiomas ni su calidad por idioma.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede generar texto no presente en el audio, especialmente con ruido o acentos no vistos en entrenamiento.
- Sesgos desconocidos: no se dispone de informacion sobre sesgos demograficos, acusticos o linguisticos del modelo base.
- Dependencia de llama.cpp: requiere una version concreta o posterior a la del commit indicado para cargar correctamente el encoder de audio y la plantilla de chat.
- Licencia Apache 2.0: permite uso comercial, pero los derechos del modelo pertenecen a Reson8 y debe conservarse el aviso de licencia incluido en el repositorio.
- Sin datos de entrenamiento: se desconoce el volumen de tokens, la composicion del dataset y si hubo RLHF o DPO, lo que dificulta evaluar coberturas y sesgos.
- No apto para tareas generativas generales: es un modelo ASR especializado; no debe emplearse para razonamiento, codigo o agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/PatrykT/Rumble-2-Flash-GGUF
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit del conversor: https://github.com/ggml-org/llama.cpp/commit/b9073e5483713f370755b3180d94c1f22c1ba740
- Aplicacion Local Scribe: no disponible en la informacion proporcionada
- Ficheros de AtomicChat: no disponible en la informacion proporcionada
- Paper o blog de Reson8: no disponible en la informacion proporcionada
