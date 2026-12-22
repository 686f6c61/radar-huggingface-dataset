# synthetic0x/Muse-Glimmer-1.5-30B-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Heretic-GGUF es una suite de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario synthetic0x. Se trata de una derivada "abliterated" (eliminacion de rechazos mediante ablation de direcciones en el espacio de activaciones) del modelo base meta-models/Muse-Glimmer-1.5-30B, orientada a eliminar los mecanismos de rechazo del modelo original. El repositorio incluye 30 variantes cuantizadas calibradas con matriz de importancia (imatrix), proyectores de vision ViT-G/14 sin tocar, y benchmarks completos de divergencia KL y velocidad con llama.cpp.

El modelo tiene 27.854.794.240 parametros (aproximadamente 27,85 mil millones) y una arquitectura multimodal de tipo transformer con soporte de entrada imagen-texto a texto. El pipeline declarado es image-text-to-text, lo que indica que acepta imagenes junto con texto. La licencia declarada es Apache 2.0, heredada del modelo base. El repositorio ocupa 504,1 GB en total, lo que refleja la presencia de 30 cuantizaciones distintas mas el BF16 dividido en dos partes.

Su relevancia actual radica en que ofrece una via de despliegue local de un modelo multimodal de ~28B con cuantizaciones que van desde IQ1_S hasta Q8_0, con datos de calidad (KLD, perplejidad, velocidad) medidos de forma sistematica sobre una GPU profesional, lo que permite elegir el punto de la frontera de Pareto entre tamano, calidad y rendimiento. La variante IQ4_XS destaca por ofrecer el mejor rendimiento de procesamiento de prompt de toda la suite con una divergencia KL baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de vision ViT-G/14; detalles internos de capas y atencion no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 30 variantes GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, Q3_K_XL, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_K_L, Q5_0, Q5_K_S, Q5_K_M, Q5_K_L, Q6_K, Q6_K_L, Q8_0 y BF16 (dividido en dos partes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con matriz de importancia imatrix.gguf y proyectores mmproj-BF16 / mmproj-F16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, tipo de atencion, dimensiones del transformer). Lo que si se conoce es que se trata de un modelo multimodal de tipo image-text-to-text con un proyector de vision ViT-G/14, que se distribuye sin modificar en el repositorio como mmproj-BF16 y mmproj-F16. El modelo base es meta-models/Muse-Glimmer-1.5-30B, del cual esta version es una derivada cuantizada.

La innovacion tecnica principal de esta derivada es la ablitation "heretic" aplicada sobre el BF16 original: segun la model card, se trata de una ablacion protegida con metrica D post-norm (identificador V4_fix_r2_loxh_prot_tctools_s105). El proceso de cuantizacion emplea una matriz de importancia (imatrix) calculada directamente sobre el BF16 abliterated con 100 fragmentos de 512 tokens (calibration_datav3.txt). Las variantes con sufijo _L y _XL actualizan ambas matrices de vocabulario no ligadas (202.048 x 6.656, token_embd y output) a Q8_0. El cuantizador y el benchmarker son el commit 79513e8fbb9d de ggml-org/llama.cpp, que incluye el PR #35153 con soporte de vision y video para muse-glimmer-1.5.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (el repositorio esta marcado como conversational y endpoints_compatible).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector ViT-G/14.
- Soporte de vision y video segun el PR #35153 de llama.cpp incluido en el cuantizador.
- Capacidad de razonamiento y codigo: no confirmada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado explicitamente; el identificador de la ablacion menciona "tctools", pero no se detalla su significado.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Al ser una version abliterated, el modelo no aplica los mecanismos de rechazo del modelo base, lo que afecta a su comportamiento en solicitudes sensibles.

## Casos de uso

- Despliegue local de un modelo multimodal de ~28B en hardware de consumo o semi-profesional: gracias a las cuantizaciones IQ4_XS (14,17 GiB) o Q4_K_M (15,77 GiB), es posible ejecutar el modelo en GPU con 16-24 GB de VRAM usando llama.cpp, manteniendo una divergencia KL baja respecto al BF16.
- Analisis de imagenes en entornos con requisitos de privacidad: el modelo procesa pares imagen-texto localmente sin enviar datos a servicios externos, lo que resulta adecuado para documentos, capturas o imagenes medicas o corporativas que no deben salir de la infraestructura.
- Investigacion sobre seguridad y alineacion: al ser una version abliterated con harness de verificacion publico (heretic-muse-glimmer15), permite estudiar el efecto de la eliminacion de rechazos sobre el comportamiento del modelo y comparar con el original.
- Evaluacion de cuantizaciones para produccion: la suite incluye 30 variantes con KLD, perplejidad y velocidad medidas, lo que permite seleccionar la cuantizacion optima segun las restricciones de VRAM y latencia del despliegue concreto.
- Servicio de chat multimodal con compatibilidad de endpoints: el tag endpoints_compatible sugiere que puede exponerse a traves de APIs compatibles con OpenAI o similares, util para prototipos de asistentes con entrada de imagen.
- Generacion de descripciones y extraccion de informacion de imagenes en pipelines de datos: el modelo puede etiquetar o resumir contenido visual en flujos de preprocesamiento de datasets, aprovechando el proyector ViT-G/14 sin modificar.
- Benchmarking de infraestructura: los datos de pp512 y tg128 sobre RTX PRO 6000 Blackwell permiten usar la suite como referencia para medir el rendimiento de nuevas GPUs o configuraciones de llama.cpp.

