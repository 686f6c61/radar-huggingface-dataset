# PiotrSty/slayer-tokenizer-superbpe-32k

## Resumen
HIP-polish-superbpe-32k (identificador en Hugging Face: `PiotrSty/slayer-tokenizer-superbpe-32k`) es un tokenizador byte-level de tipo SuperBPE con un vocabulario de 32 732 tokens, desarrollado por Piotr Styla y orientado a polaco e inglés. No es un modelo de lenguaje, sino el componente de tokenización que precede a un transformer: convierte texto bruto en secuencias de identificadores enteros. Su propuesta técnica central es la combinación de BPE byte-level sin normalización (round-trip lossless del 100 % sobre NFD, saltos de línea y caracteres NUL) con una segunda fase SuperBPE que fusiona tokens más allá de los límites de palabra.

La relevancia de esta versión de 32k radica en su equilibrio entre tamaño de vocabulario y fertilidad: 1,47 en polaco y 1,19 en inglés sobre un conjunto de validación de 1 341 muestras en polaco y 635 en inglés. El polaco es un idioma morfológicamente rico y la fertilidad es la métrica crítica para estimar coste de contexto y latencia en lenguas eslavas, donde los tokenizadores dominantes entrenados sobre todo en inglés suelen fragmentar palabras en exceso. El tokenizador se presenta como parte de una familia 32k/64k/128k/256k que cubre distintos compromisos de vocabulario, y su corpus de entrenamiento incluye una fracción explícita de JSON de agente (10 %), lo que lo hace relevante para pipelines de tool calling y agentes.

## Especificaciones tecnicas
Este artefacto es un tokenizador, no un modelo de parámetros; las filas propias de un transformer (parámetros totales, cuantización, formato de pesos) se indican como no disponibles o no aplicables.

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE (BPE byte-level en fase 1 + SuperBPE en fase 2) |
| Parametros totales | No aplicable (tokenizador; no disponible número de parámetros) |
| Parametros activos | No aplicable |
| Longitud de contexto | No aplicable (no disponible; depende del modelo que consuma el tokenizador) |
| Tipos de cuantizacion | No aplicable |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (artefacto de tokenizador; no se especifica formato de fichero en la información proporcionada) |
| Vocabulario | 32 732 tokens |
| Fertilidad | 1,47 en polaco / 1,19 en inglés (conjunto de validación: 1 341 PL + 635 EN) |
| Round-trip | 100 % lossless (incluye NFD, saltos de línea y NUL) |
| Normalizacion | Ninguna (BPE byte-level sin normalización) |
| Regex de pre-tokenización | cl100k-r2l |
| Tokens de byte | 256 completos |

## Arquitectura y entrenamiento
El tokenizador se construye en dos fases. La fase 1 aplica BPE byte-level con los 256 tokens de byte completos, sin ninguna normalización Unicode o de espacios, lo que garantiza la reversibilidad exacta: cualquier texto de entrada se reconstruye bit a bit, incluidas formas NFD, saltos de línea y NUL. La pre-tokenización usa el patrón regex cl100k-r2l. La fase 2 aplica SuperBPE con `maxlen=32` y `max_sym=8`, lo que permite aprender fusiones que atraviesan fronteras de palabra y genera tokens más largos que el BPE convencional, reduciendo la longitud de secuencia para textos repetitivos como código y estructuras JSON.

La composición del corpus de entrenamiento es: 40 % polaco, 35 % inglés, 15 % código y 10 % JSON de agente. Esta distribución explica la presencia de una cuota alta de código (15 %) y de JSON de agente (10 %), poco habituales en tokenizadores generalistas, y condiciona tanto la fertilidad como el comportamiento en dominios estructurados. No se informa del número total de tokens de entrenamiento, de la fuente concreta de los textos ni de la semilla o hiperparámetros completos del proceso, por lo que esos datos quedan como no disponibles.

## Capacidades
- Codificación y decodificación byte-level lossless: round-trip del 100 % documentado sobre el conjunto de validación, incluidas líneas partidas, formas NFD y caracteres NUL.
- Fertilidad baja en polaco (1,47) e inglés (1,19), lo que reduce el número de tokens por palabra respecto a tokenizadores entrenados solo en inglés.
- Pre-tokenización basada en regex cl100k-r2l, reutilizando el patrón de segmentación de la familia cl100k.
- Vocabulario de 32 732 tokens, adecuado para modelos compactos y contextos en los que el coste de la matriz de embeddings sea significativo.
- Cobertura explícita de código (15 % del corpus) y de JSON de agente (10 %), lo que favorece la tokenización de carga útil de tool calling.
- Soporte de dos idiomas: polaco e inglés.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni visión: el artefacto es exclusivamente un tokenizador.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso
- Entrenamiento de modelos polacos desde cero: el 32k de vocabulario con fertilidad 1,47 permite reducir hasta un 30-40 % la longitud de secuencia frente a tokenizadores de vocabulario mayor entrenados en inglés, con la consiguiente reducción de coste de attention en contextos largos. Se usaría como tokenizador fijo en la fase de pre-tokenización del dataset.
- Ajuste fino de un modelo existente al polaco: sustituir el tokenizador original por este y re-inicializar la matriz de embeddings para mejorar la compresión de texto en eslavo, midiendo la fertilidad del corpus objetivo antes y después.
- Agentes y tool calling con salida JSON: la cuota del 10 % de JSON de agente en el corpus y la fase SuperBPE generan tokens que cubren estructuras de llamada habituales, lo que reduce el número de tokens por turno en bucles de agente multi-paso.
- Generación de código asistida: con un 15 % de código en el entrenamiento y el regex cl100k-r2l, el tokenizador mantiene la segmentación de espacios y símbolos típica de lenguajes de programación mientras admite comentarios e identificadores polacos con fertilidad baja.
- Pipelines de encuentro entre polaco e inglés: modelos de traducción y de clasificación bilingües se benefician de un vocabulario que cubre ambos idiomas con fertilidades comparables (1,47 y 1,19), evitando que el polaco pague un sobrecoste de tokenización sistémico.
- Verificación de entradas con rigor de byte: en sistemas que deben procesar NFD, CRLF o NUL sin alteración (logs, ficheros, protocolos binarios textualizados), el round-trip lossless del 100 % permite usar el tokenizador como capa reversible de serialización.
- Benchmark de tokenizadores: sirve como referencia reproducible (con DOI y licencia Apache-2.0) para comparar fertilidad y coste de secuencia frente a SentencPiece o tiktoken en corpus polacos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el artefacto es un tokenizador y no un modelo de lenguaje. Los únicos datos métricos publicados son los del tokenizador:

