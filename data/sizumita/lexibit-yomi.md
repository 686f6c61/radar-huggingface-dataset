# sizumita/lexibit-yomi

## Resumen

LexiBit-Yomi es un frontend compacto de G2P (grapheme-to-phoneme) y acento tonal para japones, desarrollado por el usuario sizumita y publicado en Hugging Face bajo licencia CC-BY-SA-4.0. A partir de texto japones en bruto predice la lectura en katakana, los limites de frase acentual, los nucleos de acento y un contorno tonal de cuatro niveles por mora. No es un modelo generativo de lenguaje, sino un sistema hibrido de etiquetado de tokens que combina un lexico comprimido con codificacion LOUDS, reglas WFST deterministicas y un pequeno scorer neuronal.

Su relevancia radica en que resuelve un problema practico de los pipelines de sintesis de voz en japones: la conversion de texto a lectura con prosodia correcta sin depender de un modelo grande. Con solo 0,93 M de parametros en la variante Fast (542 KB cuantizados) y un bundle WebAssembly total de 2,30 MB, funciona integramente en el navegador sin dependencias externas de JavaScript.

El modelo se disena como companero directo de `simulacra-inc/chibi-tts`, al que alimenta con simbolos y contornos tonales de nivel 1. Frente al baseline `chibi-yomi` (10,3 M de parametros, 7,19 MB), LexiBit-Yomi reduce el tamano en mas de un 65 % manteniendo o mejorando las metricas de lectura y acento, y elimina por completo las violaciones fonologicas de nucleo y las caidas falsas de final de frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: lexico LOUDS + WFST determinista + scorer neuronal en lattice con decoder Semi-Markov CRF restringido |
| Parametros totales | 0,93 M (Fast) / 2,48 M (Standard); metadatos Hub: 926.028 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4/int8 con group-64 en formato `.lbq`; pesos Float32 EMA en safetensors |
| Idiomas soportados | japones (ja), con fallback G2P para ingles en el lexico |
| Licencia | CC-BY-SA-4.0 para el modelo; Apache-2.0 para el codigo de runtime |
| Formato de pesos | safetensors (Float32), `.lbq` (cuantizado), `.wasm` (runtime), `dictionary.lyx` (lexico LOUDS) |

## Arquitectura y entrenamiento

LexiBit-Yomi es un sistema de etiquetado de tokens (`token-classification`) disenado especificamente para G2P japones. Su nucleo combina cuatro componentes: un lexico comprimido LOUDS (`dictionary.lyx`, 1,30 MB, 338.167 superficies y 396.600 entradas, con 270k en japones y 68k en ingles); un WFST determinista que resuelve numeros, fechas, contadores, fallback de kanji por componentes ideograficos (IDS) y fallback G2P de ingles basado en reglas; un scorer neuronal de lattice compacto; y un decoder Semi-Markov CRF restringido que impone validez fonologica del japones de Tokio.

El decoder garantiza cero violaciones de nucleo en moras especiales, cero violaciones de multi-nucleo y cero caidas falsas de final de frase. El runtime esta escrito en Rust y compilado a WebAssembly con SIMD128 y delta Relaxed SIMD, con un cargador ES module sin dependencias.

Los datos de entrenamiento proceden de `wikimedia/wikipedia` y de un lexico construido a partir de Open JTalk / NAIST (la model card se corta en ese punto, por lo que no se detalla el volumen total de tokens). Antes de la construccion del lexico, el preentrenamiento con Wikipedia y el ajuste supervisado se excluyeron todas las frases de evaluacion (JSUT test de 1.000 frases y KWDLC test de 700 documentos / 2.195 segmentos) mediante filtrado de holdout con SHA-256 normalizado, lo que asegura cero solapamiento de frases normalizadas.

## Capacidades

- Prediccion de lectura en katakana a partir de texto japones en bruto.
- Segmentacion en frases acentuales con offsets de caracter (tras normalizacion NFKC).
- Prediccion de nucleo de acento por frase (0 = heiban, 1..N = mora del descenso tonal).
- Contorno tonal de cuatro niveles por mora (0 = bajo post-descenso, 1 = bajo inicial, 2 = alto, 3 = nucleo de acento).
- Resolucion determinista de numeros, fechas y contadores mediante WFST.
- Fallback de kanji por componentes ideograficos (IDS) y fallback G2P de ingles basado en reglas.
- Parcheo de diccionario de usuario en runtime sin reentrenamiento (formato `LYX1`).
- Ejecucion integra en navegador via WebAssembly, sin dependencias de JavaScript externas.
- Integracion directa con `chibi-tts` mediante `bridge.mjs`, incluida inferencia de vocal larga natural.
- No dispone de tool calling, modo thinking ni capacidades de vision o audio.

## Casos de uso

- Sintesis de voz en navegador: el modelo alimenta `chibi-tts` con simbolos y contornos tonales de nivel 1, permitiendo un pipeline TTS completo en cliente sin servidor y con un bundle de 2,30 MB.
- Lectura automatica de texto japones en aplicaciones web: conversion de articulos o notas a katakana con prosodia para ayudas de accesibilidad o aprendizaje de japones.
- Correccion de acento tonal en diccionarios y materiales didacticos: la salida de nucleos y contorno de cuatro niveles permite anotar palabras y frases con precision de mora.
- Normalizacion de numeros, fechas y contadores en pipelines de voz: el WFST resuelve de forma determinista expresiones como fracciones o fechas sin recurrir a un LLM.
- Reconocimiento de nombres propios y terminos de dominio: el parcheo en runtime (`compilePatch`) permite anadir lecturas y acentos de marcas o nombres propios sin reentrenar.
- Sistemas de lectura de pantalla para contenido japones: la baja huella y la ejecucion local hacen viable el despliegue en dispositivos con recursos limitados.
- Investigacion en G2P y prosodia: el modelo sirve como baseline reproducible y ligero para experimentos de acento tonal japones con validacion fonologica estricta.

