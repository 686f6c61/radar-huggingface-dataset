# sizumita/lexibit-yomi

## Resumen

LexiBit-Yomi es un sistema compacto de conversion grafema-a-fonema (G2P) y prediccion de acento tonal (pitch accent) para japones, desarrollado por el usuario sizumita y publicado en Hugging Face el 21 de diciembre de 2026. Convierte texto japones en bruto en lecturas en katakana, fronteras de frase acentual, nucleos de acento y contornos tonales por mora de cuatro niveles. Su objetivo es servir de frontend para sintesis de voz (TTS), en particular para el modelo chibi-tts, ejecutandose integramente en el navegador via WebAssembly.

Tecnicamente combina un lexico comprimido codificado en bits LOUDS (338.167 entradas, 1,30 MB), un transductor de estados finitos ponderado (WFST) determinista para numeros, fechas y contadores, y un puntuador neuronal de lattice con cabeza de prosodia ramificada (1,10 M de parametros en variante Fast y 2,77 M en Standard), todo ello decodificado mediante un CRF semi-Markov restringido que impone validez fonologica del japones de Tokio.

Su relevancia radica en la combinacion de compacidad extrema (2,32 MB de bundle Wasm completo en la variante Fast), ejecucion sin dependencias externas y errores de lectura por debajo del 1,6 % en el benchmark KWDLC, lo que lo hace apto para despliegues en cliente donde otros modelos G2P de mayor tamano no caben.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lexico LOUDS + WFST determinista + puntuador neuronal de lattice con cabeza de prosodia ramificada (arch=2) + decodificador CRF semi-Markov restringido |
| Parametros totales | 2.765.413 (variante Standard v11-full); 1,10 M (variante Fast v10b-fast) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesamiento a nivel de frase) |
| Tipos de cuantizacion | Float32 (safetensors, EMA); int4/int8 con group-64 en formato LBQ2 |
| Idiomas soportados | Japones (ja); incluye fallback G2P para ingles y lexico con 68k entradas en ingles |
| Licencia | CC-BY-SA 4.0 (pesos y datos); Apache-2.0 para el codigo del runtime |
| Formato de pesos | safetensors (Float32), LBQ2 (cuantizado int4/int8), diccionario LYX1 |

## Arquitectura y entrenamiento

LexiBit-Yomi integra tres componentes en una tuberia determinista: primero consulta un lexico comprimido LOUDS de 338.167 superficies (270k japonesas y 68k inglesas) codificado en 1,30 MB; a continuacion un WFST maneja numeros, fechas, contadores y un fallback de componentes ideograficos (IDS) para kanji desconocidos, junto con un fallback basado en reglas para G2P ingles; finalmente un puntuador neuronal compacto evalua el lattice candidato y una cabeza de prosodia ramificada predice fronteras, nucleos y contorno tonal, todo ello restringido por un decodificador CRF semi-Markov que impone validez fonologica del japones de Tokio (0 violaciones de nucleo en moras especiales y 0 violaciones de multi-nucleo).

La variante Standard v11-full (2,77 M de parametros) se adapto sobre 1,46 millones de frases de Wikipedia japonesa con polifonias y compuestos raros, con reproduccion limpia (clean replay) y excluyendo frases de SpeechFreq-Yomi y Joyo Kanji Yomi. La variante Fast v10b-fast (1,10 M) usa tambien arch=2 con cabeza de prosodia ramificada. No se especifican en la informacion disponible detalles sobre RLHF, DPO ni composicion completa del dataset de entrenamiento. El dataset base citado es wikimedia/wikipedia.

## Capacidades