## Benchmarks y rendimiento

La model card incluye una tabla completa de 30 cuantizaciones mas BF16 evaluadas sobre WikiText-2 (20 x 512 = 10.240 tokens, llama-perplexity --kl-divergence -ngl 99 -fa on) y cronometradas con llama-bench (-ngl 99 -fa 1 -p 512 -n 128 -r 3) en una NVIDIA RTX PRO 6000 Blackwell Server Edition. La referencia BF16 tiene una perplejidad base de 7,5488 ± 0,2856 (PPL standalone de 7,5682).

| Cuantizacion | Tamano | PPL WikiText-2 (ΔPPL vs BF16) | KLD medio vs BF16 | Top-1 igual | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (2 partes) | 51,90 GiB | 7,5488 (+0,0000) | 0,0000 | 100,00% | 5675,4 | 27,5 |
| Q8_0 | 27,58 GiB | 7,5738 (+0,0250) | 0,0006 ± 0,0000 | 99,18% | 5122,6 | 48,6 |
| Q6_K_L | 21,90 GiB | 7,5839 (+0,0350) | 0,0020 ± 0,0001 | 98,37% | 3901,4 | 60,0 |
| Q6_K | 21,30 GiB | 7,5804 (+0,0316) | 0,0021 ± 0,0001 | 98,28% | 3900,7 | 60,8 |
| Q5_K_L | 19,22 GiB | 7,5894 (+0,0406) | 0,0047 ± 0,0002 | 97,23% | 4689,7 | 67,2 |
| Q5_K_M | 18,45 GiB | 7,5904 (+0,0415) | 0,0049 ± 0,0002 | 97,06% | 4716,6 | 68,2 |
| Q5_K_S | 18,02 GiB | 7,5949 (+0,0460) | 0,0053 ± 0,0002 | 96,92% | 4859,8 | 69,5 |
| Q5_0 | 18,06 GiB | 7,6316 (+0,0828) | 0,0091 ± 0,0005 | 95,88% | 5094,1 | 69,7 |
| Q4_K_L | 16,70 GiB | 7,6404 (+0,0916) | 0,0160 ± 0,0007 | 94,92% | 4754,9 | 76,2 |
| Q4_K_M | 15,77 GiB | 7,6398 (+0,0909) | 0,0166 ± 0,0007 | 94,71% | 4775,8 | 77,4 |
| Q4_K_S | 15,03 GiB | 7,6387 (+0,0899) | 0,0195 ± 0,0008 | 94,22% | 4945,0 | 80,8 |
| Q4_0 | 14,98 GiB | 7,7259 (+0,1770) | 0,0336 ± 0,0011 | 92,23% | 5261,9 | 81,3 |
| IQ4_NL | 14,94 GiB | 7,7173 (+0,1684) | 0,0219 ± 0,0008 | 93,88% | 5405,6 | 81,1 |
| IQ4_XS | 14,17 GiB | 7,7200 (+0,1712) | 0,0218 ± 0,0008 | 93,84% | 5434,7 | 86,0 |
| Q3_K_XL | 14,77 GiB | 8,0626 (+0,5137) | 0,0537 ± 0,0017 | 90,23% | 4313,4 | 84,0 |
| Q3_K_L | 13,67 GiB | 8,0703 (+0,5215) | 0,0548 ± 0,0018 | 90,37% | 4317,4 | 85,4 |
| Q3_K_M | 12,74 GiB | 8,0775 (+0,5287) | 0,0621 ± 0,0020 | 89,67% | 4329,9 | 91,3 |
| Q3_K_S | 11,65 GiB | 8,3175 (+0,7686) | 0,1041 ± 0,0030 | 87,02% | 4144,3 | 96,4 |
| IQ3_M | 11,94 GiB | 7,8793 (+0,3305) | 0,0597 ± 0,0022 | 90,78% | 4847,4 | 95,7 |
| IQ3_S | 11,66 GiB | 7,8816 (+0,3328) | 0,0657 ± 0,0021 | 90,31% | 4859,7 | 96,5 |
| IQ3_XS | 11,15 GiB | 7,9834 (+0,4346) | 0,0850 ± 0,0026 | 88,49% | 4912,9 | 101,4 |
| IQ3_XXS | 10,38 GiB | 8,1612 (+0,6124) | 0,1105 ± 0,0037 | 87,57% | 4872,4 | no disponible |

