# ttsfree/mirror-empyrealworks-phonon-40m-15lang

## Resumen

Mirror no oficial del modelo de sintesis de voz empyrealworks/Phonon-40M-15lang, un sistema TTS (text-to-speech) de aproximadamente 40 millones de parametros con soporte declarado para 15 idiomas. El repositorio lo mantiene el usuario ttsfree para garantizar la disponibilidad de los ficheros que consume su aplicacion TTSFree4U, y no introduce cambios sobre el repositorio original: los pesos se distribuyen en formato GGUF con verificacion SHA-256 contra la revision fijada `2c25f699e798a27584663eefd8d1112e90b4cd02` del origen.

La relevancia practica de esta ficha es acotada: se trata de un espejo de terceros, con 0 descargas y 0 likes en el momento de la consulta, sin model card tecnica propia y sin licencia declarada. Los metadatos del Hub indican 10.305.313 parametros en el repositorio, aunque la nomenclatura del proyecto (Phonon-40M) sugiere un modelo principal de unos 40M. El repo ocupa 0,8 GB e incluye un fichero `mimi.gguf` (20,6 MB) y un subdirectorio por idioma con `config.json`, `tokenizer.json` y `flow.q8.gguf` (unos 54 MB cada uno).

El interes para desarrolladores e investigadores es limitado pero concreto: permite inspeccionar una arquitectura TTS pequena basada en un modulo de flujo cuantizado en Q8 y un codificador de audio tipo Mimi, distribuida por idiomas en carpetas independientes (ar, de, en, es, fi, fr, hi, it, ja, ko, nl, no, pl, pt, sv).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los ficheros `flow.q8.gguf` y `mimi.gguf` sugieren un modelo de flujo/generativo de audio junto a un codec neuronal tipo Mimi; el `config.json` por idioma no se detalla en la informacion disponible) |
| Parametros totales | 10.305.313 segun metadatos del Hub; la nomenclatura del proyecto indica "40M" |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (ficheros `flow.q8.gguf`); el codec `mimi.gguf` se distribuye en un unico fichero sin etiqueta de cuantizacion |
| Idiomas soportados | 15 segun el nombre del modelo: ar, de, en, es, fi, fr, hi, it, ja, ko, nl, no, pl, pt, sv (hay subdirectorio por idioma) |
| Licencia | No disponible. La model card del espejo indica "not declared on the card" y clasifica los derechos como "non-commercial / unclear" en TTSFree4U |
| Formato de pesos | GGUF (`mimi.gguf`, `flow.q8.gguf`); `config.json` y `tokenizer.json` en JSON |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF, DPO u otro tipo de ajuste. La estructura del repositorio, con un unico `flow.q8.gguf` por idioma y un `mimi.gguf` compartido, es compatible con un diseno en dos etapas propio de TTS neuronales modernos: un codec de audio (Mimi, de Moshi/Kyutai) que convierte audio en tokens discretos y un modelo de flujo condicionado por texto que genera esos tokens. Esta interpretacion es una inferencia a partir de los nombres de fichero y no esta confirmada por el autor.

Tampoco se especifica si el modelo es autoregresivo, no autoregresivo o de difusion, ni si usa decodificacion especulativa. El `config.json` por idioma ocupa entre 4,2 y 4,6 KB, lo que sugiere una configuracion de red relativamente simple, con ligeras variaciones entre idiomas (los ficheros de en, es y pt son los mas grandes, 4634 bytes).

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en los idiomas cubiertos por los subdirectorios del repositorio: arabe, aleman, ingles, espanol, fines, frances, hindi, italiano, japones, coreano, neerlandes, noruego, polaco, portugues y sueco.
- El proposito declarado en la model card es servir los ficheros de runtime a la aplicacion TTSFree4U; no se documentan capacidades adicionales.
- No hay informacion sobre control de prosodia, emociones, clonacion de voz, control de hablante o marcas de estilo.
- No hay informacion sobre soporte de tool calling, function calling, razonamiento multi-paso ni agentes (no es un modelo de lenguaje general, es un modelo de audio).
- No hay informacion sobre streaming de audio, latencia en tiempo real ni soporte de salida a frecuencias de muestreo concretas.

## Casos de uso

