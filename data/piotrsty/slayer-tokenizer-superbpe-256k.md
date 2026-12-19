# PiotrSty/slayer-tokenizer-superbpe-256k

## Resumen

Slayer Tokenizer SuperBPE 256K v2 es un tokenizador de nivel de byte con arquitectura SuperBPE en dos etapas, desarrollado por PiotrSty y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje completo, sino el componente de tokenizacion que se situa delante de un LLM: convierte texto en identificadores enteros y viceversa. Su vocabulario contiene 262 089 entradas, repartidas en 196 352 tokens BPE de etapa 1 y 65 536 tokens de etapa 2 (multi-palabra) mas tokens de byte.

El tokenizador esta disenado con un sesgo claro hacia el polaco (41 % del corpus de entrenamiento), complementado con ingles (20 %), codigo (19 %), trazas de agentes (9 %), aleman, espanol y frances (3 % cada uno) y matematicas (2 %). La motivacion es reducir la "fertilidad" (tokens por palabra) en polaco y en otros idiomas europeos, donde los tokenizadores genericos entrenados mayoritariamente en ingles suelen fragmentar agresivamente el texto.

La innovacion principal es el enfoque SuperBPE sin perdidas: la etapa 2 fusiona secuencias de varios tokens de etapa 1 en tokens compuestos, lo que reduce la longitud de las secuencias sin introducir normalizacion destructiva. El autor verifica un round-trip del 100 % (decodificar lo codificado devuelve exactamente el texto original), algo relevante para pipelines que necesitan preservar espacios, diacriticos y caracteres especiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SuperBPE de nivel de byte en dos etapas (etapa 1: BPE clasico; etapa 2: fusion multi-palabra) |
| Parametros totales | No aplica (tokenizador); 262 089 entradas de vocabulario |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco, ingles, aleman, espanol, frances (segun model card); los tags de Hugging Face solo listan pl y en |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato de la libreria `tokenizers`), compatible con `transformers` |

## Arquitectura y entrenamiento

El tokenizador implementa SuperBPE, una variante de BPE en dos fases. La etapa 1 produce 196 352 tokens mediante BPE clasico a nivel de byte sobre el corpus de entrenamiento. La etapa 2 anade 65 536 tokens adicionales que representan secuencias de varios tokens de etapa 1, lo que permite comprimir expresiones frecuentes (por ejemplo, palabras compuestas o fragmentos de codigo) en un unico identificador. El total de 262 089 entradas incluye tambien los 256 tokens de byte base necesarios para garantizar cobertura completa y round-trip sin perdidas.

La receta de datos v2 se compone de: polaco 41 % (FineWeb-2 polaco y Wikipedia), ingles 20 % (FineWeb-Edu), codigo 19 %, trazas de agentes 9 %, aleman, espanol y frances 3 % cada uno, y matematicas 2 %. No se menciona el numero total de tokens de entrenamiento ni si hubo fases de ajuste adicionales. La fertilidad medida en un conjunto de validacion ponderado es de 6,50 en polaco, 6,67 en ingles, 5,20 en codigo, 5,23 en aleman, 5,51 en espanol y 5,46 en frances, valores que indican una fragmentacion moderada y bastante homogenea entre idiomas.

## Capacidades