## Benchmarks y rendimiento

Evaluado en splits de test con cero solapamiento normalizado de frases respecto a entrenamiento y preentrenamiento con Wikipedia. Baseline: `simulacra-inc/chibi-yomi` (v0.2.0, 10,3 M de parametros, int4 GGUF + `words.tsv` + Wasm = 7,19 MB).

| Modelo | Parametros | Pesos | Bundle Wasm total | JSUT Reading MER ↓ | JSUT Sent Acc ↑ | KWDLC Word ER ↓ | KWDLC MER ↓ | KWDLC Proper Names ER ↓ | JSUT Pitch H/L ER ↓ | JSUT Phrase Acc ↑ | Exact Nucleus ↑ | False Final Drops ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LexiBit-Yomi Fast | 0,93M | 542 KB | 2,30 MB | 1,142 % (387/33.897) | 84,4 % | 1,604 % (503/31.360) | 1,114 % | 6,44 % (54/838) | 7,594 % | 89,84 % | 89,84 % | 0 |
| LexiBit-Yomi Standard | 2,48M | 1,39 MB | 3,15 MB | 1,153 % (391/33.897) | 84,7 % | 1,508 % (473/31.360) | 1,055 % | 6,44 % (54/838) | 7,874 % | 89,40 % | 89,40 % | 0 |
| chibi-yomi (v0.2.0) | 10,3M | 6,76 MB | 7,19 MB | 1,145 % (388/33.897) | 83,1 % | 1,645 % (516/31.360) | 1,195 % | 7,52 % (63/838) | 10,302 % | 85,28 % | 82,10 % | 137 |

Cohorte comun JSUT (779 frases / 24.887 moras / 3.645 frases coincidentes leidas igual por los tres sistemas): LexiBit-Yomi Fast obtiene 7,474 % H/L ER y 90,21 % de precision de frase / nucleo exacto; Standard, 7,755 % y 89,60 %; `chibi-yomi` v0.2.0, 10,282 % y 86,34 % (83,32 % de nucleo exacto). Restricciones fonologicas en JSUT test: tanto Fast como Standard producen 0 violaciones de nucleo en moras especiales, 0 violaciones de multi-nucleo y 0 caidas falsas de final de frase.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; el modelo completo cuantizado ocupa 542 KB (Fast) o 1,39 MB (Standard), y el bundle Wasm total 2,30 MB o 3,15 MB.
- GPU recomendadas: no requiere GPU; el runtime es WebAssembly con SIMD128 y se ejecuta en CPU, tanto en navegador como en Node.js.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU dedicada, incluidos moviles y navegadores de gama baja.
- Opciones de despliegue: `lexibit.mjs` como ES module en navegador o Node.js, con `lexibit.wasm` y el diccionario `dictionary.lyx`; integracion con `chibi-tts` mediante `bridge.mjs`. No se documentan backends vLLM, llama.cpp, Ollama ni TGI por no tratarse de un LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos | Contexto | JSUT Pitch H/L ER ↓ | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| LexiBit-Yomi Fast | 0,93M | 542 KB | no disponible | 7,594 % | CC-BY-SA-4.0 | Hugging Face, Wasm en navegador |
| LexiBit-Yomi Standard | 2,48M | 1,39 MB | no disponible | 7,874 % | CC-BY-SA-4.0 | Hugging Face, Wasm en navegador |
| chibi-yomi v0.2.0 | 10,3M | 6,76 MB | no disponible | 10,302 % | no disponible | Hugging Face, int4 GGUF + Wasm |

## Limitaciones y advertencias

- Disenado exclusivamente para japones; el soporte de ingles se limita a un fallback G2P basado en reglas y a entradas del lexico, no a un modelo multilingue general.
- No es un modelo generativo: no produce texto libre ni responde instrucciones; su salida es un esquema fijo de lectura, limites, acentos y contorno tonal.
- El lexico cubre 338.167 superficies; terminos fuera de cobertura dependen del fallback IDS y del scorer neuronal, con mayor riesgo de error en nombres propios y neologismos.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de lectura incorrecta en kanji ambiguos o compuestos no vistos.
- La licencia CC-BY-SA-4.0 del modelo impone atribucion y share-alike, lo que puede condicionar el uso comercial de derivados; el codigo de runtime es Apache-2.0, pero los datos del diccionario tienen atribuciones de terceros recogidas en `NOTICE.txt`.
- La model card se corta en la seccion de datos de entrenamiento, por lo que no se detalla el volumen total de tokens ni la composicion completa del dataset.
- No se documentan sesgos especificos, latencias ni throughput en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sizumita/lexibit-yomi
- Modelo companero chibi-tts: https://huggingface.co/simulacra-inc/chibi-tts
- Baseline chibi-yomi: https://huggingface.co/simulacra-inc/chibi-yomi
- Dataset de preentrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
