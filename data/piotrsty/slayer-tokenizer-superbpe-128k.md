# PiotrSty/slayer-tokenizer-superbpe-128k

## Resumen

Slayer Tokenizer SuperBPE-128k (Hipek) es un tokenizador de nivel de byte basado en SuperBPE, publicado por el usuario PiotrSty en Hugging Face. Se trata de la variante de 128k de una familia que incluye versiones de 64k, 128k y 256k, y su vocabulario final es de 130 816 tokens. No es un modelo de lenguaje, sino el componente de tokenizacion que acompanaria a un LLM; su interes reside en las metricas de eficiencia de compresion que declara el autor sobre un conjunto de evaluacion held-out de 1341 muestras en polaco y 635 en ingles.

El tokenizador combina una primera fase de BPE de nivel de byte con normalizacion NFC y un patron regex de tipo cl100k-r2l que genera 114 432 tokens, seguida de una segunda fase SuperBPE con maxlen=32 y max_sym=8 que anade 16 384 tokens adicionales. El corpus de entrenamiento declarado tiene una composicion multilingue y de codigo: 40 por ciento polaco, 35 por ciento ingles, 15 por ciento codigo y 10 por ciento JSON de agente, lo que sugiere un diseno orientado tanto a texto natural como a flujos de agentes y tool calling.

La relevancia actual del artefacto esta en su propuesta de tokenizacion bilingue polaco-ingles con fertilidad baja (1.14 en polaco y 0.98 en ingles), round-trip del 100 por ciento y ausencia de descomposicion NFD, caracteristicas que reducen el coste por token en lenguas eslavas con diacriticos. La licencia Apache-2.0 facilita su integracion en pipelines comerciales. No obstante, el repositorio no incluye pesos de modelo ni benchmarks de tareas, por lo que su evaluacion debe limitarse a las metricas de tokenizacion reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE (BPE de dos fases) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (artefacto de tokenizador; no se especifica el formato de fichero en la model card) |

Datos adicionales declarados por el autor:

| Parametro | Valor |
|---|---|
| Vocabulario total | 130 816 tokens |
| Fase 1 (BPE byte-level) | 114 432 tokens, NFC, regex cl100k-r2l |
| Fase 2 (SuperBPE) | +16 384 tokens, maxlen=32, max_sym=8 |
| Normalizacion | NFC (lossless) |
| Composicion del corpus | PL 0.40 / EN 0.35 / codigo 0.15 / JSON de agente 0.10 |
| Fertility PL / EN | 1.14 / 0.98 |
| NFD % | 0.00 |
| Round-trip | 100% |
| Conjunto de evaluacion | 1341 muestras PL + 635 muestras EN |

## Arquitectura y entrenamiento

El tokenizador sigue una receta de dos etapas. La primera etapa aplica BPE de nivel de byte sobre texto normalizado en NFC, usando un patron regex de tipo cl100k-r2l, y produce un vocabulario base de 114 432 tokens. La segunda etapa aplica SuperBPE, una extension que permite fusiones de mayor longitud (maxlen=32) y un numero maximo de simbolos por fusion (max_sym=8), anadiendo 16 384 tokens hasta alcanzar los 130 816. La normalizacion NFC se declara como lossless, lo que garantiza que la conversion no pierde informacion y contribuye al round-trip del 100 por ciento.

El corpus de entrenamiento declarado es una mezcla ponderada de polaco (40 por ciento), ingles (35 por ciento), codigo (15 por ciento) y JSON de agente (10 por ciento). No se especifica el numero de tokens de entrenamiento ni la procedencia concreta de los datos. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable al tratarse de un tokenizador y no de un modelo generativo. La innovacion tecnica destacable es la combinacion de SuperBPE con un reparto de vocabulario que reserva capacidad tanto para texto natural bilingue como para sintaxis de codigo y estructuras JSON propias de agentes.

## Capacidades

