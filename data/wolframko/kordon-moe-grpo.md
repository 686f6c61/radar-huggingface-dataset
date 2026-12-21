# wolframko/Kordon-MoE-GRPO

## Resumen

Kordon-MoE-GRPO es un modelo de deteccion de informacion personal identificable (PII) y secretos, disenado para etiquetado de tokens (NER) en documentos bilingues ruso/ingles. Lo desarrollan Roman Khomutov (Winvestor, DSTU) y Artem Parshin (DSTU) como parte de la familia Kordon, y se construye sobre la arquitectura de `openai/privacy-filter` mediante destilacion desde un ensamblaje de profesores de 9B y un ajuste posterior con GRPO a nivel de documento.

El modelo emplea una arquitectura MoE dispersa con aproximadamente 50 millones de parametros activos por token, lo que permite inferencia en CPU sin VRAM (binario Q4_0 de 1.016 MiB). Su relevancia radica en que reduce drasticamente los falsos positivos en documentos limpios (10-18x menos que lineas base open source) manteniendo un Macro AnyF1 del 97,03% en cuatro conjuntos de evaluacion publicos, con un coste computacional muy inferior al de LLMs de 35B en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa basada en `OpenAIPrivacyFilter` |
| Parametros totales | 1.399.512.505 |
| Parametros activos | ~50M por token |
| Longitud de contexto | no disponible (se evaluan documentos de 256-512 tokens) |
| Tipos de cuantizacion | Q4_0 (formato propietario `opfbin`), safetensors (BF16/FP) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, opfbin (Q4_0 para CPU) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE dispersa derivada de `openai/privacy-filter`, con unos 1.400M de parametros totales pero solo ~50M activos por token. El entrenamiento se divide en dos fases: una primera etapa de destilacion alineada por caracteres desde un ensamblaje de tres profesores de 9B (`Kordon-3Ens`), y una segunda etapa de GRPO a nivel de documento con G=16 trayectorias y β_KL=0,04, optimizando simultaneamente el recall de entidades sin fugas y la precision en documentos limpios (cero falsos positivos).

Incluye componentes auxiliares de calibracion Viterbi (`viterbi_biases.json`, `viterbi_calibration.json`) y un motor de inferencia propio en C++ con kernels AVX2 (`engine/opf_engine.cpp`) y empaquetador (`engine/pack_model.py`) para ejecucion en CPU. El corpus de entrenamiento es `wolframko/Kordon-Corpus-159K`, con 167.230 documentos en parquet, 18 clases de PII y 73 etiquetas BIOES.

## Capacidades

- Deteccion de PII y secretos en texto (token-classification / NER) con 18 clases de entidades y 73 etiquetas BIOES.
- Etiquetado bilingue ruso/ingles.
- Inferencia en CPU sin VRAM mediante el binario Q4_0 incluido.
- Modo hibrido con regex para mejorar el recall de entidades.
- Optimizado para documentos de 256-512 tokens con latencias de 139-289 ms en 20 hilos de CPU.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision: es un modelo discriminativo de etiquetado.

## Casos de uso

- Redaccion y anonimizacion de documentos antes de enviarlos a LLMs externos: el modelo marca PII y secretos en documentos de 256-512 tokens en menos de 300 ms en CPU, permitiendo pipelines de preprocesado sin GPU.
- Cumplimiento normativo (GDPR, proteccion de datos) en corpus empresariales: su baja tasa de falsos positivos en documentos limpios (0,0% CleanFPR en los holdouts CastelStudio RU y eGemma Secrets) reduce la carga de revision manual.
- Escaneo de repositorios y logs en busca de secretos y credenciales: el checkpoint `v5_precision` logra 96,4% de precision de consenso y 31 falsos positivos huerfanos frente a 522-552 de las lineas base open source.
- Procesamiento de atencion al cliente bilingue RU/EN: clasifica entidades en conversaciones y tickets sin depender de GPU, adecuado para despliegues on-premise.
- Moderacion de contenido en plataformas con requisitos de privacidad: al ejecutarse en CPU con 0 VRAM, puede integrarse en servidores sin aceleradores.
- Investigacion en destilacion y RL para NER: el modelo y su paper documentan la combinacion de destilacion desde ensamblajes de 9B y GRPO a nivel de documento, util como referencia reproducible.
- Clasificacion de entidades en lotes de documentos empresariales: el checkpoint `v5_precision` sirve cuando prima la precision (31 FP) y `v5.1` cuando prima el equilibrio F1 (97,03% Macro AnyF1).

