# tawankri/paxa-poopeyasr-50m-coreml

## Resumen

Paxa PoopeyASR 50M es un modelo de reconocimiento automático del habla (ASR) para tailandés e inglés desarrollado por Paxa Labs, con aproximadamente 50 millones de parámetros y una arquitectura CTC sobre caracteres. Esta ficha concreta corresponde a una conversión no oficial a Core ML realizada por el usuario tawankri, pensada para ejecutar el modelo de forma nativa en el ecosistema Apple (macOS, iOS) aprovechando el Neural Engine. El modelo base es `paxalabs/paxa-poopeyasr-50m`.

La conversión mantiene los pesos originales sin reentrenamiento y ofrece dos variantes: FP16 (102 MB) e INT8 con cuantización lineal simétrica por canal de salida (52 MB). La lógica de decodificación se ha reestructurado en dos grafos Core ML (red de frames y lector de sílabas) con buckets estáticos de longitud, de modo que el modelo relee el enunciado completo cada 0,64 segundos mientras el usuario habla. En 20 clips de verificación la salida de texto fue idéntica a la del `infer.transcribe` original.

Es relevante ahora porque demuestra que un ASR compacto de 50M puede desplegarse en dispositivos Apple con latencia de encoder de 7 ms por llamada en el Neural Engine, manteniendo una tasa de error de caracteres (CER) prácticamente idéntica a la del modelo original en PyTorch/NeMo. El repositorio tiene 46 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre caracteres (red de frames + lector de silabas), convertida a Core ML ML Program |
| Parametros totales | aproximadamente 50M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa utterances por ventanas de frames con buckets de 250, 500, 1000 y 1500 frames |
| Tipos de cuantizacion | FP16 e INT8 (linear_symmetric por canal de salida, computo FP16) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); codigo Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (ML Program), assets de frontend en `Assets/frontend.bin`, tokenizer/vocabulario incluidos |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de tipo CTC sobre caracteres con unos 50M parametros, orientado a tailandes e ingles. La conversion a Core ML separa el grafo original en dos redes: una red de frames con funciones estaticas (`f250`, `f500`, `f1000`, `f1500`) que corresponden a buckets de longitud de frame, y un lector de silabas (`r32`, `r64`, `r128`, `r192`) con mascaras de clave. Las entradas se rellenan hasta el siguiente bucket. El frontend de audio (log-mel) no forma parte de los grafos: sus parametros, tomados del original, se guardan en `Assets/frontend.bin`.

La conversion se realizo con coremltools 9.0, target minimo macOS 15 y computo FP16. La variante INT8 aplica cuantizacion `linear_symmetric` por canal de salida mediante `optimize.coreml` y solo se conserva si su CER se mantiene dentro de 0,3 puntos del FP16. No hay fine-tuning ni cambios en los pesos originales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento de voz en tailandes e ingles con salida CTC a nivel de caracter.
- Decodificacion en streaming por relectura del enunciado completo cada 0,64 s.
- Ejecucion nativa en Apple Silicon con reparto de operaciones al Neural Engine (96,8 % de las operaciones en FP16).
- Variante INT8 con menor huella de memoria (52 MB de pesos) y CER dentro de 0,3 puntos del FP16.
- Frontend log-mel empaquetado aparte, lo que permite integrarlo en pipelines de audio propios.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion en dispositivos Apple: integrar el `.mlpackage` en una app macOS o iOS para dictado y subtitulado en tailandes e ingles, aprovechando los 7 ms por llamada del encoder en el Neural Engine.
- Asistentes de voz offline: al ejecutarse en local sin dependencia de red, es adecuado para escenarios de privacidad donde el audio no debe salir del dispositivo.
- Subtitulado en tiempo real de reuniones bilingues tailandes-ingles: la relectura cada 0,64 s permite actualizar la hipotesis mientras se habla.
- Prototipado rapido en Mac: usar la variante FP16 en un Mac con M1 y 8 GB para validar pipelines de ASR antes de portar a produccion.
- Evaluacion comparativa de backends: comparar CER y latencia entre Neural Engine, GPU y CPU con el mismo modelo y scorer, como documenta el autor.
- Aplicaciones de bajo consumo en movil: la variante INT8 (52 MB, 100 MB de memoria pico en ANE) encaja en dispositivos con restricciones de memoria.

## Benchmarks y rendimiento

Datos del autor sobre 100 clips del split de test de FLEURS Thai (`google/fleurs` th_th, CC BY 4.0), CER tras el normalizador VISAI. "original" es el modelo en PyTorch/NeMo sobre CPU Linux con los mismos clips y scorer.

| Variante | Unidad de computo | CER original | CER Core ML | Encoder ms p50 | Ops en ANE | Memoria pico MB |
|---|---|---|---|---|---|---|
| fp16 | Neural Engine | 9,04 | 9,09 | 7,04 | 96,8 % | 105 |
| fp16 | GPU | 9,04 | 9,03 | 17,12 | - | 190 |
| fp16 | CPU | 9,04 | 9,06 | 41,01 | - | 1518 |
| w8 | Neural Engine | 9,04 | 9,06 | 23,71 | 80,0 % | 100 |
| w8 | GPU | 9,04 | 9,01 | 24,73 | - | 204 |
| w8 | CPU | 9,04 | 9,01 | 35,36 | - | 1514 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM/memoria: pico de 105 MB en Neural Engine (FP16) y 100 MB (INT8); 190-204 MB en GPU; 1514-1518 MB en CPU.
- GPU recomendadas: no aplica GPU dedicada; el objetivo es Apple Silicon. El autor valida en Apple M1 con 8 GB.
- Cabe en cualquier Mac con Apple Silicon y en dispositivos iOS compatibles con el target macOS 15 / equivalente.
- Despliegue: Core ML (coremltools 9.0, ML Program). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia: encoder 7,04 ms p50 en ANE con FP16; 23,71 ms en ANE con INT8; 17,12 ms en GPU FP16; 41,01 ms en CPU FP16.
- Unidad de computo recomendada: `.cpuAndNeuralEngine`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| paxa-poopeyasr-50m-coreml (esta ficha) | ~50M | th, en | Core ML | CC BY-SA 4.0 | Conversion no oficial, FP16/INT8 |
| paxalabs/paxa-poopeyasr-50m | ~50M | th, en | PyTorch/NeMo | CC BY-SA 4.0 | Modelo original, referencia de CER 9,04 |
| Whisper (variantes pequenas) | no disponible en la informacion | multilingue | varios | no disponible en la informacion | No comparable con los datos aportados |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por los autores originales de Paxa Labs.
- Solo cubre tailandes e ingles; no se documentan otros idiomas.
- El frontend log-mel no esta incluido en los grafos Core ML, por lo que la integracion requiere gestionar `Assets/frontend.bin` por separado.
- La licencia CC BY-SA 4.0 impone ShareAlike: las obras derivadas deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial.
- El CER de referencia (aproximadamente 9 %) implica un margen de error no despreciable en produccion; conviene validar con datos propios.
- La cuantizacion INT8 se acepto solo si el CER quedaba dentro de 0,3 puntos del FP16, pero puede degradar en dominios alejados de FLEURS.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Dependencia de macOS 15 o superior y del ecosistema Apple; no es portable a otros backends sin reconversion.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/tawankri/paxa-poopeyasr-50m-coreml
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paper: https://arxiv.org/abs/2612.05198
- Codigo: https://github.com/paxalabs/paxa-poopeyasr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
