# PiotrSty/HIP-indic-256k

## Resumen

HIP-indic-256k es un tokenizador BPE de nivel de byte (byte-level SuperBPE) entrenado específicamente para 22 idiomas programados de la India más inglés, desarrollado por PiotrSty y publicado con licencia Apache-2.0. No es un modelo de lenguaje sino un componente de tokenización: su propósito es reducir el coste en tokens que los tokenizadores centrados en inglés (GPT, Llama, Qwen, Gemma) imponen a los sistemas de escritura índicos, donde las matras del devanagari y las escrituras abugida inflan los recuentos entre 2 y 4 veces respecto al inglés.

El vocabulario tiene 262 144 tokens, de los cuales 65 536 corresponden a fusiones cross-word de la etapa SuperBPE (un 37,5 % del total). Se entrenó desde cero sobre el corpus Sangraha de AI4Bharat para las lenguas índicas y FineWeb-2 y FineWeb-Edu para el inglés. La propuesta diferencial es la cobertura equilibrada de las 22 lenguas, sin fallos catastróficos en lenguas de bajos recursos o de escritura árabe, y la conservación íntegra de bytes (lossless) en todos los planos Unicode suplementarios.

Su relevancia ahora es doble: por un lado, ataca un cuello de botella medible en coste de inferencia y longitud efectiva de contexto para aplicaciones multilingües en la India; por otro, publica una evaluación reproducible e independiente con intervalos de confianza del 95 % frente a Sarvam-1 y o200k_base, incluyendo los casos en los que pierde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE (ByteLevel pretokenizer, BPE etapa 1, fusiones cross-word etapa 2); decodificacion BPE greedy |
| Parametros totales | No aplica (tokenizador); vocabulario de 262 144 tokens |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el nombre 256k se refiere al tamano de vocabulario, no a contexto) |
| Tipos de cuantizacion | No aplica (tokenizador, sin pesos cuantizables) |
| Idiomas soportados | 22 lenguas programadas de la India + ingles: hi, bn, ta, te, ml, mr, or, en, gu, kn, pa, ur, as, ne, ks, sd, sat, mni, brx, doi, mai, npi |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros de tokenizador compatibles con tiktoken y transformers (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El pipeline de tokenización tiene tres fases: un pretokenizador ByteLevel con alfabeto completo de 256 bytes (sin normalizador intermedio), una primera etapa de BPE clásico que llega a 196 608 tokens base, y una segunda etapa de fusiones cross-word SuperBPE que añade 65 536 tokens adicionales hasta los 262 144. Las fusiones cross-word permiten que el tokenizador absorba combinaciones de varias palabras, algo que en lenguas aglutinantes y con sandhi reduce de forma notable el número de tokens por byte.

Los datos de entrenamiento son el corpus Sangraha de AI4Bharat para las 22 lenguas programadas, complementado con FineWeb-2 y FineWeb-Edu para inglés. No hay RLHF ni DPO porque no es un modelo generativo. Una decisión técnica destacable y documentada es el uso de decodificación BPE greedy en lugar de Unigram shortest-path: el autor señala que, a diferencia del polaco (donde Unigram gana por morfología fusionante), en las lenguas drávidas aglutinantes Unigram produce segmentaciones Viterbi inestables en palabras largas y BPE greedy obtiene mejores resultados.

## Capacidades

- Tokenización y detokenización lossless de nivel de byte: recorrido de ida y vuelta exacto en los 282 198 puntos de código Unicode asignados, incluidos los planos suplementarios U+20000 a U+10FFFF (0 puntos de código perdidos, 0 bytes ausentes según las pruebas `bte probes`).
- Cobertura de 22 lenguas programadas de la India más inglés, con reparto de vocabulario proporcional al uso real en corpus índicos, no al remanente de un BPE anglófono.
- Fusiones cross-word (37,5 % del vocabulario) que reducen el número de tokens en texto continuo y en combinaciones frecuentes de palabras.
- Compatibilidad con `tiktoken` y `transformers`, y con el marco de evaluación `brahmai-tokenizer-eval` (`bte`).
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente, visión ni audio: es exclusivamente un tokenizador.
- Soporte multilingüe limitado a los 23 idiomas listados; otras lenguas caen al fallback de bytes, con el consiguiente aumento de tokens.

## Casos de uso

- Reducción de coste de inferencia en aplicaciones multilingües para la India: sustituir el tokenizador por defecto de un LLM por HIP-indic-256k reduce tokens por cada 1 000 bytes de 273,5 (Sarvam) y 249,9 (o200k) a 145,4 en el conjunto in22, lo que se traduce directamente en menos tokens facturados por petición.
- Ampliación efectiva de la ventana de contexto en lenguas índicas: con aproximadamente la mitad de tokens por byte que o200k en FLORES (99,9 frente a 220,1), un modelo con ventana fija puede procesar textos casi dos veces más largos en hindi, bengalí u odia.
- Procesamiento de documentos legales y administrativos en lenguas de bajos recursos: en urdu, cachemirí y santali, donde Sarvam-1 sufre fallos graves (premium de 6,829; 7,278 y 10,948 respectivamente), este tokenizador baja a 1,196; 3,044 y 1,842, haciendo viable la indexación y el análisis de corpus en esas lenguas.
- Preentrenamiento y ajuste fino de modelos índicos: un vocabulario dedicado de 262 144 tokens con fusiones cross-word mejora la eficiencia de muestras por token en el entrenamiento de LLM para hindi, asamés, bodo, dogri, konkani, maithili, nepalí y sánscrito.
- Sistemas de búsqueda y RAG multilingües: la tokenización lossless garantiza que las citas y los fragmentos recuperados se reconstruyan byte a byte, algo necesario para trazabilidad de fuentes y para procesar texto mixto índico/inglés con símbolos matemáticos.
- Evaluación de benchmarks en hindi y lenguas índicas: en el conjunto indiceval-gsm8k baja de 229,6 (Sarvam) a 135,8 tokens por 1 000 bytes, y en indiceval-mmlupro de 208,2 a 124,5, lo que reduce el coste de ejecutar evaluaciones completas y permite comparar modelos con presupuesto de contexto equivalente.

## Benchmarks y rendimiento

Evaluación con BrahmAI Tokenizer Eval (`bte`) sobre 153 corpus (IN22-Gen, FLORES-200, Indic-LLM-Eval-Suite, MILU, Dakshina), con intervalos de confianza bootstrap del 95 %. Se muestra el "token premium" (coste de la lengua relativo al inglés; menor es mejor):

| Lengua | Sarvam | o200k | HIP-indic-256k |
|---|---|---|---|
| Hindi `hin_Deva` | 1,099 | 1,546 | **1,058** |
| Bengali `ben_Beng` | 1,292 | 1,668 | **1,256** |
| Marathi `mar_Deva` | **1,062** | 1,806 | 1,220 |
| Gujarati `guj_Gujr` | **1,233** | 1,778 | 1,338 |
| Tamil `tam_Taml` | **1,213** | 2,037 | 1,490 |
| Telugu `tel_Telu` | **1,171** | 1,961 | 1,381 |
| Kannada `kan_Knda` | **1,303** | 2,116 | 1,558 |
| Malayalam `mal_Mlym` | **1,429** | 2,044 | 1,617 |
| Odia `ory_Orya` | 1,678 | 5,210 | **1,620** |
| Punjabi `pan_Guru` | 1,315 | 2,359 | **1,442** |
| Assamese `asm_Beng` | 2,594 | 2,044 | **1,371** |
| Bodo `brx_Deva` | 1,877 | 2,516 | **1,316** |
| Dogri `doi_Deva` | 1,646 | 2,021 | **1,496** |
| Konkani `gom_Deva` | 1,450 | 1,983 | **1,242** |
| Maithili `mai_Deva` | 1,359 | 1,703 | **1,177** |
| Nepali `npi_Deva` | 1,396 | 1,609 | **1,182** |
| Sanskrit `san_Deva` | 1,721 | 2,248 | **1,594** |
| Sindhi `snd_Deva` | 1,817 | 2,230 | **1,901** |
| Urdu `urd_Arab` | 6,829 | 1,614 | **1,196** |
| Kashmiri `kas_Arab` | 7,278 | 3,107 | **3,044** |
| Santali `sat_Olck` | 10,948 | 13,153 | **1,842** |
| Meitei `mni_Mtei` | **10,067** | 11,476 | 13,839 |

Tokens por 1 000 bytes, agrupados por corpus (menor es mejor):

| Grupo | Sarvam | o200k | HIP-indic-256k |
|---|---|---|---|
| in22 (22 lenguas) | 273,5 | 249,9 | **145,4** |
| flores | 273,2 | 220,1 | **99,9** |
| dakshina | 347,7 | 215,8 | 226,6 |
| indiceval-gsm8k | 229,6 | 205,3 | **135,8** |
| indiceval-math500 | 309,9 | 274,1 | **239,1** |
| indiceval-arc | 173,9 | 169,3 | **100,2** |
| indiceval-mmlupro | 208,2 | 192,2 | **124,5** |
| indiceval-humaneval | 264,1 | 219,7 | **206,9** |
| milu | 161,5 | 177,1 | **127,1** |

Lossless (elementos que no se decodifican de vuelta exactamente):

| Tokenizador | Elementos fallidos |
|---|---|
| HIP-indic-256k | **0** |
| HIP-indic-512k | **0** |
| o200k | 0 |
| Sarvam-1 | 493 |

Las pruebas `bte probes` (cobertura Unicode, símbolos de byte ausentes, manejo de números, colisión de tokens especiales, fronteras UTF-8) dan 0 puntos de código perdidos sobre los 282 198 puntos asignados, igual que o200k y mejor que Sarvam.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; un tokenizador no requiere GPU. El repositorio ocupa 0,2 GB en disco.
- GPU: ninguna recomendación específica es necesaria. La tokenización se ejecuta en CPU y la carga de la tabla de vocabulario es de decenas de megabytes de RAM.
- Cabe en cualquier máquina: portátiles, contenedores sin GPU, instancias de CPU en la nube.
- Despliegue: se integra como componente en el pipeline del LLM (con `tiktoken` o `transformers`), y en el marco de evaluación mediante `bte run -t HIPind=PiotrSty/HIP-indic-256k ...`.
- Latencia y throughput: no se han publicado cifras. En la práctica el cuello de botella no es el tokenizador sino el modelo que lo consume; el beneficio se mide en la reducción de tokens de entrada y salida.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Lossless | Licencia | Lenguas principales |
|---|---|---|---|---|---|
| HIP-indic-256k | 262 144 | SuperBPE byte-level + fusiones cross-word | Sí (0 fallos) | Apache-2.0 | 22 lenguas índicas + inglés, cobertura equilibrada |
| Sarvam-1 | no disponible en la información | Tokenizador índico centrado en drávidas | No (493 fallos) | no disponible en la información | 22 lenguas; fuerte en drávidas, falla en urdu, cachemirí y santali |
| o200k_base (OpenAI) | no disponible en la información | BPE centrado en inglés | Sí (0 fallos) | no disponible en la información | Inglés y multilingüe general; premium de 1,5 a 13 veces en lenguas índicas |

No hay otros tokenizadores índicos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Enlazarlo en un pipeline requiere un modelo que lo consuma y debe coincidir con el vocabulario usado en el entrenamiento.
- Pierde frente a Sarvam-1 en las cuatro lenguas drávidas principales (tamil, telugu, kannada, malayo) y en maratí y guyaratí. Si el producto se centra en el sur de la India, Sarvam sigue siendo competitivo en esos casos.
- En meitei (mni_Mtei) el resultado es el peor de los tres tokenizadores comparados (13,839 frente a 10,067 de Sarvam), con un vocabulario muy ineficiente para esa escritura.
- En sindhi (1,901) y cachemirí (3,044), aunque muy superiores a Sarvam, el premium sigue por encima de 1,8 y de 3,0 respectivamente: el texto en esas lenguas consume sustancialmente más tokens que el inglés.
- Lenguas no incluidas en el vocabulario caen al fallback byte a byte, con inflación de tokens; no hay normalizador Unicode, de modo que textos con caracteres combinados o formas no canónicas pueden tokenizarse de manera subóptima.
- El decodificador es BPE greedy por decisión de diseño; los usuarios que esperen el comportamiento de Unigram shortest-path deben verificarlo en su pipeline.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar las condiciones de los corpus de entrenamiento (Sangraha, FineWeb-2, FineWeb-Edu) si se redistribuyen datos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento del análisis: no hay evidencia de adopción en producción ni de validación por terceros más allá de la evaluación del propio autor.
- Riesgo de alucinación: no aplica directamente al tokenizador, pero sí al modelo que lo utilice. La tokenización no corrige sesgos ni errores semánticos del modelo consumidor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PiotrSty/HIP-indic-256k
- Marco de evaluación BrahmAI Tokenizer Eval: https://github.com/zenteiq-research/brahmai-tokenizer-eval
- Tokenizador Sarvam-1 (comparativa): https://huggingface.co/sarvamai/sarvam-1
- Corpus Sangraha de AI4Bharat: no disponible en la información proporcionada como enlace directo.
