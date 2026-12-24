# wolframko/Kordon-Probe-12M

## Resumen

Kordon-Probe-12M es un modelo de etiquetado de tokens (token classification) especializado en la deteccion de datos personales (PII) y secretos tecnicos en ruso e ingles. Lo desarrolla wolframko (Roman Khomutov y Artem Parshin, en el contexto de Winvestor y DSTU) como parte de la familia Kordon, orientada a guardrails de privacidad en pipelines de produccion.

Tecnicamente no es un modelo generativo: consiste en una cabeza ligera de 12,5 MB formada por una BiGRU de dos capas y un decodificador BIOES-CRF que opera sobre las representaciones congeladas del encoder pplx-embed-v2-late-0.6b de Perplexity AI. El resultado es un detector de spans con una huella total de 372 MiB en cuantizacion Q4 para CPU, lo que permite inferencia en servidores x86_64 sin GPU mediante un runtime C++ AVX2 propio (KordonCPU).

Su relevancia actual radica en que iguala o supera en Macro AnyF1 (97,80 % en BF16, 97,55 % en CPU Q4) a baselines externos de mayor huella como openai/privacy-filter o apararti/opf-ru sobre cuatro conjuntos de evaluacion publicos, con tasas de fuga y falsos positivos sensiblemente menores, y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza BiGRU de 2 capas + decodificador BIOES-CRF sobre encoder congelado pplx-embed-v2-late-0.6b |
| Parametros totales | 12,5 MB de cabeza (parametros exactos no disponibles); encoder de 0,6B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; las pruebas de latencia llegan a 512 tokens |
| Tipos de cuantizacion | BF16 (GPU), Q4_G128 (372 MiB total), Q8 (487 MiB total) en formato pplxbin para KordonCPU |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | best.pt (PyTorch), kordon_probe12m_q4.pplxbin, kordon_probe12m_q8.pplxbin (runtime C++ KordonCPU) |

## Arquitectura y entrenamiento

El modelo es un probe de extraccion de spans: el encoder pplx-embed-v2-late-0.6b permanece congelado y solo se entrena la cabeza de 12,5 MB, compuesta por una BiGRU de dos capas y una capa CRF con esquema de etiquetado BIOES. Durante el entrenamiento, los offsets de caracteres alinean las predicciones de tres modelos profesores con los tokens del estudiante (destilacion a nivel de token). El modelo profesor independiente de 9B alcanzo 97,73 % Macro AnyF1 y 94,88 % StrictF1, frente a 97,80 % y 93,90 % del probe BF16.

El conjunto de datos utilizado es wolframko/Kordon-Corpus-159K, segun los metadatos del repositorio. La calibracion del decodificador se realizo con un conjunto de validacion interno: viterbi_calibration.json registra los seis sesgos de transicion calibrados, y el runtime exige construir la matriz de transicion y los scores de inicio/fin y pasarlos a pplx_set_viterbi antes de invocar pplx_forward_viterbi; sin esa inicializacion el runtime devuelve simplemente la etiqueta de mayor puntuacion por token. No se detalla en la informacion disponible si hubo RLHF, DPO ni el numero exacto de tokens de entrenamiento.

## Capacidades

- Deteccion de spans de datos personales (PII) y secretos tecnicos en ruso e ingles, con etiquetado a nivel de token en esquema BIOES.
- Inferencia en CPU x86_64 mediante runtime C++ AVX2 (KordonCPU), con latencias de 27,2 ms a 32 tokens, 98,8 ms a 128 tokens y 458,7 ms a 512 tokens (medianas batch uno en Xeon E5-2696 v4 con 20 hilos).
- Modo batch con rendimiento amortizado de 26,8 ms/documento en Hivetrace y 59,7 ms/documento en RedMadRobot (batch de ocho).
- Dos formatos de despliegue: BF16 en GPU (cabeza de 12,5 MB compartiendo encoder) y binarios Q4/Q8 autocontenidos para CPU.
- Integrable como filtro de guardrails previo a otros modelos o como componente de pipelines de anonimizacion.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador de secuencias.

