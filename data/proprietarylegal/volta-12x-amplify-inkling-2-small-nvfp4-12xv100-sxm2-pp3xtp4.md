# ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4

## Resumen

Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4 es un paquete de pesos cuantizados de Inkling 2 Small (modelo MoE en formato NVFP4) preparado por Nick Mermiges (PLI Labs) para servirse sobre doce GPU Tesla V100-SXM2 de 32 GB. No es un checkpoint estandar de Transformers: los pesos estan reorganizados en un layout especifico para Volta (SM70), repartidos en tres grupos NVLink de cuatro tarjetas con paralelismo de pipeline 3 y tensor 4 (PP3xTP4), y requieren un motor de servido propio con kernels CUDA adaptados.

El objetivo del proyecto es habilitar la inferencia de un modelo MoE de gran contexto sobre hardware Volta, que carece de soporte nativo para los formatos de cuantizacion de baja precision tipo NVFP4 en las pilas convencionales. Incluye decodificacion especulativa, matrices densas calibradas de 8 y 9 bits, y un conjunto de mediciones publicadas el 26 de diciembre de 2026 sobre 12x V100 (contexto de hasta ~420.000 tokens de prompt y ventanas de chat de hasta 251.893 tokens, con tasas de decodificacion de 200-510 tokens/s en un solo chat).

Es relevante para quien necesite ejecutar modelos MoE de contexto muy largo en infraestructura V100 existente, con requisitos muy concretos (x86-64 Linux, >=130 GiB de RAM de host, ~400 GB de disco y doce V100 en tres grupos NVLink) y mediante un motor acoplado al repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), Transformer; pesos reorganizados para Volta SM70 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se publica el numero de expertos activos) |
| Longitud de contexto | no disponible oficialmente; mediciones propias hasta 420.387 tokens de prompt y chats de 251.893 tokens |
| Tipos de cuantizacion | NVFP4 (pesos base), matrices densas calibradas de 8 y 9 bits, cuatro shards de ranking pequenos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Layout propietario en 594 ficheros (354.036.729.041 bytes); no es un checkpoint de Transformers; incluye pack y pack-89 y un directorio de servido con enlaces locales |

## Arquitectura y entrenamiento

Inkling 2 Small es un modelo MoE (tags `inkling2`, `moe`) del que este repositorio es una requantizacion y reempaquetado con relacion `quantized` respecto a `btbtyler09/Inkling-2-Small-NVFP4`. La distribucion de pesos usa paralelismo de pipeline sobre tres grupos de cuatro V100-SXM2 conectadas por NVLink, con TP4 dentro de cada grupo y comunicacion entre grupos por PCIe. Los pesos de expertos se almacenan en un layout especifico para Volta y se leen mediante kernels CUDA del motor incluido; los ficheros no se pueden abrir con Transformers. El paquete `pack-89` contiene matrices densas calibradas de 8 y 9 bits y cuatro shards de ranking pequenos; el paquete `pack` contiene los pesos base cortados para las tarjetas. El directorio de servido comparte expertos, embeddings, cabeza de salida y drafter con `pack` mediante enlaces locales creados por el descargador.

La decodificacion especulativa (tag `speculative-decoding`) se emplea para aumentar el throughput de generacion, con un "drafter" propio presente en el paquete. No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada. El proyecto aporta scripts de conversion y calibracion a partir del checkpoint original; el autor advierte de que una calibracion local puede producir bytes distintos a los del repo. Se ha omitido el procesamiento de imagenes.

## Capacidades

