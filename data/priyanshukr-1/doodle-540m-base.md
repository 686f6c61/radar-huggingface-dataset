# Priyanshukr-1/doodle-540m-base

## Resumen

Doodle 540M (base) es un modelo de lenguaje pequeno entrenado desde cero por Priyanshu Kumar, disenado para ejecutarse en un telefono movil sin conexion de red. No reutiliza pesos de ningun modelo existente y emplea pesos ternarios (denominados "1.58-bit") con unos 540 millones de parametros, lo que reduce el fichero del modelo a unos 190 MB.

Su arquitectura es hibrida: combina mayoritariamente capas recurrentes de tiempo lineal con unas pocas capas de atencion completa, junto con un tokenizador propio de 40.960 tokens y un runtime en C tambien propio. Se entreno con aproximadamente 40.000 millones de tokens de texto, codigo, matematicas y conversacion en ingles e hindi.

Es relevante porque explora el entrenamiento from-scratch de pesos ternarios orientado a inferencia en dispositivo, con licencia CC-BY-4.0 y binarios para Windows x64 y Linux/Android arm64. Se trata de una primera version, declarada explicitamente como trabajo en curso, con capacidades de chat pero con numerosas limitaciones documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: mayoritariamente capas recurrentes de tiempo lineal y algunas capas de atencion completa |
| Parametros totales | Aproximadamente 540 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios ("1.58-bit"); fichero de modelo de unos 190 MB |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | CC-BY-4.0 (sujeta tambien a los terminos de los datos de origen) |
| Formato de pesos | No disponible como formato estandar (runtime propio en C con binarios incluidos) |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido que mezcla, en su mayoria, capas recurrentes de tiempo lineal con un numero reducido de capas de atencion completa. Los pesos son ternarios, lo que reduce drasticamente el tamano del fichero y facilita la inferencia en dispositivos con memoria limitada. Incluye un tokenizador propio de 40.960 tokens y un runtime en C propio; en esta version solo se distribuyen binarios para Windows x64 (con requisito de AVX2) y Linux/Android arm64, no el codigo fuente del runtime.

El entrenamiento se realizo desde cero con aproximadamente 40.000 millones de tokens procedentes de texto, codigo, matematicas y dialogos en abierto, con cobertura de ingles e hindi. Parte de los datos es de origen sintetico: subsets de SmolTalk (Apache-2.0), incluido texto generado por Llama 3.1 405B (`smol-magpie-ultra`) y GPT-4 (`openhermes-100k`), ademas de Cosmopedia, `self-oss-instruct-sc2` y algunos datasets de tool calling. No se menciona el uso de RLHF o DPO. El formato de chat documentado es `<|im_start|>role\n...<|im_end|>\n`, y el autor advierte de que el bloqueo de repeticiones debe permanecer desactivado porque perjudica las respuestas.

## Capacidades

- Generacion de texto conversacional multi-turno en formato de chat propio.
- Capacidad de codigo, matematicas y datos, aunque el autor la califica explicitamente de debil en depuracion, razonamiento de multiples pasos y escritura de codigo correcto.
- Tool calling y cadenas de uso de herramientas, con resultados parciales: 5 de 12 casos superados en tool chains. Puede invocar herramientas inexistentes.
- Multilingue en ingles e hindi.
- Despliegue local sin red en Windows x64 y Linux/Android arm64 mediante binarios prepackaged.
- No se documentan modo de pensamiento, vision, audio ni otras capacidades multimodales.

## Casos de uso

- Chat local en telefono sin conexion: el fichero de unos 190 MB y los binarios arm64 permiten conversacion basica offline en Android, adecuado cuando la privacidad y la ausencia de red son prioritarias.
- Prototipado de inferencia ternaria en dispositivo: util para estudiar el comportamiento real de pesos 1.58-bit en hardware movil con el runtime propio del autor.
- Evaluacion academica de modelos from-scratch: sirve como referencia reproducible de un entrenamiento completo con tokenizador, datos y runtime propios.
- Asistencia conversacional en ingles e hindi para tareas de baja criticidad, como generacion de ideas o borradores, aprovechando su cobertura bilingue.
- Experimentos de tool calling supervisado: puede emplearse en cadenas de herramientas de laboratorio, revisando siempre las llamadas antes de ejecutarlas, dada su tendencia a inventar herramientas.
- Docencia y aprendizaje sobre modelos hibridos recurrentes de tiempo lineal, por la combinacion de capas recurrentes y de atencion completa en un tamano manejable.
- Distribucion de demos offline en Windows x64 con AVX2, donde los binarios incluidos simplifican la puesta en marcha.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre un conjunto de 155 prompts, no un benchmark publico. Un prompt se considera superado si al menos el 60 % de sus ejecuciones aciertan.

| Modo de muestreo | Superados |
|---|---|
| Strict | 118 / 155 |
| Precise | 116 / 155 |
| Balanced | 126 / 155 |
| Creative | 110 / 155 |
| Los cuatro modos juntos | 103 / 155 |

Adicionalmente, 12 de las 155 respuestas fueron copiadas literalmente de los datos de entrenamiento, y en cadenas de tool use se superaron 5 de 12 casos. No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada: el fichero de pesos es de unos 190 MB; la memoria total en ejecucion no esta detallada en la informacion disponible.
- Dispositivos objetivo: telefono movil y escritorio, con binarios para Linux/Android arm64 y Windows x64 (requiere AVX2 en x64).
- GPU recomendada: no disponible. El modelo esta disenado para CPU con ejecucion en dispositivo, no para GPU de datacenter.
- Despliegue: runtime propio en C incluido como binario; no se mencionan soporte directo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El codigo fuente del runtime no forma parte de la release.
- Uso basico: `pip install tokenizers` y `python chat.py`, con el bloqueo de repeticiones desactivado.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion disponible. La combinacion de arquitectura hibrida, pesos ternarios y entrenamiento from-scratch en un tamano de 540 millones de parametros no tiene referencias de comparacion en los datos proporcionados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Doodle 540M (base) | ~540M | No disponible | CC-BY-4.0 | Hugging Face, binarios Windows/Linux/Android |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo declarado como trabajo en curso: el autor indica que a menudo se equivoca.
- Hechos frecuentemente incorrectos y respuestas confiadas cuando no sabe.
- Debilidad documentada en depuracion, razonamiento de multiples pasos y escritura de codigo correcto.
- Persistencia en respuestas erroneas: una vez dado un error tiende a mantenerlo; abrir un chat nuevo ayuda.
- Riesgo de invocar herramientas inexistentes; no ejecutar sus llamadas a herramientas ni su codigo sin verificacion.
- 12 de 155 respuestas copiadas literalmente de datos de entrenamiento.
- Contexto maximo no documentado.
- Uso no recomendado en entornos medicos, legales, financieros ni de alto riesgo.
- Licencia CC-BY-4.0 sobre pesos y documentacion, pero los datos de origen (SmolTalk, Cosmopedia, subsets con texto de Llama 3.1 405B y GPT-4) imponen terminos adicionales que deben revisarse antes de reutilizar los pesos.
- No se distribuye el codigo fuente del runtime en esta version.
- Requiere AVX2 en Windows x64.

## Enlaces

- Hugging Face: https://huggingface.co/Priyanshukr-1/doodle-540m-base
- CREDITS.md (fuentes de datos): https://huggingface.co/Priyanshukr-1/doodle-540m-base/blob/main/CREDITS.md
- SmolTalk (dataset): https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Cosmopedia (dataset): https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
