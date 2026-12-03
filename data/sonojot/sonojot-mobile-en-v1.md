# SonoJot/sonojot-mobile-en-v1

## Resumen

SonoJot Mobile EN v1 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por SonoJot, especializado en despliegue en dispositivos de borde (edge) con requisitos de memoria muy bajos. Se trata de una versión cuantizada a 4 bits (GPTQ) del modelo base `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM, empaquetada en formato ONNX y optimizada para su ejecución con onnxruntime en CPU. El paquete completo ocupa 136,3 MB en disco (131,0 MB del reconocedor más 5,24 MB de un modelo de lenguaje KenLM de 5-gramas) y alcanza un pico de RAM de 629 MB.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) de 8 capas con vocabulario específico para inglés, e incorpora además una "Format Head" acústico-prosódica de 6,25 MB entrenada desde cero (clean-room) bajo licencia Apache-2.0, que añade puntuación, capitalización, formato de interrogación y normalización inversa de texto (ITN) sobre la transcripción cruda. Según el autor, el sistema alcanza entre 95,7 y 138 veces tiempo real (RTFx) sobre 4 hilos de CPU, lo que lo sitúa como una opción competitiva frente a alternativas de mayor tamaño en varios conjuntos de evaluación.

La relevancia actual del modelo radica en su orientación a inferencia local en CPU sin GPU, con un consumo de memoria inferior a 1 GB, lo que lo hace adecuado para aplicaciones móviles, embedded y entornos con recursos limitados. La licencia Apache-2.0 y la procedencia declarada de datos estrictamente permisivos facilitan su uso comercial. No obstante, el modelo solo soporta inglés y su adopción pública es todavía muy reducida (35 descargas en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC de 8 capas (derivada de granite-speech-5.0-470m-turboctc), cuantización GPTQ a 4 bits, más Format Head acústico-prosódica INT8 y modelo de lenguaje KenLM de 5-gramas |
| Parametros totales | No disponible (el modelo base declara 470M; el autor no detalla los parámetros efectivos tras la cuantización) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (Gram-GPTQ) para el reconocedor CTC; INT8 para la Format Head; FP32 como referencia de paridad |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (el código de runtime de KenLM es LGPL-2.1-or-later, documentado aparte) |
| Formato de pesos | ONNX (onnxruntime); artefactos adicionales: `permissive_v2_5gram_kn.arpa.gz`, `format_head_mobile_int8.onnx`, `format_head_vocab.json`, `format_head_thresholds.json`, `format_head_inference_profiles.json`, `itn_renderer_p10.py`, `inference_recipe.json` |

## Arquitectura y entrenamiento

El reconocedor es un modelo CTC de 8 capas con vocabulario específico para inglés, derivado del modelo base `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM y cuantizado a 4 bits mediante GPTQ. Sobre la salida CTC cruda se aplica decodificación beam search con un modelo de lenguaje KenLM de 5-gramas permisivo (`permissive_v2_5gram_kn.arpa.gz`, con parámetros `alpha=0.2` y `beta=1.4`), y se incorpora una técnica de "blank-skip" que descarta posiciones con probabilidad de blank superior a 0,99, reduciendo el coste de CPU del beam en un 15 % sin degradación de WER declarada. Opcionalmente se puede activar un trie de hotwords personalizadas de 1,7 KB (peso `w=6.0`) que, según el autor, reduce el error en palabras raras entre un 39 % y un 48 %.

La Format Head es un componente independiente de 6,25 MB entrenado desde cero (clean-room) bajo Apache-2.0, que opera en modo B (audio más prosodia) y añade puntuación, capitalización, marcas de interrogación e ITN sobre la transcripción. El autor declara una paridad de argmax INT8/FP32 del 99,98 % con un incremento de RSS de 23,1 MB, una deriva de CTC cruda de 0,000 puntos porcentuales y una latencia mediana de 0,499 ms para 20 palabras en CPU de 4 hilos. La procedencia de datos de entrenamiento y calibración se declara como 100 % de corpus públicos permisivos (Apache-2.0, MIT, CC-BY, CC0, dominio público), sin datos NC/ND/SA, sin conjuntos de benchmark retenidos (SPGI, GigaSpeech, Earnings-22, EDACC, FLEURS) en la calibración y sin audio privado. El modelo base upstream, no obstante, declara en su propia model card 150 horas de AMI y 105 horas de Earnings-22 en su corpus de preentrenamiento.

## Capacidades

