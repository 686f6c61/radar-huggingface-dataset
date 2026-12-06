# suru8-ai/luso-mt-small

## Resumen

luso-mt-small es un modelo de traducción automática neuronal de tipo encoder-decoder desarrollado por Rexplore Research Labs (Lilongwe, Malaui), con Byamasu Patrick Paul como autor principal. Traduce entre inglés y chichewa (ny) y entre inglés y tumbuka (tum), dos lenguas bantúes de Malaui escasamente cubiertas por los sistemas de traducción comerciales. Forma parte de la familia luso-mt, junto a luso-mt-tiny y luso-mt-3b.

El modelo emplea una arquitectura Transformer encoder-decoder en la variante T5 v1.1 (RMSNorm, gated-GELU, posiciones relativas) con un encoder profundo de 12 capas y un decoder superficial de 4 capas, d_model de 512 y 87,7 millones de parámetros con embeddings de entrada y salida atados. Se entrenó desde cero mediante destilación de conocimiento a nivel de secuencia a partir de MADLAD-400 3B afinado sobre el corpus propio del laboratorio.

Su relevancia radica en el objetivo de despliegue en dispositivo: el checkpoint en fp32 ocupa 350,9 MB y 153,5 MB con cuantización dinámica int8, con velocidades de 2,96 frases/s en modo greedy y 7,28 frases/s en int8 sobre 8 vCPU. Está publicado bajo licencia Apache-2.0, lo que permite uso comercial sin las restricciones de alternativas como NLLB-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder, variante T5 v1.1 (RMSNorm, gated-GELU, posiciones relativas), encoder profundo / decoder superficial |
| Parametros totales | 87.707.136 (87,7 M), embeddings de entrada y salida atados |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (350,9 MB) e int8 dinamica (153,5 MB) documentadas; otras no disponibles |
| Idiomas soportados | ingles (en), chichewa (ny), tumbuka (tum) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimensiones internas | d_model 512, 8 cabezas de 64, d_ff 2048, 12 capas de encoder, 4 de decoder |
| Vocabulario | 32.000 piezas SentencePiece unigram compartidas por los tres idiomas |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la forma T5 v1.1 con normalizacion RMSNorm, activacion gated-GELU y embeddings de posicion relativos. La asimetria encoder/decoder (12 capas frente a 4) concentra la capacidad en la comprension de la entrada, una eleccion coherente con tareas de traduccion donde la representacion de la fuente condiciona la calidad. El vocabulario unificado de 32.000 piezas SentencePiece unigram cubre los tres idiomas y evita fragmentaciones excesivas en chichewa y tumbuka.

El entrenamiento se realizo desde cero por destilacion de conocimiento a nivel de secuencia, usando como profesor MADLAD-400 3B afinado sobre los datos del laboratorio. Los datos publicos empleados incluyen 90.441 pares de texto web malaui en chichewa (noticias, blogs, Wikipedia) con ingles generado por traduccion automatica (Gemini 3.8 Flash, Gemma 3 27B), aproximadamente 50.000 pares de Wikipedia y sitios de noticias en tumbuka con ingles por Gemini 3.8 Flash, traducciones profesionales de SMOL (Google, CC-BY-4.0) y 285.952 traducciones del profesor sobre las mismas fuentes. Cada par se usa en ambas direcciones y las frases fuente generadas por maquina se etiquetan con el marcador bt. Se eliminaron las frases de test y desarrollo, asi como cualquier par de entrenamiento que compartiera una ventana de 8 palabras con ellas. El dataset no se ha publicado.

## Capacidades

- Traduccion bidireccional ingles-chichewa (en ↔ ny) e ingles-tumbuka (en ↔ tum) en un unico checkpoint.
- Seleccion del idioma destino mediante una etiqueta al inicio de la entrada (2en, 2ny, 2tum); el idioma origen se infiere automaticamente.
- Generacion de texto seq2seq con decodificacion por beams (la model card usa num_beams=4 y max_new_tokens=192).
- Manejo de vocabulario cotidiano y de noticias: las salidas de ejemplo cubren consultas medicas, instrucciones sanitarias y frases de actualidad.
- Capacidad de traduccion a partir de texto fuente generado por maquina, gracias al etiquetado bt durante el entrenamiento.
- Inferencia en CPU y en dispositivo, con cuantizacion int8 dinamica.
- No dispone de tool calling, function calling, modo de razonamiento, vision ni audio: es un modelo especializado exclusivamente en traduccion.

## Casos de uso

- Aplicaciones moviles de traduccion para Malaui: el checkpoint int8 de 153,5 MB cabe en el almacenamiento de un telefono y alcanza 7,28 frases/s en 8 vCPU, lo que permite traduccion casi interactiva sin conexion.
- Atencion sanitaria en zonas rurales: traduccion de instrucciones medicas e indicaciones de triaje entre ingles y chichewa o tumbuka, con la ventaja de funcionar en local cuando no hay red.
- Traduccion de noticias y contenido web: el modelo se evaluo sobre NTREX-128 (noticias) y obtiene chrF++ de 47,6 en en→ny, adecuado para pretraduccion con revision humana en redacciones.
- Digitalizacion de contenido en tumbuka: al ser una de las pocas opciones con soporte tum→en bajo licencia permisiva, sirve para llevar Wikipedia y prensa local al ingles y ampliar su alcance.
- Subtitulado y localizacion de material educativo: traduccion por lotes de frases cortas con beam search para generar subtitulos en chichewa o tumbuka a partir de guiones en ingles.
- Integracion en pipelines de ONG y administracion publica: al ser Apache-2.0, puede incorporarse en sistemas internos de traduccion de formularios, avisos y campanas de salud sin coste de licencia.
- Pretraduccion asistida por ordenador (CAT): generacion de borradores que un traductor humano postedita, aprovechando el throughput en CPU para procesar volumenes medios sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (chrF++ / BLEU con sacreBLEU, beam 4; no verificados de forma independiente). NTREX-128: 500 frases de noticias en ↔ ny. SMOL: 500 frases cotidianas en ↔ tum.

