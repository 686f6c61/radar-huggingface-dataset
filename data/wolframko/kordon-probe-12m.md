# wolframko/Kordon-Probe-12M

## Resumen

Kordon-Probe-12M es un modelo de etiquetado de tokens (token classification) especializado en la deteccion de datos personales (PII) y secretos tecnicos en ruso e ingles. Lo desarrolla Roman Khomutov (Winvestor, DSTU) junto a Artem Parshin (DSTU), dentro de proyectos de infraestructura de IA en produccion. El modelo resuelve el problema de identificar spans sensibles en texto para construir guardrails de privacidad, con un enfoque orientado a inferencia en CPU.

Tecnicamente es una sonda ligera: una cabeza de 12,5 MB formada por una BiGRU de dos capas y un decodificador BIOES-CRF que consume las representaciones de tokens de un encoder congelado, `perplexity-ai/pplx-embed-v2-late-0.6b`. El entrenamiento alinea las predicciones de tres modelos maestros con los tokens del estudiante mediante offsets de caracteres. El resultado es un sistema que alcanza 97,80% de Macro AnyF1 en BF16 sobre cuatro conjuntos de evaluacion publicos, con un footprint total de 372 MiB en la variante Q4 para CPU.

Su relevancia actual reside en la relacion rendimiento/tamano: iguala o supera a filtros de privacidad de 1,0 GiB como `openai/privacy-filter` y `apararti/opf-ru` con una fraccion del coste computacional, y ofrece un runtime C++ AVX2 propio (`KordonCPU`) con latencias de 27,2 ms a 32 tokens y 458,7 ms a 512 tokens en un Xeon E5-2696 v4 con 20 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado `pplx-embed-v2-late-0.6b` + cabeza BiGRU de 2 capas + CRF BIOES |
| Parametros totales | Cabeza de 12,5 MB; el encoder base es de 0,6B (congelado, no incluido en la cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el benchmark de latencia llega a 512 tokens) |
| Tipos de cuantizacion | BF16, Q4 (`Q4_G128`), Q8; binarios `.pplxbin` empaquetados |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `best.pt` (cabeza), `kordon_probe12m_q4.pplxbin` (372 MiB), `kordon_probe12m_q8.pplxbin` (487 MiB) |
| Pipeline | token-classification |
| Modelo base | perplexity-ai/pplx-embed-v2-late-0.6b |
| Dataset de entrenamiento | wolframko/Kordon-Corpus-159K |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es una sonda de clasificacion de secuencias sobre representaciones congeladas. El encoder `pplx-embed-v2-late-0.6b` no se ajusta: se usa como extractor de caracteristicas y sobre sus representaciones de token opera una BiGRU de dos capas seguida de una capa CRF con esquema de etiquetado BIOES. Esta combinacion permite modelar dependencias bidireccionales y restricciones de transicion entre etiquetas, lo que reduce predicciones invalidas como spans sin cierre.

Durante el entrenamiento, offsets de caracteres alinean las predicciones de tres modelos maestros (entre ellos `Kordon-Teacher-9B`, un `pplx-9b` hibrido con LoRA r=64 y CRF BIOES, y `Kordon-0.6B-Full`, un Qwen3.5 Hybrid de 12 capas con ajuste completo) con los tokens del estudiante. El decodificador incluye seis sesgos de transicion calibrados, registrados en `viterbi_calibration.json`, que se cargan en el runtime mediante `pplx_set_viterbi`. Sin esa inicializacion, el runtime devuelve la etiqueta de mayor puntuacion por token en lugar de aplicar la decodificacion Viterbi completa. El repo incluye ademas `pack_pplx.py`, que escribe el mapeo de etiquetas y los sesgos en los metadatos de los binarios.

## Capacidades

- Deteccion de PII en ruso e ingles: nombres, direcciones, identificadores y otros spans personales con etiquetado BIOES.
- Deteccion de secretos tecnicos: claves, tokens y credenciales en texto (evaluado en el holdout eGemma Secrets con F1 de 97,7 en BF16 y 98,3 en Q4).
- Etiquetado de tokens con limites exactos de span (StrictF1) y solapamiento parcial (AnyF1).
- Inferencia en CPU x86_64 con AVX2 mediante el runtime C++ `KordonCPU` incluido en el repositorio.
- Empaquetado autonomo de encoder, cabeza y metadatos del decodificador en un unico binario `.pplxbin`.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes: es un modelo de clasificacion, no un LLM generativo.