## Casos de uso

- Redaccion y anonimizacion en atencion al cliente: el detector marca spans de PII en transcripciones de chat ruso/ingles antes de almacenarlas o enviarlas a un LLM externo, con latencias de decenas de milisegundos por peticion de 32-128 tokens en CPU.
- Guardrail de entrada en pipelines LLM: se ejecuta como filtro previo que bloquea o enmascara secretos (claves, tokens, credenciales) antes de que el prompt llegue al modelo generativo; la huella de 372 MiB permite colocalizarlo con el encoder en un unico servidor.
- Cumplimiento normativo y auditoria de documentos: en el holdout RedMadRobot la proporcion de documentos sensibles con algun span no detectado es del 4,0 % en BF16 y 8,6 % en Q4, lo que lo hace util como primera pasada de revision sobre volumenes grandes con coste de CPU.
- Procesamiento de documentacion tecnica y logs: los holdouts eGemma Secrets (F1 97,7-98,3, fuga 0,7-1,4 %) y Hivetrace (F1 97,6-98,1 %) muestran buen rendimiento sobre secretos tecnicos, adecuado para escanear configuraciones y registros antes de compartirlos.
- Enmascarado en flujos de analitica: aplicar el modelo en batch sobre lotes de documentos (26,8-59,7 ms/documento amortizado) para seudonimizar identificadores antes de cargarlos en un almacen de datos.
- Evaluacion comparativa de sistemas de privacidad: sirve como modelo de referencia ligero frente a configuraciones de 1,0 GiB (openai/privacy-filter, apararti/opf-ru) cuando la restriccion es CPU y memoria.
- Despliegue en entornos sin GPU: el runtime AVX2 con libreria compartida libpplx_cpu.so compilable con g++ -O3 -mavx2 cubre infraestructura x86_64 convencional de servidores.

## Benchmarks y rendimiento

Resultados sobre cuatro holdouts publicos (5.130 documentos). AnyF1 da credito a solapamiento de spans; StrictF1 exige limites exactos y etiqueta correcta; Leak cuenta documentos sensibles con algun span anotado no detectado; FPR cuenta documentos limpios con falso positivo.

| Variante | Huella | CastelStudio RU (F1 / Leak / FPR) | eGemma Secrets (F1 / Leak / FPR) | Hivetrace (F1 / Leak / FPR) | RedMadRobot (F1 / Leak / FPR) | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| openai/privacy-filter (Q4) | 1,0 GiB | 96,0 / 5,5 / 52,5 | — | 94,5 / 8,4 / 5,3 | 78,7 / 34,4 / 22,1 | — |
| apararti/opf-ru (Q4) | 1,0 GiB | 95,8 / 4,1 / 85,0 | — | 95,9 / 5,9 / 4,0 | 79,5 / 30,8 / 31,3 | — |
| Kordon-Probe-12M (BF16 GPU) | 12,5 MB cabeza | 99,4 / 1,8 / 12,5 | 97,7 / 1,4 / 0,0 | 98,1 / 2,7 / 2,6 | 96,0 / 4,0 / 10,7 | 97,80 % |
| Kordon-Probe-12M (Q4_G128 CPU) | 372 MiB total | 99,7 / 1,8 / 2,5 | 98,3 / 0,7 / 0,0 | 97,6 / 4,0 / 2,1 | 94,6 / 8,6 / 13,4 | 97,55 % |

Media de AnyF1 en los tres holdouts compartidos con los baselines externos: 97,30 % para Probe Q4, 89,73 % para OpenAI+regex y 90,40 % para OPF-RU+regex. Ambos baselines externos incluyen regex en su configuracion.

## Requisitos de hardware