- Narracion de contenido multilingue: al disponer de subdirectorio y tokenizer propios por idioma, el modelo puede emplearse para generar locuciones en 15 idiomas sin depender de un modelo multilingue unico, lo que simplifica el enrutado por idioma en una aplicacion TTS.
- Generacion de audiolibros y podcasts: un modelo TTS de ~40M con pesos en Q8 (unos 54 MB por idioma) es viable para sintetizar lotes de texto en un servidor modesto, reduciendo el coste por minuto de audio frente a APIs comerciales.
- Accesibilidad web: sintetizar avisos, noticias o articulos para lectores de pantalla en una aplicacion que necesite cubrir varios idiomas europeos e indios (es, fr, de, it, pt, nl, sv, no, fi, pl, hi, ar, ja, ko, en).
- Integracion en asistentes de voz embebidos: el peso reducido (unos 54 MB por idioma mas 20,6 MB del codec) permite desplegar TTS en dispositivos con memoria limitada o en el borde de la red si se valida el runtime GGUF compatible.
- Prototipos de entrenamiento o fine-tuning de TTS: investigadores que quieran inspeccionar una arquitectura minima de flujo + codec Mimi pueden usar estos ficheros como punto de partida y comparar entre idiomas para estudiar adaptaciones por lengua.
- Evaluacion y verificacion de integridad de artefactos: al incluir SHA-256 de cada fichero, el repositorio sirve para practicar pipelines de verificacion de pesos en produccion (comprobar el hash antes de cargar un `.gguf`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. A partir del tamano de los ficheros (unos 54 MB por `flow.q8.gguf` y 20,6 MB de `mimi.gguf`), el conjunto de pesos por idioma ocupa unos 75 MB, por lo que en teoria cabe en cualquier GPU consumer moderna e incluso en CPU con memoria RAM holgada.
- GPU recomendadas: no disponibles. Por peso, una GPU con 2-4 GB de VRAM deberia ser suficiente, aunque el modelo no documenta requisitos.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y derivados (por ejemplo, servidores basados en ggml), pero no se documenta compatibilidad especifica con vLLM, Ollama, TGI ni con runtimes de TTS como F5-TTS o XTTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ttsfree/mirror-empyrealworks-phonon-40m-15lang | ~40M (10,3M segun metadatos del Hub) | No disponible | No disponible | Espejo en HF, 0 descargas | Ficheros GGUF por idioma |
| Kokoro (hexgrad/Kokoro-82M) | 82M | Texto, sin contexto declarado | Apache-2.0 | Publico en HF | Mencionado indirectamente en la model card del espejo como origen de Chotu-TTS |
| Chotu-TTS v0.3 (KingNish/Chotu-TTS-v0.3) | No disponible en la informacion | No disponible | Apache-2.0 (segun la model card del espejo) | Publico en HF | Destilado de Kokoro, citado como "fast tier" en TTSFree4U |
| XTTS v2 (Coqui) | No disponible en la informacion | Multilingue | CPML (no comercial) | Publico | Alternativa conocida de TTS multilingue, no comparada directamente |

La comparativa es incompleta porque la mayoria de los datos del modelo del espejo no estan publicados. Kokoro-82M y Chotu-TTS son los referentes mas cercanos en tamano y naturaleza (TTS ligero), pero no hay benchmarks para contrastar la calidad de Phonon-40M frente a ellos.

## Limitaciones y advertencias

- Licencia no declarada: la model card del espejo indica explicitamente "not declared on the card" y clasifica los derechos como "non-commercial / unclear". No se debe usar en produccion comercial sin aclarar la licencia con el autor original (empyrealworks).
- El espejo no es el repositorio canonico y no garantiza actualizaciones ni soporte; si el origen cambia o elimina la revision `2c25f699e798a27584663eefd8d1112e90b4cd02`, el espejo quedara desfasado.
- Sin benchmarks publicados: no se puede afirmar nada sobre calidad de sintesis, naturalidad, MOS, WER de transcripcion inversa ni cobertura real por idioma.
- Sin documentacion tecnica: se desconoce el tipo de entrada (fonemas, texto crudo, normalizacion) y el formato de salida; el uso real exige inspeccionar `config.json` y `tokenizer.json` de cada idioma.
- Riesgo de sesgo y alucinacion en TTS: no hay evaluacion publicada de sesgos de voz, cobertura de hablantes ni comportamiento ante texto fuera de dominio; en TTS esto se traduce en pronunciaciones incorrectas, omisiones o artefactos de audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que impide usar popularidad como proxy de calidad.
- El modelo no es un modelo de lenguaje: no tiene contexto conversacional ni capacidades de razonamiento; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Los idiomas cubiertos se deducen de los nombres de carpeta; no hay confirmacion de calidad ni de cobertura de variantes dialectales.

## Enlaces

- Repositorio espejo: https://huggingface.co/ttsfree/mirror-empyrealworks-phonon-40m-15lang
- Repositorio original: https://huggingface.co/empyrealworks/Phonon-40M-15lang
- Aplicacion que consume los ficheros: https://ttsfree4u.vercel.app
- Revision fijada del origen: `2c25f699e798a27584663eefd8d1112e90b4cd02` (no disponible como URL directa en la informacion proporcionada)
- Referencia citada en la model card (Chotu-TTS): https://huggingface.co/KingNish/Chotu-TTS-v0.3
