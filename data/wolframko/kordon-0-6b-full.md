# wolframko/Kordon-0.6B-Full

## Resumen

Kordon-0.6B-Full es un modelo de deteccion de informacion personal identificable (PII) y secretos, especializado en etiquetado de secuencias (token classification con esquema BIOES), desarrollado por Roman Khomutov (Winvestor) y Artem Parshin (DSTU). Parte de `perplexity-ai/pplx-embed-v2-late-0.6b` como modelo base y ha sido sometido a un ajuste fino completo de sus 12 capas, combinando 6 capas GatedDeltaNet con 6 capas GQA (arquitectura hibrida Qwen3.5) y una capa CRF lineal sobre salidas BIOES. Cuenta con 239,3 millones de parametros no de embedding.

El modelo se ha destilado 1:1 de un ensamblado docente de 9B con tres arquitecturas (`Kordon-3Ens`) y esta disenado para servir como guardrail de privacidad en pipelines de produccion, tanto en GPU como en CPU sin VRAM mediante kernels AVX2. Su relevancia actual radica en que ofrece deteccion de PII en ruso e ingles con una latencia de 22,3 ms por documento en CPU (32 hilos) y un rendimiento cercano al de modelos mucho mayores: 97,70% Macro AnyF1 en BF16 calibrado y 97,28% en cuantizacion Q8_G128.