- Reconocimiento automático del habla en inglés con salida CTC.
- Puntuación, capitalización y formato de interrogación mediante la Format Head acústico-prosódica.
- Normalización inversa de texto (ITN) con 13 tipos cubiertos y resultado declarado de 763/763 en el conjunto ITN-763.
- Decodificación con modelo de lenguaje KenLM de 5-gramas para mejorar la fluidez y reducir errores.
- Soporte de hotwords personalizadas tipadas mediante trie opcional para vocabulario específico de dominio.
- Inferencia en CPU sin GPU, con RTFx declarado de 95,7 a 138 veces tiempo real sobre 4 hilos.
- Ejecución con onnxruntime con opciones de sesión ligeras para reducir el pico de memoria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No soporta visión ni audio más allá de la transcripción de voz a texto.
- Capacidad multilingüe limitada exclusivamente al inglés.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: el modelo cabe en 136,3 MB de disco y 629 MB de RAM pico, por lo que puede ejecutarse en un teléfono o tableta sin GPU, transcribiendo audio del micrófono con latencia baja gracias a su RTFx de 95,7 a 138 veces sobre 4 hilos de CPU.
- Subtitulado y actas de reuniones en local: con la Format Head integrada, el sistema produce transcripciones con puntuación y mayúsculas listas para lectura, adecuadas para reuniones y notas de voz sin enviar audio a la nube.
- Asistentes de voz embebidos en dispositivos IoT o domóticos: el bajo consumo de memoria y la licencia Apache-2.0 permiten integrar el reconocedor en firmware o aplicaciones de borde con requisitos estrictos de recursos.
- Dictado por voz en aplicaciones de productividad: la ITN y la puntuación automática facilitan la inserción directa de texto dictado en editores y campos de formulario, con normalización de números y formatos.
- Transcripción de audio con vocabulario específico: el trie de hotwords opcional permite adaptar el reconocimiento a nombres propios, términos técnicos o jerga de dominio, reduciendo el error en palabras raras entre un 39 % y un 48 % según el autor.
- Procesamiento por lotes de audio en servidores CPU: al no requerir GPU, el modelo puede desplegarse en flotas de servidores convencionales para transcribir grandes volúmenes de audio en inglés con un coste de infraestructura bajo.
- Preprocesado de pipelines de voz para análisis posteriores: la salida CTC con marcas de tiempo y la transcripción formateada sirven como entrada a sistemas de análisis de sentimiento, resumen o indexación de audio.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). WER en porcentaje, menor es mejor.

| Conjunto de evaluacion | WER (%) |
|---|---|
| OpenASR-7 (media de 7 conjuntos, harness interno) | 7,12 |
| LibriSpeech test-clean | 2,14 |
| LibriSpeech test-other | 4,76 |
| AMI-IHM | 10,30 |
| VoxPopuli | 7,34 |
| Earnings-22 | 10,75 |
| GigaSpeech | 10,66 |
| SPGISpeech | 3,91 |
| EDACC-500 (con acento) | 18,29 |
| FLEURS-EN | 9,50 |

Comparativa declarada por el autor en el mismo harness (WER %, menor es mejor):

| Modelo | Disco / RAM pico | RTFx en CPU 4 hilos | OA-7 | Fast-5 | LS-C | LS-O | AMI-IHM | AMI-SDM | VP | E22 | Giga | SPGI | EDACC | FLEURS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SonoJot Mobile EN v1 | 136,3 MB / 629 MB | 95,7–138× | 7,12 | 7,06 | 2,14 | 4,76 | 10,30 | 25,22 | 7,34 | 10,75 | 10,66 | 3,91 | 18,29 | 9,50 |
| FermionResearch/Phonon-2 | 163,5 MB / 1.404 MB | 139–151× | 5,21* | 7,24 | 2,11 | 4,32 | 11,37 | 29,87† | 7,11 | 11,33 | — | — | 15,24 | 7,20 |
| Moonshine-v2 Medium | 245 MB | 8,3× | 6,65* | 7,93 | — | — | — | — | — | — | — | — | — | — |

\* Cifra OA-7 tomada de la model card o paper del creador. † Rebanada de 500 enunciados de AMI-SDM.

Resultados de la Format Head en SonoJot-FormatBench-v1 (5.229 enunciados públicos):