- GPU (BF16): solo la cabeza de 12,5 MB en VRAM mas el encoder pplx-0.6b compartido; encaja en cualquier GPU consumer con suficiente memoria para el encoder.
- CPU: binario Q4 autocontenido de 372 MiB o Q8 de 487 MiB; ejecutable en CPU x86_64 con AVX2 y FMA (runtime KordonCPU), sin necesidad de GPU.
- Rendimiento CPU medido: 27,2 ms (32 tokens), 98,8 ms (128 tokens) y 458,7 ms (512 tokens) por peticion batch uno en un Intel Xeon E5-2696 v4 con 20 hilos.
- Rendimiento batch: 26,8 ms/documento en Hivetrace y 59,7 ms/documento en RedMadRobot con batch de ocho.
- Opciones de despliegue: runtime C++ KordonCPU (compilacion via g++ con -mavx2 -mfma -mf16c -fopenmp); no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Requisito de inicializacion: hay que cargar las etiquetas y los seis sesgos de viterbi_calibration.json y configurar la matriz de transicion y los scores de inicio/fin en el runtime antes de inferir con CRF.

## Comparativa con modelos similares

| Modelo | Arquitectura | Huella | Macro AnyF1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Kordon-Probe-12M | Encoder congelado 0,6B + BiGRU+CRF | 12,5 MB cabeza / 372 MiB Q4 | 97,80 % (BF16) / 97,55 % (Q4) | Apache 2.0 | Hugging Face |
| Kordon-0.6B-Full | Qwen3.5 Hybrid 12 capas + CRF, FT completo | 480 MiB Q8 / 366 MiB Q4 | 97,70 % (BF16) / 97,28 % (Q8) | No disponible en la informacion | Hugging Face |
| Kordon-Shared128 | Cabeza BiGRU+CRF de 128 d sobre embedding L2 | 3,9 MB cabeza | 96,83 % (0.6B) / 95,58-95,80 % (9B) | No disponible en la informacion | Hugging Face |
| openai/privacy-filter (Q4) | No disponible | 1,0 GiB | 89,73 % (media en tres holdouts) | No disponible | Baseline externo |
| apararti/opf-ru (Q4) | No disponible | 1,0 GiB | 90,40 % (media en tres holdouts) | No disponible | Baseline externo |

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no hay evidencia de rendimiento en otros idiomas.
- La cuantizacion Q4 degrada la deteccion en documentos sensibles: la tasa de fuga en RedMadRobot pasa de 4,0 % en BF16 a 8,6 % en Q4, y el FPR sube de 10,7 a 13,4 en ese holdout.
- El modelo es un clasificador de spans, no un generador; no corrige, resume ni razona sobre el texto.
- Sin inicializacion de viterbi_set_viterbi con los sesgos calibrados, el runtime devuelve la etiqueta mas probable por token y pierde la coherencia de secuencia del CRF.
- Las etiquetas y su politica de anotacion dependen del corpus Kordon-Corpus-159K; los falsos positivos en documentos limpios varian entre holdouts (0,0 % en eGemma Secrets hasta 13,4 % en RedMadRobot Q4).
- La cabeza "probe" requiere cargar siempre el encoder pplx-0.6b; best.pt por si solo no es autosuficiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base pplx-embed-v2-late-0.6b impone sus propias condiciones que deben verificarse antes de produccion.
- No se especifica la longitud maxima de contexto soportada; las pruebas llegan a 512 tokens, pero no se documenta el limite del encoder.
- El runtime CPU esta orientado a x86_64 con AVX2; no se documenta soporte para ARM u otras arquitecturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Probe-12M
- Encoder base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Familia Kordon: Kordon-0.6B-Full, Kordon-Shared128, Kordon-MoE-GRPO, Kordon-Teacher-9B (referenciados en la model card)
- Organizacion del autor: https://huggingface.co/apararti
- Winvestor: https://winvestor.ru/
- Paper EN (PDF): ./paper/kordon_paper.pdf
- Articulo RU (PDF): ./paper/kordon_paper_ru.pdf
- Articulo HF: ./paper/kordon_hf_article.md
- Fuente LaTeX: ./paper/kordon_paper.tex
- Version corta: ./paper/kordon_paper.md
- Bundle arXiv: ./paper/kordon_arxiv_bundle.tar.gz