| Modelo | en→ny | ny→en | en→tum | tum→en |
|---|---|---|---|---|
| luso-mt-small | 47,6 / 20,1 | 46,9 / 23,6 | 35,8 / 8,2 | 30,0 / 8,8 |
| luso-mt-tiny | 46,3 / 19,1 | 45,5 / 22,0 | 34,9 / 8,1 | 29,1 / 7,9 |
| luso-mt-3b (2,9B) | 51,7 / 23,1 | 54,9 / 32,9 | 40,7 / 12,6 | 36,3 / 14,2 |
| Profesor luso-mt (MADLAD-400 3B afinado) | 49,9 / 21,9 | 53,8 / 31,4 | 37,5 / 9,7 | 34,7 / 12,7 |
| NLLB-200-distilled-600M (referencia, no comercial) | 50,0 / 20,1 | 55,2 / 34,2 | 38,2 / 13,0 | 32,7 / 12,0 |
| MADLAD-400 3B (zero-shot) | 37,8 / 11,5 | 51,3 / 30,7 | no soportado | 26,8 / 5,9 |
| OPUS-MT en-ny / ny-en / tum-en (75M cada uno) | 41,0 / 12,0 | datos truncados en la model card | no disponible | no disponible |

Rendimiento en CPU (8 vCPU, batch 1, frases de noticias): 2,96 frases/s en greedy fp32, 3,11 frases/s con beam 4 y 7,28 frases/s en int8 greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 y alrededor de 0,3-0,5 GB en int8, incluyendo activaciones; el peso del modelo es de 350,9 MB (fp32) y 153,5 MB (int8).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; una RTX 4090 o A100 esta enormemente sobredimensionada y solo aportaria ventaja en lotes muy grandes.
- Cabe en cualquier GPU de consumo, e incluso en CPU: la model card reporta 2,96 frases/s en greedy y 7,28 frases/s en int8 sobre 8 vCPU.
- Opciones de despliegue: transformers (referencia), text-generation-inference segun los tags del repositorio, y exportacion a otros runtimes seq2seq (ONNX, llama.cpp no aplica por ser encoder-decoder T5) no documentada en la informacion disponible.
- Latencia y throughput: los unicos datos publicados son los de CPU citados; no hay cifras de GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | chrF++ en→ny | Licencia | Despliegue en dispositivo |
|---|---|---|---|---|---|
| luso-mt-small | 87,7 M | en, ny, tum | 47,6 | Apache-2.0 | Si (153,5 MB int8) |
| luso-mt-3b | 2,9 B | en, ny, tum | 51,7 | Apache-2.0 (segun familia) | No practico |
| NLLB-200-distilled-600M | 600 M | 200 idiomas, incluye ny y tum | 50,0 | CC-BY-NC-4.0 (no comercial) | Posible, pero pesado |
| MADLAD-400 3B | 3 B | 400+ idiomas | 37,8 (zero-shot) | Apache-2.0 (segun el proyecto MADLAD) | No |
| OPUS-MT en-ny | 75 M | en, ny | 41,0 | Apache-2.0 (segun OPUS-MT) | Si |

luso-mt-small ofrece la mejor relacion calidad/tamano de la tabla para chichewa bajo licencia comercial, con un rendimiento cercano a NLLB-600M (que no permite uso comercial) y por encima de OPUS-MT. Para tumbuka, la comparativa es mas limitada: NLLB-600M obtiene mejores cifras (38,2 / 13,0 en en→tum) pero con licencia no comercial, y MADLAD-400 3B no soporta el idioma en zero-shot.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- El modelo se entreno con datos parcialmente sinteticos: el ingles de la mayoria de pares chichewa y tumbuka se genero por traduccion automatica, lo que puede introducir artefactos y sesgos de estilo.
- La calidad en tumbuka es notablemente inferior a la de chichewa (chrF++ 35,8 frente a 47,6 en en→tum), con BLEU por debajo de 10 en ambas direcciones.
- El ejemplo de la model card muestra un fallo de copia: la entrada en chichewa "Please wash your hands before eating." se devuelve sin traducir, lo que indica riesgo de alucinacion por copia en entradas cortas o fuera de dominio.
- No hay informacion publicada sobre longitud de contexto, por lo que se desconoce el limite practico para documentos largos; el ejemplo de uso limita la salida a 192 tokens.
- Solo cubre tres idiomas; no es un modelo multilingue general y no debe usarse para otras lenguas.
- El dataset de entrenamiento no se ha publicado, lo que limita la reproducibilidad y la auditoria de sesgos.
- Aunque la licencia Apache-2.0 permite uso comercial, la procedencia de parte de los datos (texto web y traducciones generadas por modelos propietarios) conviene revisarla en despliegues regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suru8-ai/luso-mt-small
- Modelo hermano luso-mt-3b: https://huggingface.co/suru8-ai/luso-mt-3b
- Anuncio: https://rexplore.ai/blog/introducing-luso-mt
- Informe tecnico: https://rexplore.ai/blog/luso-mt-technical-report
- Dataset de benchmark con salidas y puntuaciones: https://huggingface.co/datasets/suru8-ai/luso-mt-benchmark
- Dataset SMOL (Google, CC-BY-4.0): https://huggingface.co/datasets/google/smol
