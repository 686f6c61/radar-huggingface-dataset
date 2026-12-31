# PiotrSty/HIP-korean-32k

## Resumen

HIP-korean-32k es un tokenizador byte-level BPE para coreano con un vocabulario de 32.000 tokens, publicado por PiotrSty bajo licencia Apache 2.0. No es un modelo de lenguaje, sino el componente de tokenizacion que se usaria como base para entrenar o adaptar un LM en coreano; la model card lo presenta como la variante orientada a calidad de la familia HIP Korean, frente a la variante de 128.000 tokens orientada a compresion.

El tokenizador desactiva la normalizacion Unicode (`normalizer = null`), de modo que las silabas Hangul permanecen en forma precompuesta sin penalizacion NFD, y activa `byte_fallback = true`, lo que garantiza ida y vuelta sin perdida para cualquier secuencia de bytes, incluidos emoji y bytes crudos. No define tokens especiales (`unk_token = null`, sin BOS/EOS/PAD).

Su relevancia actual radica en la comparativa publicada por el autor: con 32.000 tokens obtiene 0,744 tokens por silaba Hangul en Wikipedia coreana y 0,881 en C4 coreano, frente a 0,886 y 1,106 de klue/roberta-large y 1,227 y 1,206 de o200k (GPT-4o). La tesis del autor es que un vocabulario mas pequeno mantiene reducida la cabeza de embeddings/salida y mejora la eficiencia de muestras del LM a igual presupuesto de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level Byte-Pair Encoding (BPE) |
| Parametros totales | no disponible (no es un modelo de lenguaje; es un tokenizador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el sufijo "32k" se refiere al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | fichero de tokenizador de la libreria `tokenizers` (JSON `tokenizer.json`); no disponible el detalle exacto de ficheros publicados |
| Tamano de vocabulario | 32.000 tokens |
| Normalizacion Unicode | desactivada (`normalizer = null`) |
| Byte fallback | activado (`byte_fallback = true`) |
| Tokens especiales | ninguno (`unk_token = null`, sin BOS/EOS/PAD) |

## Arquitectura y entrenamiento

Se trata de un tokenizador BPE a nivel de byte entrenado sobre texto coreano de licencia abierta, segun indica la model card. La configuracion busca tres propiedades verificadas por el autor: ida y vuelta sin perdida gracias a `byte_fallback`, penalizacion NFD del 0 % al no aplicar normalizacion Unicode, e integridad silabica, es decir, se conservan silabas Hangul completas sin descomposicion en jamo.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del corpus ni el procedimiento de entrenamiento del BPE (tamano de muestra, criterios de filtrado, semilla). El unico dato de evaluacion es el ratio de tokens por silaba Hangul medido sobre una muestra de Wikipedia coreana y el subconjunto coreano de C4, con el mismo metodo para todos los tokenizadores comparados. El autor agradece al equipo de Fabryka AI por el proyecto Slayer y por los benchmarks y talleres abiertos de tokenizadores en los que se basa el trabajo.

## Capacidades

- Tokenizacion y detokenizacion de texto coreano en Hangul con vocabulario de 32.000 tokens.
- Codificacion sin perdida de cualquier secuencia de bytes mediante `byte_fallback`, incluidos bytes crudos y emoji.
- Preservacion de silabas Hangul precompuestas: no descompone en jamo ni aplica normalizacion NFD.
- Compresion medida de 0,744 tokens por silaba Hangul en Wikipedia coreana y 0,881 en C4 coreano.
- Sin tokens especiales predefinidos: el usuario debe anadir BOS/EOS/PAD/UNK si su pipeline los requiere.
- No dispone de capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Entrenamiento de un LM coreano desde cero: usar el tokenizador como capa de entrada y salida con un vocabulario de 32.000 tokens reduce el tamano de la matriz de embeddings y de la cabeza de salida, lo que segun el autor mejora la eficiencia de muestras a igual presupuesto de parametros.
- Adaptacion de un modelo preentrenado al coreano: sustituir el tokenizador original por HIP-korean-32k y reentrenar embeddings y cabeza de salida cuando se busque una compresion mejor que la de tokenizadores multilingues como o200k (1,227 frente a 0,744 tokens por silaba en Wikipedia coreana).
- Preprocesado de corpus coreanos para analisis o indexacion: la tokenizacion determinista y sin perdida permite calcular longitudes en tokens, construir indices invertidos o estimar costes de contexto antes de pasar el texto a un modelo.
- Pipelines de investigacion sobre morfologia coreana: al mantener silabas completas y no descomponer en jamo, el tokenizador sirve para experimentos que necesitan preservar la integridad silabica del Hangul.
- Evaluacion comparativa de tokenizadores: los ratios publicados (Wikipedia coreana y C4 coreano) permiten usarlo como referencia en benchmarks propios de compresion para coreano.
- Manejo de texto ruidoso o mixto: gracias a `byte_fallback`, contenidos con emoji, simbolos raros o bytes arbitrarios se codifican y decodifican sin errores, algo util en scrapers y datasets web sin limpieza exhaustiva.

## Benchmarks y rendimiento

Resultados publicados en la model card: tokens por silaba Hangul (menor es mejor), medidos sobre texto coreano reservado (muestra de Wikipedia coreana y subconjunto coreano de C4) con el mismo metodo para todos los tokenizadores.

| Tokenizador | Vocabulario | ko-wiki | c4-ko |
|---|---:|---:|---:|
| HIP-korean-32k | 32.000 | 0,744 | 0,881 |
| klue/roberta-large | 32.000 | 0,886 | 1,106 |
| kanana-2-30b | 131.072 | 0,950 | 0,991 |
| HIP-korean-128k | 128.000 | 0,601 | 0,700 |
| o200k (GPT-4o) | 200.019 | 1,227 | 1,206 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el artefacto es un tokenizador.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizador BPE de 32.000 tokens es una estructura de datos en CPU y no requiere GPU.
- GPU recomendadas: no aplica; puede ejecutarse en cualquier CPU. La carga y tokenizacion de texto son operaciones de memoria y CPU.
- GPU de consumo: no aplica; el coste es despreciable frente a cualquier modelo de lenguaje al que acompane.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (`Tokenizer.from_pretrained("PiotrSty/HIP-korean-32k")`); al exportarse habitualmente como `tokenizer.json`, es compatible con `transformers`, `vLLM`, `TGI` y `llama.cpp` cuando se integra en un pipeline de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del volumen de texto, y en la practica quedan dominados por el modelo de lenguaje, no por el tokenizador.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | ko-wiki (tokens/silaba) | c4-ko (tokens/silaba) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| HIP-korean-32k | 32.000 | 0,744 | 0,881 | Apache 2.0 | Hugging Face (PiotrSty) |
| HIP-korean-128k | 128.000 | 0,601 | 0,700 | no disponible en la informacion | Hugging Face (misma familia) |
| klue/roberta-large | 32.000 | 0,886 | 1,106 | no disponible en la informacion | Hugging Face (klue) |
| kanana-2-30b | 131.072 | 0,950 | 0,991 | no disponible en la informacion | Hugging Face (tokenizador de kanana-2-30b) |
| o200k (GPT-4o) | 200.019 | 1,227 | 1,206 | no disponible en la informacion | tokenizador de OpenAI |

Frente a HIP-korean-128k, la variante de 32.000 tokens comprime peor (0,744 frente a 0,601 en Wikipedia coreana) pero, segun el autor, favorece la calidad del modelo aguas abajo al reducir el tamano de la cabeza de embeddings. Frente a klue/roberta-large, con el mismo vocabulario de 32.000, mejora la compresion en ambas metricas. Frente a tokenizadores multilingues de gran vocabulario como o200k, la mejora en tokens por silaba es sustancial.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza y detokeniza. Cualquier ficha de "modelo" debe interpretarse en ese sentido.
- Sin tokens especiales: `unk_token = null` y no hay BOS/EOS/PAD, por lo que los pipelines que los esperan deben definirlos manualmente.
- Normalizacion Unicode desactivada: textos en forma NFD no se normalizan a NFC, lo que puede producir tokenizaciones distintas segun la forma Unicode del texto de entrada.
- Entrenado sobre texto coreano de licencia abierta; la model card no detalla la composicion del corpus, por lo que no se puede evaluar el sesgo de dominio (por ejemplo, peso de Wikipedia frente a texto conversacional).
- El sufijo "32k" del nombre se refiere al vocabulario, no a una ventana de contexto; no debe confundirse con un modelo de 32.000 tokens de contexto.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- Sin descargas ni likes en el momento de la consulta (0 y 0) y sin pipeline declarado: el artefacto no tiene validacion de la comunidad ni integracion automatica en `transformers` como modelo.
- Los ratios de compresion publicados provienen de dos dominios (Wikipedia coreana y C4 coreano); no hay datos para texto tecnico, juridico, conversacional o con mucho codigo.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-korean-32k
- Fabryka AI (agradecimiento en la model card): https://fabryka.ai/
- Repositorio y benchmarks de tokenizadores de Fabryka AI (proyecto Slayer): no disponible el enlace exacto en la informacion proporcionada