## Casos de uso

- Guardrails de privacidad en pipelines de texto: el modelo se coloca como filtro previo a sistemas que registran o reenvian texto de usuario, detectando spans de PII antes de que salgan del perimetro. Su footprint de 372 MiB en Q4 permite desplegarlo junto al servicio sin GPU dedicada.
- Redaccion automatica de documentos: los spans detectados con limites exactos (StrictF1) se sustituyen por marcadores antes de almacenar o compartir documentos, con tasas de fuga del 1,8% en CastelStudio RU y del 4,0% en RedMadRobot en BF16.
- Escaneo de secretos en repositorios y logs: el holdout eGemma Secrets muestra 0,0% de falsos positivos en documentos limpios y 0,7-1,4% de documentos sensibles con span perdido, lo que lo hace apto para revision de credenciales en texto tecnico en ruso e ingles.
- Procesamiento por lotes en servidores sin GPU: el benchmark de batch ocho reporta 26,8 ms/documento en Hivetrace y 59,7 ms/documento en RedMadRobot amortizados, adecuado para trabajos nocturnos de clasificacion de corpus.
- Cumplimiento normativo y auditoria de datos: la deteccion de PII en ruso e ingles encaja en flujos de revision de datos personales en organizaciones con documentacion bilingue, con la ventaja de licencia Apache 2.0 para integrarlo en productos propietarios.
- Servicio compartido en GPU: la variante BF16 con cabeza de 12,5 MB puede convivir con otros modelos en la misma GPU, reutilizando el encoder `pplx-0.6b` si ya esta cargado en el entorno.

## Benchmarks y rendimiento

Resultados sobre cuatro holdouts publicos (5.130 documentos). AnyF1 da credito por solapamiento de span; StrictF1 exige limites exactos y etiqueta correcta; Leak cuenta documentos sensibles con algun span anotado no detectado; CleanFPR cuenta documentos limpios con falso positivo.

| Variante | Footprint | CastelStudio RU (F1 / Leak / FPR) | eGemma Secrets (F1 / Leak / FPR) | Hivetrace (F1 / Leak / FPR) | RedMadRobot (F1 / Leak / FPR) | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| `openai/privacy-filter` (Q4) | 1,0 GiB | 96,0 / 5,5 / 52,5 | — | 94,5 / 8,4 / 5,3 | 78,7 / 34,4 / 22,1 | — |
| `apararti/opf-ru` (Q4) | 1,0 GiB | 95,8 / 4,1 / 85,0 | — | 95,9 / 5,9 / 4,0 | 79,5 / 30,8 / 31,3 | — |
| Kordon-Probe-12M (BF16 GPU) | 12,5 MB cabeza | 99,4 / 1,8 / 12,5 | 97,7 / 1,4 / 0,0 | 98,1 / 2,7 / 2,6 | 96,0 / 4,0 / 10,7 | 97,80% |
| Kordon-Probe-12M (`Q4_G128` CPU) | 372 MiB total | 99,7 / 1,8 / 2,5 | 98,3 / 0,7 / 0,0 | 97,6 / 4,0 / 2,1 | 94,6 / 8,6 / 13,4 | 97,55% |

En los tres holdouts compartidos por ambas lineas base externas, la media de AnyF1 es 97,30% para Probe Q4, 89,73% para OpenAI+regex y 90,40% para OPF-RU+regex. El maestro independiente de 9B obtuvo 97,73% de Macro AnyF1 y 94,88% de StrictF1, frente a 97,80% y 93,90% del Probe BF16. La latencia en CPU (Xeon E5-2696 v4, 20 hilos, mediana batch uno) es de 27,2 ms a 32 tokens, 98,8 ms a 128 y 458,7 ms a 512.

## Requisitos de hardware

