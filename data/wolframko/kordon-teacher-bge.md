# wolframko/Kordon-Teacher-BGE

## Resumen

Kordon-Teacher-BGE es un modelo de etiquetado de tokens (token classification) especializado en deteccion de informacion personal identificable (PII) y secretos, desarrollado por Roman Khomutov (Winvestor, DSTU) y Artem Parshin (DSTU) bajo el proyecto Kordon. Se construye sobre el encoder `BAAI/bge-m3` (568 millones de parametros, backbone XLM-RoBERTa con atencion completa y tokenizacion SentencePiece) al que se anade una cabeza BIOES-CRF para etiquetado de secuencias.

Su proposito dentro del proyecto es actuar como uno de los tres "teachers" del ensemble `Kordon-3Ens` (con peso `w=0.30`), sirviendo como referencia para destilar modelos mucho mas pequenos (entre 12 MB y ~1 GB) que puedan ejecutarse en CPU en menos de 30 ms por documento. El modelo aborda el problema de detectar PII y secretos en documentos en ruso e ingles con alta precision y baja tasa de fugas, un requisito critico para pipelines de produccion que procesan datos sensibles.

Es relevante ahora porque, evaluado de forma individual sobre cuatro holdouts publicos, alcanza un 97,90% de Macro AnyF1 y un 93,35% de StrictF1, con una tasa de fuga de solo 1,8% en el holdout CastelStudio RU y 0,7% en eGemma Secrets. Su licencia Apache-2.0 y el corpus de entrenamiento abierto (`Kordon-Corpus-159K`, 167.230 documentos) facilitan su reproduccion y auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (base `BAAI/bge-m3`) con cabeza BIOES-CRF |
| Parametros totales | 568 millones (encoder base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en precision completa; tamano de repo 1,1 GB) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 (modelo base `BAAI/bge-m3` bajo MIT) |
| Formato de pesos | No disponible (repo de 1,1 GB; no se indica formato GGUF ni safetensors explicitamente) |

## Arquitectura y entrenamiento

El modelo parte del encoder `BAAI/bge-m3`, un XLM-RoBERTa de 568 millones de parametros con self-attention completa y tokenizacion SentencePiece, y le anade una cabeza de etiquetado BIOES con capa CRF. La innovacion tecnica destacada es un kernel Triton fusionado que calcula la perdida y los gradientes de la CRF en complejidad `O(T·L)` (T tokens, L etiquetas), lo que reduce el coste de entrenamiento frente a una implementacion CRF ingenua.

El entrenamiento se realizo sobre el dataset `Kordon-Corpus-159K` (167.230 documentos en ruso e ingles, 18 clases de PII y secretos, 73 etiquetas BIOES, en formato Parquet), con split de 159.107 documentos de entrenamiento, 2.993 de validacion y 5.130 de test. La anotacion fue revisada por un modelo de lenguaje local para resolver anotaciones disputadas, y una auditoria encontro 0 duplicados exactos o casi duplicados entre entrenamiento y evaluacion. Al coexistir en el ensemble con otros teachers de backbone Qwen3.5 Hybrid, las predicciones se alinean por offset de caracteres antes de combinarse. No se documenta el uso de RLHF ni DPO en esta ficha.

## Capacidades

- Deteccion de PII y secretos en documentos en ruso e ingles mediante etiquetado de secuencias BIOES (73 etiquetas, 18 clases).
- Etiquetado de spans con fronteras y clase, medido por AnyF1 (solapamiento) y StrictF1 (fronteras y etiqueta exactas).
- Salida compatible con pipelines de `token-classification` de Hugging Face.
- Uso como teacher en destilacion y en ensembles de alineacion por offset de caracteres.
- Capacidad de servir como componente de referencia (`w=0.30`) en `Kordon-3Ens`.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Filtrado de PII en pipelines de ingesta de datos: el modelo etiqueta tokens sensibles en documentos rusos e ingleses antes de almacenarlos o entrenar con ellos, reduciendo el riesgo de fuga (1,8% de fuga en CastelStudio RU y 0,7% en eGemma Secrets sobre documentos sensibles).
- Deteccion de secretos en repositorios y logs: con su cabeza CRF sobre 73 etiquetas, permite marcar credenciales, claves y tokens en texto plano dentro de flujos de CI/CD o revision de codigo antes de publicar.
- Generacion de etiquetas para destilacion de modelos ligeros: al ser un teacher de `Kordon-3Ens`, se usa para producir pseudo-etiquetas de alta calidad que entrenen detectores de 12 MB a ~1 GB desplegables en CPU.
- Auditoria de conjuntos de datos anotados: comparar sus predicciones con anotaciones humanas para localizar anotaciones omitidas o erroneas (la metrica Leak mide la proporcion de documentos sensibles con al menos una anotacion perdida).
- Validacion de modelos de deteccion en produccion: su StrictF1 del 93,35% (exactitud de fronteras y etiqueta) permite usarlo como referencia de evaluacion frente a detectores mas rapidos.
- Conformidad en entornos regulados rusos e ingleses: el corpus y las evaluaciones cubren holdouts como RedMadRobot o Hivetrace, relevantes para empresas que procesan datos personales en ambos idiomas.
- Ensemble multi-arquitectura: combinado con los teachers Qwen3.5 Hybrid (`Kordon-Teacher-9B`, `w=0.45`), el ensemble alcanza un 98,40% de Macro AnyF1, con una mejora reportada de +14,8 pp en `GOV_ID` de RedMadRobot al incluir BGE.

