# wolframko/Kordon-MoE-GRPO

## Resumen

Kordon-MoE-GRPO es un modelo de deteccion de informacion personal identificable (PII) y secretos, disenado como un detector de entidades token-classification. Lo desarrollan Roman Khomutov (Winvestor) y Artem Parshin (DSTU) dentro de la familia Kordon, y se construye sobre la arquitectura `openai/privacy-filter` mediante destilacion desde un ensemble de profesores de 9B (Kordon-3Ens) y un posterior ajuste con GRPO a nivel de documento. El modelo resuelve el problema de detectar PII y secretos en documentos bilingues ruso/ingles con muy bajo coste de inferencia, pensado para despliegue en CPU sin VRAM.

Tecnicamente es un MoE disperso con unos 1.400 millones de parametros totales y aproximadamente 50 millones de parametros activos por token, lo que le permite procesar documentos de 256 a 512 tokens en 139-289 ms sobre 20 hilos de CPU. Su relevancia actual radica en que ofrece cifras competitivas frente a LLMs mucho mayores (se compara con un LLM de 35B en GPU) usando 0 VRAM, lo que lo hace atractivo para pipelines de privacidad en produccion con restricciones de hardware.

La licencia es Apache 2.0, los pesos estan en safetensors (mas un binario Q4_0 para CPU) y el modelo soporta ruso e ingles. El checkpoint por defecto es la version v5.1, con una variante `v5_precision` orientada a maxima precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso sobre arquitectura `OpenAIPrivacyFilter`, con decodificacion Viterbi/BIOES-CRF |
| Parametros totales | 1.399.512.505 (~1,4B) |
| Parametros activos | ~50M por token |
| Longitud de contexto | no disponible (se evaluan documentos de 256-512 tokens) |
| Tipos de cuantizacion | Q4_0 (binario CPU incluido); safetensors en precision completa |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; binario propietario `.opfbin` (Q4_0) para motor CPU AVX2 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura `openai/privacy-filter` y la convierte en un MoE disperso con unos 50M de parametros activos por token. El entrenamiento se realiza en dos etapas: una primera etapa de destilacion alineada a nivel de caracter desde un ensemble de tres arquitecturas de 9B (Kordon-3Ens), y una segunda etapa de GRPO a nivel de documento con G=16 trayectorias y β_KL=0.04, optimizando simultaneamente el recall de entidades sin fugas (zero-leakage) y la precision en documentos limpios (zero-FP). La decodificacion usa sesgos y calibracion Viterbi (`viterbi_biases.json`, `viterbi_calibration.json`) sobre etiquetado BIOES.

El corpus de entrenamiento es el dataset propio `wolframko/Kordon-Corpus-159K` (167.230 documentos Parquet, bilingue RU/EN, 18 clases de PII y 73 etiquetas BIOES, protocolo estricto de cero fugas). El modelo incluye un motor de inferencia CPU AVX2 (`engine/opf_engine.cpp`) y un empaquetador (`engine/pack_model.py`).

## Capacidades

- Deteccion de PII en texto: identificacion de entidades personales (nombres, direcciones, documentos de identidad, etc.) en 18 clases.
- Deteccion de secretos (secrets-detection): credenciales, claves y tokens en documentos.
- Clasificacion de entidades tipo NER con etiquetado BIOES y decodificacion CRF/Viterbi.
- Procesamiento bilingue ruso/ingles.
- Inferencia en CPU sin VRAM (0 VRAM), con binario Q4_0 listo para usar.
- Modo de alta precision (`v5_precision`) orientado a minimizar falsos positivos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes; es un modelo de token-classification.

## Casos de uso