| Metrica | Valor | Conjunto |
|---|---|---|
| Fertilidad PL | 1,47 | Validación: 1 341 muestras PL |
| Fertilidad EN | 1,19 | Validación: 635 muestras EN |
| Round-trip | 100 % (lossless) | Incluye NFD, saltos de línea y NUL |
| Vocabulario | 32 732 tokens | — |

## Requisitos de hardware
- VRAM de inferencia: no aplicable directamente; el coste en memoria de un tokenizador de 32 732 entradas es del orden de unos pocos MB, despreciable frente al modelo que lo consume.
- GPU: no requiere GPU; es un artefacto de CPU. En el modelo que lo use, el coste de la matriz de embeddings es de `32732 × d_model` parámetros, por ejemplo unos 134 M de parámetros para `d_model=4096` (cálculo derivado del tamaño de vocabulario, no publicado por el autor).
- GPU de consumo: no aplicable al tokenizador en sí; el modelo que lo use dependerá de su propio tamaño.
- Opciones de despliegue: no se han documentado integraciones concretas con vLLM, llama.cpp, Ollama o TGI. El formato de fichero del tokenizador no está especificado en la información disponible, por lo que la compatibilidad con esas herramientas no puede confirmarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Tokenizador | Vocabulario | Idiomas | Round-trip lossless | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIP-polish-superbpe-32k | 32 732 | pl, en | 100 % documentado | Apache-2.0 | Hugging Face (`PiotrSty/slayer-tokenizer-superbpe-32k`) |
| cl100k_base (regex de referencia) | 100 000 aprox. | mayoritariamente inglés | no documentado en la información disponible | propietario (OpenAI) | vía herramientas de OpenAI |
| Variantes de la familia HIP 64k/128k/256k | 64k / 128k / 256k (según la familia anunciada) | pl, en | no disponible en la información proporcionada | Apache-2.0 (heredada, no verificada) | no disponible en la información proporcionada |

No se dispone de datos de fertilidad de los comparadores en el mismo conjunto de validación, por lo que no es posible establecer comparaciones cuantitativas directas.

## Limitaciones y advertencias
- No se han publicado métricas de sesgo. El corpus de entrenamiento (40 % PL, 35 % EN, 15 % código, 10 % JSON de agente) sesga el tokenizador hacia esos dominios; su comportamiento en otros idiomas o en texto literario no está medido.
- No se informa del número de tokens de entrenamiento ni de la procedencia de los datos; no es posible auditar la composición real del corpus.
- La ficha original y la API de Hugging Face usan nombres distintos para el artefacto (`slayer-tokenizer-superbpe-32k` frente a `HIP-polish-superbpe-32k`); al integrarlo conviene verificar el identificador exacto del repositorio y del fichero de vocabulario.
- El campo `pipeline_tag` del repositorio es `token-classification`, lo que puede confundir a las herramientas de descubrimiento: no es un modelo de clasificación de tokens entrenado, sino un tokenizador.
- La licencia Apache-2.0 obliga a conservar el fichero `NOTICE` y la atribución al redistribuir.
- Al ser un tokenizador no genera texto ni toma decisiones: no tiene riesgo de alucinación propio, pero condiciona la longitud de contexto efectiva y la calidad de la representación del modelo que lo use.
- La fertilidad se ha medido sobre 1 976 muestras de validación; no hay datos sobre dominios especializados (medicina, jurídico, matemáticas) ni sobre texto altamente fragmentado.
- No se especifica el formato de serialización del tokenizador, por lo que la compatibilidad con tokenizadores rápidos o con herramientas de inferencia debe comprobarse antes de adoptarlo en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-32k
- DOI: 10.57967/hf/12884 (https://doi.org/10.57967/hf/12884)
- Fabryka AI (proyecto Slayer y benchmarks abiertos de tokenizadores): https://fabryka.ai/
- Repositorio citado en la model card para la variante renombrada: https://huggingface.co/PiotrSty/HIP-polish-superbpe-32k
