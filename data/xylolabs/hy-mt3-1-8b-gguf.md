# Xylolabs/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-1.8B, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base tiene 1.791.080.448 parametros (aproximadamente 1,8 mil millones) y esta disenado especificamente para tareas de traduccion entre un amplio conjunto de idiomas, con soporte declarado para mas de 100 lenguas, incluyendo espanol, ingles, chino, aleman, frances, coreano, japones y muchas de bajos recursos como quechua cketchwa (ckb), bambara (bm), gaélico escoces (gd) o nepalí (ne).

La relevancia de esta publicacion radica en que ofrece cuantizaciones de alta calidad —hasta Q8_0 con 1,91 GB— que permiten ejecutar un modelo multilingue de traduccion en hardware de consumo, incluso en GPUs de 8 GB con contexto de hasta 32K tokens. Xylolabs documenta metricas rigurosas de degradacion por cuantizacion (KL contra BF16 y chrF++ en WMT24++) para cada archivo, lo que facilita la eleccion del compromiso entre tamano y fidelidad.

El modelo se distribuye bajo licencia Apache 2.0, con la misma licencia que el modelo base, y esta integrado en el ecosistema llama.cpp con soporte de plantilla Jinja y modo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de traduccion basado en transformer, segun el modelo base; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 1.791.080.448 (~1,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K tokens mencionados para Q8_0 en GPU de 8 GB; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | mas de 100 (zh, en, es, de, fr, it, pt, ja, ko, ru, ar, hi, y muchos de bajos recursos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base tencent/Hy-MT3-1.8B (tipo de transformer, mecanismos de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO). El pipeline declarado es `translation` y el modelo esta etiquetado como conversacional, con un token EOS especifico (120020, end-of-turn) y soporte de plantilla Jinja.

El trabajo de Xylolabs se centra en la cuantizacion: los archivos Q4_K_S y Q4_K_M se reconstruyeron el 2026-12-07 con OBS/GPTQ, y se empleo imatrix (matriz de importancia) para mejorar la fidelidad de las cuantizaciones de baja precision. Se documentan metricas de divergencia KL contra BF16 en WikiText-2, chat y texto reservado, ademas de chrF++ sobre 200 segmentos de WMT24++ por direccion, lo que permite evaluar la perdida de calidad de cada nivel de cuantizacion.

## Capacidades

- Traduccion automatica multilingue entre mas de 100 idiomas, incluyendo pares con lenguas de bajos recursos.
- Traduccion directa con instrucciones en lenguaje natural (por ejemplo, "Translate the following text into Korean").
- Generacion de texto en modo conversacional con plantilla Jinja y token end-of-turn.
- Soporte de decodificacion determinista con temperatura 0 para traduccion reproducible.
- Integracion con llama.cpp en CUDA, Metal y CPU.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir manuales y guias entre los mas de 100 idiomas soportados con instrucciones directas, usando cuantizaciones Q5_K_M o Q6_K para mantener alta fidelidad (chrF++ ~41,7) en un servidor modesto.
- Localizacion de contenido web en tiempo real: desplegado con `llama-server`, puede atender peticiones de traduccion de articulos o paginas con contexto de hasta 8K-32K tokens, adecuado para parrafos largos y coherencia terminologica.
- Traduccion en dispositivos de consumo: la cuantizacion IQ3_XXS (0,77 GB) permite ejecutar el modelo en portatiles o mini-PC sin GPU, con una degradacion controlada respecto a Q2_K (KL ~0,37 frente a ~0,62 en WikiText-2).
- Procesamiento por lotes de corpus: con temperatura 0 y `llama-completion`, se pueden traducir grandes volumenes de segmentos de forma reproducible, util para datasets de entrenamiento o evaluacion.
- Atencion al cliente multilingue en entornos con recursos limitados: el modelo puede traducir mensajes entrantes y salientes en tiempo real en un servidor con una GPU de 8 GB, gracias al contexto de 32K tokens de Q8_0.
- Traduccion de lenguas de bajos recursos: el soporte declarado de idiomas como cebuano (ceb), waray (war), bambara (bm), gaélico escoces (gd) o quechua cketchwa (ckb) lo hace util para proyectos de preservacion linguistica y acceso a informacion en comunidades minoritarias.
- Integracion en pipelines de CI/CD para localizacion: mediante llama.cpp y plantillas Jinja, se puede automatizar la traduccion de cadenas de interfaz y mensajes de error en repositorios multilingues.

## Benchmarks y rendimiento

Los datos disponibles son metricas de cuantizacion de Xylolabs (KL contra BF16 y chrF++ en WMT24++):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 1,91 GB | 0,001531 | 0,001249 | 0,001884 | 41,80 |
| Q6_K | 1,47 GB | 0,005641 | 0,004730 | 0,006545 | 41,73 |
| Q5_K_M | 1,30 GB | 0,015369 | 0,012669 | 0,021031 | 41,76 |
| Q4_K_M | 1,13 GB | 0,032111 | 0,031628 | 0,042670 | 41,58 |
| Q4_K_S | 1,08 GB | 0,037508 | 0,036105 | 0,047985 | 41,59 |
| IQ4_NL | 1,08 GB | 0,069767 | 0,054280 | 0,089145 | no disponible |
| IQ4_XS | 1,03 GB | 0,052421 | 0,045714 | 0,061127 | 41,35 |
| Q3_K_M | 0,95 GB | 0,171603 | 0,149093 | 0,250698 | 40,27 |
| IQ3_M | 0,90 GB | 0,191423 | 0,171274 | 0,257685 | no disponible |
| IQ3_S | 0,88 GB | 0,222353 | 0,193314 | 0,321920 | no disponible |
| Q2_K | 0,78 GB | 0,616055 | 0,629628 | 0,968391 | no disponible |
| IQ3_XXS | 0,77 GB | 0,369566 | 0,364140 | 0,579573 | no disponible |
| IQ2_M | 0,70 GB | 0,666131 | 0,636185 | 0,961079 | no disponible |
| IQ2_S | 0,66 GB | 0,973146 | 0,958109 | 1,444103 | no disponible |
| IQ2_XS | 0,63 GB | 1,230754 | 1,227353 | 1,791000 | no disponible |
| IQ2_XXS | 0,59 GB | 1,847222 | 1,676846 | 2,288720 | no disponible |
| IQ1_M | 0,54 GB | 3,300310 | 3,158844 | 3,571260 | no disponible |
| IQ1_S | 0,50 GB | 4,677690 | 4,163671 | 4,673470 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU en WMT) para el modelo base o sus cuantizaciones en la informacion disponible. La recomendacion del autor es preferir IQ3_XXS (0,77 GB) frente a Q2_K (0,78 GB) por ofrecer un tamano similar con mucha menor divergencia respecto a BF16.

## Requisitos de hardware

- VRAM estimada: desde ~0,5 GB (IQ1_S) hasta ~1,9 GB (Q8_0) solo para pesos; anadir el coste de la cache KV segun contexto. El autor indica que Q8_0 cabe en una GPU de 8 GB con contexto de 32K.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) para cuantizaciones Q4-Q8; A100 o H100 no son necesarias salvo para alto throughput en lote.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas desde 4 GB de VRAM usando Q4_K_M (1,13 GB) o inferiores.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion) sobre CUDA, Metal o CPU; compatible con endpoints. Se requiere llama.cpp en el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior.
- Latencia y throughput: no disponible en la informacion proporcionada. El ejemplo de arranque usa `-c 8192 -ngl 99` para descargar todas las capas en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy-MT3-1.8B-GGUF (este) | 1,8B | hasta 32K (segun cuantizacion y VRAM) | Apache 2.0 | Hugging Face (GGUF) |
| Modelos de traduccion NLLB-200 (distilled 1.3B) | 1,3B | no disponible | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (418M / 1.2B) | 0,4B / 1,2B | no disponible | MIT | Hugging Face |
| OPUS-MT (coleccion de modelos pequenos) | 65M-300M por par | no disponible | Apache 2.0 / MIT segun modelo | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos y Hy-MT3-1.8B en la informacion proporcionada. La ventaja diferencial de este modelo es la cobertura de mas de 100 idiomas en un unico modelo de 1,8B con cuantizaciones GGUF documentadas para llama.cpp y licencia Apache 2.0 (a diferencia de NLLB-200, que restringe el uso comercial).