- Conversion G2P de texto japones a lectura en katakana (conversion grafema-a-fonema).
- Prediccion de fronteras de frase acentual (accent-phrase boundaries) con offsets de caracter.
- Prediccion de nucleos de acento por frase (heiban o posicion 1-indexada de la caida de tono).
- Generacion de contorno tonal de cuatro niveles por mora (0 = post-caida bajo, 1 = inicial bajo, 2 = alto, 3 = nucleo de acento).
- Manejo determinista de numeros, fechas y contadores mediante WFST.
- Fallback para kanji mediante componentes ideograficos (IDS) y para ingles mediante reglas.
- Soporte de diccionario de usuario en tiempo de ejecucion via parches LYX1 sin reentrenamiento (por ejemplo, nombres propios o terminos de dominio).
- Integracion directa con chibi-tts mediante bridge.mjs (adaptador lexibitToLayer1).
- Inferencia en navegador via WebAssembly (SIMD128 y Relaxed SIMD) sin dependencias externas de JavaScript.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso: es un modelo especializado de etiquetado de tokens (token-classification).

## Casos de uso

- Sintesis de voz en navegador con chibi-tts: LexiBit-Yomi genera la lectura y el contorno tonal que alimentan la capa 1 de chibi-tts, permitiendo TTS completamente en cliente sin servidor, gracias a su runtime Wasm de 374 KB y al bundle total de 2,32 MB en la variante Fast.
- Lectura asistida de texto japones (furigana y ruby automaticos): la salida en katakana y las fronteras acentuales permiten anadir anotaciones de lectura a articulos, subtitulos o interfaces de accesibilidad sin enviar texto a servidores externos.
- Normalizacion de texto para pipelines de voz (fechas, numeros y contadores): el WFST convierte expresiones como "1/4" en "ヨンブンノイチ" de forma determinista, evitando errores tipicos de modelos genericos en telefonos, direcciones y fechas.
- Correccion prosodica en doblaje y audiolibros japoneses: la prediccion de nucleos de acento y contorno de cuatro niveles sirve para ajustar marcas de prosodia antes de la sintesis o de la grabacion, reduciendo la necesidad de revision manual de frases con nombres propios.
- Personalizacion de vocabulario de dominio en produccion: mediante parches LYX1 cargados en tiempo de ejecucion, se pueden anadir nombres de marca, toponimos o terminos tecnicos (por ejemplo, "星詠社 ホシヨミシャ 3") sin reentrenar el modelo, lo que simplifica el mantenimiento en aplicaciones de atencion al cliente o guias turisticas.
- Integracion en aplicaciones moviles o extensiones con recursos limitados: la variante Fast (589 KB de pesos cuantizados) cabe en entornos de memoria muy restringidos y su inferencia en Wasm con SIMD128 reduce la dependencia de GPU o de servicios en la nube.
- Generacion de datasets de anotacion prosodica: el modelo puede preetiquetar automaticamente frases de Wikipedia o corpus propios con lecturas, fronteras y acentos para acelerar la creacion de corpus de entrenamiento o evaluacion de sistemas TTS.

## Benchmarks y rendimiento

Evaluacion en particiones de test retenidas, con 0 solapamiento de frases normalizadas respecto al entrenamiento o al preentrenamiento con Wikipedia. Baseline: simulacra-inc/chibi-yomi v0.2.0 (10,3 M de parametros, GGUF int4 + words.tsv + Wasm = 7,19 MB).

| Modelo | Parametros | Pesos | Bundle Wasm total | JSUT test Reading MER | JSUT test Sent Acc | KWDLC test Word ER | KWDLC test MER | KWDLC Proper Names ER | JSUT test Pitch H/L ER | JSUT Phrase Acc | Exact Nucleus | False Final Drops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LexiBit-Yomi Standard (v11-full) | 2,77 M | 1,40 MB | 3,17 MB | 1,221 % (414/33.897) | 84,3 % | 1,435 % (450/31.360) | 1,008 % | 6,32 % (53/838) | 7,615 % | 89,69 % | 89,67 % | 1 |
| LexiBit-Yomi Fast (v10b-fast) | 1,10 M | 589 KB | 2,32 MB | 1,156 % (392/33.897) | 84,5 % | 1,582 % (496/31.360) | 1,104 % | 5,61 % (47/838) | 7,584 % | 89,79 % | 89,79 % | 0 |
| chibi-yomi (v0.2.0) | 10,3 M | 6,76 MB | 7,19 MB | no disponible en la informacion proporcionada | | | | | | | | |

