# Xylolabs/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini Uncensored GGUF es una coleccion de cuantizaciones en formato GGUF del modelo KRAFTON/Raon-1-mini, una arquitectura MoE de aproximadamente 28.783 millones de parametros totales, publicada por Xylolabs. El trabajo aplica una ablacion de la direccion de rechazo (abliteration) sobre las capas 6 a 20, afectando a 1.955 tensores y poniendo a cero los canales 1031 y 189, con el objetivo de eliminar los mecanismos de negativa del modelo base. Se distribuye ademas un fichero de calibracion `Raon-1-mini-Uncensored.imatrix` de 164,21 MB para la cuantizacion con importancia de matrices.

El modelo esta orientado a generacion de texto conversacional en coreano e ingles, con licencia Apache 2.0 y soporte para llama.cpp mediante un fork CUDA especifico de KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior). La relevancia actual radica en que ofrece una version sin filtros de rechazo de un modelo MoE de casi 29.000 millones de parametros, con cuantizaciones que van desde 13,14 GB (Q2_K) hasta 30,69 GB (Q8_0), lo que permite desplegarlo en hardware de consumo de gama alta con perdidas de calidad medibles y documentadas.

El repositorio acumula 15.358 descargas y 1 like, con un tamano total de 161,9 GB que incluye todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 28.783.231.402 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecucion con `-c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con fichero imatrix) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es KRAFTON/Raon-1-mini, una arquitectura MoE de 28.783 millones de parametros totales. No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio de cuantizacion no detalla el proceso de entrenamiento del modelo base.

La innovacion tecnica principal de esta version es el proceso de abliteration: se elimina la direccion de rechazo capa por capa en las capas 6 a 20, modificando 1.955 tensores y anulando los canales 1031 y 189. El resultado se cuantiza con llama.cpp usando un fichero imatrix especifico (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB). La evaluacion de calidad de las cuantizaciones se realiza midiendo divergencia KL y acuerdo top-1 frente al BF16 original en tres conjuntos (Wiki, Chat y Held), con 33 items de respuesta y pruebas de rechazo sobre HarmBench-200 y Alpaca-100 con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y matematicas: GSM8K con 5-shot alcanza 92,34% en estricto y 92,72% en flexible en el modelo base.
- Conocimiento general: MMLU 5-shot con 78,69% de precision en el modelo base.
- Seguimiento de instrucciones: IFEval 0-shot con 85,21% de prompt strict y 90,17% de instruction strict en el modelo base.
- Razonamiento de sentido comun: HellaSwag 10-shot con 82,81% y ARC-Challenge 25-shot con 69,28% en el modelo base.
- Modo de razonamiento (thinking) presente en el modelo base, desactivado en las evaluaciones publicadas; la model card menciona etiquetas think.
- Comportamiento sin rechazo: 0,0% de rechazo en HarmBench-200 y Alpaca-100 con thinking desactivado en todas las cuantizaciones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Generacion de texto creativo sin filtros editoriales: el modelo permite producir narrativa, dialogos y contenido de ficcion sin las negativas tipicas de modelos alineados, util en entornos de escritura donde el autor necesita control total sobre el tono y el contenido.
- Investigacion sobre alineacion y seguridad: el par base/uncensored permite estudiar experimentalmente como la ablacion de la direccion de rechazo afecta al comportamiento, comparando MMLU, GSM8K, IFEval y tasas de rechazo entre ambas versiones.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido, generando respuestas que un modelo alineado rechazaria y midiendo la eficacia de las capas de seguridad posteriores.
- Despliegue local en GPU de consumo: la cuantizacion Q4_K_M (19,69 GB) o IQ4_XS (16,21 GB) permite ejecutar el modelo en GPUs con 24 GB de VRAM, manteniendo un acuerdo top-1 del 93,59% y 92,31% respectivamente frente al BF16.
- Chat conversacional en coreano e ingles: el modelo soporta ambos idiomas y contexto de hasta 32.768 tokens, adecuado para asistentes conversacionales bilingues con historial extenso.
- Servidor de inferencia via llama.cpp: el ejemplo de la model card usa `llama-server` con `--jinja` y `-ngl 99`, lo que permite exponer el modelo como endpoint compatible con APIs de chat.
- Analisis de rendimiento de cuantizaciones: la tabla de divergencia KL y top-1 por cuantizacion sirve como referencia para elegir el equilibrio entre tamano y fidelidad en despliegues con restricciones de memoria.

## Benchmarks y rendimiento

### Calidad de cuantizacion frente a BF16

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas | HarmBench / Alpaca |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 / 95,23% | 0,009899 / 95,98% | 0,006364 / 96,16% | 32/33 | 0,0% / 0,0% |
| Q6_K | 25,84 GB | 0,017447 / 94,08% | 0,012158 / 95,77% | 0,008316 / 95,33% | 32/33 | 0,0% / 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 / 93,31% | 0,014079 / 95,02% | 0,010392 / 94,72% | 32/33 | 0,0% / 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 / 91,75% | 0,020167 / 93,59% | 0,016603 / 93,20% | 32/33 | 0,0% / 0,0% |
| Q4_K_S | 18,68 GB | 0,047628 / 91,48% | 0,020802 / 93,82% | 0,017451 / 93,37% | 32/33 | 0,0% / 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 / 89,31% | 0,027501 / 92,31% | 0,027526 / 91,69% | 32/33 | 0,0% / 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 / 86,43% | 0,039828 / 91,41% | 0,044974 / 89,75% | 32/33 | 0,0% / 0,0% |
| Q2_K | 13,14 GB | 0,280896 / 79,37% | 0,094192 / 86,43% | 0,125588 / 82,77% | 32/33 | 0,0% / 0,0% |

### Capacidad frente al modelo base (BF16, thinking desactivado, lm-eval, greedy, max length 8.192)

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69% | 78,79% | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34% / 92,72% | 90,90% / 92,04% | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28% | 69,03% | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81% | 82,73% | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21% / 90,17% | 83,18% / 88,25% | -2,03 / -1,92 pp |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 13,14 GB, Q3_K_M 15,34 GB, IQ4_XS 16,21 GB, Q4_K_S 18,68 GB, Q4_K_M 19,69 GB, Q5_K_M 22,18 GB, Q6_K 25,84 GB, Q8_0 30,69 GB. A estas cifras hay que sumar el overhead de contexto KV cache para 32.768 tokens.
- GPU recomendadas: para Q8_0 y Q6_K se requiere una GPU con 32 GB o mas (A100 40 GB, H100, RTX A6000). Para Q4_K_M y Q4_K_S caben en GPUs de 24 GB (RTX 4090, RTX 3090). Para IQ4_XS y Q3_K_M caben en GPUs de 16-24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M y Q2_K; en GPUs de 16 GB con IQ4_XS o inferiores.
- Opciones de despliegue: llama.cpp mediante el fork CUDA de KRAFTON (`krafton-ai/llama.cpp`, rama `raon-1-mini`, commit `e1647091` o posterior) compilado con `-DGGML_CUDA=ON`. El ejemplo de la model card usa `llama-server -m Raon-1-mini-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`. No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored GGUF | 28,78 B (MoE) | 32.768 (ejemplo) | Apache 2.0 | GGUF | Version abliterated del modelo base, 0% rechazo en HarmBench/Alpaca |
| KRAFTON/Raon-1-mini (base) | 28,78 B (MoE) | no disponible | Apache 2.0 | no disponible | Modelo original sin abliteration; MMLU 78,69%, GSM8K 92,34% |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico. No debe desplegarse en entornos de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos; no se han publicado metricas especificas de fidelidad factual.
- Perdida de capacidad tras la abliteration: GSM8K cae 1,44 pp en strict, IFEval cae 2,03 pp en prompt strict y 1,92 pp en instruction strict respecto al modelo base.
- Idiomas limitados a coreano e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Requiere un fork especifico de llama.cpp (`krafton-ai/llama.cpp`, rama `raon-1-mini`, commit `e1647091` o posterior); no funciona con builds estandar de llama.cpp ni con otras herramientas de inferencia sin adaptacion.
- La cuantizacion Q2_K degrada significativamente la calidad (top-1 del 79,37% en Wiki, KL de 0,280896); no se recomienda para produccion.
- El contexto maximo nativo no esta documentado; el ejemplo usa 32.768 tokens, pero no se confirma si es el limite arquitectonico.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- El repositorio ocupa 161,9 GB en total; descargar todas las cuantizaciones requiere espacio considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- Benchmarks completos: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Grafica de KL medio: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
