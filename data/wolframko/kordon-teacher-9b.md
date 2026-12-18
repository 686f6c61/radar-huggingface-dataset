# wolframko/Kordon-Teacher-9B

## Resumen

Kordon-Teacher-9B es un adaptador LoRA de rango 64 (307 MB) con una cabeza CRF BIOES fusionada en Triton, entrenado sobre el modelo base `perplexity-ai/pplx-embed-v2-late-9b` para la deteccion de informacion personal identificable (PII) y secretos en texto bilingue ruso/ingles. Lo desarrollan Roman Khomutov (Winvestor, DSTU) y Artem Parshin (DSTU) como parte de la familia de modelos Kordon, orientada a deteccion de PII en entornos de produccion.

El modelo actua como "teacher" principal (peso 0.45) dentro del ensemble de tres arquitecturas Kordon-3Ens, que combina este modelo con Kordon-Teacher-BGE (peso 0.30) y Kordon-0.6B-Base (peso 0.25) para alcanzar un 98.40% de Macro AnyF1 y un 95.53% de StrictF1. Su relevancia radica en que demuestra que un adaptador LoRA de 307 MB sobre un modelo de 9B puede lograr deteccion de PII con muy baja tasa de falsos positivos (1.90% Macro CleanFPR) y un 100% de AnyF1 en el conjunto CastelStudio RU, lo que lo hace util como componente de destilacion hacia modelos mucho mas pequenos (12M-0.6B) desplegables en CPU.

La tarea es `token-classification` con 18 clases de PII y 73 etiquetas BIOES, sobre un corpus bilingue de 167.230 documentos (Kordon-Corpus-159K). El modelo no es un generador de texto: es un detector de entidades entrenado especificamente para reconocer datos personales y secretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA r=64 sobre `perplexity-ai/pplx-embed-v2-late-9b` (hibrida, tag `qwen3.5`) + cabeza BIOES-CRF fusionada en Triton |
| Parametros totales | No disponible (modelo base 9B; adaptador LoRA de 307 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en precision de entrenamiento; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA (safetensors, 307 MB) + cabeza CRF; requiere el modelo base `perplexity-ai/pplx-embed-v2-late-9b` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 (307 MB) acoplado a `perplexity-ai/pplx-embed-v2-late-9b`, un modelo base de 9B de arquitectura hibrida etiquetado como `qwen3.5`. Sobre las representaciones del modelo base se anade una cabeza CRF BIOES con complejidad `O(T·L)` fusionada en kernels Triton, que modela las transiciones entre etiquetas BIOES para la extraccion de entidades. El pipeline completo es de token-classification, no de generacion.

El entrenamiento se realizo sobre `Kordon-Corpus-159K`, un corpus bilingue RU/EN de 167.230 documentos (formato Parquet) con 18 clases de PII y 73 etiquetas BIOES, curado mediante un protocolo de "LLM-healing" y validacion de cero fugas (strict 0-leakage). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO. La innovacion tecnica destacable es la combinacion de LoRA de bajo rango con una cabeza CRF fusionada en Triton, que permite servir el modelo como teacher de un ensemble sin necesidad de reentrenar el backbone completo.

## Capacidades

- Deteccion de PII en texto bilingue ruso/ingles: 18 clases de entidades y 73 etiquetas BIOES.
- Deteccion de secretos (secrets-detection) ademas de datos personales.
- Clasificacion a nivel de token con modelado de transiciones BIOES mediante CRF.
- Capacidad de recuperacion semantica standalone: 97% de recall en nombres de persona rusos aislados (`PERSON_PARTIAL`) en el conjunto RedMadRobot.
- Baja tasa de falsos positivos en texto limpio: 1.90% Macro CleanFPR en cuatro holdouts no vistos.
- Actua como teacher en un ensemble de tres arquitecturas (peso 0.45) para destilacion hacia modelos mas pequenos.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Redaccion y anonimizacion de documentos en produccion: el modelo identifica entidades PII (nombres, direcciones, identificadores) en textos RU/EN para enmascararlas antes de almacenar o compartir, con una tasa de falsos positivos del 1.90% que reduce el ruido en revisiones manuales.
- Cumplimiento normativo y auditoria de datos: integrado en pipelines de ingesta para detectar y etiquetar PII en logs, correos y registros antes de que entren en sistemas de analitica, aprovechando su cobertura de 18 clases y su bajo CleanFPR.
- Deteccion de fugas de secretos en repositorios y canales corporativos: la capacidad de secrets-detection permite escanear codigo, tickets y mensajes en busca de credenciales o tokens expuestos.
- Generacion de datos etiquetados para destilacion: al ser el teacher principal del ensemble Kordon-3Ens, sus predicciones se usan para entrenar detectores mucho mas pequenos (Kordon-Probe-12M, Kordon-0.6B-Full) desplegables en CPU con latencias de 22-60 ms.
- Filtrado de datasets para entrenamiento de LLM: eliminar documentos con PII de corpus web o internos antes de usarlos en entrenamiento, con el objetivo de reducir riesgos de memorizacion de datos personales.
- Enrutamiento y moderacion en plataformas multilingues RU/EN: clasificar mensajes entrantes para decidir si requieren tratamiento especial (redaccion, bloqueo o revision humana) en funcion de las entidades detectadas.
- Analisis forense y de incidentes: localizar rapidamente identificadores personales y secretos en volcados de texto durante investigaciones de seguridad.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Macro AnyF1 (4 holdouts) | 97.73% |
| CastelStudio RU AnyF1 | 100.0% |
| CastelStudio RU Leak | 0.0% |
| CastelStudio RU CleanFPR | 0.0% |
| Macro CleanFPR (4 holdouts) | 1.90% |
| CleanFPR eGemma | 0.0% |
| CleanFPR Hivetrace | 0.3% |
| CleanFPR RedMadRobot | 7.3% |
| Recall PERSON_PARTIAL (RedMadRobot) | 97% |
| Kordon-3Ens Macro AnyF1 | 98.40% |
| Kordon-3Ens StrictF1 | 95.53% |

Los cuatro holdouts no vistos son CastelStudio RU, eGemma, Hivetrace y RedMadRobot. No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) porque el modelo es un detector de entidades y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 307 MB; el modelo base de 9B requiere aproximadamente 18 GB en BF16, unos 10 GB en FP8/INT8 y unos 5-6 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el modelo base en BF16 o cuantizado. El adaptador en si es ligero pero no funciona sin el backbone.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con el modelo base en BF16; en GPUs de 12-16 GB sera necesario cuantizar el backbone a 8 o 4 bits.
- Opciones de despliegue: vLLM o TGI no aplican directamente porque la tarea es token-classification; el despliegue tipico seria con PyTorch/Transformers cargando el backbone y el adaptador LoRA mas la cabeza CRF, o mediante un servidor de inferencia custom con los kernels Triton. No se documenta soporte de llama.cpp ni Ollama para este adaptador.
- Latencia y throughput estimados: no disponibles para este modelo concreto. Como referencia de la familia, los modelos destilados alcanzan 22-60 ms por documento en CPU; el teacher de 9B requiere GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura / rol | Tamano | Macro AnyF1 (4 holdouts) | Licencia |
|---|---|---:|---:|---|
| Kordon-Teacher-9B | LoRA r=64 sobre pplx-9b + BIOES-CRF | 307 MB adaptador | 97.73% | Apache 2.0 |
| Kordon-Teacher-BGE | BAAI/bge-m3 (XLM-R, 568M) + BIOES-CRF | 1.083 MB | 97.90% | Apache 2.0 |
| Kordon-0.6B-Full | Qwen3.5 Hybrid 12 capas + CRF | 239M activos / 366-480 MiB cuantizado | 97.70% (BF16) / 97.28% (CPU Q8) | Apache 2.0 |
| Kordon-Probe-12M | pplx-0.6b congelado + BiGRU+CRF | 12.5 MB cabeza | 97.80% (BF16) / 97.55% (CPU Q4) | Apache 2.0 |

