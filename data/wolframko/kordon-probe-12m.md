# wolframko/Kordon-Probe-12M

## Resumen

Kordon-Probe-12M es un detector bilingue (ruso/ingles) de informacion personal identificable (PII) y secretos, desarrollado por Roman Khomutov en el contexto de proyectos de infraestructura de IA en produccion de Winvestor. Se trata de la pieza central de la familia Kordon y su funcion es identificar y etiquetar fragmentos sensibles (nombres, documentos, credenciales, claves API, etc.) dentro de texto no estructurado, actuando como capa de guardrails o filtro de privacidad antes de que los datos lleguen a otros sistemas.

Tecnicamente no es un modelo generativo: es una cabeza de token-classification compuesta por una BiGRU de 2 capas (1024 a 384x2) mas una proyeccion lineal BIOES-CRF de 73 clases, montada sobre un encoder `perplexity-ai/pplx-embed-v2-late-0.6b` completamente congelado. La cabeza pesa solo 12,5 MB y se entrena por destilacion entre arquitecturas (1:1) desde un ensemble de tres profesores de 9B (`Kordon-3Ens`). El resultado es un detector que alcanza 97,80% de Macro AnyF1 en GPU BF16 y 97,55% en CPU AVX2 con cuantizacion Q4, con un footprint total de 372 MiB en modo CPU.