## Benchmarks y rendimiento

Resultados publicados en la model card (Q4_0 en CPU):

| Checkpoint | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 | OrphFP empresarial (500 docs) |
|---|---|---|---|---|---|---|
| `openai/privacy-filter` | 96,0 / 5,5 / 52,5 | — | 94,5 / 8,4 / 5,3 | 78,7 / 34,4 / 22,1 | — | 522 |
| `Kordon-MoE-GRPO v5` (`v5_precision/`) | 99,2 / 4,5 / 7,5 | 96,6 / 4,2 / 1,3 | 98,5 / 1,7 / 1,3 | 93,3 / 5,7 / 17,6 | 96,90% (97,00 +R) | 31 (96,4% prec) |
| `Kordon-MoE-GRPO v5.1` (por defecto) | 99,2 / 3,2 / 0,0 | 98,0 / 2,1 / 0,0 | 97,8 / 3,0 / 1,9 | 93,1 / 7,5 / 16,5 | 97,03% (97,10 +R) | 56 (80,3% rec, 86,6% F1) |

El modelo reporta tambien 97,10% Macro AnyF1 con hibrido regex y 0,0% CleanFPR en CastelStudio RU y eGemma Secrets para `v5.1`. Comparado con un LLM de 35B en GPU (96,3% / 37 FP), el checkpoint `v5_precision` logra 96,4% / 31 FP con 0 VRAM.

## Requisitos de hardware

- VRAM: 0 VRAM en modo CPU con el binario Q4_0 (`opfbin`, 1.016 MiB); el checkpoint completo en safetensors ocupa ~5,0 GB de repositorio.
- GPU: no requiere GPU; puede ejecutarse en cualquier CPU x86 con AVX2.
- Cabe en CPU consumer sin problemas; no se especifican modelos de GPU concretos porque el diseno es CPU-first.
- Despliegue: motor propio `engine/opf_engine.cpp` (AVX2) y empaquetador `engine/pack_model.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `opfbin` es propietario).
- Latencia y throughput: 139-289 ms por documento de 256-512 tokens en 20 hilos de CPU; ~50M de pesos activos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Macro AnyF1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Kordon-MoE-GRPO` | 1.399M totales / ~50M activos | no disponible | 97,03% solo / 97,10% hibrido | Apache-2.0 | Hugging Face |
| `openai/privacy-filter` | no disponible | no disponible | linea base inferior en los holdouts (ver tabla) | Apache-2.0 | Hugging Face |
| `Kordon-Probe-12M` | 12,5 MB de cabeza + `pplx-0.6b` congelado | no disponible | 97,80% BF16 / 97,55% CPU Q4 | Apache-2.0 | Hugging Face |
| `Kordon-0.6B-Full` | 239M activos | no disponible | 97,70% BF16 / 97,28% CPU Q8 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no se documenta cobertura de otros idiomas.
- Es un modelo discriminativo de etiquetado: no genera texto ni soporta tool calling, agentes o vision.
- El formato Q4_0 propietario (`opfbin`) requiere el motor AVX2 incluido; no es directamente compatible con vLLM, llama.cpp u Ollama.
- La longitud de contexto no esta documentada; las evaluaciones se limitan a documentos de 256-512 tokens.
- Riesgo de sesgo y alucinacion en el sentido de etiquetas incorrectas: la model card no documenta analisis de sesgos por dominio ni por tipo de entidad.
- Aunque la licencia es Apache-2.0, la seccion 4(d) exige conservar `LICENSE` y `NOTICE` en redistribuciones y derivados, y se solicita atribucion a los autores en publicaciones.
- El checkpoint por defecto (`v5.1`) prioriza F1 (56 FP huerfanos) frente a `v5_precision` (31 FP), por lo que en entornos sensibles a falsos positivos conviene usar el segundo.
- Los resultados de benchmarks provienen de la model card del autor; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Coleccion Kordon: https://huggingface.co/collections/wolframko/kordon-6b1957975888c954eca76f64
- Dataset: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Paper tecnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Modelo base: https://huggingface.co/openai/privacy-filter
- Modelos de la familia: https://huggingface.co/wolframko/Kordon-Probe-12M, https://huggingface.co/wolframko/Kordon-0.6B-Full, https://huggingface.co/wolframko/Kordon-Shared128, https://huggingface.co/wolframko/Kordon-Teacher-9B, https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Perfil del autor: https://huggingface.co/wolframko, https://huggingface.co/apararti
- Winvestor: https://winvestor.ru/
