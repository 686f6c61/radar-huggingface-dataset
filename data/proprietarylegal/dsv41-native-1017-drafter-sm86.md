# ProprietaryLegal/dsv41-native-1017-drafter-sm86

## Resumen

Este repositorio no contiene un modelo generativo completo, sino un drafter de decodificacion especulativa para DeepSeek-V4.1-Flash-1017, publicado por PLI Labs (el brazo de investigacion abierta de Proprietary Legal Intelligence) bajo licencia Apache 2.0. El drafter emplea las etapas `mtp.0` a `mtp.2` de DeepSeek, cabezas Markov y de confianza, y 2.401 tensores de borrador. Su particularidad es que implementa kernels que decodifican pesos nativos MXFP4 (expertos enrutados) y FP8 E4M3 con escalas de bloque E8M0 de 32x32 (matrices densas) sobre GPUs Ampere SM86, que carecen de instrucciones tensor-core FP8/FP4; los valores se decodifican a operandos BF16 y se acumulan en FP32.

El objetivo era acelerar la generacion sobre dos RTX 3090 conectadas por NVLink (TP2 fisico) frente a dos DGX Spark que ejecutaban el modelo objetivo. Sin embargo, el modelo esta marcado como retirado: los tests de motor posteriores no encontraron una ganancia clara de velocidad y nunca entro en produccion. El archivo conserva el benchmark historico y la fabrica de kernels, no un artefacto listo para servir.

Es relevante como registro metodologico de investigacion sobre decodificacion especulativa en formatos de baja precision sobre hardware sin soporte nativo, y como referencia de los compromisos numericos y de fidelidad que introducen estas tecnicas. No se publican pesos del modelo ni ficheros de captura en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa sobre DeepSeek-V4.1-Flash-1017 (etapas MTP `mtp.0-2`, cabezas Markov y de confianza, 2.401 tensores de borrador); comparte embedding y cabeza de vocabulario con el objetivo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (componente de drafting sobre un modelo objetivo MoE; no se detalla numero de parametros) |
| Longitud de contexto | no disponible (heredada del modelo objetivo, no especificada) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; FP8 E4M3 con escalas de bloque E8M0 32x32 en matrices densas; la cabeza de borrador desplegada usa EXL3 K6; operacion en SM86 via decodificacion a BF16 con acumulacion FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se incluyen pesos en el repositorio; se requiere el paquete de shards oficiales y un control EXL3 compatible suministrados por separado) |

## Arquitectura y entrenamiento

El componente es un borrador MTP de DeepSeek-V4.1 con tres etapas (`mtp.0`, `mtp.1`, `mtp.2`), una cabeza Markov para la prediccion autorregresiva del borrador y una cabeza de confianza para decidir cuantos tokens aceptar. Comparte el embedding y la cabeza de vocabulario con el modelo objetivo, lo que reduce la huella de memoria y garantiza alineacion de representaciones.

La innovacion tecnica esta en los kernels para SM86. Al no existir instrucciones tensor-core FP8/FP4 en Ampere, los kernels decodifican los valores MXFP4/FP8 dentro de GEMMs pequenos, conservando las operaciones de cuantizacion/descuantizacion de activaciones, los routers y sesgos en FP32 y los limites de redondeo declarados. Se describen cuatro variantes: `native-packed` (expertos MXFP4 decodificados dentro del GEMM y densas en FP8 empaquetado), `native-expanded` (decodificacion exacta a BF16 para ambas), `native-hybrid-kx` (MXFP4 en registros y densas BF16) y `native-hybrid-kx2` (MoE MXFP4 fusionado con despacho estatico, FP8 selectivo en M5/M10/M15 y proyeccion principal M8, BF16 en el resto; brazo historico mas rapido medido). No se detallan datos de entrenamiento (tokens, composicion, RLHF/DPO) porque el drafter se hereda del modelo oficial, no se reentrena aqui.

## Capacidades

- Generacion especulativa de tokens (drafting) para acelerar la decodificacion del modelo objetivo DeepSeek-V4.1-Flash-1017.
- Prediccion multi-paso mediante las etapas MTP para proponer varios tokens candidatos por paso del objetivo.
- Estimacion de confianza del borrador a traves de la cabeza de confianza.
- Decodificacion de pesos MXFP4 y FP8 E4M3 a BF16/FP32 en GPUs SM86 sin soporte nativo de esos formatos.
- Paralelismo tensorial fisico TP2 sobre dos GPU NVLink (RTX 3090 con puente NV4 y acceso peer).
- Soporte de cuantizacion selectiva por forma (M/T) en el brazo `native-hybrid-kx2`, con despacho de formas estaticas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues en este componente.
- No se documenta soporte de "thinking mode" ni etiquetas think.

## Casos de uso

- Investigacion de kernels de cuantizacion en SM86: usar el paquete para estudiar como decodificar MXFP4/FP8 dentro de GEMMs sin instrucciones tensor-core nativas, midiendo el coste de trafico de memoria frente a precision efectiva.
- Comparativa controlada de drafters: ejecutar el drafter nativo frente al control EXL3 K6 sobre el mismo objetivo y verificador, monitorizando tasa de aceptacion, KL y desviaciones numericas para validar si un formato da ventaja real.
- Auditoria de fidelidad numerica: reproducir las comprobaciones de estado, desacuerdo no explicado y KL descritas para evaluar cuan fiel es un desplegable de baja precision respecto al calculo de referencia.
- Prototipado de despliegue con decodificacion especulativa en hardware de consumo: usar dos RTX 3090 en TP2 con NVLink como entorno aislado para experimentar con radiadores de borrador antes de comprometer infraestructura mayor.
- Ciencia de rendimiento (profiling) de GEMMs empaquetados: evaluar rendimiento de las variantes `native-packed`, `native-hybrid-kx` y `native-hybrid-kx2` en formas especificas (M5, M8, M10, M15, T20) para caracterizar throughput y latencia por kernel.
- Reproduccion de resultados historicos: dado que el archivo conserva el benchmark y la fabrica previos a las correcciones de atencion y aritmetica de cabeza/Markov en FP32, sirve para reproducir el metodo y documentar las discrepancias observadas.
- Educacion y transferencia de conocimiento interno: como referencia de ingenieria para equipos que disenen raders nativos sobre arquitecturas con mejor soporte de precisiones bajas (por ejemplo, la build actual DGX 2X AmPLIfy).

