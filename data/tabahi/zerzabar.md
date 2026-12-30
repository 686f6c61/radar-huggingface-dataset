# Tabahi/ZerZabar

## Resumen

ZerZabar es un conjunto de modelos de grafema-a-fonema (G2P, grapheme-to-phoneme) desarrollado por Tabahi para la librería del mismo nombre (`pip install ZerZabar`). Su función es convertir texto escrito en transcripción fonética IPA, una tarea básica para síntesis de voz (TTS), reconocimiento de voz (ASR) y herramientas de pronunciación. La propuesta se organiza en un modelo Transformer de caracteres pequeño por grupo de escritura, más un modelo específico para idiomas sin grupo y un modelo de respaldo, cubriendo 253 idiomas en total.

La relevancia del proyecto reside en su cobertura y en su arquitectura híbrida léxico-red: cada archivo de modelo incluye además el léxico de pronunciación de su grupo, que se consulta antes de invocar la red neuronal. Esto permite resolver palabras frecuentes con una búsqueda directa y delegar en el Transformer únicamente los casos no cubiertos, incluidas palabras desconocidas o deletreadas. El repositorio de Hugging Face ocupa 1,3 GB y los pesos se almacenan en float16, ejecutándose en float32.

El proyecto está publicado bajo licencia GPL-3.0 y no declara pipeline estándar de Hugging Face ni metadatos de idioma en la ficha del Hub, sino una librería propia (`zerzabar`). La información disponible no detalla el número exacto de parámetros de cada modelo, la longitud de contexto ni los datos de entrenamiento, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de caracteres (uno por grupo de escritura, uno para idiomas sin grupo y uno de respaldo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se almacenan en float16 y se ejecutan en float32 |
| Idiomas soportados | 253 idiomas repartidos en grupos: abjad, brahmic, cjk, cirílico, japonés, latino, otras alfabéticas, tailandés-khmer, vietnamita y respaldo (cualquier otro idioma de forma aproximada) |
| Licencia | GPL-3.0 (código y pesos); los léxicos embebidos conservan la licencia de sus fuentes, listada en `DICT_LICENSES.tsv` |
| Formato de pesos | archivos `.pt` (PyTorch), con manifiesto `manifest.json` descargado por la librería |

## Arquitectura y entrenamiento

ZerZabar emplea un Transformer de caracteres pequeño por grupo de escritura. Los grupos documentados son abjad (con una variante específica para árabe), brahmic, cjk, cirílico (con variante específica para ruso), japonés, latino (con variante específica para inglés), otras alfabéticas, tailandés-khmer, vietnamita y un modelo de respaldo que cubre cualquier otro idioma de forma aproximada. Cada archivo de modelo incorpora el léxico de pronunciación de su grupo: la librería consulta primero ese léxico y solo recurre a la red neuronal cuando la palabra no está presente, devolviendo en la respuesta el origen de cada palabra (`lexicon` o `spelled`).

La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO; tampoco detalla innovaciones como decodificación especulativa. Sí se indica que los pesos se almacenan en float16 y se ejecutan en float32, y que ciertos datos de entrenamiento con licencia exclusivamente GPL (KaamelDict, persa) se usaron para entrenar pero se excluyeron de los léxicos distribuidos. Las fuentes con licencia no comercial o sin redistribución no se emplearon.

## Capacidades

- Conversión de grafema a fonema en notación IPA para 253 idiomas, con segmentación por palabras y salida de fonemas, estrés y número de palabra.
- Fonemización de idiomas con escrituras diversas: latina, cirílica, árabe, brahmic, CJK (chino mandarín y cantonés), japonés, tailandés, vietnamita, entre otras.
- Manejo de tonos en idiomas tonales: chino, vietnamita y tailandés devuelven marcas de tono en la transcripción IPA.
- Resolución híbrida léxico-red: consulta de léxico por grupo antes de la inferencia neuronal, con indicación del origen de cada palabra.
- Soporte de palabras deletreadas (por ejemplo, siglas como «NHS») mediante la ruta `spelled`.
- API de Python con métodos `phonemize` e `ipa`, con descarga bajo demanda de `manifest.json` y de cada modelo en su primer uso.
- No se documentan capacidades de generación de texto libre, razonamiento, código, visión, audio, tool calling ni agentes; el modelo está especializado exclusivamente en G2P.

## Casos de uso

- Síntesis de voz (TTS) multilingüe: el modelo convierte el texto de entrada en IPA antes de pasarlo al modelo acústico, cubriendo 253 idiomas con una sola librería y evitando mantener un fonemizador distinto por idioma.
- Reconocimiento de voz (ASR) con léxico fonético: la salida IPA y la segmentación por palabras permiten construir léxicos de pronunciación para decodificadores o para alineamiento forzado en pipelines de ASR.
- Herramientas de aprendizaje de idiomas: la API devuelve la transcripción IPA por palabra y el índice de estrés, lo que permite mostrar la pronunciación de cada término en aplicaciones de estudio de idiomas.
- Normalización de pronunciación en sistemas de lectura en voz alta: el orden léxico-red resuelve palabras frecuentes de forma determinista y delega las desconocidas en la red, reduciendo errores en nombres propios y neologismos.
- Investigación lingüística comparada: al agrupar los modelos por sistema de escritura y exponer fonemas, estrés y tono, facilita experimentos de fonología comparada entre idiomas del mismo grupo.
- Localización de contenidos de audio: para doblaje o audiolibros en mercados con escrituras no latinas (árabe, hindi, chino, japonés, tailandés), el modelo cubre la etapa de fonemización sin depender de servicios externos.
- Integración en pipelines de accesibilidad: generación de guías de pronunciación para lectores de pantalla y subtitulado fonético en aplicaciones educativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 1,3 GB, pero los modelos se descargan individualmente bajo demanda, por lo que la huella en disco y en memoria depende del grupo de idiomas utilizado.
- Al ser Transformers de caracteres pequeños con pesos en float16 ejecutados en float32, la inferencia cabe previsiblemente en GPU de consumo (no se dispone de cifras exactas de VRAM por modelo).
- No se documentan GPU recomendadas ni requisitos mínimos específicos (A100, H100, RTX 4090 u otras); dato no disponible.
- Opciones de despliegue: la librería oficial `zerzabar` en Python (PyTorch), con descarga de modelos desde Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Cobertura de idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZerZabar | Transformer de caracteres por grupo + léxico embebido | 253 idiomas | GPL-3.0 (léxicos con licencias de sus fuentes) | Hugging Face + `pip install ZerZabar` |
| eSpeak NG | Reglas fonéticas y motores por idioma | Más de 100 idiomas | GPL-3.0 | Código abierto |
| Phonemizer / espeak-ng bindings | Envoltorio sobre eSpeak y otros motores | Amplia, dependiente del backend | GPL-3.0 | Paquete Python |
| ByT5 / G2P neuronales específicos | Transformer de caracteres entrenado por idioma o conjunto | Variable según el modelo | Variable | Hugging Face |

Los datos concretos de parámetros, contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada, por lo que no se ofrece una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia GPL-3.0 impone obligaciones copyleft sobre el código y los pesos; para uso comercial en productos propietarios debe revisarse la compatibilidad legal.
- Los léxicos embebidos mantienen las licencias de sus fuentes, detalladas en `DICT_LICENSES.tsv` y `NOTICE.md`; no todas las condiciones pueden coincidir con la GPL-3.0.
- El modelo de respaldo cubre «cualquier otro idioma aproximadamente», lo que implica menor precisión en idiomas no incluidos en los grupos principales.
- No se han publicado métricas de precisión (por ejemplo, tasa de error fonético) ni benchmarks; no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- La ficha del Hub no declara pipeline estándar ni metadatos de idioma, y la librería es propia (`zerzabar`), lo que limita la integración directa con ecosistemas estándar de Hugging Face (transformers, pipelines).
- No se dispone de información sobre sesgos, tasas de alucinación o comportamiento en palabras fuera de vocabulario más allá de la ruta `spelled`.
- El tamaño de contexto y el número de parámetros no están documentados, lo que dificulta estimar costes de despliegue y latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabahi/ZerZabar
- Repositorio del proyecto: https://github.com/tabahi/zerzabar
- Paquete de Python: `pip install ZerZabar`
