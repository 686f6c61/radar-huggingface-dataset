# Xylolabs/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-30B-A3B, publicada por Xylolabs. El modelo original es un transformer de arquitectura Mixture of Experts (MoE) con 30.064.725.888 parametros totales (30B) y aproximadamente 3B parametros activos por token, disenado especificamente para traduccion entre mas de 90 idiomas.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de traduccion de calidad de 30B en hardware de consumo mediante llama.cpp, con cuantizaciones que van desde Q2_K (12,10 GB) hasta Q8_0 (29,50 GB). Incluye un fichero imatrix (240,99 MB) para cuantizacion con importancia, y el autor publica metricas de degradacion por cuantizacion (KL en WikiText-2, Chat y held-out, ademas de chrF++), lo que facilita elegir el compromiso entre tamano y calidad.

El pipeline declarado es `translation`, con soporte conversacional y compatibilidad con endpoints. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 30.064.725.888 (30B) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Mas de 90: zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, etc. (lista completa en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | tencent/Hy-MT3-30B-A3B |
| Tamano del repo | 157,4 GB |
| Libreria | gguf (llama.cpp) |
| Sidecar | Hy-MT3-30B-A3B.imatrix (240,99 MB) |
| Token EOS de fin de turno | 120025 |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-30B-A3B emplea una arquitectura Mixture of Experts con 30B parametros totales y 3B activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de ~3B manteniendo la capacidad representacional de 30B. Esta especializado en traduccion automatica y cubre mas de 90 idiomas, incluyendo lenguas de bajos recursos como cebuano, waray, yiddish, tibetano, mongol, uigur, kazajo, gujarati, oriya, asames, etc.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de la cuantizacion tampoco documenta innovaciones tecnicas adicionales del modelo base (decodificacion especulativa, attention linear, etc.). El trabajo de Xylolabs se centra en la cuantizacion GGUF con imatrix, publicando curvas de degradacion KL y chrF++ por nivel de cuantizacion.

## Capacidades

- Traduccion automatica multilingue entre mas de 90 idiomas, con especial cobertura de lenguas asiaticas, europeas y de bajos recursos.
- Generacion de texto conversacional (tag `conversational`), apto para instrucciones de traduccion con formato natural.
- Seguimiento de instrucciones de traduccion con restricciones explicitas (por ejemplo, "solo devuelve la traduccion sin explicaciones"), como muestra el ejemplo de la model card.
- Compatibilidad con `llama-server` y `--jinja`, lo que habilita plantillas de chat y uso via API compatible con OpenAI.
- Ejecucion en CUDA, Metal y CPU mediante llama.cpp.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica en produccion: el modelo puede integrarse en un pipeline que reciba Markdown o HTML y devuelva la version traducida, aprovechando su especializacion en traduccion y la instruccion de "solo devolver la traduccion" para evitar texto extra en la salida.
- Localizacion de interfaces de producto: con soporte para mas de 90 idiomas, es adecuado para traducir cadenas de UI y textos de ayuda en lote, ejecutando Q4_K_M (18,98 GB) en una GPU de 24 GB o en CPU con llama.cpp.
- Atencion al cliente multilingue: puede gestionar conversaciones multi-turno traduciendo mensajes entrantes y salientes en tiempo real; el formato conversacional y la compatibilidad con `llama-server` permiten desplegarlo como servicio HTTP.
- Traduccion de contenido de soporte y base de conocimiento: para volcar articulos y FAQs a varios idiomas manteniendo coherencia terminologica, ejecutando el modelo con temperatura 0 (`--temp 0`) para salidas deterministas.
- Traduccion de subtitulos y transcripciones: el modelo puede procesar segmentos de texto cortos con baja latencia usando cuantizaciones Q4_K_S o IQ4_XS (17,25 GB y 16,91 GB respectivamente) en GPUs de consumo.
- Procesamiento de corpus multilingues para investigacion: util para generar traducciones de referencia o aumentar datasets en lenguas de bajos recursos (cebuano, waray, tibetano, mongol, etc.), donde los modelos genericos suelen tener cobertura limitada.
- Traduccion en entornos sin GPU: gracias a GGUF y llama.cpp, puede ejecutarse en CPU con cuantizaciones Q3_K_M o Q2_K (15,33 GB y 12,10 GB) para prototipos y entornos de desarrollo.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por Xylolabs (KL menor es mejor; chrF++ mayor es mejor):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 29,50 GB | 0,042717 | 0,030018 | 0,066924 | 43,83 |
| Xylolabs Q6_K | 25,11 GB | 0,043942 | 0,032400 | 0,068222 | 44,00 |
| Xylolabs Q5_K_M | 21,96 GB | 0,048884 | 0,035770 | 0,099190 | 43,71 |
| Xylolabs Q4_K_M | 18,98 GB | 0,064053 | 0,044697 | 0,105201 | 43,81 |
| Xylolabs Q4_K_S | 17,25 GB | 0,074510 | 0,045868 | 0,111486 | 43,77 |
| Xylolabs IQ4_XS | 16,91 GB | 0,081084 | 0,048743 | 0,122981 | 43,80 |
| Xylolabs Q3_K_M | 15,33 GB | 0,130692 | 0,076324 | 0,168438 | 43,83 |
| Xylolabs Q2_K | 12,10 GB | 0,302520 | 0,177591 | 0,344441 | 43,33 |

Observaciones: la calidad en chrF++ se mantiene estable (43,3-44,0) hasta Q3_K_M, con caida apreciable solo en Q2_K. El KL held-out se degrada de forma mas marcada por debajo de Q5_K_M. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU/COMET por par de idiomas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Q4_K_M (18,98 GB) requiere ~20-22 GB de VRAM; Q8_0 (29,50 GB) requiere ~31-33 GB; Q2_K (12,10 GB) requiere ~14 GB.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas (Q6_K, Q8_0); RTX 4090 (24 GB) para Q4_K_M o Q4_K_S; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 16 GB con IQ4_XS o Q3_K_M; en GPUs de 12 GB con Q2_K.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`), Ollama (via GGUF), y cualquier runtime compatible con GGUF. El ejemplo oficial usa `llama-server -m ... --jinja -ngl 99 -c 8192`.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B parametros activos, el coste por token es sensiblemente menor que un denso de 30B, pero no se publican cifras de tokens/s.
- Sidecar imatrix disponible para re-cuantizacion o ajuste: `Hy-MT3-30B-A3B.imatrix` (240,99 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-GGUF (este) | 30B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF | Especializado en traduccion, >90 idiomas |
| tencent/Hy-MT3-30B-A3B | 30B totales / 3B activos (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Otros modelos de traduccion GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas como NLLB, M2M-100 o modelos genericos multilingues en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en traduccion: como modelo generativo, puede introducir contenido no presente en el original; se recomienda temperatura 0 y validacion en dominios sensibles.
- Cobertura desigual entre idiomas: aunque declara mas de 90 idiomas, la calidad en lenguas de bajos recursos (cebuano, waray, yiddish, tibetano, etc.) previsiblemente sera inferior a la de pares mayoritarios; no se publican metricas por par de idiomas.
- Degradacion por cuantizacion: Q2_K presenta un KL held-out de 0,344 frente a 0,067 en Q8_0, con caida de chrF++ a 43,33; no recomendado para produccion.
- Contexto maximo no documentado: el ejemplo usa 8192 tokens, pero no se especifica la longitud de contexto nativa del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE; conviene revisar la licencia del modelo base tencent/Hy-MT3-30B-A3B por si impone condiciones adicionales.
- Dependencia de version de llama.cpp: la model card exige el commit `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior; versiones antiguas pueden no soportar correctamente el modelo.
- Token EOS especifico (120025): configuraciones incorrectas del tokenizador o de la plantilla pueden provocar generaciones truncadas o bucles.
- No se documentan capacidades de tool calling, vision ni modo de razonamiento; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
