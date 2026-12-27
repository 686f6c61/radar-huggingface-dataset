# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix es una cuantizacion de los pesos de meta-llama/Llama-3.2-3B preparada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo conserva la arquitectura original de Llama 3.2 de 3.000 millones de parametros y el tokenizador de Meta, pero sustituye el almacenamiento estandar por tiles Tensix empaquetados con precisiones de bloque (block floating point): bfloat4_b y bfloat8_b en las capas de atencion y MLP, manteniendo el resto en bf16.

La relevancia de esta publicacion radica en que lleva un modelo de produccion de Meta a hardware no-GPU con un flujo de ejecucion propio (tensix-runner) y con cifras publicadas de rendimiento y calidad (KL media frente a BF16 de 0,0440 en la variante BFP4 y 0,0009 en BFP8). El repositorio ocupa 5,4 GB y se distribuye en dos carpetas, bfp4-packed (2,383 GB) y bfp8-packed (3,792 GB), cada una con una unica precision de bloque para simplificar el despliegue.

Se trata de un proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y hereda la licencia Llama 3.2 Community License de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con pesos empaquetados como tiles Tensix y cuantizacion de bloque (block floating point) en atencion y MLP |
| Parametros totales | 3.000 millones (heredados de meta-llama/Llama-3.2-3B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el benchmark incluye una medicion a 4096 tokens de profundidad (columna d4096) |
| Tipos de cuantizacion | bfloat4_b (atención y MLP) con resto en bf16; bfloat8_b (atención y MLP) con resto en bf16 |
| Idiomas soportados | en, ko |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy de Meta |
| Formatos de pesos | safetensors con tiles Tensix empaquetados (carpetas bfp4-packed y bfp8-packed); unpack a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B de Meta: un transformer causal decoder-only denso con atencion por grupos (GQA), capas de MLP con activacion SwiGLU y normalizacion RMSNorm. Xylolabs no reentrena el modelo; aplica una cuantizacion de bloque de tipo GPTQ, calibrada, que asigna bfloat4_b o bfloat8_b a las matrices de atencion y MLP y deja el resto de tensores en bf16. Los pesos resultantes se empaquetan en tiles con el formato nativo de los nucleos Tensix y se ejecutan mediante TT-NN (version 0.83.0 documentada en los benchmarks) y el modelo metal tt-metal, con kernels propios del repositorio tensix-kernels.

La calibracion y el procedimiento de cuantizacion se describen en el repositorio tensix-bfp-gptq, y los detalles completos de calibracion, listado de ficheros y comparativas estan en BENCHMARKS.md. La calidad de la cuantizacion se evalua frente a BF16 mediante KL media: 0,0440 para BFP4 y 0,0009 para BFP8. Ademas, la decodificacion greedy de 32 tokens coincide con transformers en 32/32 casos en todos los ajustes excepto BFP8 a 4 chips (31+1/32), con un PCC minimo por capa superior o igual a 0,999961. No se documenta en la informacion disponible ningun tipo de RLHF, DPO o entrenamiento adicional por parte de Xylolabs.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano, con el tokenizador y el vocabulario originales de Llama 3.2 3B.
- Razonamiento basico, redaccion, resumen y respuesta a preguntas propias de un modelo denso de 3.000 millones de parametros.
- Generacion de codigo y matematicas de nivel introductorio y medio, heredadas del modelo base.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta comportamiento de agente ni razonamiento multi-paso explicito.
- No hay soporte de vision ni de audio; el pipeline declarado es text-generation.
- La cuantizacion BFP4 reduce la huella de memoria a costa de una KL de 0,0440 frente a BF16; BFP8 mantiene una KL de 0,0009.
- Ejecucion especifica sobre NPU Tensix (Wormhole y Blackhole), no sobre GPU estandar con los artefactos publicados.

## Casos de uso

- Inferencia de bajo consumo en un Blackhole p300c de 180 W TDP: con BFP4 en un solo chip se miden 136,73 tok/s en generacion y 0,503 J/tok, lo que permite desplegar chat de texto en entornos con presupuesto energetico ajustado.
- Servicio de chat en edge con TT-QuietBox 2 de dos chips: el throughput en generacion sube a 197,30 tok/s con BFP4 y 129,1 W, adecuado para un asistente interno de baja concurrencia.
- Prototipado de pipelines de IA sobre hardware Tenstorrent: el modelo sirve como referencia funcional para validar tensix-runner y los kernels antes de pasar a modelos mayores.
- Evaluacion de cuantizacion de bloque: las dos carpetas (BFP4 y BFP8) permiten medir la perdida de calidad frente a BF16 con una sola variable, usando la KL media y la coincidencia greedy de 32 tokens.
- Generacion de texto en ingles y coreano en aplicaciones de documentacion o soporte que no requieran contexto muy largo ni herramientas externas.
- Entornos de investigacion en hardware abierto: al ser un proyecto comunitario con codigo fuente publico (tensix-runner, tensix-kernels, tensix-bfp-gptq), facilita reproducir los benchmarks y adaptar los kernels.
- Despliegue offline en placas con aceleradores Wormhole o Blackhole, donde no hay GPU disponible y se necesita un modelo de 3.000 millones de parametros a 2,383 GB en disco.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c de 180 W TDP, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0, tensix-runner de 2026-12-15 a 2026-12-18 y tensix-kernels de 2026-12-14 a 2026-12-17):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 4.354,96 | 136,73 | 113,53 | 161,29 | 81,0 | 0,503 |
| bfp4-packed | 2 | 10.316,53 | 197,30 | 163,06 | 220,50 | 129,1 | 0,585 |
| bfp4-packed | 4 | 10.880,26 | 181,65 | 155,59 | 201,38 | 200,3 | 0,994 |
| bfp8-packed | 1 | 3.437,27 | 90,25 | 81,56 | 112,12 | 74,7 | 0,667 |
| bfp8-packed | 2 | 8.596,69 | 164,77 | 139,00 | 176,90 | 139,0 | 0,786 |
| bfp8-packed | 4 | 11.718,49 | 165,49 | 143,26 | 179,63 | 223,5 | 1,244 |

