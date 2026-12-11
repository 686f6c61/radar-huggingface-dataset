# Xylolabs/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la distribución en formato GGUF del modelo de traducción automática Hy-MT3-1.8B desarrollado por Tencent, publicada por Xylolabs. Se trata de un modelo especializado en traducción multilingüe con 1.791.080.448 parámetros (aproximadamente 1,8 mil millones), pensado para ejecutarse localmente mediante llama.cpp sobre CUDA, Metal o CPU. El repositorio incluye un conjunto amplio de cuantizaciones que van desde Q8_0 (1,91 GB) hasta IQ1_S (0,505 GB), lo que permite desplegarlo en hardware muy modesto.

La relevancia de esta ficha reside en que la model card documenta con detalle el impacto de cada nivel de cuantización sobre la calidad, mediante métricas de divergencia KL frente a BF16 y chrF++ sobre segmentos de WMT24++. Esto permite elegir el compromiso tamaño/calidad con datos objetivos en lugar de a ciegas. El modelo cubre más de 90 idiomas, incluidos pares poco habituales como jemer, birmano, guyaratí, cebuano o yidis, y se distribuye bajo licencia Apache 2.0.

El modelo base es de tipo conversacional (etiqueta `conversational`), con un token EOS identificado como 120020 (end-of-turn) y compatibilidad con la plantilla Jinja de llama.cpp. Esta ficha describe la versión cuantizada; los detalles de arquitectura y entrenamiento del modelo original corresponden a Tencent y no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de traducción de Tencent; pesos en formato GGUF para llama.cpp) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | más de 90, entre ellos zh, en, es, de, fr, it, pt, ru, ja, ko, ar, hi, vi, th, tr, nl, pl, uk, fa, ur, he, bn, ta, te, mr, gu, kn, ml, pa, or, as, si, ne, km, my, lo, bo, mn, kk, ug, yue, ceb, jv, su, tl, war, mg, ms, id, sw, am, so, af, cy, ga, gd, gl, ca, eu, ro, bg, sr, hr, sl, sk, cs, hu, el, lt, lv, et, fi, sv, da, nb, nn, is, sq, mk, hy, ka, az, uz, ky, tk, tt, ba, ht, ku, ckb, ps, yi, eo, sa, lb, mt |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base tencent/Hy-MT3-1.8B en la documentación proporcionada. El repositorio es una conversión a GGUF para llama.cpp, generada con una importance matrix (`Hy-MT3-1.8B.imatrix`) y con cuantizaciones refinadas mediante técnicas de Full-Hessian Block-OBS e Intra-Block GPTQ en las actualizaciones de diciembre de 2026 (Q4_K_S, Q4_K_M, Q6_K e IQ4_XS). El modelo se presenta como conversacional, con token EOS 120020 correspondiente a fin de turno, y requiere llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior.

En cuanto al proceso de cuantización, la model card documenta la divergencia KL frente a BF16 sobre WikiText-2, datos de chat y texto reservado, así como chrF++ sobre 200 segmentos de WMT24++ por dirección. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, incluidos pares de bajos recursos y lenguas minoritarias.
- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Instrucciones de traducción en formato natural, por ejemplo "Translate the following text into Korean...".
- Ejecución local en CPU, CUDA y Metal mediante llama.cpp.
- Compatibilidad con la plantilla Jinja (`--jinja`) y con endpoints compatibles (`endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: con la cuantización Q4_K_M (1,13 GB) puede ejecutarse en un runner con CPU y traducir ficheros Markdown o cadenas de recursos entre los idiomas del proyecto, manteniendo un chrF++ de 41,58 según la model card.
- Localización de aplicaciones móviles: el modelo cubre decenas de idiomas de Europa del Este, Asia meridional y Sudeste Asiático, lo que permite generar ficheros de cadenas para mercados poco cubiertos por traductores comerciales.
- Traducción en el dispositivo (edge): las cuantizaciones IQ2 e IQ3 (0,5-0,9 GB) caben en dispositivos con poca memoria y permiten traducción offline en portátiles antiguos o sistemas embebidos.
- Procesamiento por lotes de corpus multilingües: con llama-server y `-ngl 99` se puede servir el modelo en una GPU consumer para traducir grandes volúmenes de texto con temperatura 0 y salida determinista.
- Asistencia a la traducción humana: el modelo puede generar una primera versión que un traductor revise, útil en pares de idiomas con poca oferta de herramientas (por ejemplo, birmano-coreano o jemer-neerlandés).
- Traducción de conversaciones en atención al cliente: el formato conversacional y el token de fin de turno permiten integrarlo en diálogos multi-turno, traduciendo mensajes entrantes y salientes en tiempo real.
- Investigación en evaluación de cuantización: el repositorio publica métricas KL y chrF++ por nivel, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en tareas de traducción.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (KL frente a BF16) y calidad de traducción (chrF++ sobre WMT24++):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 1,91 GB | 0,001531 | 0,001249 | 0,001884 | 41,80 |
| Q6_K | 1,47 GB | 0,005641 | 0,004730 | 0,006545 | 41,73 |
| Q5_K_M | 1,30 GB | 0,015369 | 0,012669 | 0,021031 | 41,76 |
| Q4_K_M | 1,13 GB | 0,032111 | 0,031628 | 0,042670 | 41,58 |
| Q4_K_S | 1,08 GB | 0,037508 | 0,036105 | 0,047985 | 41,59 |
| IQ4_XS | 1,03 GB | 0,052421 | 0,045714 | 0,061127 | 41,35 |
| Q3_K_M | 0,95 GB | 0,171603 | 0,149093 | 0,250698 | 40,27 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: desde unos 0,6 GB para IQ2_XS/IQ1_S hasta 2 GB para Q8_0, más el espacio para el contexto KV.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para servir con llama-server y mayor contexto.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida usando IQ2/IQ3.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion), con soporte de CUDA, Metal y CPU; no se documentan integraciones con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-GGUF | 1,79 B | no disponible | más de 90 | Apache 2.0 | GGUF |
| tencent/Hy-MT3-1.8B | 1,79 B | no disponible | más de 90 | Apache 2.0 | safetensors |
| Alternativas de traducción de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se han documentado sesgos específicos del modelo en la información disponible; al ser un modelo multilingüe entrenado con corpus web, es probable que herede sesgos de esos datos.
- Riesgo de alucinación y de traducciones inventadas, especialmente en pares de idiomas de bajos recursos y en cuantizaciones por debajo de 4 bits.
- Las cuantizaciones IQ2 e IQ3 (por debajo de 4,5 bits por peso) están marcadas por el autor como "for memory-limited use" y presentan divergencia KL notablemente mayor (por ejemplo, Q3_K_M con KL de 0,17 en WikiText-2).
- La longitud de contexto no está documentada; el ejemplo de la model card usa 8192 tokens, pero no se confirma como máximo.
- El modelo está especializado en traducción; no se documentan capacidades de razonamiento general, código o matemáticas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio por posibles atribuciones adicionales.
- Requiere una versión concreta o posterior de llama.cpp; versiones antiguas pueden no interpretar correctamente la plantilla o el token EOS.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
