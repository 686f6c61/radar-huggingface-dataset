# Xylolabs/Hy-MT3-7B-GGUF

## Resumen

Hy-MT3-7B-GGUF es la distribucion cuantizada en formato GGUF del modelo de traduccion automatica Hy-MT3-7B, desarrollado originalmente por Tencent y empaquetado por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo resuelve el problema de la traduccion multilingue de alta calidad en entornos donde no se dispone de GPUs de datacenter, ofreciendo 95 idiomas soportados en un unico modelo de 7.500 millones de parametros.

La relevancia de esta ficha concreta radica en el trabajo de cuantizacion: Xylolabs publica una matriz de importancia (imatrix) propia y una escala completa de cuantizaciones desde Q8_0 hasta IQ1_S, con mediciones de divergencia KL frente al modelo BF16 original y evaluacion chrF++ sobre 200 segmentos WMT24++ por direccion de traduccion. Esto permite elegir el nivel de compresion adecuado con datos objetivos sobre la perdida de calidad.

El modelo base es un transformer denso de 7.500 millones de parametros, licencia Apache 2.0, orientado exclusivamente a traduccion (pipeline `translation`), con soporte conversacional mediante plantilla de chat y token EOS 127960 para fin de turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla en la informacion disponible) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K, IQ4_NL, IQ3_S, IQ3_M, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | 95 idiomas, incluidos zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, th, vi, tr, nl, pl, uk y otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tamano del repo | 67,7 GB |
| Token EOS | 127960 (end-of-turn) |
| Version minima de llama.cpp | commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o superior |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna (tipo de atencion, normalizacion, activaciones) ni sobre el proceso de entrenamiento del modelo base tencent/Hy-MT3-7B: numero de tokens, composicion del dataset, uso de RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion aplicado por Xylolabs.

Las cuantizaciones de mayor calidad (Q6_K, Q5_K_M, Q4_K_M, Q4_K_S) se generaron con una combinacion de Full-Hessian Block-OBS e Intra-Block GPTQ, tecnicas que optimizan los pesos cuantizados minimizando el error de reconstruccion capa por capa. Se publica ademas una matriz de importancia (`Hy-MT3-7B.imatrix`, 10,07 MB) usada para los niveles cuantizados, lo que permite reproducir el proceso y sirve de referencia para quien quiera generar sus propias cuantizaciones. Los niveles por debajo de 4,5 bits por peso (IQ3_S, IQ4_NL, IQ3_XXS, IQ2_XXS, IQ1_M, IQ1_S, IQ3_M, IQ2_M, IQ2_S, IQ2_XS) aparecen marcados como "pending" en la model card.

## Capacidades

- Traduccion automatica entre 95 idiomas, incluidos pares de bajos recursos como camboyano, birmano, guyaratí, cebuano, waray, yidis, tibetano, mongol, uigur o gaélico escoces.
- Generacion de texto conversacional mediante plantilla de chat (el repo esta etiquetado como `conversational`).
- Instrucciones de traduccion con formato natural: el ejemplo de la model card pide traducir al coreano indicando que solo se devuelva el resultado sin explicaciones.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecucion en CPU, CUDA y Metal mediante llama.cpp.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: con la cuantizacion Q4_K_M (4,62 GB) se puede desplegar en un servidor sin GPU dedicada y traducir ficheros Markdown o paginas de manuales entre los 95 idiomas soportados, manteniendo coherencia terminologica gracias al contexto de 8192 tokens.
- Localizacion de interfaces de producto: el modelo acepta instrucciones de estilo ("solo devuelve la traduccion, sin explicaciones"), lo que encaja en flujos automatizados que insertan la salida directamente en ficheros de recursos i18n.
- Atencion al cliente multilingue en local: desplegado con llama-server, puede traducir mensajes entrantes y salientes en tiempo real sin enviar datos a APIs externas, lo que resulta relevante para sectores con requisitos de residencia de datos.
- Traduccion de contenido para comunidades de bajos recursos: pares como espanol-camboyano, ingles-birmano o chino-tibetano estan cubiertos de forma explicita, algo poco comun en modelos de traduccion generalistas.
- Procesamiento por lotes en CPU: con las cuantizaciones IQ2 o IQ3 (entre 1,8 y 3,8 GB) el modelo cabe en maquinas modestas y permite traducir volumenes grandes de texto sin GPU, aceptando una perdida de calidad medible en KL.
- Traduccion de subtitulos y transcripciones: el formato de instruccion conversacional permite segmentos cortos con contexto de turno previo, util para mantener coherencia en dialogos.
- Investigacion en cuantizacion: la publicacion de imatrix, escala completa de cuantizaciones y metricas KL/chrF++ por fichero convierte este repo en un banco de pruebas para estudiar el impacto de la compresion en tareas de traduccion.

