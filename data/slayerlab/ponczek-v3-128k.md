# SlayerLab/pOnczek-v3-128k

## Resumen

pOnczek-v3-128k es un tokenizador de tipo byte-level con arquitectura de dos etapas SuperBPE, desarrollado por SlayerLab (Aleksander Ogrodzki). No es un modelo de lenguaje, sino el componente de tokenizacion que se situa delante de un modelo: convierte texto UTF-8 en secuencias de identificadores. Su vocabulario contiene 131.072 entradas, repartidas en 81.664 tokens BPE de nivel de palabra (etapa 1), 49.152 tokens multi-palabra SuperBPE (etapa 2) y 256 tokens especiales reservados.

El objetivo es mejorar la compresion sobre texto polaco, ingles, lenguas europeas (DE/FR/ES), codigo, matematicas, formatos estructurados y dialogos de agentes con tool calling, reduciendo el numero de tokens necesarios para representar el mismo texto. La etapa 2 agrupa secuencias de varias palabras dentro de una misma linea, lo que eleva los ratios de bytes por token (BPT) frente a tokenizadores BPE clasicos del mismo tamano.

Es relevante ahora porque el coste de inferencia depende directamente de la longitud de secuencia: un BPT mas alto implica menos tokens por documento y, por tanto, menor coste por token generado. El autor publica tres tamanos con la misma receta (32K, 64K y 128K) y una comparativa de compresion frente a su tokenizador previo y frente a Bielik-v3. La licencia es Apache-2.0 y el tokenizador es lossless: `decode(encode(text)) == text` para cualquier entrada UTF-8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE en dos etapas (SuperBPE) |
| Parametros totales | no disponible (no es un modelo de parametros; el vocabulario tiene 131.072 entradas) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el tokenizador no define ventana de contexto; el sufijo "128k" hace referencia al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no aplica (tokenizador, no modelo de pesos) |
| Idiomas soportados | pl, en, de, fr, es |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica; artefactos de tokenizador compatibles con `transformers` (tokenizer.json y ficheros asociados) |

## Arquitectura y entrenamiento

El tokenizador sigue la receta SuperBPE en dos etapas. La etapa 1 aprende tokens BPE de nivel de palabra con `max_token_length = 32`. La etapa 2 anade 49.152 tokens multi-palabra que solo se forman dentro de una misma linea: nunca cruzan saltos de linea ni secuencias de dos o mas espacios (indentacion). Ademas, se descartan tokens inalcanzables para garantizar que todas las entradas del vocabulario son validas y utilizables en la practica.

El texto de entrenamiento suma 1,6 GB con la siguiente composicion: polaco 41% (FineWeb-2 `pol_Latn` 34% + Wikipedia en polaco 7%), ingles 20% (FineWeb-Edu), codigo 19%, dialogos de tool calling y agentes 9%, matematicas 7% (FineMath-4+), lenguas europeas 2% (DE/FR/ES de FineWeb-2) y formatos estructurados 2% (JSON-RPC, YAML, TOML, XML, logs). Un 20% de los documentos polacos muestreados se incluyeron tambien en forma Unicode NFD.