El hallazgo destacado por el autor es que IQ4_XS (14,17 GiB, KLD 0,0218 ± 0,0008, Top-1 93,84%) logra el mayor rendimiento de procesamiento de prompt de las 30 cuantizaciones (pp512 = 5434,7 tok/s, tg128 = 86,0 tok/s), dominando estrictamente a IQ4_NL, Q4_0 y Q3_K_XL en tamano, KLD, pp512 y tg128. Las fronteras de Pareto identificadas son: en KLD vs tamano, IQ1_S hasta Q8_0; en KLD vs tg128, Q8_0 hasta IQ1_S; y en KLD vs pp512, solo Q8_0 e IQ4_XS.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. IQ4_XS ocupa 14,17 GiB de pesos; Q4_K_M 15,77 GiB; Q5_K_M 18,45 GiB; Q6_K 21,30 GiB; Q8_0 27,58 GiB; BF16 51,90 GiB. A estos valores hay que sumar el proyector de vision (mmproj) y la memoria para la cache KV, no cuantificada en los datos disponibles.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition es la GPU usada para los benchmarks. Para Q4_K_M o IQ4_XS se requiere al menos 16-20 GB de VRAM; para Q6_K, 24 GB o mas; para Q8_0, 32 GB o mas; para BF16, 64 GB o mas (A100 80GB, H100 80GB o similar).
- Cabe en GPU de consumo: si, en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) caben las cuantizaciones hasta Q6_K aproximadamente, asumiendo margen para cache KV y proyector. En GPUs de 16 GB caben IQ4_XS, Q4_K_M y Q4_K_S con margen ajustado.
- Opciones de despliegue: llama.cpp (el cuantizador y benchmarker usan el commit 79513e8fbb9d de ggml-org/llama.cpp con soporte de vision/video), y por extension los servidores compatibles con GGUF como llama-server. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: segun la tabla de benchmarks en RTX PRO 6000 Blackwell, por ejemplo IQ4_XS alcanza 5434,7 tok/s en pp512 y 86,0 tok/s en tg128; Q4_K_M alcanza 4775,8 tok/s en pp512 y 77,4 tok/s en tg128; BF16 alcanza 5675,4 tok/s en pp512 y 27,5 tok/s en tg128. El throughput de generacion aumenta a medida que baja la cuantizacion (hasta 101,4 tok/s en IQ3_XS).

## Comparativa con modelos similares

No se dispone de datos de otros modelos multimodales de ~28B en la informacion proporcionada para una comparativa cuantitativa. La unica comparacion directa disponible es con el propio modelo base y su version BF16 abliterated:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-GGUF (este) | ~27,85B | No disponible | Apache 2.0 | GGUF (30 cuantizaciones) | Hugging Face, 83.494 descargas |
| Muse-Glimmer-1.5-30B-Heretic (BF16) | ~27,85B | No disponible | Apache 2.0 | BF16 | Hugging Face (synthetic0x) |
| Muse-Glimmer-1.5-30B (base) | ~27,85B | No disponible | Apache 2.0 (segun este repo) | No disponible | Hugging Face (meta-models) |

No se conocen modelos comparables adicionales en la informacion disponible.

## Limitaciones y advertencias

- Al ser una version abliterated, el modelo ha sido modificado para eliminar los mecanismos de rechazo del modelo base. Esto implica que puede generar contenido que el modelo original rechazaria, con implicaciones de seguridad y cumplimiento normativo en produccion.
- La ablitation puede degradar capacidades del modelo respecto al original; no se proporcionan benchmarks de tareas (MMLU, HumanEval, etc.) que cuantifiquen ese posible deterioro.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion en la informacion disponible.
- Las cuantizaciones bajas (Q2_K, IQ2_*, IQ1_*) muestran incrementos notables de perplejidad y KLD (por ejemplo, IQ3_XXS tiene KLD 0,1105 y ΔPPL +0,6124; IQ3_S tiene KLD 0,0657), por lo que su uso en produccion conlleva perdida de calidad medible.
- La licencia Apache 2.0 se declara en este repositorio, pero no se confirma en la informacion disponible que el modelo base meta-models/Muse-Glimmer-1.5-30B tenga la misma licencia; conviene verificar los terminos del modelo base antes de uso comercial.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- El repositorio ocupa 504,1 GB, lo que exige espacio de almacenamiento considerable si se descarga la suite completa; para uso practico conviene descargar solo la cuantizacion y el proyector necesarios.
- La evaluacion de calidad se limita a perplejidad y KLD sobre WikiText-2; no hay evaluaciones de tareas multimodales ni de vision en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic-GGUF
- Modelo BF16 abliterated: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Harness de ablitation y verificacion: https://github.com/synthetic0x/heretic-muse-glimmer15
- Benchmarks JSON: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic-GGUF/blob/main/gguf_pareto_benchmarks.json
- Checksums: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic-GGUF/blob/main/SHA256SUMS.txt
- Manifiesto de cuantizaciones: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic-GGUF/blob/main/quant_manifest.json
