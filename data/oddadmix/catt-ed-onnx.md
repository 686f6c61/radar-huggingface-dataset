# oddadmix/catt-ed-onnx

## Resumen

CATT encoder-decoder (ONNX) es un espejo sin modificaciones del export ONNX del modelo CATT (Character-based Arabic Tashkeel Transformer), desarrollado originalmente por el equipo de abjadai (Faris Alasmary et al.). Su funcion es la diacritizacion del arabe, es decir, la restauracion de las marcas vocalicas (tashkeel) sobre texto arabe sin vocalizar, una tarea esencial para desambiguar la pronunciacion y el significado en un idioma cuya escritura convencional omite las vocales cortas.

El repositorio lo publica oddadmix como mirror con un proposito muy concreto: Hugging Face sirve los ficheros con cabeceras CORS, mientras que los assets de release de GitHub no lo hacen, de modo que este espejo permite cargar el modelo directamente desde navegador mediante onnxruntime-web. El modelo se usa como componente de diacritizacion en el front end de los modelos de texto a voz tiny-voca Arabic y tiny-voca-arabic-code-switching del mismo autor.

Tecnicamente se trata de una arquitectura transformer encoder-decoder basada en caracteres, exportada a ONNX en dos ficheros separados (encoder de 40,0 MB y decoder de 52,7 MB), con un tamano total de repositorio de 0,1 GB. La informacion publicada no detalla el numero de parametros, la longitud de contexto ni los datos de entrenamiento, por lo que esos datos se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder basado en caracteres (CATT, Character-based Arabic Tashkeel Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (export ONNX sin cuantizacion declarada) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx y decoder.onnx) |

## Arquitectura y entrenamiento

CATT es un transformer encoder-decoder que opera a nivel de caracter, disenado especificamente para la tarea de tashkeel (diacritizacion) del arabe. El export publicado separa el modelo en dos grafos ONNX independientes: `onnx/encoder.onnx` (40,0 MB, sha256 `988a91ec817bc50a7857a9851a5edd80d6a4c2f594b7ba6fea615b4ebe336590`) y `onnx/decoder.onnx` (52,7 MB, sha256 `9ab419f6e48b25f81e08e64479fc1caa6921a88dbba9932a901fc64ce8cf1240`). Los hashes coinciden con los ficheros del zip original de la release v2 de abjadai/catt.

La informacion disponible no incluye el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor del mirror indica que se trata de un export sin modificaciones, por lo que cualquier detalle de entrenamiento debe consultarse en el repositorio original y en el paper de CATT. La innovacion practica de este repositorio no esta en el modelo sino en la distribucion: al alojarse en Hugging Face con CORS habilitado, el modelo puede ejecutarse en el navegador con onnxruntime-web sin necesidad de backend.

## Capacidades

- Diacritizacion de texto arabe: restaura las marcas vocalicas (tashkeel) sobre texto sin vocalizar.
- Procesamiento a nivel de caracter, lo que le permite operar sobre palabras fuera de vocabulario sin depender de un tokenizador de subpalabras.
- Ejecucion en navegador mediante onnxruntime-web gracias al export ONNX y a las cabeceras CORS de Hugging Face.
- Integracion como etapa de preprocesado en pipelines de texto a voz en arabe (es el diacritizador del front end de tiny-voca Arabic y tiny-voca-arabic-code-switching).
- Soporte de code-switching en la medida en que lo permita el pipeline TTS que lo consume (el modelo en si esta orientado a arabe).
- No dispone de tool calling, function calling, modo thinking, vision ni audio: es un modelo especializado de una unica tarea.

## Casos de uso

- Preprocesado para TTS en arabe: el modelo inserta las vocales necesarias antes de la sintesis, lo que mejora la pronunciacion en sistemas de texto a voz como tiny-voca Arabic; es exactamente el uso para el que se publica este mirror.
- Aplicaciones web sin backend: al cargarse desde Hugging Face con CORS y ejecutarse con onnxruntime-web, permite diacritizar texto en el propio navegador del usuario sin enviar datos a un servidor.
- Ensenanza del arabe: generar texto vocalizado a partir de material escrito sin diacriticos para estudiantes que aun no dominan la lectura sin vocales.
- Procesamiento de corpus arabes: normalizar y vocalizar textos antiguos o sin tashkeel para tareas posteriores de analisis linguistico o busqueda.
- Desambiguacion lexica: al explicitar la vocalizacion se reducen ambiguedades de pronunciacion y significado en pipelines de NLP en arabe.
- Accesibilidad: producir versiones vocalizadas de contenido para lectores con dificultades de lectura o para sistemas de lectura asistida.
- Prototipado rapido en demos: integracion en demos web estaticas (por ejemplo, GitHub Pages) que necesiten diacritizacion sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de los ficheros (40,0 MB el encoder y 52,7 MB el decoder) el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU moderna (RTX 3060 en adelante) es mas que suficiente, y la ejecucion en CPU es viable.
- Cabe en GPU de consumo: si, con margen amplio; tambien es apto para ejecucion en navegador via WebGPU/WASM con onnxruntime-web.
- Opciones de despliegue: onnxruntime (Python/C++), onnxruntime-web (navegador), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un mirror, no el modelo original: cualquier correccion o actualizacion debe buscarse en abjadai/catt; este repositorio no modifica los pesos.
- Especializado exclusivamente en arabe y en la tarea de diacritizacion; no sirve para generacion de texto general, codigo ni otras tareas.
- No se publican datos de entrenamiento, parametros, contexto ni evaluacion, lo que dificulta estimar su calidad frente a alternativas.
- Riesgo de errores de vocalizacion en palabras ambiguas, nombres propios, dialectos o texto con code-switching.
- La licencia Apache-2.0 permite uso comercial, pero conviene citar el trabajo original de CATT segun indique el repositorio de abjadai.
- El modelo esta pensado para integrarse en un pipeline TTS; usarlo de forma aislada requiere implementar el pre/postprocesado del texto arabe.
- No dispone de soporte multilingue mas alla del arabe.

## Enlaces

- Repositorio del mirror: https://huggingface.co/oddadmix/catt-ed-onnx
- Repositorio original de CATT: https://github.com/abjadai/catt
- Release original v2 (ed_model_onnx.zip): https://github.com/abjadai/catt/releases/download/v2/ed_model_onnx.zip
- Modelo TTS que lo consume: https://huggingface.co/oddadmix/tiny-voca-arabic
- Modelo TTS con code-switching que lo consume: https://huggingface.co/oddadmix/tiny-voca-arabic-code-switching
