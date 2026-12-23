# tinytrashlabs/supertonic-3-ane

## Resumen

SuperTonic 3 ANE es la conversión a Core ML de Supertone/supertonic-3, un modelo de texto a voz (TTS) desarrollado originalmente por Supertone. La conversión la realiza Tiny Trash Labs, un tercero no afiliado ni respaldado por Supertone, y está orientada específicamente a ejecutar el modelo en el Neural Engine (ANE) de dispositivos Apple, como iPhone o Mac.

El modelo original se distribuye en formato ONNX y esta versión lo recompila en modelos Core ML compilados (`.mlmodelc`, iOS 18 o superior) con longitudes de entrada fijas y precisión predominantemente de 16 bits. El repositorio ocupa 0,2 GB e incluye los cuatro componentes del pipeline TTS (predictor de duración, codificador de texto, estimador de vectores y vocoder), diez voces predefinidas (F1 a F5 y M1 a M5) y los ficheros de configuración `tts.json` y `unicode_indexer.json`.

Es relevante porque permite ejecutar síntesis de voz de forma local en hardware Apple sin depender de servicios en la nube, aprovechando la aceleración dedicada del Neural Engine. La licencia es Open RAIL-M, con restricciones de uso que se heredan y deben propagarse a cualquier copia o derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en cuatro componentes: predictor de duración, codificador de texto, estimador de vectores y vocoder (arquitectura interna de la red no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitudes de entrada fijas en la conversión Core ML; valores concretos no especificados) |
| Tipos de cuantizacion | Precisión de 16 bits en la mayoría de los componentes; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | BigScience Open RAIL-M (openrail) |
| Formato de pesos | Core ML compilado (`.mlmodelc`, iOS 18 o superior); el modelo base está en ONNX |

## Arquitectura y entrenamiento

El modelo es un sistema de texto a voz compuesto por cuatro módulos encadenados: un predictor de duración que determina la longitud temporal de la locución, un codificador de texto que transforma la entrada textual en representaciones intermedias, un estimador de vectores que genera las características acústicas y un vocoder que convierte dichas características en audio. Esta conversión a Core ML mantiene la estructura del modelo original de Supertone, pero recompila cada componente con longitudes de entrada fijas y precisión mayoritariamente de 16 bits para su ejecución en el Neural Engine.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste como RLHF o DPO, ni sobre innovaciones técnicas específicas del modelo original. La model card de esta conversión no detalla el proceso de entrenamiento de la red subyacente.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Diez voces predefinidas incluidas en el repositorio: cinco femeninas (F1 a F5) y cinco masculinas (M1 a M5).
- Ejecución local acelerada por el Neural Engine en dispositivos Apple (iPhone y Mac) mediante Core ML.
- Compatibilidad con iOS 18 o superior en el caso de los modelos compilados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.
- El soporte multilingüe no está especificado en la información disponible.

## Casos de uso

- Lectura de contenido en aplicaciones iOS: integrar el pipeline Core ML en una app para leer artículos, noticias o correos en voz alta de forma totalmente local, aprovechando el Neural Engine y sin enviar texto a servidores externos.
- Asistentes de voz en el dispositivo: generar respuestas habladas en asistentes personales o chatbots locales en iPhone y Mac, con baja latencia al ejecutarse en hardware dedicado.
- Accesibilidad: convertir texto en pantalla a audio para usuarios con discapacidad visual, con diez voces seleccionables según preferencia.
- Audiolibros y narración de documentos: sintetizar capítulos o informes largos en Mac por lotes, eligiendo voces distintas para diferentes secciones.
- Sistemas de navegación o avisos en tiempo real: producir indicaciones habladas breves en aplicaciones de conducción o domótica, donde la ejecución local evita dependencias de red.
- Prototipado de interfaces conversacionales: evaluar voces y estilos en desarrollo de apps antes de integrar un servicio TTS en producción, gracias a que el repositorio incluye las diez voces de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 0,2 GB; el espacio en disco necesario para los modelos compilados es reducido.
- Ejecución orientada al Neural Engine de Apple, por lo que el hardware objetivo son chips Apple (A-series en iPhone y M-series en Mac).
- No se especifican GPU compatibles de otros fabricantes (NVIDIA, AMD); la conversión Core ML está pensada para hardware Apple.
- Compatibilidad declarada con iOS 18 o superior en el caso de los `.mlmodelc`.
- Opciones de despliegue: Core ML en apps iOS y macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Voces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperTonic 3 ANE (esta versión) | Core ML (`.mlmodelc`) | Neural Engine de Apple (iPhone, Mac) | 10 predefinidas (F1-F5, M1-M5) | Open RAIL-M | Hugging Face (tinytrashlabs) |
| Supertone/supertonic-3 (original) | ONNX | Multiplataforma (CPU/GPU) | 10 predefinidas (según la conversión) | Open RAIL-M | Hugging Face (Supertone) |
| Otros modelos TTS locales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo base, ya que no se dispone de datos de otros modelos TTS en la información proporcionada. La diferencia principal entre esta versión y el original es el formato (Core ML frente a ONNX) y el hardware objetivo (Neural Engine frente a ejecución genérica).

## Limitaciones y advertencias

- La conversión no está afiliada ni respaldada por Supertone; los problemas derivados de la conversión deben atribuirse a Tiny Trash Labs.
- La licencia Open RAIL-M impone restricciones de uso (párrafo 5 y Apéndice A) que se heredan y deben propagarse con cualquier copia o derivado; es imprescindible revisar el fichero LICENSE antes de un uso comercial.
- Los modelos Core ML tienen longitudes de entrada fijas, lo que puede limitar la longitud máxima de texto por síntesis.
- Requiere iOS 18 o superior para los modelos compilados, lo que excluye dispositivos con versiones anteriores del sistema.
- No se especifican los idiomas soportados, por lo que no se puede garantizar la calidad en castellano u otros idiomas.
- No hay información sobre sesgos, riesgo de alucinación acústica o artefactos de síntesis en la documentación disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tinytrashlabs/supertonic-3-ane
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Sitio de Tiny Trash Labs: https://tinytrashlabs.com