- Generacion de texto en modo chat multi-turno, con ventanas registradas de hasta 251.893 tokens y prompts de hasta 420.387 tokens en las mediciones del autor.
- Modo de razonamiento ("reasoning") activable por separado, medido con la etiqueta think activada.
- Rendimiento medido en dominios de prosa, derecho (law) y codigo (code), con tasas de decodificacion diferenciadas por dominio.
- Decodificacion especulativa integrada en el motor de servido para acelerar la generacion.
- Servicio HTTP en loopback con peticiones concurrentes (probado con hasta 8 chats simultaneos).
- Capacidades de vision: no incluidas (el autor indica que se ha omitido el procesamiento de imagenes).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Analisis de documentos legales de gran extension: con prompts de hasta ~420.000 tokens y una latencia al primer token de 56,44 s para 420.387 tokens (7.448 tokens/s de prefilling medidos), el modelo puede ingerir contratos, expedientes o normativa completos en una sola peticion y responder sobre ellos.
- Chat de soporte o asistencia sobre corpus tecnicos largos: ventanas de 127.642-251.893 tokens con tasas de 242-384 tokens/s en un solo chat permiten mantener conversaciones largas con contexto acumulado dentro de una misma sesion.
- Generacion de codigo en lote: en la medicion con 1.024 tokens de apertura, el dominio de codigo alcanza 509,9 tokens/s a temperatura 0 y 488,6 tokens/s a temperatura 1, lo que lo hace adecuado para tareas de generacion masiva de codigo sobre infraestructura V100.
- Redaccion juridica concurrente: el autor mide hasta 8 chats simultaneos de redaccion legal; a 61.440 tokens de apertura y 8 chats se obtiene un agregado de 1.028,0 tokens/s, util para despachos o equipos legales con varias solicitudes en paralelo.
- Investigacion academica y reproducibilidad en hardware antiguo: el repositorio incluye scripts de conversion y calibracion, SHA256SUMS y mediciones detalladas, lo que permite reproducir y auditar el comportamiento de un MoE de contexto largo sobre V100.
- Evaluacion de decodificacion especulativa: al incluir drafter y un motor propio con benchmarks de prefill y decode, sirve como banco de pruebas para estudiar el impacto de la especulacion y del particionado PP3xTP4 en hardware SM70.
- Servicio de razonamiento por lotes en entornos cerrados: el modo de razonamiento separado y las tasas medidas (321,1-413,7 tokens/s segun contexto y temperatura) permiten ejecutar tareas de razonamiento de forma controlada en un servidor dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica, en cambio, mediciones de servido propias ejecutadas el 26 de diciembre de 2026 sobre 12 V100-SXM2 de 32 GB, tres grupos NVLink de cuatro tarjetas, con limites de potencia de 185 W (grupos de entrada y central) y 200 W (grupo de salida).

Un chat, tokens de salida por segundo (media tras el primer token):

| Tokens de apertura | Temperatura | Prosa | Derecho | Codigo | Razonamiento |
|---|---|---|---|---|---|
| 1.024 | 0 | 277,2 | 327,0 | 509,9 | 413,7 |
| 1.024 | 1 | 274,9 | 327,0 | 488,6 | 387,1 |
| 61.440 | 0 | 267,6 | 296,6 | 332,1 | 360,8 |
| 61.440 | 1 | 256,7 | 282,6 | 302,7 | 346,5 |
| 127.642 | 0 | 256,2 | 277,0 | 383,0 | 370,2 |
| 127.642 | 1 | 242,4 | 281,1 | 313,8 | 347,9 |
| 251.893 | 0 | 232,9 | 271,4 | 289,6 | 321,1 |
| 251.893 | 1 | 218,1 | 250,5 | 290,5 | 320,2 |

Varios chats simultaneos (redaccion juridica, temperatura 0; "combinado" = media de la suma de las tasas individuales):

| Tokens de apertura por chat | Chats | Salida por chat | Media por chat | Combinado |
|---|---|---|---|---|
| 1.024 | 1 | 768 | 348,7 | 348,7 |
| 1.024 | 2 | 768 | 256,8 | 513,6 |
| 1.024 | 3 | 768 | 220,6 | 661,7 |
| 1.024 | 4 | 768 | 180,4 | 721,5 |
| 1.024 | 6 | 384 | 113,9 | 683,1 |
| 1.024 | 8 | 384 | 79,5 | 635,8 |
| 61.440 | 6 | 384 | 107,7 | 646,4 |
| 61.440 | 8 | 384 | 128,5 | 1.028,0 |
| 127.642 | 1 | 768 | 299,8 | 299,8 |
| 127.642 | 2 | 768 | 232,1 | 464,3 |
| 127.642 | 3 | 768 | 182,6 | 547,9 |
| 127.642 | 4 | 768 | 138,6 | 554,5 |

Prefilling de prompts nuevos (texto publico del Titulo 28 del Codigo de los Estados Unidos):

| Tokens de prompt | Segundos hasta el primer token | Tokens/s |
|---|---|---|
| 1.024 | 0,21 | 4.904 |
| 16.384 | 1,50 | 10.938 |
| 61.440 | 5,21 | 11.800 |
| 94.208 | 8,03 | 11.733 |
| 127.642 | 11,55 | 11.047 |
| 128.000 | 11,56 | 11.070 |
| 251.893 | 27,28 | 9.236 |
| 420.387 | 56,44 | 7.448 |

