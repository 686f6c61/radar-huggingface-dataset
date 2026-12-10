# sangwan001/voice-flow-translation-mozilla-bergamot

## Resumen

Voice Flow Offline Translation Models es un espejo (mirror) de los artefactos de traduccion automatica neuronal de Mozilla Bergamot, en formato intgemm, extraidos del registro Remote Settings de Firefox Translations. No se trata de un modelo entrenado por el autor del repositorio (sangwan001), sino de una copia byte a byte de los pesos publicados por Mozilla para su motor de traduccion local en el navegador. El repositorio actua como contenedor de artefactos para un pipeline de traduccion offline orientado a la aplicacion Voice Flow.

Tecnicamente, cada direccion de idioma se compone de tres piezas: el modelo de traduccion en si (cuantizado con intgemm, pensado para inferencia en CPU), un vocabulario SentencePiece y una lista corta lexica (lexical shortlist) que acelera la decodificacion. El tamano total del repositorio es de aproximadamente 0,2 GB, lo que refleja el caracter compacto de los modelos de Bergamot, disenados para ejecutarse en el propio dispositivo sin GPU.

La relevancia de esta ficha es limitada: se trata de un mirror sin modificaciones, con cero descargas y cero likes en el momento de la consulta, y sin model card propia que documente idiomas, licencia a nivel de repositorio ni pipeline de Hugging Face. La informacion disponible procede casi integramente de la model card, que a su vez remite a la documentacion de Mozilla Translations.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de traduccion automatica neuronal (marian/Bergamot), cuantizado con intgemm |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | intgemm (enteros de 8 bits para inferencia en CPU) |
| Idiomas soportados | no disponible (la model card indica que cada direccion de idioma tiene su propio modelo, vocabulario y shortlist, pero no enumera los pares) |
| Licencia | MPL-2.0 (pesos y pipeline, segun Mozilla Translations; confirmado por un contribuidor de Mozilla en el issue #1434) |
| Formato de pesos | artefactos intgemm, vocabulario SentencePiece y shortlist lexica; hashes SHA-256 en `manifest.json` |

## Arquitectura y entrenamiento

Los modelos subyacentes son los de Mozilla Bergamot, un motor de traduccion automatica neuronal derivado del proyecto Marian y optimizado para ejecucion en CPU dentro de Firefox. La arquitectura es un transformer encoder-decoder clasico, pero el artefacto distribuido esta cuantizado con intgemm, una libreria de multiplicacion de matrices enteras que permite inferencia de baja latencia sin GPU. Cada direccion de idioma se empaqueta de forma independiente con su vocabulario SentencePiece y una lexical shortlist que restringe el espacio de busqueda durante la decodificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO; la model card no los detalla y remite al registro de Mozilla. La innovacion tecnica destacable es precisamente el despliegue: traduccion offline en el dispositivo, con cuantizacion entera y shortlists lexicas para reducir coste computacional. Este repositorio no anade cambios a los artefactos originales, solo los replica.

## Capacidades

- Traduccion automatica neuronal entre pares de idiomas (cada direccion con su propio modelo, vocabulario y shortlist).
- Inferencia offline en CPU gracias a la cuantizacion intgemm, sin dependencia de GPU.
- Ejecucion local en el dispositivo, adecuada para entornos con privacidad estricta o sin conectividad.
- Integracion en pipelines de traduccion dentro de aplicaciones (el nombre del repositorio sugiere su uso en Voice Flow).
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta modo thinking ni capacidades multimodales.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio o moviles: al estar cuantizado con intgemm y pensado para CPU, el modelo puede empaquetarse dentro de una app sin requerir GPU ni conexion a Internet, traduciendo texto localmente.
- Navegacion privada o entornos air-gapped: el caracter offline y la ejecucion en dispositivo permiten traducir contenido sin enviar texto a servidores externos, util en contextos de confidencialidad.
- Extensiones de navegador: es el caso de uso original de Bergamot en Firefox Translations; este mirror puede reutilizarse en extensiones que necesiten traduccion local.
- Procesamiento por lotes de documentos en servidores sin GPU: la cuantizacion entera permite ejecutar la traduccion en CPU de forma economica para volumenes moderados.
- Traduccion de subtitulos o transcripciones en pipelines de voz: encaja con el nombre Voice Flow, donde se traduciria texto transcrito antes de sintetizarlo.
- Prototipado e investigacion en traduccion automatica de bajo coste: al ser artefactos con hashes verificables en `manifest.json`, sirven para reproducir experimentos con los pesos oficiales de Mozilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; los artefactos intgemm estan disenados para inferencia en CPU. No se dispone de estimacion de memoria RAM concreta.
- GPU recomendadas: no aplica para el formato intgemm; no se documenta soporte GPU.
- Cabe en hardware consumer: si, al estar orientado a CPU y tener un repo de aproximadamente 0,2 GB; no se especifican modelos concretos de CPU.
- Opciones de despliegue: el ecosistema natural es el motor Bergamot/Mozilla Translations y las librerias intgemm; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Voice Flow Offline Translation Models (este repo) | no disponible | no disponible | MPL-2.0 (pesos) | Mirror en Hugging Face, 0 descargas | Copia byte a byte de artefactos Bergamot intgemm |
| Mozilla Bergamot (original) | no disponible | no disponible | MPL-2.0 | Registro Remote Settings de Firefox | Fuente original; mismo contenido |
| Marian NMT | no disponible | no disponible | MIT (segun version) | GitHub, Hugging Face | Framework base del que deriva Bergamot |
| OPUS-MT | no disponible | no disponible | varía por par | Hugging Face | Alternativa de traduccion open source, habitualmente en formato transformer estandar |

## Limitaciones y advertencias

- Repositorio sin model card propia: no hay pipeline declarado, ni idiomas enumerados, ni licencia a nivel de repo; la licencia MPL-2.0 se infiere de la documentacion de Mozilla.
- Es un mirror: no incorpora mejoras, correcciones ni cambios respecto a los artefactos originales.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Solo traduccion: no es un modelo de proposito general; no genera texto libre, codigo ni razonamiento.
- Idiomas no documentados: la model card no enumera los pares disponibles, por lo que hay que consultar el `manifest.json` para conocerlos.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos NMT, especialmente en dominios especializados o pares con pocos datos.
- Sesgos: no documentados; los modelos de traduccion pueden reproducir sesgos de genero, registro o culturales presentes en los corpus de entrenamiento.
- Uso comercial: permitido bajo MPL-2.0, pero conviene revisar las obligaciones de la licencia (atribucion y publicacion de modificaciones) antes de redistribuir.
- Sin benchmarks publicados en la informacion disponible: no se puede comparar su calidad de forma objetiva con alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sangwan001/voice-flow-translation-mozilla-bergamot
- Mozilla Translations (repositorio): https://github.com/mozilla/translations
- Issue #1434 de Mozilla Translations (confirmacion de licencia MPL-2.0): https://github.com/mozilla/translations/issues/1434#issuecomment-2984103816
- Registro Remote Settings de Firefox Translations: no disponible como URL directa en la informacion proporcionada
- Manifest de artefactos: `manifest.json` dentro del repositorio