Las reglas del pre-tokenizador son especificas: los saltos de linea consecutivos y los espacios o tabuladores finales antes de un salto se agrupan con el patron `[^\S\r\n]{0,16}[\r\n]{1,16}`; la indentacion de dos o mas espacios se preserva como piezas de espacio separadas; los numeros se dividen en grupos de hasta 3 digitos desde la derecha (`\p{N}{1,3}(?=(?:\p{N}{3})*(?!\p{N}))`), alineados con los separadores de millar; y no se aplica normalizacion Unicode. El vocabulario reserva 256 tokens especiales, entre ellos `<|eot|>`, `<|bos|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, las etiquetas think, `<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`, `<|untrusted_start|>`, `<|untrusted_end|>`, `<|fim_pad|>`, `<|repo_name|>` y `<|file_sep|>`. No se anaden BOS ni EOS de forma automatica.

## Capacidades

- Tokenizacion lossless de texto UTF-8 arbitrario: la decodificacion recupera exactamente la entrada original.
- Compresion reforzada en polaco, ingles, aleman, frances y espanol.
- Compresion especifica para codigo fuente, con soporte para indentacion preservada como piezas separadas.
- Compresion de expresiones matematicas y contenido cientifico (FineMath-4+).
- Compresion de dialogos de agentes y tool calling, con tokens especiales dedicados para llamadas y resultados de herramientas.
- Compresion de formatos estructurados: JSON-RPC, YAML, TOML, XML y logs.
- Tokens especiales para FIM (fill-in-the-middle) orientados a tareas de completado de codigo.
- Tokens especiales para delimitacion de contenido no confiable (`<|untrusted_start|>` / `<|untrusted_end|>`).
- Etiquetas think reservadas para modos de razonamiento explicito en el modelo que lo acompanhe.
- Manipulacion de numeros alineada con separadores de millar, util para texto financiero y tabular.
- Compatibilidad con la libreria `transformers` mediante `AutoTokenizer`.

## Casos de uso

- Preentrenamiento de modelos de lenguaje en polaco y lenguas europeas: el tokenizador reduce la longitud de secuencia por documento gracias a un BPT de 5,556 en polaco y 6,027 en ingles, lo que disminuye el coste computacional por token procesado durante el preentrenamiento.
- Modelos de codigo y asistentes de programacion: con un BPT de 4,060 en codigo y tokens FIM dedicados, es adecuado para tareas de completado en linea y relleno de huecos en editores.
- Agentes con tool calling: los tokens especiales `<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>` y `<|tool_result_end|>` permiten delimitar de forma inequivoca las llamadas y respuestas de herramientas en dialogos multi-turno.
- Procesamiento de datos estructurados y logs: la compresion en formatos estructurados (BPT 3,407) y la agrupacion de numeros por millares facilitan el tratamiento de JSON-RPC, YAML, TOML y trazas de sistema.
- Modelos matematicos y cientificos: el BPT de 4,898 en matematicas y la segmentacion de digitos alineada con separadores de millar reducen la fragmentacion de expresiones numericas.
- Pipelines multilingues europeos: cubre pl, en, de, fr y es con un BPT medio en lenguas europeas de 3,734, adecuado para sistemas de traduccion, resumen y clasificacion en estos idiomas.
- Entrenamiento de modelos pequenos y medianos con presupuesto ajustado: las variantes de 32K y 64K permiten reducir el tamano de la tabla de embeddings (la de 128K es el doble que la de 64K y el cuadruple que la de 32K) manteniendo ratios de compresion competitivos.

## Benchmarks y rendimiento

Los datos disponibles son de compresion (bytes UTF-8 por token, BPT), medidos sobre shards fuera de distribucion con `add_special_tokens=False`. Un BPT mas alto implica menos tokens para el mismo texto.

| Tokenizador | Vocab | PL | EN | Code | PRIMARY | EU | Math | Chat/Agent | Struct | SCORE7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pOnczek-v3-128k | 131.072 | 5,556 | 6,027 | 4,060 | 5,215 | 3,734 | 4,898 | 5,393 | 3,407 | 4,725 |
| slayer-tokenizer-v9.1-128k | 131.072 | 5,688 | 6,009 | 3,915 | 5,204 | 3,192 | 4,892 | 4,993 | 3,155 | 4,549 |
| pOnczek-v3-64k | 65.536 | 4,891 | 5,427 | 3,762 | 4,693 | 3,360 | 4,486 | 4,759 | 3,214 | 4,271 |
| slayer-tokenizer-v9.1-64k | 65.536 | 4,988 | 5,448 | 3,641 | 4,693 | 2,948 | 4,503 | 4,356 | 2,955 | 4,120 |
| pOnczek-v3-32k | 32.768 | 4,261 | 4,820 | 3,455 | 4,179 | 3,050 | 4,038 | 4,130 | 2,951 | 3,815 |
| Bielik-v3 (APT4) | 32.000 | 4,246 | 2,845 | 1,814 | 2,968 | 2,372 | 2,286 | 2,583 | 1,559 | 2,529 |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el artefacto publicado es un tokenizador y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al tokenizador en si; el consumo depende del modelo que lo utilice. La tabla de embeddings del modelo asociado debe dimensionarse con `len(tok) = 131.072`, lo que implica una matriz de embeddings mas grande que con las variantes de 64K o 32K.
- GPU recomendadas: no aplica al tokenizador; para el modelo que lo integre, la eleccion de GPU dependera del tamano de dicho modelo.
- Cabe en GPU de consumo: el tokenizador se ejecuta en CPU sin requisitos relevantes; el modelo asociado dependera de su tamano y cuantizacion.
- Opciones de despliegue: `transformers` mediante `AutoTokenizer`. Para `llama.cpp` y otros motores de inferencia es necesario soporte de la regex del pre-tokenizador personalizado para garantizar paridad token a token.
- Latencia y throughput: no disponible. La reduccion de longitud de secuencia derivada del mayor BPT puede traducirse en menor coste por token en el modelo asociado, pero no se han publicado mediciones de latencia o throughput.

## Comparativa con modelos similares

| Tokenizador | Vocab | SCORE7 | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| pOnczek-v3-128k | 131.072 | 4,725 | Apache-2.0 | Hugging Face (SlayerLab) |
| slayer-tokenizer-v9.1-128k | 131.072 | 4,549 | no disponible en la informacion | Hugging Face |
| pOnczek-v3-64k | 65.536 | 4,271 | Apache-2.0 | Hugging Face (SlayerLab) |
| Bielik-v3 (APT4) | 32.000 | 2,529 | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita a metricas de compresion, ya que no hay datos de calidad downstream para ninguno de los tokenizadores listados. pOnczek-v3-128k supera a slayer-tokenizer-v9.1-128k en SCORE7 (4,725 frente a 4,549) y en la mayoria de ejes, salvo en polaco, donde v9.1-128k obtiene 5,688 frente a 5,556.

## Limitaciones y advertencias

- La compresion no equivale a calidad de modelo: un BPT mas alto reduce la longitud de secuencia y el coste de inferencia, pero la calidad downstream debe validarse en preentrenamiento y post-entrenamiento.
- La tabla de embeddings de 128K es el doble de grande que la de 64K y el cuadruple que la de 32K, lo que incrementa el numero de parametros del modelo asociado.
- El pre-tokenizador usa una regex personalizada; motores como `llama.cpp` necesitan soporte equivalente para garantizar paridad exacta token a token.
- En decodificacion JSON con gramatica restringida, los tokens multi-palabra de la etapa 2 incluyen patrones frecuentes de puntuacion JSON y codigo; se recomienda usar token healing o muestreo sin restricciones.
- El tokenizador no anade BOS ni EOS automaticamente; el pipeline debe gestionarlos de forma explicita.
- No se aplica normalizacion Unicode; el texto en formas NFD y NFC puede tokenizarse de manera distinta.
- Para texto de usuario no confiable se recomienda usar `split_special_tokens=True` y mantener las cadenas de control literales como texto plano.
- La licencia Apache-2.0 permite uso comercial, pero no se han publicado garantias ni evaluaciones de sesgo o alucinacion, ya que el artefacto no genera texto por si mismo.
- Cobertura limitada a pl, en, de, fr y es; otros idiomas pueden presentar una compresion notablemente inferior.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/pOnczek-v3-128k
- Variante 64K: https://huggingface.co/SlayerLab/pOnczek-v3-64k
- Variante 32K: https://huggingface.co/SlayerLab/pOnczek-v3-32k
- Repositorio y scripts: https://github.com/slayerlabs/tokenizer
