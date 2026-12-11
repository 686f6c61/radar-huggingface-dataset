# SlayerLab/slayer-tokenizer-v10-256k-pathpiece

## Resumen

Slayer Tokenizer v10 — 256K PathPiece es un tokenizador byte-level de tipo shortest-path desarrollado por SlayerLab (Fabryka AI). No es un modelo de lenguaje, sino el componente de tokenizacion que acompana a la familia de modelos Slayer. Emplea un vocabulario de 262.144 entradas, de las cuales 256 estan reservadas como tokens especiales en el rango de IDs 65280 a 65535, y esta disenado para segmentar texto y codigo en polaco e ingles con un sesgo explicito hacia contenido tecnico (codigo, matematicas, JSON, YAML y texto de tool-calls).

La relevancia de este lanzamiento esta en su receta de construccion: un vocabulario BPE de dos etapas entrenado con un presupuesto de muestreo de 2,3 GB, convertido despues a un modelo Unigram de Hugging Face para permitir segmentacion por camino minimo (PathPiece) sin alterar el mapeo token-a-ID. Frente a la variante de 128K, esta version se entreno directamente a 256K en lugar de rellenarse, lo que segun el autor evita artefactos de padding en el vocabulario.

El tokenizador declara una compresion media de 5,5596 bytes por token en los 11 benchmarks de texto por defecto y 5,3480 bytes por token en los 15 benchmarks de texto totales de su leaderboard interno. Estas cifras son medidas de compresion, no de calidad de modelo, y el propio autor advierte que un menor numero de tokens no implica mejor calidad linguistica ni menor tiempo hasta alcanzar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE de dos etapas convertido a Unigram para segmentacion PathPiece |
| Parametros totales | no disponible (no es un modelo de lenguaje; 262.144 entradas de vocabulario) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | no aplica (artefacto de tokenizacion, no de pesos) |
| Idiomas soportados | pl, en (receta de entrenamiento incluye tambien de, fr, es y contenido de codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | tokenizer.json (formato Hugging Face); sin exportacion GGUF |

## Arquitectura y entrenamiento

El vocabulario se construyo como un BPE de dos etapas con 65.536 slots de superpalabras, entrenado con semilla `tok64k`, pre-tokenizador `clean-lines-xd3-tna` y sin normalizacion Unicode NFC. Posteriormente se convirtio a un modelo Unigram de Hugging Face para habilitar la segmentacion por camino minimo (PathPiece), preservando intacto el mapeo token-a-ID. El resultado es un tokenizador byte-level: garantiza round-trip exacto de bytes, lo que permite reconstruir el texto original bit a bit, incluidos caracteres de control, saltos de linea LF/CR/CRLF y caracteres fuera del plano basico multilingue (BMP).

La receta de entrenamiento incluye polaco, ingles, aleman, frances, espanol, codigo, matematicas, texto de tool-calls, JSON y YAML. El autor reporta verificaciones tecnicas de 534/534 sondas superadas tanto para la fuente BPE como para la exportacion PathPiece, cubriendo escenarios NFC/NFD, variantes de salto de linea, caracteres de control, caracteres fuera del BMP y cadenas que contienen literalmente tokens especiales. La medicion de compresion se valido con dos implementaciones independientes sobre los 16 datasets del Slayer of Tokenizers Leaderboard, con concordancia en las 64 celdas dentro de una tolerancia absoluta de 1e-9 y una diferencia maxima de 5,55e-17.

## Capacidades

- Tokenizacion byte-level con round-trip exacto: reconstruye el texto original sin perdida, incluidos bytes no validos como UTF-8.
- Segmentacion PathPiece por camino minimo sobre un modelo Unigram, con 262.144 entradas de vocabulario.
- Sin normalizacion Unicode: preserva la forma exacta del texto de entrada (NFC y NFD se tratan como secuencias distintas).
- Manejo correcto de saltos de linea LF, CR y CRLF, caracteres de control y caracteres fuera del BMP.
- Tratamiento literal de cadenas que coinciden con tokens especiales mediante `split_special_tokens=True` o `encode_special_tokens = True`.
- 256 tokens especiales reservados en el rango 65280–65535, con IDs fijos para `<|eot|>` (65280), `<|bos|>` (65281), `<|pad|>` (65282), `<|im_start|>` (65283) e `<|im_end|>` (65284).
- No inserta BOS/EOS automaticamente.
- Cobertura declarada de polaco e ingles, con presencia en la receta de aleman, frances, espanol, codigo, matematicas, tool-calls, JSON y YAML.

## Casos de uso

- Preprocesamiento de corpus polaco-ingles: el tokenizador esta optimizado para ambos idiomas y permite tokenizar grandes volumenes de texto con una compresion media de 5,3480 bytes por token en los 15 benchmarks de texto, reduciendo el numero de tokens por documento.
- Tokenizacion de codigo fuente en pipelines de entrenamiento: la receta incluye codigo y matematicas, por lo que es adecuado para preparar datasets de instruccion o de continuacion de codigo donde la preservacion exacta de bytes es critica.
- Serializacion de tool-calls y JSON/YAML: los IDs especiales `<|im_start|>` e `<|im_end|>` permiten delimitar turnos de conversacion y payloads estructurados en formatos de agente.
- Construccion de un modelo de lenguaje propio desde cero: al ser un tokenizador independiente con licencia Apache-2.0, puede usarse como cabecera de vocabulario en un entrenamiento nuevo, con la advertencia de que el autor modela un coste de USD 735,48 para un cuerpo de 1B con cabeza de vocabulario directa y USD 608,58 con cabeza factorizada de rango 1024.
- Evaluacion comparativa de tokenizadores: el paquete esta disenado para reproducir las mediciones del Slayer of Tokenizers Leaderboard, lo que permite contrastar su compresion frente a otros tokenizadores en los mismos 16 datasets.
- Procesamiento de texto multilingue con requisitos de fidelidad byte a byte: util en tareas donde la normalizacion Unicode degradaria la entrada, como analisis forense de texto, diffing de documentos o verificacion de integridad de cadenas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Bytes/token medio, 11 benchmarks de texto por defecto | 5,5596 |
| Bytes/token medio, 15 benchmarks de texto totales | 5,3480 |
| Coste modelado, throughput constante de modelo 32K | USD 511,66 |
| Coste modelado, cuerpo 1B con cabeza de vocabulario directa | USD 735,48 |
| Coste modelado, cuerpo 1B con cabeza factorizada de rango 1024 | USD 608,58 |

Los costes son estimaciones analiticas derivadas de la compresion, no facturas de entrenamiento ni mediciones de calidad del modelo. La columna de cabeza factorizada representa una arquitectura distinta, no una aceleracion medida. No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el tokenizador es un artefacto de CPU que no requiere GPU.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: libreria `transformers` mediante `AutoTokenizer`; API `tokenizers` con `encode_special_tokens = True`; endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponible. El unico dato de rendimiento publicado es la compresion en bytes por token, no una medida de velocidad de tokenizacion.
- Exportacion GGUF: no incluida; el autor no reclama compatibilidad con llama.cpp ni paridad entre motores para esta variante de 256K.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Normalizacion | Licencia | Formato |
|---|---:|---|---|---|---|
| Slayer Tokenizer v10 256K PathPiece | 262.144 | pl, en (+ de, fr, es en receta) | ninguna | Apache-2.0 | tokenizer.json (HF Unigram) |
| Slayer Tokenizer v10 128K (referencia del autor) | 131.072 | pl, en | ninguna | Apache-2.0 | tokenizer.json |
| Slayer Tokenizer v10 32K (variante del autor) | 32.768 | pl, en | ninguna | Apache-2.0 | tokenizer.json |

La informacion disponible no incluye tokenizadores de terceros con los que comparar directamente; el propio autor senala que el tokenizador de 128K publicado sigue siendo la referencia y que no se completo una replicacion completa del entrenamiento a 128K para esta release. Los IDs especiales de esta variante de 256K difieren de los de la variante de 32K, por lo que no deben reutilizarse IDs codificados a mano.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas. Solo segmenta texto en tokens.
- Solapamiento de fuentes de entrenamiento con `wiki_pl`, `wiki_en`, `qa_pl_poquad` y `agent_glaive`; estas cuatro columnas requieren marcadores de solapamiento en el leaderboard y el autor lo califica como evaluacion exploratoria, no como prueba de generalizacion sobre datos no vistos.
- La release no incluye una replicacion completa del entrenamiento a 128K, por lo que la comparacion con el tokenizador de referencia de 128K es parcial.
- No hay exportacion GGUF ni garantia de compatibilidad con llama.cpp o paridad entre motores para esta variante de 256K.
- Un menor numero de tokens no implica mejor calidad de modelo ni menor tiempo hasta alcanzar calidad; las cifras de coste son estimaciones analiticas.
- Sin normalizacion Unicode: textos equivalentes en NFC y NFD produciran secuencias de tokens distintas, lo que puede afectar a la consistencia en pipelines que mezclan fuentes normalizadas y no normalizadas.
- Los IDs de tokens especiales difieren de la variante de 32K; reutilizar IDs fijos de otra variante provocara errores silenciosos.
- No inserta BOS/EOS automaticamente, lo que exige gestion explicita en el codigo de entrenamiento e inferencia.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a `LICENSE` para los terminos completos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SlayerLab/slayer-tokenizer-v10-256k-pathpiece
- Leaderboard Slayer of Tokenizers: https://huggingface.co/spaces/SlayerLab/slayer-of-tokenizers-leaderboard
