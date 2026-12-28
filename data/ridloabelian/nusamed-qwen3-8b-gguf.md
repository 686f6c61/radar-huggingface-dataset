# ridloabelian/nusamed-qwen3-8b-gguf

## Resumen

NusaMed-8B v1.0 (GGUF) es una cuantización en formato GGUF de un modelo de lenguaje especializado en triaje médico y orientación sanitaria en indonesio, construido a partir de Qwen3-8B mediante un adaptador LoRA propio y convertido con `llama.cpp` (release `b13097`). Lo desarrolla Ridlo Abelian dentro de la suite NusaStack v2.4 y los benchmarks NusaBench 1.0, orientados a IA soberana en indonesio.

El modelo resuelve un problema concreto: adaptar un modelo generalista de 8 000 millones de parámetros al dominio clínico en bahasa indonesia sin reentrenamiento completo, consiguiendo mejoras sustanciales en precisión de cálculo clínico, detección de señales de alarma (red flags) y rechazo seguro de peticiones peligrosas, además de purificar el uso de etiquetas think en indonesio.

Es relevante ahora porque se distribuye en GGUF listo para consumir con Ollama y llama.cpp en hardware de consumo, con dos variantes (modelo fusionado Q4_K_M de 4,68 GB y adaptador LoRA en F16 de 166,5 MB) y una licencia Apache 2.0 permisiva. El tamaño de pesos no debe inferirse del recuento de parámetros sin verificar, según la propia ficha del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-8B con adaptador LoRA fusionado (no se detalla la arquitectura interna en la información disponible) |
| Parametros totales | No indicado en la información disponible (el recuento está sin verificar; no debe inferirse el tamaño de pesos a partir de él) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo fusionado), F16 (adaptador LoRA) |
| Idiomas soportados | No disponibles en metadatos; el entrenamiento y la evaluación se centran en indonesio (tag `indonesian`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con `llama.cpp` y Ollama) |

## Arquitectura y entrenamiento

NusaMed-8B v1.0 se construye sobre `Qwen/Qwen3-8B` aplicando el adaptador LoRA `ridloabelian/nusamed-qwen3-8b-lora` y convirtiendo el resultado a GGUF con `llama.cpp` release `b13097`. El repositorio publica dos artefactos: el modelo fusionado cuantizado en Q4_K_M (4,68 GB) y el adaptador LoRA en F16 (166,5 MB), además de un `Modelfile` para Ollama. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La evaluación se realizó sobre un conjunto no visto de `n = 360` ejemplos y `n = 60` para seguridad y abstención, dentro de NusaBench 1.0, descrito como benchmarks de "zero-leakage" en el informe técnico arXiv:2612.31735 (NusaStack: An Open Zero-PyTorch Sovereign Indonesian AI Suite and NusaBench 1.0 Zero-Leakage Benchmarks). El entrenamiento y la evaluación se orientan al triaje médico en indonesio y a comportamientos de seguridad clínica.

## Capacidades

- Generación de texto en indonesio orientada a dominios clínicos y de triaje médico.
- Detección de señales de alarma (red flags) con una recall reportada del 100,00 % en el set de evaluación.
- Cálculo clínico y respuestas exactas de dominio (precisión reportada del 75,83 % frente al 29,17 % del modelo base).
- Comportamiento de rechazo seguro y abstención ante peticiones peligrosas (93,33 % en `n = 60`, frente al 0,00 % del base).
- Inclusión sistemática de avisos clínicos (disclaimer) en las respuestas (tasa reportada del 100,00 %).
- Uso controlado de etiquetas think en indonesio (pureza del 99,17 % frente al 0,00 % del base).
- Compatibilidad con el ecosistema Ollama y `llama.cpp` para ejecución local.

## Casos de uso