## Limitaciones y advertencias

- Riesgo de alucinacion y deriva en cuantizaciones bajas: en IQ2 y IQ1 la divergencia KL supera 0,6 y 3,0 respectivamente, lo que puede degradar seriamente la calidad de traduccion. Se recomienda no bajar de IQ3_XXS o Q3_K_M para produccion.
- El modelo esta orientado a traduccion; no se documentan capacidades de razonamiento, codigo, matematicas, vision ni tool calling.
- Sesgos conocidos: no se documentan en la informacion proporcionada; como modelo multilingue entrenado con datos web, es probable que presente sesgos de dominio y de representacion de lenguas de bajos recursos.
- Calidad desigual entre direcciones: las metricas chrF++ (~41,8 en Q8_0) se calculan sobre 200 segmentos de WMT24++ por direccion; no se detalla el rendimiento por par de idiomas, por lo que la calidad en lenguas muy minoritarias puede ser inferior.
- Requiere una version reciente de llama.cpp (commit `5a09582d` o posterior) y token EOS 120020 (end-of-turn); versiones antiguas pueden no interpretar correctamente la plantilla Jinja.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero debe conservarse el archivo NOTICE y la atribucion correspondiente.
- El modelo no es un LLM generalista: usarlo para tareas distintas de traduccion puede producir resultados pobres.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