Su relevancia actual radica en el binomio rendimiento/eficiencia: supera al profesor de 9B (97,73%) anadiendo menos de 0,5 ms sobre embeddings ya calculados, y ofrece una ruta de inferencia en CPU sin VRAM (26,8-59,7 ms por documento) mediante el motor C++20 `KordonCPU`. Ademas, al mantener el backbone congelado, la cuantizacion Q4_G128 apenas degrada 0,25 pp, frente a los 2,63 pp de una afinacion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado `pplx-embed-v2-late-0.6b` + cabeza BiGRU (1024 a 384x2, 2 capas) + proyeccion lineal BIOES-CRF (73 clases) |
| Parametros totales | 12,5 MB de cabeza (parametros totales del backbone no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (GPU), Q8 (`kordon_probe12m_q8.pplxbin`, 487 MiB), Q4_G128 (`kordon_probe12m_q4.pplxbin`, 372 MiB) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`), binario propietario `pplxbin` para el motor `KordonCPU`, JSON de calibracion Viterbi |
| Tarea | Token-classification (NER / deteccion de PII y secretos) |
| Etiquetas | 73 etiquetas BIOES, 18 clases de PII |
| Dataset de entrenamiento | `wolframko/Kordon-Corpus-159K` (167.230 documentos, Parquet) |
| Modelo base | `perplexity-ai/pplx-embed-v2-late-0.6b` (congelado) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de embeddings preentrenado y totalmente congelado (`perplexity-ai/pplx-embed-v2-late-0.6b`) con una cabeza ligera entrenable: una BiGRU de dos capas que transforma la representacion de 1024 dimensiones en 384x2, seguida de una proyeccion lineal a 73 etiquetas BIOES y una capa CRF con puntuaciones de transicion. Las transiciones del CRF (6 parametros) se calibran exclusivamente sobre `val_internal`, sin solapamiento con los cuatro conjuntos de evaluacion holdout.

El entrenamiento se realiza por destilacion entre arquitecturas 1:1 desde un ensemble de tres profesores de 9B (`Kordon-3Ens`), que incluye `Kordon-Teacher-9B` (pplx-9b Hybrid LoRA r=64 + BIOES-CRF, peso 0,45) y `Kordon-Teacher-BGE` (BAAI/bge-m3 + BIOES-CRF, peso 0,30), entre otros. El corpus de entrenamiento es `Kordon-Corpus-159K`, un dataset bilingue RU/EN "curado por LLM" con 167.230 documentos. La innovacion tecnica destacable es que, al permanecer el backbone congelado, la cuantizacion ingenua Q4_G128 solo pierde 0,25 pp de Macro AnyF1 (de 97,80% a 97,55%), lo que el autor denomina "10x quantization resilience" frente a los 2,63 pp de perdida de una afinacion completa.

## Capacidades

- Deteccion de PII en texto: 18 clases de entidades (nombres, documentos de identidad, direcciones, datos de contacto, etc.) etiquetadas con esquema BIOES de 73 etiquetas.
- Deteccion de secretos y credenciales: claves API, tokens y material sensible, evaluado en el conjunto eGemma Secrets con F1 de 97,7-98,3%.
- Token-classification / NER bilingue ruso-ingles.
- Actua como capa de guardrails o filtro de privacidad previo a otros sistemas.
- Inferencia en CPU sin VRAM mediante el motor C++20 `KordonCPU` (AVX2+FMA+F16C+OpenMP), con hasta 2.023 tok/s y paridad de argmax del 100% respecto a PyTorch.
- Inferencia en GPU compartiendo el servidor de embeddings: anade menos de 0,5 ms sobre embeddings ya calculados y solo 12,5 MB de VRAM.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un modelo de etiquetado de tokens.

## Casos de uso

- Filtrado de PII en pipelines de datos: antes de enviar documentos a un LLM o a un almacen externo, Kordon-Probe-12M etiqueta y permite enmascarar nombres, documentos y datos de contacto; su ventana de contexto no esta documentada, pero procesa documento a documento con 26,8-59,7 ms de latencia en CPU.
- Deteccion de secretos en repositorios y logs: integrado en CI/CD o en un recolector de logs, identifica claves API y tokens (F1 98,3% en eGemma Secrets) para bloquear commits o alertar antes de que se filtren credenciales.
- Guardrails de privacidad en atencion al cliente: como capa previa a un chatbot, redacta datos personales de los mensajes de usuario en ruso o ingles antes de que lleguen al modelo generativo, con FPR de 0,0% en el conjunto de secretos.
- Cumplimiento normativo y anonimizacion masiva: procesamiento por lotes de grandes volumenes de documentos en servidores solo-CPU, sin necesidad de GPU, gracias al binario Q4 de 372 MiB y al motor AVX2.
- Enriquecimiento de datos para analitica: extraccion de entidades PII para poblar bases de datos de clientes o auditar que datos sensibles contiene un corpus, usando la salida BIOES directamente.
- Despliegue en entornos con recursos limitados: en estaciones de trabajo o servidores sin acelerador, el modo 0-VRAM permite ejecutar el detector junto a otras cargas sin competir por memoria de GPU.
- Servicio compartido de embeddings: en arquitecturas donde ya se calculan embeddings con `pplx-embed-v2-late-0.6b`, la cabeza se acopla al servidor existente anadiendo 12,5 MB de VRAM y menos de 0,5 ms por peticion.

## Benchmarks y rendimiento

Resultados sobre 5.130 documentos holdout no vistos (protocolo de cero fugas), con F1 / fuga / FPR por conjunto:

| Variante | Footprint | CastelStudio RU (F1 / Leak / FPR) | eGemma Secrets (F1 / Leak / FPR) | Hivetrace (F1 / Leak / FPR) | RedMadRobot (F1 / Leak / FPR) | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| `openai/privacy-filter` (Q4) | 1,0 GiB | 96,0 / 5,5 / 52,5 | — | 94,5 / 8,4 / 5,3 | 78,7 / 34,4 / 22,1 | — |
| `apararti/opf-ru` (Q4) | 1,0 GiB | 95,8 / 4,1 / 85,0 | — | 95,9 / 5,9 / 4,0 | 79,5 / 30,8 / 31,3 | — |
| Kordon-Probe-12M (BF16 GPU) | 12,5 MB cabeza | 99,4 / 1,8 / 12,5 | 97,7 / 1,4 / 0,0 | 98,1 / 2,7 / 2,6 | 96,0 / 4,0 / 10,7 | 97,80% |
| Kordon-Probe-12M (Q4_G128 CPU) | 372 MiB total | 99,7 / 1,8 / 2,5 | 98,3 / 0,7 / 0,0 | 97,6 / 4,0 / 2,1 | 94,6 / 8,6 / 13,4 | 97,55% |

Rendimiento adicional declarado por el autor: el motor `KordonCPU` es 3,1-7,2x mas rapido que PyTorch FP32, alcanza hasta 2.023 tok/s, con coseno de 0,998522 en Q4 y 0,999986 en Q8, y paridad de argmax del 100%. Frente al profesor de 9B (97,73%) la cabeza BF16 mejora 0,07 pp; frente al MoE de 50M activos (97,03%) mejora 0,52 pp con un footprint 2,7x menor.

## Requisitos de hardware

- VRAM para inferencia GPU: 12,5 MB adicionales sobre el servidor de embeddings compartido que ya sirve `pplx-embed-v2-late-0.6b` en BF16.
- VRAM para inferencia CPU: 0 VRAM; el binario Q4 ocupa 372 MiB en RAM y el Q8 487 MiB.
- GPU recomendadas: cualquier GPU capaz de servir el encoder `pplx-embed-v2-late-0.6b` (A100, H100, RTX 4090, etc.); la cabeza apenas anade carga.
- CPU: x86_64 con AVX2, FMA y F16C; el motor usa OpenMP para paralelismo.
- Cabe en GPU de consumo: si, siempre que se disponga del encoder base; en CPU funciona sin GPU en absoluto.
- Opciones de despliegue: motor propio `KordonCPU` (C++20, compilado con `g++ -O3 -std=c++20 -march=native -mavx2 -mfma -mf16c -fopenmp`), PyTorch (`best.pt`) y servidor de embeddings compartido en GPU.
- Latencia: 26,8-59,7 ms por documento en CPU AVX2 (Q4); menos de 0,5 ms anadidos por peticion en GPU compartida; hasta 2.023 tok/s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros / footprint | Contexto | Macro AnyF1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kordon-Probe-12M | 12,5 MB cabeza / 372 MiB CPU Q4 | No disponible | 97,80% (BF16) / 97,55% (CPU Q4) | Apache 2.0 | Hugging Face |
| `openai/privacy-filter` | 1,0 GiB (Q4) | No disponible | No disponible (F1 por conjunto: 96,0 / 94,5 / 78,7) | No disponible | Hugging Face |
| `apararti/opf-ru` | 1,0 GiB (Q4) | No disponible | No disponible (F1 por conjunto: 95,8 / 95,9 / 79,5) | No disponible | Hugging Face |
| Kordon-0.6B-Full (misma familia) | 239M activos / 366-480 MiB | No disponible | 97,70% (BF16) / 97,28% (CPU Q8) | Apache 2.0 | Hugging Face |
| Kordon-MoE-GRPO (misma familia) | 50M activos / 1.016 MiB CPU Q4_0 | No disponible | 97,03% solo / 97,10% hibrido | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo cubre ruso e ingles; el rendimiento en otros idiomas no esta documentado.
- Es un modelo discriminativo de etiquetado de tokens: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La longitud de contexto no esta especificada en la informacion disponible; el procesamiento es por documento.
- Riesgo de fuga residual: entre 0,7% y 8,6% segun conjunto y variante; el FPR llega a 13,4% en RedMadRobot con Q4 CPU y a 12,5% en CastelStudio RU con BF16 GPU.
- La calibracion del CRF se limita a 6 parametros sobre `val_internal`; puede no generalizar a dominios muy distintos de los cuatro holdouts evaluados.
- El binario `pplxbin` es un formato propietario del motor `KordonCPU`; el despliegue en CPU requiere compilar el motor C++20 con AVX2, lo que excluye CPUs antiguas o ARM sin adaptacion.
- El modelo depende del encoder `perplexity-ai/pplx-embed-v2-late-0.6b`; su licencia y condiciones deben respetarse ademas de la Apache 2.0 de la cabeza.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de terceros sobre los resultados declarados por el autor.
- Posibles sesgos heredados del corpus `Kordon-Corpus-159K` y de los profesores de destilacion; no se documentan analisis de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Probe-12M
- Encoder base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Dataset: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Paper tecnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Version Markdown del paper: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.md
- Version LaTeX del paper: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.tex
- Bundle arXiv: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_arxiv_bundle.tar.gz
- Motor de inferencia: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/engine/pplx_engine.cpp
- Script de empaquetado: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/engine/pack_pplx.py
- Modelo hermano Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Modelo hermano Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Modelo hermano Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Profesor Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Profesor Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Winvestor: https://winvestor.ru/
