# wolframko/Kordon-Probe-12M

## Resumen

Kordon-Probe-12M es una cabeza de etiquetado de secuencias (token classification) de 12,5 MB diseñada para detectar datos personales (PII) y secretos tecnicos en texto en ruso e ingles. La desarrolla Roman Khomutov (Winvestor, DSTU) junto a Artem Parshin (DSTU), y forma parte de la familia Kordon de modelos de guardrails y privacidad. El modelo no es un transformer completo: reutiliza las representaciones de tokens del encoder congelado `perplexity-ai/pplx-embed-v2-late-0.6b` y añade una BiGRU de dos capas con decodificador BIOES-CRF entrenada sobre el dataset `wolframko/Kordon-Corpus-159K`.

Su relevancia radica en la relacion rendimiento/tamano: con una cabeza de solo 12,5 MB (y un paquete CPU autonomo Q4 de 372 MiB que incluye el encoder) alcanza un 97,80 % de Macro AnyF1 en BF16 y un 97,55 % en Q4 sobre cuatro holdouts publicos de 5.130 documentos, superando a baselines de alrededor de 1 GiB como `openai/privacy-filter` y `apararti/opf-ru`. Puede ejecutarse en CPU x86_64 con AVX2 sin VRAM, lo que lo hace adecuado para filtros de privacidad en linea dentro de infraestructura de produccion.