Calidad frente a BF16:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| bfp4-packed | Atencion y MLP bfloat4_b; resto bf16 | 2,383 | 0,0440 |
| bfp8-packed | Atencion y MLP bfloat8_b; resto bf16 | 3,792 | 0,0009 |

Fidelidad de decodificacion: la decodificacion greedy de 32 tokens coincide con transformers en 32/32 casos, excepto BFP8 con 4 chips (31+1/32), con PCC minimo por capa mayor o igual a 0,999961.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento en disco: 2,383 GB para bfp4-packed y 3,792 GB para bfp8-packed (5,4 GB de repositorio completo con ambas carpetas).
- Hardware de ejecucion: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole; los datos de rendimiento corresponden a Blackhole p300c (180 W TDP) en configuracion TT-QuietBox 2.
- No cabe en GPU consumer ni en GPU de centro de datos estandar con los artefactos publicados; el empaquetado es especifico de tiles Tensix.
- Configuraciones probadas: 1, 2 y 4 chips. El mejor throughput en generacion se obtiene con 2 chips en BFP4 (197,30 tok/s) y en BFP8 (164,77 tok/s); con 4 chips el throughput no sigue escalando y la eficiencia energetica empeora (0,994 y 1,244 J/tok).
- Despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) con los kernels de tensix-kernels; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Conversion a BF16: `python -m tensix_bfp.packed unpack ...` con tensix-bfp-gptq, util para inspeccion o comparacion, no para ejecutar en GPU.
- Latencia y throughput: los valores de la tabla anterior (pp512, tg128, d4096 y steady) son las unicas medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Plataforma objetivo | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.2-3B-Tenstorrent-Tensix (este) | 3.000 M | NPU Tensix (Wormhole, Blackhole) | bfloat4_b y bfloat8_b por bloques | no disponible | Llama 3.2 Community License | Hugging Face, repo 5,4 GB |
| meta-llama/Llama-3.2-3B | 3.000 M | GPU/CPU | bf16 | 128.000 tokens segun la familia Llama 3.2 (no verificado en la informacion proporcionada) | Llama 3.2 Community License | Hugging Face oficial |
| Otras cuantizaciones GGUF/AWQ de Llama-3.2-3B | 3.000 M | GPU consumer y CPU | Q4, Q8, AWQ, GPTQ | igual que el base | Llama 3.2 Community License | amplia, en Hugging Face |
| Alternativas para NPU Tensix de Xylolabs | no disponible | NPU Tensix | block floating point | no disponible | no disponible | modelzoo.xylolabs.com |

La diferencia clave frente a otras cuantizaciones del mismo modelo base es el formato de salida: este repositorio no es portable a GPU o CPU y su valor esta en ejecutar Llama 3.2 3B sobre hardware Tensix con un rendimiento medido y reproducible.

## Limitaciones y advertencias

- Hereda los sesgos y la tasa de alucinacion del modelo base Llama 3.2 3B; la cuantizacion anade una degradacion adicional medible (KL media 0,0440 en BFP4 frente a 0,0009 en BFP8).
- La cuantizacion BFP4 puede provocar divergencias puntuales en decodificacion: el propio autor reporta 31+1/32 coincidencias greedy en BFP8 a 4 chips.
- Idiomas soportados declarados: solo ingles y coreano; el rendimiento en espanol no esta documentado ni evaluado.
- No hay evidencia publicada en esta ficha sobre longitud de contexto maxima efectiva ni sobre calidad mas alla de 4096 tokens de profundidad.
- Los pesos no son ejecutables en GPU o CPU con las herramientas habituales; dependen de tensix-runner, tensix-kernels y TT-NN 0.83.0, con riesgo de incompatibilidad entre versiones.
- El uso comercial esta sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta, que imponen umbrales de usuarios activos mensuales y restricciones de uso; las modificaciones deben reflejarse en NOTICE.
- Proyecto comunitario independiente: no hay soporte, garantia ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio tiene 20 descargas y 0 likes en el momento de la consulta, con ultima actualizacion el 2026-12-24; se trata de un artefacto reciente y poco validado por terceros.
- El escalado a 4 chips no mejora el throughput de generacion y empeora los J/tok, por lo que no debe asumirse escalado lineal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.2-3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion y unpack: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia y politica de uso: LICENSE y USE_POLICY.md dentro del repositorio de Hugging Face