- Tokenizacion y detokenizacion sin perdidas (round-trip del 100 % verificado en la model card con el ejemplo "Zażółć gęślą jaźń").
- Cobertura completa de bytes: cualquier secuencia UTF-8 puede codificarse sin tokens de reemplazo.
- Compresion mejorada en polaco y en otros idiomas europeos gracias al reparto equilibrado del corpus.
- Buen rendimiento en codigo (fertilidad 5,20), adecuado para pipelines de generacion de codigo.
- Soporte de trazas de agentes en el entrenamiento (9 % del corpus), lo que puede favorecer la tokenizacion de formatos de tool calling y mensajes estructurados.
- Compatible con la libreria `transformers` y con el formato `tokenizer.json` de `tokenizers`.
- No incluye capacidades de generacion, razonamiento ni vision: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de LLM centrados en polaco: al reducir la fertilidad a 6,50 tokens por palabra, el modelo consume menos contexto para el mismo texto, lo que abarata el preentrenamiento y la inferencia en ese idioma.
- Modelos multilingues europeos (pl, en, de, es, fr): el reparto equilibrado evita que los idiomas minoritarios se fragmenten en exceso, algo habitual en tokenizadores entrenados solo con ingles.
- Generacion de codigo asistida: la fertilidad de 5,20 en codigo y la etapa 2 multi-palabra reducen el numero de tokens en identificadores y expresiones frecuentes, mejorando el throughput efectivo.
- Pipelines de agentes y tool calling: el 9 % de trazas de agentes en el corpus favorece que los formatos de llamada a herramientas se codifiquen de forma compacta.
- Preprocesado de texto para analisis morfologico o busqueda: el round-trip sin normalizacion permite indexar y recuperar el texto original exacto, incluidos diacriticos y espacios.
- Investigacion en tokenizacion comparada: sirve como referencia para medir el impacto de SuperBPE frente a BPE clasico en fertilidad y longitud de secuencia.
- Fine-tuning de modelos pequenos en polaco: un vocabulario de 262 089 entradas puede resultar excesivo para modelos muy pequenos, pero es adecuado para modelos de 1B a 8B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fertilidad en conjunto de validacion ponderado:

| Idioma / dominio | Fertilidad (tokens por palabra) |
|---|---|
| Polaco | 6,50 |
| Ingles | 6,67 |
| Codigo | 5,20 |
| Aleman | 5,23 |
| Espanol | 5,51 |
| Frances | 5,46 |

No se proporcionan comparaciones con tokenizadores de referencia (por ejemplo, GPT-4o, Llama 3 o Mistral) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica para el tokenizador en si; el consumo de memoria es minimo (unos pocos MB para cargar `tokenizer.json`).
- GPU recomendadas: ninguna en concreto; la tokenizacion se ejecuta en CPU y, si se integra en un pipeline de inferencia, comparte GPU con el modelo de lenguaje.
- Cabe en cualquier consumer GPU: si, porque el tokenizador no ocupa VRAM relevante. El modelo que lo use determinara los requisitos.
- Opciones de despliegue: `transformers` (via `AutoTokenizer`), `tokenizers` (carga directa de `tokenizer.json`), y cualquier framework que acepte tokenizadores Hugging Face (vLLM, TGI, llama.cpp si se convierte el vocabulario). No se documenta compatibilidad directa con GGUF ni con Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Con 262 089 entradas, el coste por token es ligeramente superior al de tokenizadores de 32K-128K, pero sigue siendo despreciable frente al coste de inferencia del LLM.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Idiomas principales | Licencia |
|---|---|---|---|---|
| Slayer SuperBPE 256K v2 | 262 089 | SuperBPE en dos etapas, byte-level | pl, en, de, es, fr, codigo, agentes | Apache 2.0 |
| Tokenizador Llama 3 | 128 256 | BPE byte-level | en dominante, multilingue limitado | Llama 3 Community License |
| Tokenizador Mistral / Tekken | 131 072 | BPE byte-level | en, fr, multilingue | Apache 2.0 (Tekken) |
| Tokenizador GPT-4o (o200k) | 200 000 | BPE byte-level | multilingue | Propietaria |

No se dispone de datos de fertilidad de los tokenizadores comparados en la informacion proporcionada, por lo que la comparacion se limita a vocabulario, enfoque y licencia. El Slayer SuperBPE destaca por su vocabulario mas grande (262 089) y por el sesgo explicito hacia el polaco, mientras que los tokenizadores de Llama 3 y Mistral estan mas orientados al ingles.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto ni razona por si mismo.
- El reparto del corpus esta sesgado hacia el polaco (41 %); el rendimiento en otros idiomas europeos es correcto pero no optimizado.
- Los tags de Hugging Face solo listan pl y en, mientras que la model card declara pl, en, de, es y fr; conviene verificar el soporte real de aleman, espanol y frances en produccion.
- El vocabulario de 262 089 entradas incrementa el tamano de la matriz de embeddings del modelo que lo use, lo que puede ser desventajoso en modelos pequenos.
- No se documenta compatibilidad con formatos GGUF, Ollama ni llama.cpp; la integracion en esos ecosistemas requeriria conversion manual.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y sin validacion comunitaria extensa.
- No se han publicado benchmarks de calidad downstream (perplejidad, MMLU, etc.) que respalden las cifras de fertilidad.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-256k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
