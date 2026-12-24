# RheinMetal/ZONOS3-Mini-ONNX-int4

## Resumen

ZONOS3-Mini-ONNX-int4 es una distribucion cuantizada y preparada para ONNX Runtime del modelo de sintesis de voz ZONOS3-Mini, desarrollado originalmente por Zyphra y empaquetado por el usuario RheinMetal. Su objetivo es permitir inferencia de texto a voz (TTS) con clonacion de voz enteramente en CPU, sin GPU, mediante un grafo `lm.onnx` con expertos MoE en INT4 (`com.microsoft::QMoE`) y proyecciones densas en INT8 (`MatMulNBits`), junto a un vocoder iSTFT y un codificador de locutor en FP32.

El paquete ocupa 1,42 GB (frente a los ~3,9 GB del conjunto FP32 en PyTorch) y reporta un factor de tiempo real (RTF) de 0,50 frente a 1,02 del build FP32, medido en un i5-13500HX con 4 hilos y sin GPU. Es relevante porque demuestra que un modelo MoE de TTS con control de emociones y diseno de voz puede ejecutarse en hardware de consumo sin acelerador dedicado, a costa de una ligera deriva en la similitud del locutor y de divergencias en el muestreo respecto a FP32.

La distribucion esta pensada para desarrolladores que quieran integrar el modelo en aplicaciones locales, no como un paquete listo para usar: incluye los grafos ONNX, los activos (tokenizador, voces y muestras) y las direcciones de control, pero no un driver completo de sintesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo con mezcla de expertos (MoE) + vocoder iSTFT multi-resolucion + codificador de locutor MECT-B2; exportado a ONNX Runtime |
| Parametros totales | 886,2 M (755,0 M en expertos + 131,2 M en proyecciones densas), segun la receta de cuantizacion publicada |
| Parametros activos | No disponible de forma explicita (la arquitectura es MoE, pero no se indica el numero de expertos activos por token) |
| Longitud de contexto | No disponible (secuencia dinamica en el grafo `lm.onnx`, sin cifra publicada) |
| Tipos de cuantizacion | Expertos en INT4 `Q4_0` (bloque de 32, escala FP16, valores almacenados como `q-8`, repaquetados a `QMoE`); proyecciones densas en INT8 `MatMulNBits` con `accuracy_level=4`; vocoder, codificador de locutor y normalizacion en FP32 |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, it, pt, ru |
| Licencia | Apache-2.0 para pesos y grafos; MIT para el directorio `steering/` |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`), tres grafos: `lm.onnx`, `codec_decoder.onnx`, `speaker.onnx` |

## Arquitectura y entrenamiento

El modelo base ZONOS3-Mini combina un modelo de lenguaje autorregresivo con capas de mezcla de expertos (MoE) y componentes propias de un sistema TTS moderno: un vocoder iSTFT multi-resolucion (`GroupQueryAttention` + `Col2Im`) que convierte codigos acusticos en audio, y un codificador de locutor MECT-B2 que extrae embeddings de voz para clonacion. El grafo del modelo de lenguaje incluye estados recurrentes (`conv_state`, `gdn_state`) ademas de cache de atencion (`past_k`, `past_v`), lo que indica componentes de tipo GatedDeltaNet junto con atencion clasica; el runtime requiere `com.microsoft::GatedDeltaNet` y `com.microsoft::QMoE`.

El vocabulario de texto es de 8196 entradas (+1 de offset) y el vocabulario de audio de 10 codebooks × 4098 entradas. El tokenizador es SuperBPE. Para el control de emociones y diseno de voz se incluyen 23 ejes bipolares en `steering/`, que se inyectan mediante `hidden_delta` en la fuente AttnRes aislada de la capa 19.

La cuantizacion se realizo replicando la receta de cuantizacion post-entrenamiento (PTQ) publicada por el autor original: los tensores `Q4_0` de los expertos se copiaron byte a byte desde `gguf/backbone-ptq.gguf` sin recuantizar, mientras que las proyecciones densas `Q8_0` se recuantizaron localmente porque su disposicion en filas de ggml esta transpuesta respecto al operando de `MatMul` de ONNX. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF/DPO).

## Capacidades

- Sintesis de voz a partir de texto (text-to-speech) en 10 idiomas: ingles, chino, japones, coreano, frances, aleman, espanol, italiano, portugues y ruso.
- Clonacion de voz mediante el codificador de locutor MECT-B2, con vectores de locutor (`speaker_vec`).
- Control de emociones y diseno de voz a traves de 23 ejes bipolares (por ejemplo, `identity.gender`, `emotions.happy`) inyectados mediante `hidden_delta`.
- Inclusion de 27 voces de referencia y dos muestras de audio renderizadas con este mismo build cuantizado.
- Ejecucion solo en CPU con ONNX Runtime, sin requerir GPU.
- Longitud de secuencia dinamica en el modelo de lenguaje y longitud de entrada variable en el codificador de locutor.
- No se indica soporte de tool calling, agentes, vision ni otras modalidades.

## Casos de uso

- Asistentes de voz locales o embebidos: el paquete permite sintetizar voz en CPU dentro de una aplicacion de escritorio o un dispositivo sin GPU, con un RTF de 0,50 medido en un i5-13500HX, lo que hace viable la generacion semirreal-time en portatiles modernos.
- Accesibilidad y lectores de pantalla: el modelo puede convertir texto en audio con voces personalizadas en 10 idiomas, y el control por ejes permite ajustar genero y emocion sin depender de un modelo externo de embeddings.
- Prototipado de clonacion de voz: el codificador MECT-B2 con entrada de longitud variable permite registrar una voz de referencia y reutilizarla en distintas frases, util para pruebas de producto antes de pasar a un despliegue con GPU.
- Generacion de audiolibros y narracion: la combinacion de control emocional por ejes y multiples voces integradas permite variar el tono de distintas secciones de un texto, siempre que se añada por cuenta propia la normalizacion de numeros, fechas y unidades con `zyphra-textnorm`.
- Investigacion en TTS sobre MoE: el build conserva los tensores cuantizados oficiales y ofrece verificaciones detalladas (coseno de logits, coincidencia de codigos de expertos), lo que lo convierte en una base reproducible para comparar el efecto de INT4/INT8 en la calidad del audio.
- Integracion en tuberias de audio por lotes: al ser un grafo ONNX compatible con `CPUExecutionProvider`, puede ejecutarse dentro de servicios de sintesis por lotes en entornos donde el coste de GPU no esta justificado, aunque requiere un driver de muestreo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican mediciones internas de rendimiento del paquete:

| Metrica | FP32 ONNX | Build INT4/INT8 |
|---|---|---|
| RTF (i5-13500HX, 4 hilos, 7 frases) | 1,02 | 0,50 |
| Tiempo de decodificacion por paso | 31,8 ms/step | ~14–17 ms/step |
| Tamano del paquete | ~3,9 GB (conjunto FP32 PyTorch) | 1,42 GB |
| Coseno de `QMoE` frente a FP32 | — | 1,000000 |
| Coseno de logits del prompt inicial | — | 0,9916 |
| Coseno de logits del primer paso de decodificacion | — | 0,9986 |

## Requisitos de hardware

- VRAM/almacenamiento: el paquete completo ocupa 1,42 GB en disco (1.414 MB); el grafo `lm.onnx` y sus datos asociados concentran la mayor parte del peso.
- GPU recomendadas: no se especifican; el autor indica que solo se probo CPU y que no se ha testeado un build de GPU. Cualquier GPU con soporte ONNX Runtime podria servir a nivel de runtime, pero no hay datos de rendimiento.
- Consumer GPU: el modelo esta disenado para prescindir de GPU; cabe sin problemas en cualquier equipo con 1,5 GB de RAM libre, incluidos portatiles moderados.
- Opciones de despliegue: ONNX Runtime >= 1.32 (requisito duro por los operadores `QMoE` y `GatedDeltaNet`), `CPUExecutionProvider`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 0,50 y ~14–17 ms por paso de decodificacion en un i5-13500HX con 4 hilos, medido sobre 7 frases (5 en ingles y 2 en mandarin). Se recomienda configurar `session.force_spinning_stop` para evitar que el pool del vocoder consuma CPU de forma continua.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| ZONOS3-Mini-ONNX-int4 | 886,2 M (755,0 M expertos + 131,2 M densas) | No disponible | ONNX, CPU | Apache-2.0 (MIT en `steering/`) | Paquete de 1,42 GB; RTF 0,50 en i5-13500HX |
| Zyphra/ZONOS3-Mini (original) | No disponible en la informacion proporcionada | No disponible | PyTorch / GGUF | Apache-2.0 (segun el paquete derivado) | Build FP32 de ~3,9 GB; RTF 1,02 en el mismo equipo |
| Otros modelos TTS open source (XTTS, F5-TTS, etc.) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados, ya que la informacion solo describe el modelo base ZONOS3-Mini y no incluye cifras de terceros.

## Limitaciones y advertencias

- El muestreo cuantizado diverge del build FP32 ya en el primer paso de decodificacion: aunque el coseno de logits sea 0,9986, un cambio minimo en los logits puede alterar el codigo acustico muestreado, de modo que el audio no sera identico bit a bit al de FP32. La calidad debe evaluarse por escucha, no por igualdad de codigos.
- La similitud del locutor cae aproximadamente 0,07 de coseno respecto a FP32 de forma uniforme en todas las emociones probadas (3 condiciones × 3 semillas); no se reprodujo ninguna interaccion especifica por emocion.
- La normalizacion de texto (numeros, fechas, unidades) requiere la dependencia externa `zyphra-textnorm`, que no esta incluida en este repositorio.
- El control de voz es una interfaz de ejes, no lenguaje natural: hay que pasar valores para las 23 direcciones de `steering/` y combinarlos en `hidden_delta`. La conversion de texto libre a esos ejes es trabajo de la aplicacion anfitriona.
- El paquete no incluye un driver completo de sintesis; solo `graph_contract.py`, que carga las sesiones y muestra sus firmas sin generar audio. Construir el prompt, el muestreo y la ruta de audio debe hacerse siguiendo el codigo anfitrion del modelo original.
- Dependencia estricta de ONNX Runtime >= 1.32: versiones anteriores fallan al construir la sesion por los operadores `QMoE` y `GatedDeltaNet`.
- Solo se ha probado en CPU; no hay datos de un build o ejecucion en GPU.
- Licencia Apache-2.0 en pesos y grafos, pero el contenido de `steering/` se redistribuye bajo MIT con alcance limitado a ese directorio; conviene revisar ambas condiciones en uso comercial.
- Riesgo de alucinacion en la prosodia y en la pronunciacion de texto atipico: el modelo puede producir entonaciones o fonemas plausibles pero incorrectos, especialmente con texto no normalizado.

## Enlaces

- Hugging Face: https://huggingface.co/RheinMetal/ZONOS3-Mini-ONNX-int4
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Repositorio de referencia para el contrato de grafos: `graph_contract.py` (incluido en el repositorio del modelo)
- Archivo de pesos PTQ de referencia citado en la model card: `gguf/backbone-ptq.gguf` (en el repositorio del modelo base)