Mejoras reportadas respecto a versiones previas: KWDLC test Word ER de 1,508 % a 1,435 % y MER de 1,055 % a 1,008 %; JSUT test Pitch H/L ER de 7,874 % a 7,615 %; SpeechFreq-Yomi Minority E2E accuracy de 79,9 % a 85,4 % en la variante Standard. En la variante Fast, KWDLC Proper Name ER de 6,44 % a 5,61 % y JSUT test Pitch H/L ER de 7,594 % a 7,584 %. El bridge.mjs reporta 0 fallos en 28.245 frases de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU; el modelo se ejecuta en CPU via WebAssembly. El bundle completo en navegador ocupa 2,32 MB (Fast) o 3,17 MB (Standard), por lo que el requisito real es memoria RAM del orden de decenas de MB incluyendo el runtime.
- GPU recomendadas: ninguna; no se requiere GPU. Funciona en cualquier dispositivo con soporte WebAssembly SIMD128 (navegadores modernos de escritorio y moviles).
- Cabida en consumer GPU: no aplica; es un modelo de inferencia en CPU/navegador.
- Opciones de despliegue: runtime Wasm propio (lexibit.wasm + lexibit.mjs + bridge.mjs) en navegador o entornos Wasm; los pesos Float32 en safetensors estan disponibles para inspeccion o reentrenamiento, pero no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos | Bundle Wasm | Licencia | Contexto | Rendimiento clave |
|---|---:|---:|---:|---|---|---|
| LexiBit-Yomi Standard (v11-full) | 2,77 M | 1,40 MB | 3,17 MB | CC-BY-SA 4.0 (pesos), Apache-2.0 (runtime) | No disponible (por frase) | KWDLC Word ER 1,435 %; Pitch H/L ER 7,615 % |
| LexiBit-Yomi Fast (v10b-fast) | 1,10 M | 589 KB | 2,32 MB | CC-BY-SA 4.0 (pesos), Apache-2.0 (runtime) | No disponible (por frase) | KWDLC Word ER 1,582 %; Pitch H/L ER 7,584 % |
| simulacra-inc/chibi-yomi v0.2.0 | 10,3 M | 6,76 MB | 7,19 MB | no disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada |

Frente a chibi-yomi, LexiBit-Yomi reduce el numero de parametros en un factor de aproximadamente 4x a 9x y el tamano del bundle en un factor de 2x a 3x, con metricas de error reportadas en el rango de 1,4-1,6 % en Word ER para KWDLC.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones (con fallback de reglas para ingles); no es un modelo generativo general ni soporta tareas de razonamiento, codigo o dialogo.
- Riesgo de alucinacion entendido como errores de lectura en nombres propios y compuestos raros: el error en nombres propios de KWDLC es del 6,32 % (Standard) y 5,61 % (Fast), por lo que en dominios con muchos nombres propios conviene usar parches de diccionario.
- Dependencia de un lexico LOUDS fijo de 338.167 superficies: los terminos fuera del lexico y no cubiertos por el WFST o el fallback IDS pueden generar lecturas incorrectas.
- El modelo no procesa documentos largos con contexto extendido; trabaja a nivel de frase y las fronteras devueltas son offsets de caracter tras normalizacion NFKC.
- Licencia de pesos CC-BY-SA 4.0: obliga a atribucion y a compartir obras derivadas bajo la misma licencia, lo que puede condicionar el uso comercial de modelos ajustados o de diccionarios derivados. El runtime (codigo Wasm/JS) es Apache-2.0.
- Existe un NOTICE.txt de 74 KB con atribuciones de datos y diccionarios de terceros que debe revisarse antes de redistribuir.
- El modelo esta publicado recientemente (diciembre de 2026) con solo 142 descargas y 5 likes: la comunidad y el ecosistema de herramientas aun son reducidos.
- No se documentan latencias ni throughput, por lo que las estimaciones de produccion deben medirse en el dispositivo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/sizumita/lexibit-yomi
- chibi-tts (integracion): https://huggingface.co/simulacra-inc/chibi-tts
- chibi-yomi (baseline): https://huggingface.co/simulacra-inc/chibi-yomi
- Dataset base: https://huggingface.co/datasets/wikimedia/wikipedia