Se distribuye bajo licencia Apache 2.0, con pesos en formato PyTorch (`best.pt`) para la cabeza y binarios propios `.pplxbin` para el despliegue autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder congelado `pplx-embed-v2-late-0.6b` + BiGRU de 2 capas + decodificador BIOES-CRF |
| Parametros totales | 12,5 MB de cabeza (parametros del encoder no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (latencia medida hasta 512 tokens) |
| Tipos de cuantizacion | BF16 (GPU), Q8 (`kordon_probe12m_q8.pplxbin`, 487 MiB), Q4_G128 (`kordon_probe12m_q4.pplxbin`, 372 MiB con encoder) |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `best.pt` (PyTorch) para la cabeza; `.pplxbin` (paquete autonomo con encoder, cabeza y metadatos del decodificador) |

## Arquitectura y entrenamiento

El modelo mantiene congelado el encoder `pplx-embed-v2-late-0.6b` y entrena una cabeza ligera compuesta por una BiGRU de dos capas y un decodificador CRF con esquema de etiquetado BIOES. El entrenamiento se realizo mediante destilacion desde tres profesores: como los profesores tokenizan el mismo texto de forma distinta, sus predicciones se alinearon a los tokens del estudiante por desplazamiento de caracteres. El dataset de entrenamiento es `wolframko/Kordon-Corpus-159K`.

Para el despliegue en CPU se compila `engine/pplx_engine.cpp` con OpenMP, AVX2, FMA y F16C, y se carga una matriz de transiciones BIOES con puntuaciones de inicio y fin mediante `pplx_set_viterbi` antes de llamar a `pplx_forward_viterbi`; si se omite ese paso, el runtime elige la etiqueta de mayor puntuacion de forma independiente por token (decodificacion greedy). La calibracion del decodificador se realizo sobre la particion de validacion interna, con los seis sesgos de transicion documentados en `viterbi_calibration.json`.

## Capacidades

- Deteccion de spans de datos personales (PII) en ruso e ingles: nombres, identificadores y entidades sensibles segun el esquema BIOES del corpus.
- Deteccion de secretos tecnicos (claves, tokens y credenciales) en texto.
- Reconocimiento de entidades nombradas (NER) mediante etiquetado por token con fronteras exactas.
- Funcion como filtro de privacidad y guardrail en pipelines de entrada y salida.
- Inferencia en CPU x86_64 con AVX2 sin uso de VRAM (0 VRAM en el paquete autonomo).
- Reutilizacion de las representaciones de tokens del encoder `pplx-0.6b` ya desplegado, cargando solo la cabeza de 12,5 MB.
- Decodificacion CRF con matriz BIOES configurable y sesgos de transicion calibrados.
- No dispone de generacion de texto, tool calling ni capacidades multimodales: es un modelo discriminativo de etiquetado de secuencias.

## Casos de uso

- Anonimizacion previa al envio a LLM: se ejecuta Kordon-Probe-12M sobre los prompts de usuario para localizar y enmascarar PII antes de reenviarlos a un modelo generativo, con coste de 0 VRAM si se usa el paquete Q4 en CPU.
- DLP en correo y mensajeria corporativa: el modelo marca documentos sensibles y alerta cuando detecta secretos tecnicos; en RedMadRobot Q4 la proporcion de documentos sensibles con algun span perdido es del 8,6 % frente al 4,0 % en BF16, dato relevante para dimensionar el umbral de revision humana.
- Guardrail en lineas de atencion al cliente: procesamiento de conversaciones multi-turno con latencia mediana de 27,2 ms para 32 tokens y 98,8 ms para 128 tokens en un Xeon E5-2696 v4 con 20 hilos, suficiente para filtrado en linea.
- Escaneo por lotes de repositorios y logs en busca de credenciales: el paquete autonomo de 372 MiB se integra en un contenedor CPU sin GPU y procesa documentos en lotes de ocho a 26,8–59,7 ms/documento.
- Redaccion de documentos antes de almacenarlos: los 12,5 MB de cabeza permiten compartir el encoder `pplx-0.6b` entre distintas tareas de embedding y solo añadir el detector de PII cuando se necesita.
- Cumplimiento normativo de datos en entornos rusos y angloparlantes: el modelo cubre ambos idiomas y se distribuye con licencia Apache 2.0, sin restricciones de uso comercial.
- Auditoria de conjuntos de datos de entrenamiento: clasificacion por token de corpus de 159K documentos para separar columnas textuales con PII en un paso de preprocesado.

## Benchmarks y rendimiento

Evaluacion sobre cuatro holdouts publicos (5.130 documentos). Cada columna muestra AnyF1 / Leak / CleanFPR en porcentaje; AnyF1 concede credito a spans solapados, Leak es la proporcion de documentos sensibles con al menos una anotacion perdida y CleanFPR la proporcion de documentos limpios con al menos una falsa alarma.

| Variante | Huella | CastelStudio RU (F1 / Leak / FPR) | eGemma Secrets (F1 / Leak / FPR) | Hivetrace (F1 / Leak / FPR) | RedMadRobot (F1 / Leak / FPR) | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| `openai/privacy-filter` (Q4) | 1,0 GiB | 96,0 / 5,5 / 52,5 | – | 94,5 / 8,4 / 5,3 | 78,7 / 34,4 / 22,1 | – |
| `apararti/opf-ru` (Q4) | 1,0 GiB | 95,8 / 4,1 / 85,0 | – | 95,9 / 5,9 / 4,0 | 79,5 / 30,8 / 31,3 | – |
| Kordon-Probe-12M (BF16 GPU) | Cabeza de 12,5 MB | 99,4 / 1,8 / 12,5 | 97,7 / 1,4 / 0,0 | 98,1 / 2,7 / 2,6 | 96,0 / 4,0 / 10,7 | 97,80 % |
| Kordon-Probe-12M (`Q4_G128` CPU) | 372 MiB total | 99,7 / 1,8 / 2,5 | 98,3 / 0,7 / 0,0 | 97,6 / 4,0 / 2,1 | 94,6 / 8,6 / 13,4 | 97,55 % |

Datos adicionales reportados:

| Metrica | Valor |
|---|---|
| StrictF1 BF16 Probe (4 holdouts) | 93,90 % |
| StrictF1 profesor 9B independiente | 94,88 % (Macro AnyF1 97,73 %) |
| Media AnyF1 en los tres holdouts comunes (Probe Q4) | 97,30 % |
| Media AnyF1 en los tres holdouts comunes (OpenAI+regex) | 89,73 % |
| Media AnyF1 en los tres holdouts comunes (OPF-RU+regex) | 90,40 % |
| Latencia CPU, documento de 32 tokens | 27,2 ms (mediana, Xeon E5-2696 v4, 20 hilos) |
| Latencia CPU, documento de 128 tokens | 98,8 ms |
| Latencia CPU, documento de 512 tokens | 458,7 ms |
| Rendimiento amortizado en lotes de 8 | 26,8 ms/doc (Hivetrace), 59,7 ms/doc (RedMadRobot) |

## Requisitos de hardware

- Reutilizando el encoder `pplx-0.6b` ya desplegado: basta con cargar 12,5 MB de cabeza, en GPU (BF16) o CPU.
- Paquete autonomo CPU: 372 MiB en `Q4_G128` y 487 MiB en Q8, con 0 VRAM.
- CPU requerida: x86_64 con AVX2, FMA y F16C (compilacion con `-mavx2 -mfma -mf16c -fopenmp`); no se documenta soporte para ARM ni para aceleradores sin AVX2.
- GPU: no se especifican modelos concretos; la variante BF16 se describe como "GPU de comparticion" y no se dan cifras de VRAM minimas.
- Latencia medida en un Intel Xeon E5-2696 v4 con 20 hilos: 27,2 ms (32 tokens), 98,8 ms (128 tokens) y 458,7 ms (512 tokens) en mediana por documento; 26,8–59,7 ms/documento en lotes de 8.
- Despliegue: runtime propio KordonCPU (`engine/pplx_engine.cpp` y `libpplx_cpu.so`) con llamadas `pplx_set_viterbi` y `pplx_forward_viterbi`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- No cabe en el flujo estandar de transformers sin el encoder `pplx-embed-v2-late-0.6b`; `best.pt` requiere cargar dicho encoder por separado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Macro AnyF1 (4 holdouts) | Despliegue |
|---|---|---|---|---|
| Kordon-Probe-12M | `pplx-0.6b` congelado, BiGRU de 2 capas + CRF | Cabeza de 12,5 MB; CPU Q4 de 372 MiB | 97,80 % BF16, 97,55 % CPU Q4 | GPU compartida o CPU AVX2 (0 VRAM) |
| Kordon-0.6B-Full | Qwen3.5 Hybrid de 12 capas afinado + CRF | 239M parametros activos; 480 MiB Q8, 366 MiB Q4 | 97,70 % BF16, 97,28 % CPU Q8 | GPU o CPU (Q4 en CPU: 22,3 ms a 32 tokens, 2.023 tok/s a 128 tokens) |
| Kordon-Shared128 | BiGRU y CRF sobre vectores de interaccion tardia L2-normalizados de 128 d | Cabeza de 3,9 MB | 96,83 % sobre 0.6B; 95,58 % sobre 9B con sesgos de origen; 95,80 % sobre 9B tras calibracion | Mismos pesos de cabeza para 0.6B y 9B |
| Kordon-MoE-GRPO | MoE disperso, 50M parametros activos, GRPO a nivel de documento | 1.016 MiB CPU `Q4_0` | 97,03 % solo; 97,10 % con regex | CPU (0 VRAM) |
| `openai/privacy-filter` | no disponible | 1,0 GiB en Q4 | 89,73 % medio en 3 holdouts comunes (con regex) | no disponible |
| `apararti/opf-ru` | no disponible | 1,0 GiB en Q4 | 90,40 % medio en 3 holdouts comunes (con regex) | no disponible |

## Limitaciones y advertencias

- Solo cubre ruso e ingles; no hay evaluacion ni declaracion de soporte para otros idiomas.
- La cuantizacion Q4 degrada el rendimiento a nivel de documento: en RedMadRobot la proporcion de documentos sensibles con algun span perdido sube del 4,0 % (BF16) al 8,6 % (Q4), y CleanFPR pasa de 10,7 % a 13,4 %.
- CleanFPR en BF16 sobre CastelStudio RU es del 12,5 %, lo que implica falsas alarmas en documentos limpios segun la politica de etiquetado del dataset.
- El modelo depende de un encoder externo congelado (`perplexity-ai/pplx-embed-v2-late-0.6b`) con su propia licencia y condiciones de uso, que deben verificarse antes de produccion.
- El runtime propio requiere compilar con AVX2/FMA/F16C y llamar a `pplx_set_viterbi` antes de la inferencia; omitir ese paso desactiva el CRF y reduce la coherencia de las etiquetas BIOES.
- El checkpoint y la calibracion del decodificador se seleccionaron sobre validacion interna, con solo cuatro holdouts publicos y 5.130 documentos; no se reportan resultados por dominio fuera de esos conjuntos.
- No se proporcionan datos sobre sesgos por genero, etnia u origen ni evaluaciones de robustez frente a texto ofuscado o adversarial.
- No se documenta la longitud maxima de entrada del encoder; las mediciones de latencia solo llegan a 512 tokens.
- El modelo no genera texto ni ejecuta acciones: sirve solo como clasificador auxiliar y no sustituye revision humana en decisiones sensibles.
- El repositorio es de 0,9 GB y tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de runtime propio no cuenta con integracion documentada en frameworks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Probe-12M
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Dataset: wolframko/Kordon-Corpus-159K (no se proporciona URL directa en la informacion disponible)
- Paper completo en ingles: `./paper/kordon_paper.pdf`
- Articulo completo en ruso: `./paper/kordon_paper_ru.pdf`
- Articulo en Hugging Face: `./paper/kordon_hf_article.md`
- Fuente LaTeX: `./paper/kordon_paper.tex`
- Version corta del paper: `./paper/kordon_paper.md`
- Paquete fuente arXiv: `./paper/kordon_arxiv_bundle.tar.gz`
- Script de empaquetado: `./engine/pack_pplx.py`
- Decodificador y API en C++: `./engine/pplx_engine.cpp`
- Calibracion del decodificador: `./viterbi_calibration.json`
- Resumen de evaluacion: `./eval_summary.json`
- Modelo relacionado Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Modelo relacionado Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Modelo relacionado Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Organizacion: https://winvestor.ru/
