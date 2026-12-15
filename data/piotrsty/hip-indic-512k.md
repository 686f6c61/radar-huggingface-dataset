# PiotrSty/HIP-indic-512k

## Resumen

HIP-indic-512k es un tokenizador byte-level BPE de vocabulario ampliado (516.108 tokens) orientado a lenguas indicas, desarrollado por PiotrSty. No es un modelo de lenguaje: es un componente de tokenizacion que se publica como artefacto independiente en Hugging Face bajo el tag `tokenizer`, con licencia Apache-2.0. Su proposito es servir de base para entrenar o adaptar modelos multilingues en idiomas indicos, mejorando la compresion respecto a tokenizadores genericos como los de Llama o Mistral, que dedican muy poca capacidad a estas lenguas.

Se trata de la version ampliada de HIP-indic-256k, con el mismo diseno (byte-level BPE con merges cross-word al estilo SuperBPE) pero el doble de vocabulario para reducir el numero de tokens por palabra en idiomas aglutinantes. El tokenizador cubre 22 lenguas indicas en su entrenamiento (Sangraha y FineWeb-2) e ingles (FineWeb-Edu), aunque la model card declara explicitamente ocho idiomas: hindi, bengali, tamil, telugu, malayo, marathi, oriya e ingles. Es relevante ahora porque la mayoria de los LLM abiertos tienen tokenizadores sesgados hacia el ingles y el latin, lo que penaliza en coste y contexto efectivo a los usuarios de lenguas indicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con merges cross-word (SuperBPE) |
| Parametros totales | No aplica (no es un modelo neuronal; 516.108 tokens de vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | hi, bn, ta, te, ml, mr, or, en (declarados); 22 lenguas indicas en entrenamiento |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros de tokenizador de Hugging Face (`tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`) |

## Arquitectura y entrenamiento

El tokenizador emplea byte-level BPE: parte del alfabeto completo de 256 bytes, lo que garantiza codificacion sin perdida (round-trip del 100% para cualquier cadena UTF-8) y evita tokens `<unk>`. No aplica normalizador, de modo que no destruye diacriticos ni altera la forma canonica de las escrituras indicas (devanaagari, bengali, tamil, etc.), algo critico en lenguas con marcas combinantes. Ademas incorpora merges cross-word, una tecnica inspirada en SuperBPE que permite tokens que cruzan fronteras de palabra, lo que resulta especialmente util en lenguas aglutinantes donde las palabras compuestas son frecuentes.

El entrenamiento se realizo sobre corpus de 22 lenguas indicas provenientes de Sangraha y FineWeb-2, junto con ingles de FineWeb-Edu. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del BPE (tamano de merges, frecuencia minima). Tampoco se documenta si hubo validacion de compresion por idioma.

## Capacidades

- Tokenizacion sin perdida de texto UTF-8 en lenguas indicas y en ingles.
- Compresion mejorada frente a tokenizadores genericos gracias a un vocabulario de 516.108 tokens.
- Manejo correcto de diacriticos y marcas combinantes al no aplicar normalizador.
- Merges cross-word para capturar frases multi-palabra y morfologia aglutinante.
- Compatibilidad directa con `transformers` (`AutoTokenizer.from_pretrained`).
- No realiza generacion de texto, razonamiento, codigo, tool calling ni vision: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de LLM multilingues en lenguas indicas: usar este tokenizador como base para preentrenar o hacer continued pretraining de un modelo, reduciendo el coste por token en hindi, bengali, tamil, etc. frente a tokenizadores con vocabulario de 32k-128k sesgado al ingles.
- Adaptacion de modelos existentes: sustituir el tokenizador de un modelo abierto por HIP-indic-512k y reentrenar los embeddings de entrada y salida, mejorando la eficiencia en contextos indicos sin cambiar la arquitectura.
- Reduccion de coste de inferencia: al comprimir mas tokens por palabra, se reduce el numero de tokens procesados y, por tanto, el coste de API o de GPU por documento en corpus indicos.
- Procesamiento de documentos legales o administrativos en hindi y bengali: la codificacion lossless y la ausencia de normalizador preservan nombres propios, cifras y diacriticos, importantes en dominios sensibles.
- Sistemas de busqueda y recuperacion (RAG) multilingues: tokenizar consultas y documentos indicos de forma consistente para embeddings y BM25, evitando fragmentaciones excesivas de palabras.
- Analisis de redes sociales en tamil, telugu o marathi: los merges cross-word ayudan a representar expresiones coloquiales y compuestas frecuentes en texto informal.
- Investigacion en tokenizacion comparada: servir como referencia de vocabulario 512k para estudios sobre compresion y su impacto en downstream en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por palabra o por caracter) por idioma, ni comparaciones cuantitativas con otros tokenizadores.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo; el tokenizador es una libreria de CPU. El coste en memoria es de unos pocos MB (vocabulario de 516.108 entradas).
- GPU recomendadas: no aplica; el tokenizador se ejecuta en CPU. La GPU solo es relevante para el modelo que lo utilice.
- Cabe en cualquier consumer GPU: si, porque no requiere GPU.
- Opciones de despliegue: `transformers` (AutoTokenizer), `tokenizers` de Hugging Face, y cualquier framework que cargue tokenizadores de Hugging Face (vLLM, TGI, llama.cpp si se convierte el vocabulario).
- Latencia y throughput: no disponibles; dependen del modelo y del hardware que lo use. El coste de tokenizacion en CPU es bajo pero no se ha medido en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Idiomas indicos | Licencia |
|---|---|---|---|---|
| HIP-indic-512k | 516.108 | Byte-level BPE + SuperBPE cross-word | 22 indicos + en | Apache-2.0 |
| HIP-indic-256k | ~256k (no confirmado) | Byte-level BPE + SuperBPE cross-word | 22 indicos + en | Apache-2.0 |
| Tokenizador de Llama 3 | 128.256 | BPE con tiktoken | Cobertura limitada | Licencia Llama 3 |
| Tokenizador de Mistral | 32.000 | SentencePiece BPE | Cobertura limitada | Apache-2.0 |
| Tokenizador de Sarvam / modelos indicos | no disponible | no disponible | si | no disponible |

La comparativa cuantitativa de compresion entre estos tokenizadores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza.
- La model card esta redactada en polaco y no documenta hiperparametros de entrenamiento ni metricas de compresion.
- Aunque el entrenamiento cubre 22 lenguas indicas, solo se declaran ocho en los metadatos; el comportamiento en las catorce restantes no esta documentado.
- El vocabulario de 516.108 tokens implica una matriz de embeddings grande si se usa en un modelo, lo que aumenta el coste de parametros y de memoria en la capa de embeddings.
- No se documenta el tratamiento de tokens especiales (BOS, EOS, PAD, UNK) ni su compatibilidad con plantillas de chat.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar la licencia de los corpus de entrenamiento (Sangraha, FineWeb-2, FineWeb-Edu) si redistribuye el tokenizador en productos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-indic-512k
- Version 256k: https://huggingface.co/PiotrSty/HIP-indic-256k
- Sangraha (corpus indico): no disponible en la informacion proporcionada
- FineWeb-2: no disponible en la informacion proporcionada
- FineWeb-Edu: no disponible en la informacion proporcionada
- Paper SuperBPE: no disponible en la informacion proporcionada