El Teacher-9B obtiene un AnyF1 ligeramente inferior al Teacher-BGE (97.73% frente a 97.90%) pero destaca en el holdout CastelStudio RU (100.0% AnyF1 y 0.0% CleanFPR) y en el recall de nombres rusos aislados (97%). Su ventaja competitiva no es el rendimiento aislado, sino su papel como miembro del ensemble y como fuente de destilacion hacia modelos desplegables en CPU.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a ruso e ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea pobre.
- Riesgo de alucinacion: al ser un clasificador de tokens, no genera texto, pero puede producir falsos positivos en entidades ambiguas; el CleanFPR en RedMadRobot alcanza el 7.3%, notablemente superior al de los otros holdouts.
- Limitaciones de contexto o idioma: la longitud maxima de contexto no esta documentada; el modelo solo cubre ru/en y 18 clases de PII definidas en el corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `perplexity-ai/pplx-embed-v2-late-9b` tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de produccion: el adaptador requiere cargar el backbone de 9B, por lo que no es apto para entornos sin GPU; para despliegue en CPU deben usarse los modelos destilados de la familia.
- El modelo esta disenado como componente de un ensemble; su uso aislado puede no alcanzar el rendimiento del Kordon-3Ens (98.40% Macro AnyF1).
- No se documentan tasas de error por clase ni evaluacion en dominios distintos a los cuatro holdouts citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
- Dataset Kordon-Corpus-159K: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Paper tecnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Winvestor: https://winvestor.ru/
- Perfil del coautor: https://huggingface.co/apararti