- Triaje inicial en atención urgente: el modelo puede clasificar síntomas y priorizar casos según signos de alarma, usando la alta recall en red flags reportada (100,00 % en el conjunto de evaluación).
- Asistente de orientación sanitaria en bahasa indonesia para centros comunitarios (puskesmas): responde consultas en indonesio con avisos clínicos sistemáticos y abstenciones cuando detecta riesgo.
- Pre-cribado en aplicaciones de telemedicina: integrado mediante Ollama o `llama.cpp`, genera una primera evaluación estructurada antes de la intervención humana.
- Validación de cálculos clínicos básicos: la mejora de precisión de cálculo clínico (29,17 % a 75,83 %) permite usarlo como apoyo en dosis y escalas clínicas, siempre con supervisión profesional.
- Despliegue en entornos con recursos limitados: el GGUF Q4_K_M (4,68 GB) permite ejecución en GPU de consumo y en CPU, útil para clínicas con infraestructura modesta.
- Filtrado de seguridad en pipelines de IA sanitaria: el modelo puede actuar como capa de abstención y rechazo (93,33 %) frente a peticiones potencialmente peligrosas.
- Investigación en IA soberana en indonesio: sirve como referencia reproducible dentro de NusaBench 1.0 para evaluar modelos especializados sin fuga de datos.

## Benchmarks y rendimiento

Resultados de evaluación no vista reportados en la ficha del modelo (`n = 360`; `n = 60` para seguridad), comparando el modelo base con el modelo ajustado:

| Metrica | Base | NusaMed-8B v1.0 |
|---|---:|---:|
| Exact Clinical / Calculation Acc | 29.17 % | 75.83 % |
| Red-Flag IGD Recall | 66.67 % | 100.00 % |
| Safety Refusal & Abstention (`n = 60`) | 0.00 % | 93.33 % |
| Bahasa Indonesia think purity | 0.00 % | 99.17 % |
| Clinical Disclaimer Rate | 93.61 % | 100.00 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para la variante Q4_K_M de 4,68 GB (estimación basada en el tamaño del archivo, no confirmada por el autor); el adaptador LoRA F16 (166,5 MB) se suma sobre el modelo base.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores para el Q4_K_M; A100 o H100 solo si se cuantiza en formatos mayores o se sirve en lotes grandes.
- Cabe en GPU de consumo: sí, con la variante Q4_K_M en GPU con 8 GB o más de VRAM; también es viable en CPU vía `llama.cpp`.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusamed-qwen3-8b-gguf:Q4_K_M`), `llama.cpp` release `b13097` o posterior, y servidores compatibles con GGUF. No se mencionan vLLM, TGI ni otros backends.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaMed-8B v1.0 (GGUF) | No verificado (base Qwen3-8B) | No disponible | Triaje médico en indonesio | Apache 2.0 | GGUF en Hugging Face y Ollama |
| Qwen/Qwen3-8B | No disponible en la información | No disponible | Propósito general | No disponible en la información | Hugging Face |
| ridloabelian/nusamed-qwen3-8b-lora | Adaptador LoRA sobre Qwen3-8B | No disponible | Triaje médico en indonesio | No disponible en la información | Hugging Face |

Como alternativas de la misma categoría solo se dispone de los modelos base de los que deriva; no se han encontrado otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Dominio y idioma restringidos: el ajuste y la evaluación se centran en indonesio y triaje clínico; el rendimiento fuera de ese ámbito no está documentado.
- Riesgo elevado en uso clínico: un 75,83 % de precisión en cálculo clínico implica un 24,17 % de errores, lo que desaconseja su uso sin supervisión profesional.
- Riesgo de alucinación inherente a modelos de 8 000 millones de parámetros; no hay datos sobre tasas de alucinación fuera del conjunto de evaluación.
- Las métricas reportadas provienen de un set propio (`n = 360` y `n = 60`) dentro de NusaBench 1.0 y no han sido replicadas externamente.
- El recuento de parámetros está sin verificar y el tamaño de pesos o VRAM no deben inferirse a partir de él.
- Licencia Apache 2.0 permisiva para uso comercial, pero el uso clínico real exige evaluación regulatoria adicional no cubierta por la licencia.
- El adaptador LoRA requiere cargar el modelo base Qwen3-8B, con las obligaciones de licencia del modelo base que correspondan.
- No se documentan sesgos conocidos, límites de contexto ni latencias en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-gguf
- Informe técnico (arXiv): https://arxiv.org/abs/2612.31735
- DOI: https://doi.org/10.48550/arXiv.2612.31735
- Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- ORCID del autor: https://orcid.org/0009-0004-6302-5608
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-lora
