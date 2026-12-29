# SynastriaNetworks/Ayvu

## Resumen

Ayvu es un tokenizador BPE de 32.000 entradas publicado por SynastriaNetworks, disenado especificamente para guarani, jopara (guarani-espanol), espanol, portugues e ingles. No es un modelo de lenguaje completo, sino el componente de tokenizacion con el que la organizacion preentrena desde cero su modelo experimental Peixoto. Su relevancia radica en la fuerte ineficiencia de los tokenizadores genericos actuales sobre lenguas de bajos recursos: Ayvu reduce el numero de tokens necesarios para codificar guarani alrededor de un 32% frente a o200k_base.

El tokenizador se publica bajo licencia Apache 2.0 y se distribuye para su uso directo con `transformers` mediante `AutoTokenizer`. Su valor practico es doble: por un lado, permite construir y evaluar pipelines en guarani con menor coste computacional y mayor longitud efectiva de contexto; por otro, sirve como referencia para quien quiera preentrenar modelos sobre variedades linguistica del Paraguay.

El repositorio no incluye pesos de modelo, benchmarks de tareas ni informacion sobre el preentrenamiento de Peixoto. Toda la evidencia disponible se limita a evaluaciones de compresion por conteo de tokens en FLORES-200 y en un conjunto privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de 32.000 entradas (no disponible el algoritmo exacto de entrenamiento) |
| Parametros totales | No aplica (tokenizador, sin pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (heredada del modelo que lo utilice) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Guarani (gn), jopara, espanol (es), portugues (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos de tokenizador de Hugging Face (vocabulario y merges); no disponible si incluye `tokenizer.json` |
| Tamano del vocabulario | 32.000 unidades |
| Tamano del repositorio | 0.0 GB (sin pesos de modelo) |

## Arquitectura y entrenamiento

Se trata de un tokenizador de vocabulario de 32.000 unidades, etiquetado por el autor como BPE y orientado a variedades linguisticas del Paraguay junto con espanol, portugues e ingles. No se han publicado detalles en la informacion disponible sobre el corpus de entrenamiento, el numero de documentos, el reparto por idiomas ni el proceso de deduplicacion, mas alla de la afirmacion de que FLORES-200 fue eliminado del corpus de entrenamiento por deduplicacion.

No hay datos sobre si el tokenizador se entreno conjuntamente con el modelo Peixoto o de forma previa, ni sobre tecnicas como normalizacion Unicode, pre-tokenizacion o tratamiento de caracteres diacriticos del guarani. Tampoco se describen tokens especiales, tokens de chat ni plantillas de instruccion.

## Capacidades

- Segmentacion y codificacion de texto en guarani y jopara con una compactacion sensiblemente mejor que los tokenizadores generalistas.
- Cobertura de espanol y portugues con rendimiento cercano a o200k_base (diferencias de hasta el 3,6%).
- Cobertura funcional de ingles, aunque con mayor coste en tokens.
- Compatibilidad con la API `AutoTokenizer` de `transformers` y, por extension, con todos los frameworks que consumen tokenizadores de Hugging Face.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es exclusivamente un componente de tokenizacion.

## Casos de uso

- Preentrenamiento y ajuste de modelos de lenguaje en guarani: usar Ayvu como tokenizador base reduce el numero de tokens por documento en torno a un 32%, lo que se traduce en secuencias mas cortas para el mismo texto y en un mejor aprovechamiento de la ventana de contexto durante el entrenamiento.
- Sistemas de traduccion automatica guaraniespanol: al codificar frases de guarani con menos unidades, aumenta la longitud efectiva de frase cubierta dentro de los limites del modelo y se reduce el coste de descodificacion.
- Clasificacion y filtrado de texto en guarani y jopara: con 106.712 y 95.391 tokens respectivamente sobre los conjuntos de evaluacion privados, el tokenizador permite indexar y procesar corpus reales con menor presupuesto de computo.
- Procesamiento de contenido mixto espanol-guarani (jopara): es frecuente en redes sociales y prensa paraguaya; la mejora del 37% frente a o200k_base en jopara reduce de forma directa la longitud de entrada de los modelos.
- Investigacion linguistica computacional sobre lenguas tupi-guaranies: permite analizar la segmentacion morfologica y comparar la eficiencia de distintos vocabularios sobre un mismo corpus.
- Pipelines multilingues para la region: al cubrir espanol, portugues e ingles de forma razonable, un mismo tokenizador puede servir a corpus procedentes de Paraguay, Brasil y textos tecnicos en ingles sin cambiar de vocabulario.
- Evaluacion comparativa de tokenizadores: la metodologia del autor (conteo total de tokens sobre FLORES-200 y sobre un corpus privado) se puede replicar como protocolo para medir compactacion en lenguas de bajos recursos.

## Benchmarks y rendimiento

Los valores son el total de tokens por conjunto; menos es mejor. El autor indica que FLORES-200 se elimino del corpus de entrenamiento por deduplicacion.

FLORES-200 (devtest, 1.012 frases alineadas por idioma):

| Tokenizer | Guarani | Espanol | Portugues | Ingles |
|---|---|---|---|---|
| **Ayvu** | **31.814** | 36.700 | 33.848 | 32.597 |
| Qwen3 | 57.620 | 42.051 | 40.118 | 27.621 |
| Tekken v3 | 54.335 | 36.657 | 35.436 | 27.827 |
| cl100k_base | 58.917 | 41.974 | 40.179 | 27.182 |
| o200k_base | 47.785 | **35.415** | **32.922** | **26.873** |

Evaluacion privada (1.518 textos reservados):

| Tokenizer | Guarani (KuatIA, 499) | Jopara (450) | Espanol PY (217) | Portugues BR (260) | Ingles (92) |
|---|---|---|---|---|---|
| **Ayvu** | **106.712** | **95.391** | **117.968** | 186.778 | 68.217 |
| Qwen3 | 187.423 | 183.490 | 141.186 | 220.059 | 58.678 |
| Tekken | 177.647 | 174.176 | 126.252 | 197.825 | 59.726 |
| cl100k_base | 187.918 | 189.923 | 140.247 | 215.434 | 56.893 |
| o200k_base | 157.935 | 151.720 | 118.879 | **183.319** | **55.889** |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros), dado que el artefacto es un tokenizador y no un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador se ejecuta en CPU y ocupa del orden de megabytes, no gigabytes.
- GPU recomendadas: ninguna imprescindible; puede ejecutarse en CPU en cualquier entorno, incluidos contenedores sin acelerador.
- Cabe en GPU de consumo: irrelevante, no requiere GPU dedicada.
- Opciones de despliegue: `transformers` (`AutoTokenizer.from_pretrained`), y cualquier servidor o framework que cargue tokenizadores de Hugging Face. No disponible informacion sobre compatibilidad explicita con vLLM, TGI, llama.cpp u Ollama, que dependen de los modelos que se construyan con este tokenizador.
- Latencia y throughput: no disponibles cifras medidas. El coste de codificacion es bajo por definicion al reducir el numero de tokens en guarani y jopara.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Guarani FLORES-200 (tokens) | Jopara privado (tokens) | Ingles FLORES-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Ayvu** | 32.000 | **31.814** | **95.391** | 32.597 | Apache 2.0 | Hugging Face |
| o200k_base | No disponible | 47.785 | 151.720 | **26.873** | No disponible en la informacion | Uso extendido en OpenAI |
| cl100k_base | No disponible | 58.917 | 189.923 | 27.182 | No disponible en la informacion | Uso extendido en OpenAI |
| Qwen3 (tokenizador) | No disponible | 57.620 | 183.490 | 27.621 | No disponible en la informacion | Hugging Face |
| Tekken v3 | No disponible | 54.335 | 174.176 | 27.827 | No disponible en la informacion | Integrado en modelos Mistral |

En guarani y jopara, Ayvu supera a los cuatro alternativas comparadas con holgura (del 32,7% al 44,8% menos tokens en guarani y del 37,1% al 49,6% en jopara segun el conjunto). En ingles es el menos eficiente de la comparativa, con aproximadamente un 22% mas de tokens que o200k_base.

## Limitaciones y advertencias

- En ingles genera alrededor de un 22% mas de tokens que o200k_base: el vocabulario esta optimizado para lenguas latinas, no para contenido mayoritariamente anglosajon.
- La evaluacion privada (1.518 textos) no es publica y no puede reproducirse por terceros; solo la parte de FLORES-200 es verificable externamente.
- El conteo de tokens mide compactacion, no calidad: no hay evidencia de que un modelo entrenado con Ayvu rinda mejor que uno entrenado con otro tokenizador.
- No se documentan sesgos del vocabulario ni el tratamiento de variantes dialectales del guarani; no disponible.
- No se especifican tokens especiales, plantillas de chat ni tokens de control, lo que puede requerir trabajo adicional para integrarlo en pipelines de instruccion.
- No hay informacion sobre el modelo Peixoto (tamano, arquitectura, datos de entrenamiento), por lo que no se puede evaluar la calidad final del ecosistema asociado.
- Licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; conviene revisar el texto completo de la licencia antes de produccion.
- El repositorio tiene un tamano de 0.0 GB y 0 descargas en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SynastriaNetworks/Ayvu
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