## Benchmarks y rendimiento

Metricas publicadas por Xylolabs: divergencia KL frente a BF16 sobre WikiText-2, chat y texto reservado (40/20/20 fragmentos de 512 tokens), y chrF++ sobre 200 segmentos WMT24++ por direccion.

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL reservado | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,98 GB | 0,003794 | 0,002879 | 0,006260 | 43,69 |
| Q6_K | 6,16 GB | 0,008636 | 0,004969 | 0,011686 | 43,74 |
| Q5_K_M | 5,37 GB | 0,017033 | 0,009475 | 0,023824 | 43,79 |
| Q4_K_M | 4,62 GB | 0,041989 | 0,033675 | 0,058861 | 43,83 |
| Q4_K_S | 4,40 GB | 0,043985 | 0,037175 | 0,062311 | 43,77 |
| IQ4_XS | 4,17 GB | 0,079126 | 0,051231 | 0,116065 | 43,73 |
| Q3_K_M | 3,79 GB | 0,184679 | 0,112487 | 0,234513 | 43,81 |
| Q2_K | 3,01 GB | 0,550986 | 0,296734 | 0,564730 | 43,42 |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base frente a otros modelos de traduccion (MMLU, HumanEval, GSM8K u otros), ya que el modelo esta orientado a traduccion y no a tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el contexto. Q8_0 ronda 8 GB; Q4_K_M unos 4,6 GB; IQ2_XXS unos 2,2 GB.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput con Q8_0; RTX 4090 o RTX 3090 para Q4_K_M y superiores con contexto completo.
- Cabe en GPU de consumo: si. Q4_K_M (4,62 GB) entra en tarjetas de 8 GB; IQ4_XS (4,17 GB) y Q3_K_M (3,79 GB) en tarjetas de 6 GB; las variantes IQ2 e IQ1 caben en 4 GB o incluso menos.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`) en CUDA, Metal o CPU. No se documenta soporte de vLLM, TGI u Ollama en la informacion disponible, aunque el formato GGUF es compatible con Ollama en general.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de version: llama.cpp commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior; usar `--jinja` para la plantilla de chat.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de traduccion (por ejemplo, NLLB, MADLAD-400, M2M-100 o SeamlessM4T). La model card menciona que existe un fichero `BENCHMARKS.md` con "rivals", pero su contenido no se ha incluido en la informacion disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-7B (Xylolabs GGUF) | 7,5 B | no disponible | 95 | Apache 2.0 | GGUF |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en traduccion: no esta disenado para razonamiento general, codigo o matematicas; su uso fuera de tareas de traduccion o conversacion no esta respaldado por la documentacion.
- Perdida de calidad medible en cuantizaciones bajas: Q2_K multiplica por mas de 100 la KL de Q8_0 en WikiText-2 (0,55 frente a 0,0038); para produccion se recomienda Q5_K_M o superior.
- Varias cuantizaciones de la tabla (IQ4_NL, IQ3_S, IQ3_XXS, IQ2_XXS, IQ1_M, IQ1_S, IQ3_M, IQ2_M, IQ2_S, IQ2_XS) figuran como "pending", por lo que su disponibilidad real puede ser incompleta.
- Longitud de contexto no documentada: el ejemplo usa 8192 tokens, pero no se confirma el maximo del modelo base.
- Riesgo de alucinacion en traduccion: como cualquier modelo generativo, puede omitir, anadir o reformular contenido, especialmente en idiomas de bajos recursos y en cuantizaciones agresivas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; la calidad puede variar de forma notable entre pares de idiomas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE.txt` y `NOTICE` del repo por si hay condiciones adicionales del modelo base.
- Dependencia de una version concreta de llama.cpp: versiones anteriores pueden no interpretar correctamente el token EOS 127960 ni la plantilla de chat.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Benchmark completo: https://huggingface.co/Xylolabs/Hy-MT3-7B-GGUF/blob/main/BENCHMARKS.md
- Herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