| Configuracion | Tamano | Latencia CPU 4 hilos (20 palabras) | PC-WER (FE) | FLEURS | E22 | Sent F1 | Comma F1 | Q? F1 | Case F1 | Real ITN | ITN-763 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mobile v2 (crudo) | 136,3 MB | — | 19,28 % | 16,13 % | 22,43 % | 0,926 | 0,690 | 0,663 | 0,874 | 61,8 % | — |
| Mobile v2 + Format Head (Modo B) | +6,25 MB | 0,499 ms | 18,80 % | 15,56 % | 22,03 % | 0,926 | 0,692 | 0,663 | 0,884 | 68,8 % | 763/763 |
| FermionResearch/Phonon-2 (crudo) | 163,5 MB | — | 20,96 % | — | — | 0,916 | 0,420 | 0,790 | 0,919 | 0,8 % | — |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU. RAM pico declarada de 629 MB con las opciones de sesión recomendadas (`enable_cpu_mem_arena=False`, `enable_mem_pattern=False`, `session.set_denormal_as_zero="1"`), frente a 710 MB sin ellas.
- GPU recomendadas: no se especifican; el despliegue objetivo es CPU. No se documenta soporte GPU en la información disponible.
- Cabe en cualquier CPU de consumo moderna con al menos 1 GB de RAM libre; no requiere GPU dedicada.
- Opciones de despliegue: onnxruntime (librería declarada), con sesión ligera y decodificación beam search CTC más KenLM. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTFx declarado de 95,7 a 138 veces tiempo real sobre 4 hilos de CPU; la Format Head añade 0,499 ms de mediana para 20 palabras en CPU de 4 hilos.
- Almacenamiento: 136,3 MB en disco para el paquete completo (reconocedor más KenLM) y 6,25 MB adicionales para la Format Head; el repositorio ocupa 0,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento ASR (WER declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Mobile EN v1 | 136,3 MB en disco; base 470M cuantizado a 4 bits | No disponible | OA-7 7,12; LS-C 2,14; LS-O 4,76 | Apache-2.0 | Hugging Face (35 descargas) |
| FermionResearch/Phonon-2 | 163,5 MB en disco; RAM pico 1.404 MB | No disponible | OA-7 5,21 (cifra del creador); LS-C 2,11; LS-O 4,32 | No disponible en la información proporcionada | Hugging Face |
| Moonshine-v2 Medium | 245 MB en disco | No disponible | OA-7 6,65 (cifra del creador); Fast-5 7,93 | MIT | Hugging Face |

SonoJot Mobile EN v1 destaca por su menor huella de memoria (629 MB frente a 1.404 MB de Phonon-2) y por superar a Phonon-2 en Fast-5, AMI-IHM, AMI-SDM, Earnings-22 y en las métricas de formato (Comma F1, Case F1, Real ITN), aunque queda por detrás en OA-7, LS-C, LS-O, VoxPopuli, EDACC y FLEURS según los datos del propio autor. Frente a Moonshine-v2 Medium, el modelo declara un RTFx muy superior (95,7–138× frente a 8,3×) y mejor WER en Fast-5, aunque peor en la cifra OA-7 del creador de Moonshine.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index); el harness OpenASR-7 es interno.
- El WER en audio con acento es notablemente alto (18,29 % en EDACC-500), lo que limita su uso en poblaciones con acentos marcados.
- El rendimiento en audio de reuniones y dominios ruidosos es peor que en lectura limpia (AMI-IHM 10,30 %, AMI-SDM 25,22 %, Earnings-22 10,75 %, GigaSpeech 10,66 %).
- El modelo base upstream declara 150 horas de AMI y 105 horas de Earnings-22 en su corpus de preentrenamiento, lo que puede introducir solapamiento con conjuntos de evaluación usados en la comparativa; el autor afirma que su calibración y Format Head no usan conjuntos de benchmark retenidos, pero la procedencia del base debe considerarse.
- El código de runtime de KenLM es LGPL-2.1-or-later, distinto de la licencia Apache-2.0 del modelo; debe revisarse para su distribución.
- No soporta tool calling, agentes, visión ni razonamiento; es exclusivamente un modelo ASR.
- La adopción pública es muy reducida (35 descargas, 0 likes), por lo que no hay validación comunitaria significativa.
- No se dispone de información sobre sesgos demográficos o acústicos más allá de los datos de acento declarados.
- Riesgo de alucinación en la decodificación con KenLM y hotwords: el modelo de lenguaje puede introducir palabras plausibles no presentes en el audio, especialmente en segmentos ruidosos.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-mobile-en-v1
- Portal de investigación y benchmarks: https://cody-stevens.github.io/sonojot-research/
- Repositorio público de investigación: https://github.com/Cody-Stevens/sonojot-research
- Aplicación SonoJot: https://sonojot.com
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
