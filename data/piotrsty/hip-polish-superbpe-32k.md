# PiotrSty/HIP-polish-superbpe-32k

## Resumen
HIP-polish-superbpe-32k es un tokenizador byte-level basado en SuperBPE, desarrollado por PiotrSty (Styla, Piotr) y publicado en Hugging Face con licencia Apache-2.0. Forma parte de una familia de tokenizadores con vocabularios de 32k, 64k, 128k y 256k, y esta orientado a texto en polaco e ingles, con una receta de corpus que incluye codigo y JSON de agentes.

El modelo resuelve un problema concreto del pipeline de LLM en lenguas eslavas: la baja eficiencia de tokenizacion del polaco en tokenizadores entrenados predominantemente en ingles. Con una fertilidad de 1,47 tokens por palabra en polaco y 1,19 en ingles sobre un conjunto held-out de 1341 ejemplos en polaco y 635 en ingles, el tokenizador reduce el coste en contexto y en computo frente a alternativas con mayor fragmentacion.

Su rasgo distintivo es la propiedad lossless (round-trip del 100 %), verificada incluso con texto en forma NFD, saltos de linea y bytes NUL, al no aplicar normalizacion en la etapa BPE. Esto lo hace relevante para pipelines que requieren identidad exacta en la reconstruccion del texto, como indexacion, trazabilidad o procesamiento de datos crudos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: tokenizador byte-level SuperBPE (dos etapas: BPE byte-level + SuperBPE) |
| Parametros totales | No disponible (no es una red neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no procede para un tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (artefactos de tokenizador de Hugging Face, sin especificar formato de empaquetado en la informacion proporcionada) |

## Arquitectura y entrenamiento
El tokenizador emplea una receta en dos etapas. La etapa 1 es un BPE byte-level sin normalizacion (lossless) con un patron regex de tipo cl100k con extension para polaco (r2l) y el conjunto completo de 256 tokens de byte. La etapa 2 aplica SuperBPE con maxlen=32 y max_sym=8, lo que permite fusiones de unidades de mayor longitud que el BPE convencional.

El corpus de entrenamiento se compone de un 40 % polaco, un 35 % ingles, un 15 % codigo y un 10 % JSON de agentes. El vocabulario final tiene 32732 entradas. No se reporta uso de RLHF ni entrenamiento por refuerzo (no procede en un tokenizador), ni numero de tokens procesados. El proyecto se apoya en el proyecto Slayer y en los benchmarks y talleres abiertos de tokenizadores del equipo de Fabryka AI.

## Capacidades
- Tokenizacion y detokenizacion byte-level reversible (round-trip 100 % lossless).
- Preserva exactamente saltos de linea, texto en forma NFD y bytes NUL, al no normalizar la entrada.
- Eficiencia de tokenizacion medida: fertilidad de 1,47 en polaco y 1,19 en ingles sobre el conjunto held-out.
- Soporte de codigo y de JSON de agentes segun la composicion del corpus.
- Uso como componente de tokenizacion en pipelines de token-classification (pipeline declarado: token-classification).
- No incluye generacion de texto, razonamiento, vision, audio ni tool calling: es exclusivamente un tokenizador, no un modelo de lenguaje.

## Casos de uso
- Preentrenamiento de modelos de lenguaje para polaco: usar este tokenizador reduce el numero de tokens por palabra en polaco (1,47) frente a tokenizadores centrados en ingles, lo que amplia el texto efectivo que cabe en una ventana de contexto fija y abarata el coste por token.
- Procesamiento de datos crudos en produccion: la propiedad lossless permite tokenizar y detokenizar registros sin alterar saltos de linea, formas NFD o bytes NUL, algo necesario en auditoria, trazabilidad y reconstruccion exacta de documentos.
- Aplicaciones de agentes con salida JSON: el 10 % del corpus dedicado a JSON de agentes y el 15 % a codigo favorecen una tokenizacion eficiente de estructuras de function calling y respuestas de herramientas.
- Indexacion y busqueda de texto polaco: al mantener el texto original sin normalizacion, los offsets de token pueden mapearse a posiciones exactas del documento para resaltado de coincidencias y extraccion de fragmentos.
- Pipelines de token-classification: el pipeline declarado en el repositorio encaja con tareas de etiquetado de secuencias (NER, clasificacion de tokens) en las que la fidelidad del texto de entrada es critica.
- Evaluacion comparativa de tokenizadores: util como referencia en estudios de fertilidad y round-trip para polaco/ingles, con metricas publicadas sobre un conjunto held-out (1341 PL + 635 EN) que permite comparar de forma reproducible con otros 32k.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertilidad PL | 1,47 |
| Fertilidad EN | 1,19 |
| Round-trip | 100 % (lossless), incluyendo saltos de linea, NFD y NUL |
| Vocabulario | 32732 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas numericas frente a otros tokenizadores.

## Requisitos de hardware
- No requiere GPU: es un tokenizador, se ejecuta en CPU.
- Huella de memoria minima (vocabulario de 32732 entradas y fusiones asociadas); no se proporciona cifra exacta de RAM en la informacion disponible.
- Compatible con cualquier maquina, incluidos entornos sin acelerador y despliegues en contenedores ligeros.
- Integrable en las librerias habituales de tokenizacion del ecosistema Hugging Face y en pipelines de entrenamiento e inferencia (vLLM, TGI, llama.cpp y Ollama usarian el tokenizador como componente del modelo, aunque no se documenta soporte explicito en la informacion disponible).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio autor indica que este tokenizador forma parte de la familia HIP-polish-superbpe en versiones de 32k, 64k, 128k y 256k, y que el proyecto se apoya en los benchmarks abiertos de tokenizadores de Fabryka AI; no se incluyen cifras de esas versiones ni de terceros.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIP-polish-superbpe-32k | No aplica (tokenizador) | No aplica | Fertilidad PL 1,47 / EN 1,19; round-trip 100 % | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un tokenizador, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni instrucciones.
- Cobertura linguistica limitada a polaco e ingles en el corpus de entrenamiento; el rendimiento en otras lenguas no esta documentado.
- La ausencia de normalizacion implica que variantes Unicode equivalentes (por ejemplo, NFC frente a NFD) producen secuencias de tokens distintas, lo que puede afectar a la consistencia en busqueda o deduplicacion si no se controla aguas arriba.
- Riesgo de sesgo derivado de la composicion del corpus (40 % PL, 35 % EN, 15 % codigo, 10 % JSON de agentes); dominios poco representados pueden tokenizarse de forma menos eficiente.
- Las metricas publicadas (fertilidad y round-trip) provienen del conjunto held-out indicado por el autor; no hay evaluacion independiente en la informacion disponible.
- Uso comercial permitido por Apache-2.0, con la obligacion de mantener el archivo NOTICE y la atribucion al redistribuir.
- Popularidad muy baja en el momento de la consulta (0 descargas, 0 likes), por lo que la validacion por parte de la comunidad es practicamente inexistente.
- El pipeline declarado en el repositorio es token-classification, lo cual puede resultar confuso si se espera un tokenizador puro; conviene verificar la carga en la libreria antes de integrarlo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/PiotrSty/HIP-polish-superbpe-32k
- DOI: https://doi.org/10.57967/hf/12884
- Fabryka AI: https://fabryka.ai/