## Benchmarks y rendimiento

Resultados individuales sobre los cuatro holdouts publicos (Macro AnyF1: 97,90%; StrictF1: 93,35%):

| Holdout | AnyF1 | Leak |
|---|---:|---:|
| CastelStudio RU | 99,3% | 1,8% |
| eGemma Secrets | 99,3% | 0,7% |
| Hivetrace | 98,1% | 2,7% |
| RedMadRobot | 94,9% | 5,1% |

Falsos positivos sobre documentos limpios: 0,0% en eGemma Secrets y 2,4% en Hivetrace. En el ensemble `Kordon-3Ens`, el Macro AnyF1 combinado es del 98,40%, y se reporta una ganancia de +14,8 pp en `GOV_ID` sobre RedMadRobot al incorporar BGE.

## Requisitos de hardware

- El repo de pesos pesa 1,1 GB (1.083 MB), coherente con un encoder de 568M de parametros en precision completa.
- Inferencia en GPU: un encoder de 568M se ejecuta con comodidad en GPUs de 16 GB o superiores; los datos concretos de VRAM no estan disponibles en la informacion proporcionada.
- Cabida en GPU consumer: previsiblemente si en tarjetas de 8-16 GB en precision completa, pero no se han publicado mediciones especificas de VRAM.
- Despliegue: el modelo expone el pipeline `token-classification` de Hugging Face; no se documentan opciones especificas (vLLM, llama.cpp, Ollama, TGI) para este teacher.
- Latencia y throughput: no disponibles para este modelo; las cifras publicadas de 22,3 ms y 2.023 tok/s corresponden a otros modelos del proyecto (Kordon-0.6B-Full y Kordon-Probe-12M), no a Kordon-Teacher-BGE.
- El ensemble del que forma parte esta orientado a despliegue en CPU, pero este teacher concreto es la referencia de mayor coste del conjunto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Macro AnyF1 (4 holdouts) | Licencia | Rol |
|---|---|---|---:|---|---|
| Kordon-Teacher-BGE | `BAAI/bge-m3` (XLM-R, 568M) + BIOES-CRF | 1.083 MB | 97,90% | Apache-2.0 | Teacher en `Kordon-3Ens` (`w=0.30`) |
| Kordon-Teacher-9B | `pplx-9b` Hybrid + LoRA `r=64` + BIOES-CRF | 307 MB adapter | 97,73% | No disponible | Teacher en `Kordon-3Ens` (`w=0.45`) |
| Kordon-0.6B-Full | Qwen3.5 Hybrid 12 capas + CRF | 239M activos; 480 MiB Q8 / 366 MiB Q4 | 97,70% BF16 / 97,28% CPU Q8 | No disponible | Estudiante desplegable en GPU o CPU |
| Kordon-Probe-12M | `pplx-0.6b` congelado + BiGRU 2 capas + CRF | 12,5 MB head; 372 MiB CPU Q4 | 97,80% BF16 / 97,55% CPU Q4 | No disponible | Detector CPU AVX2, 26,8-59,7 ms/doc |
| Kordon-MoE-GRPO | MoE disperso + GRPO documental | 50M activos; 1.016 MiB Q4_0 | 97,03% solo / 97,10% con regex | No disponible | Detector CPU (0 VRAM) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: el modelo es un etiquetador de secuencias, no generativo; su error principal es de clasificacion y segmentacion (falsos positivos y fugas), no de alucinacion textual.
- Limitaciones de idioma: soporta unicamente ruso e ingles; no esta entrenado ni evaluado en castellano.
- Rendimiento desigual entre corpora: 94,9% AnyF1 en RedMadRobot frente a 99,3% en CastelStudio RU o eGemma Secrets, lo que sugiere sensibilidad al dominio.
- Tasa de falsos positivos del 2,4% en documentos limpios de Hivetrace, relevante en entornos con alto volumen de documentos no sensibles.
- Longitud de contexto no documentada; el encoder XLM-RoBERTa de base impone un limite que no se explicita en la informacion disponible.
- Restricciones de licencia: Apache-2.0 exige conservar `LICENSE` y `NOTICE` en redistribuciones y derivados (seccion 4(d)). El modelo base `BAAI/bge-m3` es MIT.
- Uso en produccion: el modelo esta disenado como teacher de referencia y ensemble, no como detector de baja latencia; para despliegues en CPU el proyecto ofrece modelos estudiantes mas pequenos.
- Fuente de pesos: no se indica el formato exacto (safetensors, bin, etc.), por lo que conviene verificar la carga antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Dataset de entrenamiento: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Coleccion Kordon: https://huggingface.co/collections/wolframko/kordon-6b1957975888c954eca76f64
- Paper tecnico (PDF): https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Modelo relacionado Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Modelo relacionado Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Modelo relacionado Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Modelo relacionado Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Modelo relacionado Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Perfil del autor: https://huggingface.co/wolframko
- Perfil de colaborador: https://huggingface.co/apararti
- Organizacion Winvestor: https://winvestor.ru/