- Redaccion de PII en pipelines de datos: el modelo detecta entidades sensibles antes de almacenar o compartir documentos, con 0 VRAM y latencia de 139-289 ms por documento de 256-512 tokens.
- Cumplimiento normativo (RGPD y similares): clasificacion automatica de documentos para auditar exposicion de datos personales en corpus bilingues RU/EN.
- Deteccion de secretos en repositorios y logs: identificacion de credenciales y claves embebidas en texto antes de commit o publicacion.
- Anonimizacion masiva en servidores sin GPU: el binario Q4_0 de 1.016 MiB permite desplegar en CPU con AVX2 y 20 hilos, reduciendo coste de infraestructura.
- Filtrado previo en pipelines de LLM: eliminar PII de prompts y documentos de contexto antes de enviarlos a modelos generativos en la nube.
- Etiquetado y curacion de datasets: uso como anotador automatico de entidades PII para construir o validar corpus de entrenamiento.
- Modo de alta precision para entornos empresariales: el checkpoint `v5_precision` reduce falsos positivos huérfanos (31 FP en 500 documentos) alli donde la precision es critica.

## Benchmarks y rendimiento

Resultados publicados por el autor (Q4_0 en CPU), con formato Recall / FPR / F1 por holdout:

| Checkpoint (Q4_0 CPU) | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 | OrphFP empresarial (500 docs) |
|---|---|---|---|---|---|---|
| `openai/privacy-filter` | 96.0 / 5.5 / 52.5 | — | 94.5 / 8.4 / 5.3 | 78.7 / 34.4 / 22.1 | — | 522 |
| `Kordon-MoE-GRPO v5` (`v5_precision/`) | 99.2 / 4.5 / 7.5 | 96.6 / 4.2 / 1.3 | 98.5 / 1.7 / 1.3 | 93.3 / 5.7 / 17.6 | 96.90% (97.00 +R) | 31 (96.4% precision) |
| `Kordon-MoE-GRPO v5.1` (por defecto) | 99.2 / 3.2 / 0.0 | 98.0 / 2.1 / 0.0 | 97.8 / 3.0 / 1.9 | 93.1 / 7.5 / 16.5 | 97.03% (97.10 +R) | 56 (80.3% recall, 86.6% F1) |

Rendimiento de inferencia: 139-289 ms para documentos de 256-512 tokens en 20 hilos de CPU; el binario Q4_0 ocupa 1.016 MiB.

## Requisitos de hardware

- VRAM estimada: 0 VRAM en modo CPU Q4_0; el binario pesa 1.016 MiB.
- GPU: no requerida para el modo CPU; el checkpoint safetensors puede cargarse en GPU si se desea.
- Cabe en CPU consumer con AVX2; se recomiendan al menos 20 hilos para las latencias publicadas.
- Opciones de despliegue: motor CPU AVX2 propio (`engine/opf_engine.cpp`), binario Q4_0 `.opfbin`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: 139-289 ms por documento de 256-512 tokens en 20 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro AnyF1 | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kordon-MoE-GRPO v5.1 | ~1,4B totales / ~50M activos | no disponible | 97.03% | Apache 2.0 | CPU 0 VRAM |
| `openai/privacy-filter` (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Kordon-Probe-12M | 12M (cabeza) sobre pplx-0.6b | no disponible | 97.80% (BF16) | no disponible | CPU AVX2 / GPU compartida |
| Kordon-0.6B-Full | 239M activos | no disponible | 97.70% (BF16) | no disponible | GPU / CPU rapida |

## Limitaciones y advertencias

- Solo soporta ruso e ingles; otros idiomas no estan cubiertos.
- Es un modelo de token-classification, no generativo: no responde preguntas ni genera texto.
- Las cifras de rendimiento provienen del autor y de holdouts propios; no hay validacion independiente publicada.
- El modo `v5.1` por defecto prioriza recall (80.3% en el benchmark empresarial) y puede generar mas falsos positivos que `v5_precision`.
- El despliegue optimizado depende de un motor CPU propietario (`.opfbin` + AVX2); la portabilidad a otros runtimes no esta documentada.
- Riesgo de fuga de entidades en dominios no representados en el corpus de entrenamiento (RU/EN, 18 clases PII).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base `openai/privacy-filter`.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Dataset: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Modelo base: https://huggingface.co/openai/privacy-filter
- Paper tecnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Winvestor: https://winvestor.ru/
- Perfil del coautor: https://huggingface.co/apararti