- Segmentacion de texto polaco e ingles con fertilidad declarada de 1.14 y 0.98 tokens por palabra, respectivamente.
- Codificacion y decodificacion byte-level con round-trip del 100 por ciento sobre el conjunto de evaluacion.
- Normalizacion NFC sin descomposicion NFD (0.00 por ciento), adecuada para texto con diacriticos del polaco.
- Cobertura de codigo fuente gracias al 15 por ciento del corpus dedicado a codigo.
- Cobertura de estructuras JSON orientadas a agentes, con un 10 por ciento del corpus dedicado a JSON de agente.
- Compatibilidad con el esquema de pipeline token-classification declarado en el repositorio.
- No se declaran capacidades de generacion, razonamiento, vision, audio, tool calling ni modo thinking, ya que el artefacto es un tokenizador.

## Casos de uso

- Preprocesado de corpus polaco para entrenamiento de LLM: el tokenizador reduce el numero de tokens por palabra en polaco a 1.14, lo que disminuye el coste computacional y la longitud efectiva de las secuencias en comparacion con tokenizadores entrenados solo en ingles.
- Integracion en pipelines de agentes con salida JSON: la reserva del 10 por ciento del corpus a JSON de agente permite representar estructuras de llamadas a herramientas con menos tokens, lo que agiliza el parseo y reduce errores de formato.
- Tokenizacion de codigo en entornos de desarrollo asistido: el 15 por ciento de codigo en el corpus facilita la segmentacion de identificadores y sintaxis habituales en tareas de autocompletado o generacion.
- Sistemas bilingues polaco-ingles de atencion al cliente: al cubrir ambos idiomas con fertilidad cercana a 1, el mismo vocabulario sirve para conversaciones mixtas sin penalizacion severa en ninguno de los dos.
- Investigacion en tokenizacion multilingue: la receta de dos fases y las metricas publicadas permiten reproducir y comparar variantes de 64k, 128k y 256k dentro de la misma familia.
- Normalizacion y limpieza de texto para indexacion o busqueda: la garantia de round-trip del 100 por ciento y la normalizacion NFC sin NFD permiten almacenar y recuperar texto sin perdida de caracteres.
- Evaluacion comparativa de eficiencia de compresion: las metricas de fertility sobre 1341 muestras PL y 635 EN sirven como referencia para contrastar otros tokenizadores en lenguas eslavas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertility PL | 1.14 |
| Fertility EN | 0.98 |
| NFD % | 0.00 |
| Round-trip | 100% |
| Vocabulario | 130 816 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el artefacto es un tokenizador y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU y se ejecuta en CPU con memoria despreciable.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU consumer: si, aunque no es necesario; el coste es de CPU.
- Opciones de despliegue: integracion como componente de la libreria transformers o mediante implementaciones de BPE de nivel de byte; la model card no especifica librerias concretas ni ficheros de vocabulario.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertility PL | Fertility EN | Licencia |
|---|---|---|---|---|---|
| Slayer SuperBPE-128k | 130 816 | pl, en | 1.14 | 0.98 | Apache-2.0 |
| Slayer SuperBPE-64k | no disponible | pl, en | no disponible | no disponible | Apache-2.0 |
| Slayer SuperBPE-256k | no disponible | pl, en | no disponible | no disponible | Apache-2.0 |

Las variantes de 64k y 256k pertenecen a la misma familia segun la model card, pero no se aportan sus metricas ni sus tamanos de vocabulario. No se dispone de datos de tokenizadores alternativos comparables (por ejemplo, cl100k o Llama 3) en la informacion proporcionada, por lo que la comparativa externa se considera no disponible.

## Limitaciones y advertencias

- El repositorio no incluye pesos de modelo ni benchmarks de tareas; su utilidad esta limitada al componente de tokenizacion.
- La cobertura linguistica declarada se restringe a polaco e ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- El corpus de entrenamiento mezcla codigo y JSON de agente, lo que puede sesgar el vocabulario hacia esos dominios en detrimento de texto literario o conversacional.
- No se especifica el numero de tokens de entrenamiento ni la procedencia de los datos, lo que dificulta auditar sesgos de dominio.
- Las metricas de fertility se han medido sobre un conjunto held-out de 1341 muestras PL y 635 EN; su extrapolacion a otros corpus no esta garantizada.
- El pipeline declarado es token-classification, lo que puede inducir a confusion sobre el uso previsto del artefacto.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la integridad del vocabulario antes de desplegarlo en produccion.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion comunitaria independiente de las metricas declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-128k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