## Benchmarks y rendimiento

En la informacion disponible no se reportan valores numericos concretos de benchmarks (MMLU, HumanEval, GSM8K ni latencia/throughput cuantificados). Se indica que:

- `native-hybrid-kx2` es el brazo historico medido mas rapido, pero esas mediciones preceden a las correcciones de atencion y de aritmetica FP32.
- Los tests de motor posteriores no encontraron una ganancia clara de velocidad frente al control EXL3.
- No se debe extrapolar los tiempos de un solo shard a rondas remotas completas ni a tasas de token del motor.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dos RTX 3090 con puente NV4 y acceso peer para TP2 fisico; la emulacion en una sola tarjeta usa colectivas locales y tiene restricciones distintas de capacidad.
- Memoria: los brazos `native-packed` y hybrid necesitan mas memoria que el control EXL3; los footprints medidos por par no se detallan en el texto proporcionado. El brazo `native-expanded` requiere sustancialmente mas memoria y no cabe completo en emulacion de dos rangos en una tarjeta.
- Entorno historico de kernels: PyTorch 2.10.0+cu126, CUDA 12.6, Triton 3.6 y build SM86; cabeceras CUTLASS externas fijadas en el lock del kernel donante.
- El control y la cabeza K6 requieren la extension exllamav3 correspondiente y metadatos de checkpoint.
- Despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este paquete en su estado archivado; la libreria declarada es vllm pero el artefacto es solo de investigacion y requiere el objetivo y control externos.
- Latencia y throughput: no disponible en cifras; solo se indica cualitativamente que la ganancia no fue clara en pruebas de motor.
- Cabe en GPU de consumo: si, dos RTX 3090 (24 GB cada una) para el par TP2 con NVLink; el brazo expandido no cabe en una solo tarjeta en emulacion.

## Comparativa con modelos similares

| Aspecto | Este drafter (`dsv41-native-1017-drafter-sm86`) | Control EXL3 K6 (referencia interna) | Build actual DGX 2X AmPLIfy (DeepSeek-V4.1-Flash-1214-EXL3) |
|---|---|---|---|
| Proposito | Drafter nativo MXFP4/FP8 sobre SM86 | Drafter/control EXL3 K6 | Despliegue completo sobre 2 DGX Spark (GB10) |
| Hardware objetivo | 2x RTX 3090 SM86 (TP2 NVLink) | 2x RTX 3090 o compatible EXL3 | 2x DGX Spark |
| Precision | MXFP4 expertos, FP8 densas (decodificado a BF16/FP32) | EXL3 K6 | EXL3 |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible en la informacion |
| Estado | Retirado (archivo historico) | Control operativo | Build vigente |
| Rendimiento | Sin ganancia clara medida en motor | Base de comparacion | No disponible |

## Limitaciones y advertencias

- Marcado como retirado: los tests de motor no mostraron ganancia clara de velocidad y nunca entro en produccion; no debe usarse en despliegues reales.
- Los tiempos incluidos en la ficha preceden a correcciones de atencion y de aritmetica FP32 de cabeza y Markov; tanto el worker corregido como un control oficial de atencion en GPU quedaron fuera de la tolerancia original y la causa no se resolvio.
- El acuerdo de componentes, la igualdad grafo/eager y una aceptacion equivalente no demuestran fidelidad del drafter completo; la fidelidad aritmetica completa esta gateada por separado.
- No se incluyen pesos del modelo ni fixtures de captura; se requieren shards oficiales y un paquete de control EXL3 compatible por separado.
- La cabeza de borrador desplegada en los brazos nativos sigue siendo la EXL3 K6, no la representacion oficial; no debe asumirse que todos los tensores usan el formato nativo.
- Limitacion de hardware: SM86 no tiene instrucciones tensor-core FP8/FP4, por lo que no se puede ejecutar la baja precision de forma nativa; el rendimiento y la fidelidad dependen de la decodificacion software.
- No se deben extrapolar tiempos de un solo shard a rondas remotas completas ni a tasas de token del motor.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alulcinacion especifico de este componente; dichos riesgos recaen en el modelo objetivo DeepSeek-V4.1-Flash-1017.
- Aunque la licencia es Apache 2.0, las dependencias (exllamav3, CUTLASS, shards oficiales) pueden tener sus propias condiciones que deben revisarse antes de cualquier uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-native-1017-drafter-sm86
- Codigo y documentacion (GitHub): https://github.com/ProprietaryLegal/dsv41-native-1017-drafter-sm86
- Build actual DGX 2X AmPLIfy: https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Proyecto relacionado DGX sPLIce: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Coleccion completa: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Archivo fuente del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Harness de medicion: https://github.com/ProprietaryLegal/dsv41-window-harness
- Sampled drafting: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe de proyecto del 27 de octubre: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