La familia Kordon incluye variantes como `Kordon-Probe-12M`, `Kordon-Shared128`, `Kordon-MoE-GRPO` y el corpus `Kordon-Corpus-159K`, lo que permite elegir el compromiso entre huella de memoria, latencia y precision segun el escenario de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: 12 capas (6 GatedDeltaNet + 6 GQA) + capa CRF lineal BIOES |
| Parametros totales | 239,3 M no de embedding (tamano de repo 1,9 GB en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_G128 (480 MiB), Q4_G128 (366 MiB) en formato `.pplxbin` para motor CPU AVX2 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pplxbin` (motor propio `KordonCPU`); pesos BF16 en el repo (1,9 GB) |
| Tarea | Token classification (NER / deteccion de PII y secretos, 73 etiquetas BIOES, 18 clases de PII) |
| Modelo base | perplexity-ai/pplx-embed-v2-late-0.6b |

## Arquitectura y entrenamiento

Kordon-0.6B-Full emplea una arquitectura hibrida bidireccional de 12 capas basada en Qwen3.5, con 6 capas GatedDeltaNet (atencion lineal con estado recurrente) y 6 capas GQA (Grouped Query Attention), rematada por una capa CRF lineal que modela transiciones entre etiquetas BIOES. Esta combinacion permite procesar secuencias completas de documento con coste O(T·L) y mantener coherencia en las etiquetas de entidades, algo critico en deteccion de PII donde las fronteras de las entidades importan.

El entrenamiento consistio en un ajuste fino completo (full fine-tuning) destilado 1:1 del ensamblado docente de 9B con tres arquitecturas (`Kordon-3Ens`, que combina `Kordon-Teacher-9B`, `Kordon-Teacher-BGE` y otros). El corpus de entrenamiento es `Kordon-Corpus-159K` (167.230 documentos en parquet, bilingue RU/EN, 18 clases de PII, 73 etiquetas BIOES, con protocolo estricto de cero fugas). No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; si se documenta que la variante `Kordon-MoE-GRPO` emplea GRPO a nivel de documento, pero no se indica que Kordon-0.6B-Full lo use. Una innovacion destacable es el uso de kernels AVX2 especificos para CPU y la calibracion post-entrenamiento de umbrales que reduce la tasa de falsos positivos en modo raw.

## Capacidades

- Deteccion de PII y secretos en texto en ruso e ingles con etiquetado BIOES de 73 etiquetas y 18 clases de PII.
- Clasificacion de entidades nombradas (NER) orientada a privacidad: nombres, direcciones, telefonos, correos, identificadores, credenciales, claves API y secretos.
- Modo calibrado que reduce la tasa de falsos positivos (1,38% Macro CleanFPR en modo raw BF16).
- Inferencia en GPU (BF16) y en CPU sin VRAM mediante motor `KordonCPU` con kernels AVX2.
- Cuantizacion Q8_G128 con perdida minima (-0,42 pp respecto a BF16) y Q4_G128 con mayor degradacion (-2,63 pp).
- Soporte de procesamiento a nivel de documento con CRF para coherencia de etiquetas.
- No dispone de generacion de texto, razonamiento generativo, tool calling, capacidades de agente ni vision: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso

- Guardrail de privacidad en pipelines de LLM: antes de enviar prompts a un modelo generativo, Kordon-0.6B-Full detecta y enmascara PII y secretos en la entrada, con 97,70% Macro AnyF1 en BF16 calibrado y 1,38% de falsos positivos en modo raw.
- Redaccion de documentos en atencion al cliente: el modelo etiqueta nombres, telefonos, direcciones y correos en transcripciones bilingues RU/EN para cumplir con normativas de proteccion de datos antes de almacenar o analizar.
- Escaneo de secretos en repositorios y logs: con 73 etiquetas BIOES y deteccion especifica de secretos (eGemma Secrets 98,6% con 0,0% FPR en Q8), se integra en hooks de pre-commit o en ingesta de logs para bloquear credenciales expuestas.
- Procesamiento en servidores sin GPU: el motor CPU AVX2 con Q8_G128 (480 MiB) procesa documentos en 22,3 ms a 32 hilos y 2.023 tok/s en 20 nucleos Broadwell, adecuado para entornos enterprise con CPU exclusivamente.
- Analisis de documentos legales y medicos: la capa CRF y el procesamiento a nivel de documento permiten extraer entidades sensibles en contratos o historiales con coherencia de fronteras, usando el modo calibrado para minimizar falsos positivos.
- Enriquecimiento de datasets para anonimizacion: el modelo puede etiquetar corpus RU/EN masivos antes de entrenar modelos generativos, aprovechando su throughput en CPU para lotes grandes sin coste de GPU.
- Filtrado en tiempo real de formularios y chats: con latencia de decenas de milisegundos en CPU, se puede desplegar como microservicio de token classification que valide entradas de usuario antes de persistirlas.

## Benchmarks y rendimiento

| Precision / Modo | Huella | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| BF16 GPU (raw) | 942 MB | 99,0 / 8,2 / 0,0 | 98,6 / 2,8 / 0,0 | 95,9 / 8,6 / 0,3 | 91,4 / 16,9 / 5,2 | 96,22% (1,38% FPR) |
| BF16 GPU (calibrado) | 942 MB | 99,7 / 0,5 / 5,0 | 98,6 / 2,1 / 0,0 | 97,6 / 4,0 / 1,6 | 94,9 / 6,1 / 8,6 | 97,70% (94,38% Strict) |
| Q8_G128 CPU (`KordonCPU`) | 480 MiB | 99,7 / 0,5 / 5,0 | 98,6 / 2,1 / 0,0 | 97,5 / 4,1 / 1,6 | 93,3 / 11,1 / 11,7 | 97,28% (-0,42 pp) |
| Q4_G128 CPU (`KordonCPU`) | 366 MiB | 98,1 / 11,4 / 12,5 | 98,3 / 2,8 / 0,0 | 94,8 / 9,8 / 2,9 | 89,1 / 22,3 / 11,3 | 95,07% (-2,63 pp) |

Los valores por dataset se presentan como tres cifras separadas por barras (presumiblemente precision/recall/FPR u otra metrica triple, no especificada en la informacion disponible). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, dado que el modelo es de token classification y no generativo.

Rendimiento de latencia en CPU (Q4_G128, `kordon_06b_full_q4.pplxbin`, 366 MiB): 22,3 ms a 32 hilos, 31,9 ms a 64 hilos y 63,3 ms a 128 hilos; 2.023 tok/s en 20 nucleos Broadwell.

## Requisitos de hardware

- GPU: BF16 requiere aproximadamente 942 MB de VRAM (pesos) mas overhead de activaciones; cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, etc.) con margen amplio.
- CPU: modo 0-VRAM con motor `KordonCPU` y kernels AVX2; Q8_G128 ocupa 480 MiB de RAM y Q4_G128 ocupa 366 MiB.
- GPUs recomendadas: A100, H100 o RTX 4090 para maximo throughput; cualquier GPU con al menos 2 GB de VRAM libre es suficiente para BF16.
- Despliegue: motor propio `KordonCPU` (AVX2) para CPU; en GPU se puede servir con frameworks estandar de transformers/token-classification (no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible).
- Latencia y throughput: 22,3 ms por documento a 32 hilos en CPU (Q4_G128); 2.023 tok/s en 20 nucleos Broadwell. No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura / Rol | Huella | Macro AnyF1 | Modo de servicio |
|---|---|---:|---:|---|
| Kordon-0.6B-Full | Full FT 12 capas Qwen3.5 Hybrid + CRF | 239M act. / 480 MiB Q8 / 366 MiB Q4 | 97,70% (BF16) / 97,28% (CPU Q8) | GPU / CPU AVX2 |
| Kordon-Probe-12M | Frozen pplx-0.6b + 2 capas BiGRU+CRF | 12,5 MB head / 372 MiB CPU Q4 | 97,80% (BF16) / 97,55% (CPU Q4) | GPU compartida / CPU 0-VRAM |
| Kordon-Shared128 | Frozen 128-d L2-norm late-int BiGRU+CRF | 3,9 MB head | 96,83% (0.6B) / 95,80% (9B zero-shot) | Head compartida 0.6B/9B |
| Kordon-MoE-GRPO | MoE disperso 50M activos + Doc-Level GRPO | 1.016 MiB CPU Q4_0 | 97,03% solo / 97,10% hibrido | CPU 0-VRAM |

Frente a `Kordon-Probe-12M`, Kordon-0.6B-Full ofrece un rendimiento ligeramente inferior en BF16 (97,70% frente a 97,80%) pero una latencia CPU mucho menor (22,3 ms frente a 26,8-59,7 ms) y mejor comportamiento en Q8 (97,28% frente a 97,55% en Q4 del Probe). Frente a `Kordon-MoE-GRPO`, el modelo denso obtiene mejor precision (97,70% frente a 97,03%) a cambio de una huella menor en Q8 (480 MiB frente a 1.016 MiB). No se dispone de comparativas con modelos externos de deteccion de PII en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no se ha validado en otros idiomas.
- La cuantizacion Q4_G128 degrada el rendimiento en 2,63 pp (95,07% Macro AnyF1); para produccion en 4 bits se recomienda `Kordon-Probe-12M Q4` (97,55%) en lugar de este modelo.
- El modo raw BF16 presenta 1,38% de Macro CleanFPR; es necesario aplicar la calibracion para reducir falsos positivos.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita el diseno de pipelines con documentos muy largos.
- Riesgo de alucinacion de entidades: como todo modelo de token classification, puede etiquetar falsos positivos en texto ambiguo o dominios no cubiertos por el corpus de entrenamiento.
- No es un modelo generativo: no puede explicar sus decisiones ni generar texto; solo emite etiquetas BIOES.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`perplexity-ai/pplx-embed-v2-late-0.6b`) puede tener condiciones propias que conviene revisar antes de desplegar en produccion.
- El formato `.pplxbin` es propietario del motor `KordonCPU`; la portabilidad a otros runtimes no esta documentada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Dataset: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Variante Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Variante Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Variante Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Variante Kordon-Teacher-9B: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Variante Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Paper tecnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Perfil del autor colaborador: https://huggingface.co/apararti
- Winvestor: https://winvestor.ru/