El autor indica tambien que existe un conjunto de mediciones de continuacion de chats abiertos con 128.000 tokens (seguimientos de 877 tokens), pero el detalle no aparece completo en la informacion disponible.

## Requisitos de hardware

- GPU: doce Tesla V100-SXM2 de 32 GB, en tres grupos NVLink de cuatro tarjetas. El grupo de entrada y el central con limite de potencia de 185 W (relojes de memoria 1.053 MHz y 877 MHz respectivamente) y el grupo de salida a 200 W y 1.053 MHz.
- Interconexion: NVLink dentro de cada grupo de cuatro tarjetas; comunicacion entre grupos por PCIe.
- Sistema: x86-64 Linux.
- Memoria de host: al menos 130 GiB disponibles.
- Almacenamiento: ~400 GB libres.
- Descarga: 594 ficheros, 354.036.729.041 bytes, con SHA256SUMS sobre ambos directorios.
- Cabe en GPU de consumo: no; el paquete esta disenado y cortado para 12 V100 de 32 GB y no se puede abrir como checkpoint de Transformers.
- Despliegue: motor de servido propio del repositorio (scripts/install.sh, scripts/bench.sh, scripts/stop.sh), que compila el motor, descarga y verifica los ficheros, lanza un servidor en loopback y ejecuta pruebas. Variables: CUDA_VISIBLE_DEVICES con los doce UUID de dispositivo.
- Rendimiento estimado: 218-510 tokens/s en decodificacion de un chat segun dominio y contexto; 4.904-11.800 tokens/s de prefill segun longitud de prompt; hasta 1.028 tokens/s agregados con 8 chats concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4 | no disponible | Mediciones hasta 420.387 tokens de prompt | 218-510 tokens/s (decode), 4.904-11.800 tokens/s (prefill) en 12x V100 | apache-2.0 | Hugging Face (0 descargas, 0 likes; subida en curso) + repo del motor |
| btbtyler09/Inkling-2-Small-NVFP4 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes de Inkling 2 Small | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de especificaciones comparables de modelos de la misma categoria en la informacion proporcionada, mas alla del checkpoint base del que deriva. El rendimiento reportado no es comparable en igualdad de condiciones con despliegues en A100/H100, donde no se ha medido segun la informacion disponible.

## Limitaciones y advertencias

- El paquete no es un checkpoint estandar de Transformers: requiere el motor del repositorio y kernels CUDA especificos para Volta; no funcionara en vLLM, TGI, llama.cpp u Ollama de forma directa.
- Requisito de hardware extremadamente rigido: doce V100-SXM2 de 32 GB en tres grupos NVLink, x86-64 Linux, >=130 GiB de RAM de host y ~400 GB de disco. El autor solo lo ha probado en una maquina.
- Los ficheros estaban "siendo subidos" segun la model card en el momento de la informacion; el repo ocupa 6,1 GB en Hugging Face frente a los 354 GB que el autor declara para el conjunto completo.
- Capacidades de vision omitidas deliberadamente.
- La calibracion local puede generar bytes distintos, por lo que los resultados pueden variar respecto a las mediciones publicadas.
- No hay informacion sobre sesgos, idiomas soportados ni evaluacion estandar independiente (MMLU, HumanEval, GSM8K), lo que impide validar la calidad del modelo frente a alternativas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia apache-2.0 en el repo, pero conviene verificar la licencia y condiciones del checkpoint base `btbtyler09/Inkling-2-Small-NVFP4` antes de uso comercial en produccion.
- Los numeros de rendimiento corresponden a una instalacion concreta (limites de potencia, relojes de memoria y reparto PP3xTP4 especificos del autor), no a un entorno generalizado.
- El proyecto tiene 0 descargas y 0 likes, sin validacion externa de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4
- Modelo base: https://huggingface.co/btbtyler09/Inkling-2-Small-NVFP4
- Repositorio del motor: https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4
- Documento de diseno: https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4/blob/main/docs/design.md
- Requisitos de compilacion y orden de tarjetas: https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4/blob/main/RUNNING.md
- Conversion y calibracion: https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4/blob/main/RUNNING.md#convert-from-the-original-checkpoint
- Script de descarga: https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4/blob/main/tools/model.py
- SHA256SUMS: https://huggingface.co/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4/blob/main/SHA256SUMS
- PLI Labs: https://proprietarylegal.com/labs.html
- Builds para V100: https://proprietarylegal.com/v100-builds.html