- VRAM para la cabeza: 12,5 MB en BF16; el encoder `pplx-0.6b` congelado anade el grueso del consumo, no cuantificado en la informacion disponible.
- Inferencia en CPU: 372 MiB totales con `Q4_G128` y 487 MiB con Q8, incluyendo encoder, cabeza y metadatos.
- CPU recomendada: x86_64 con AVX2, FMA y F16C; el benchmark usa un Intel Xeon E5-2696 v4 con 20 hilos.
- GPU: no se especifican modelos concretos; la variante BF16 se evalua en GPU y la cabeza es lo bastante pequena para compartir GPU con otros modelos.
- Cabe en GPU de consumo: si, la cabeza de 12,5 MB es trivial; el requisito real lo marca el encoder de 0,6B, que en cuantizacion baja cabe en GPUs de consumo, aunque no se publican cifras concretas.
- Despliegue: runtime propio `KordonCPU` (C++20, AVX2, OpenMP, compilado con `g++ -O3 -std=c++20 -march=native -mavx2 -mfma -mf16c -fopenmp -shared -fPIC`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: batch ocho, 26,8 ms/documento en Hivetrace y 59,7 ms/documento en RedMadRobot; en el modelo hermano `Kordon-0.6B-Full` Q4 en CPU se reportan 22,3 ms a 32 tokens y 2.023 tokens/s a 128 tokens.

## Comparativa con modelos similares

| Modelo | Arquitectura | Footprint | Macro AnyF1 (4 holdouts) | Licencia | Notas |
|---|---|---:|---:|---|---|
| Kordon-Probe-12M | Encoder congelado + BiGRU + CRF | 12,5 MB cabeza / 372 MiB Q4 | 97,80% BF16 / 97,55% Q4 | Apache 2.0 | Runtime CPU AVX2 propio |
| `openai/privacy-filter` | No disponible | 1,0 GiB Q4 | No disponible (media 89,73% en 3 holdouts con regex) | No disponible | Baseline externo con regex |
| `apararti/opf-ru` | No disponible | 1,0 GiB Q4 | No disponible (media 90,40% en 3 holdouts con regex) | No disponible | Baseline externo con regex |
| Kordon-0.6B-Full | Qwen3.5 Hybrid 12 capas + CRF | 366 MiB Q4 / 480 MiB Q8 | 97,70% BF16 / 97,28% Q8 | No disponible | Mismo autor, ajuste completo |
| Kordon-Teacher-9B | pplx-9b Hybrid LoRA r=64 + CRF | 307 MB adaptador | 97,73% | No disponible | Maestro del que deriva la sonda |

## Limitaciones y advertencias

- Solo cubre ruso e ingles; no hay soporte documentado para otros idiomas.
- La cuantizacion Q4 degrada la deteccion: la proporcion de documentos sensibles con span perdido en RedMadRobot sube del 4,0% en BF16 al 8,6% en Q4, y el CleanFPR pasa de 10,7 a 13,4.
- El CleanFPR en CastelStudio RU es del 12,5% en BF16, notablemente mas alto que en Q4 (2,5%); conviene calibrar el umbral segun el dominio.
- El runtime `KordonCPU` exige inicializar la matriz de transicion y las puntuaciones de inicio/fin con `pplx_set_viterbi` antes de `pplx_forward_viterbi`; sin ello la decodificacion es por token y pierde las restricciones BIOES.
- El modelo no genera texto ni razona: cualquier uso fuera de etiquetado de spans requiere otro componente.
- No se documentan sesgos especificos, riesgos de alucinacion (no aplica a un clasificador) ni restricciones de uso comercial mas alla de la licencia Apache 2.0.
- La informacion sobre contexto maximo y requisitos de GPU para el encoder no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Probe-12M
- Encoder base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Dataset: wolframko/Kordon-Corpus-159K (referenciado en la model card)
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Paper completo EN (PDF): `./paper/kordon_paper.pdf` en el repositorio del modelo
- Paper completo RU (PDF): `./paper/kordon_paper_ru.pdf` en el repositorio del modelo
- Articulo HF: `./paper/kordon_hf_article.md` en el repositorio del modelo
- Fuente LaTeX: `./paper/kordon_paper.tex` en el repositorio del modelo
- Paper corto: `./paper/kordon_paper.md` en el repositorio del modelo
- Bundle arXiv: `./paper/kordon_arxiv_bundle.tar.gz` en el repositorio del modelo
- Runtime C++: `./engine/pplx_engine.cpp` y `./engine/pack_pplx.py` en el repositorio del modelo
- Winvestor: https://winvestor.ru/
- Perfil del coautor: https://huggingface.co/apararti
