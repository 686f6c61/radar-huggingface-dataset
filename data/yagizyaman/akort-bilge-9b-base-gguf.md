# yagizyaman/Akort-Bilge-9B-base-GGUF

## Resumen

Akort-Bilge-9B-base-GGUF es un repositorio de cuantizaciones GGUF de 14 archivos derivados del modelo base BILGEM-AI/Bilge-9B-base, un modelo de lenguaje de 9.031.693.312 parámetros desarrollado por TÜBİTAK BİLGEM (Turquía). El repositorio está mantenido por yagizyaman bajo la herramienta Akort y no es una publicación oficial de TÜBİTAK ni está certificado por la institución.

El propósito del repositorio es ofrecer versiones cuantizadas del modelo original (pesos en safetensors BF16) listas para ejecutarse con llama.cpp, con matrices de importancia (imatrix) y mediciones de calidad frente al BF16 de referencia sobre texto turco retenido. Es relevante porque permite ejecutar un modelo de 9B en GPU de consumo y CPU con pérdidas de calidad acotadas y documentadas, algo especialmente útil para la comunidad turca de IA open source.

El modelo es de tipo base, no de chat, y soporta turco (tr) e inglés (en). La cuantización por defecto recomendada es Q4_K_M (5,53 GB), con un rango de 3,09 GB (IQ2_S) a 9,60 GB (Q8_0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 9.031.693.312 parámetros; no se detalla la arquitectura) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor indica que la caché de contexto consume ~0,15 MB por token, ~1,2 GB para 8.192 tokens con caché F16 por defecto) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_XS, Q2_K, IQ2_M, IQ2_S |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | GGUF (derivados de safetensors BF16) |
| Tamaño del repositorio | 72,1 GB |
| Requisito de runtime | llama.cpp ≥ b13263 |
| Modelo base | BILGEM-AI/Bilge-9B-base |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo base Bilge-9B-base en la información disponible (tipo de transformer, mecanismos de atención, datos de entrenamiento, número de tokens, uso de RLHF/DPO o innovaciones técnicas). Lo que sí consta es que se trata de un modelo de 9.031.693.312 parámetros distribuido originalmente en safetensors BF16 por TÜBİTAK BİLGEM.

El trabajo del repositorio Akort-Bilge-9B-base-GGUF consiste en la conversión de los pesos BF16 a formato GGUF y su cuantización con llama.cpp usando matrices de importancia (imatrix). No se han entrenado ni fusionado pesos: todos los archivos `.gguf` son versiones modificadas de los pesos originales. Cada archivo fue evaluado frente a la referencia BF16 sobre el mismo texto turco retenido, midiendo divergencia KL media (KLD), coincidencia del token top-1 y perplejidad (PPL).

## Capacidades

- Generación de texto en turco e inglés como modelo base (no ajustado para chat).
- Continuación de texto y modelado de lenguaje; al ser un modelo base, no incluye plantilla de chat ni instrucciones de sistema.
- Capacidad de razonamiento y generación de código: no disponible explícitamente en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a turco e inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Continuación de texto en turco: usar el modelo como base para generación de texto libre en turco, aprovechando que las cuantizaciones han sido evaluadas específicamente sobre texto turco retenido con métricas de KLD y PPL.
- Fine-tuning posterior sobre dominio específico: al ser un modelo base, es adecuado como punto de partida para ajuste supervisado o instrucción en tareas turcas (resumen, clasificación, extracción) antes de desplegar.
- Inferencia en GPU de consumo: con Q4_K_M (5,53 GB) puede ejecutarse en GPUs de 8 GB, y con IQ3_M (4,25 GB) en GPUs de 6 GB, lo que permite prototipado local sin infraestructura de servidor.
- Inferencia en CPU: las cuantizaciones Q4_0 y Q*_K son opciones prácticas para ejecución en CPU con llama.cpp; el autor advierte que los archivos IQ son más lentos en CPU.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `Akort-Bilge-9B-base.quality.json` con las métricas crudas de los 14 archivos, útil para investigar el impacto de la cuantización en modelos turcos de 9B.
- Despliegue en entornos con memoria muy limitada: IQ2_M (3,31 GB) e IQ2_S (3,09 GB) permiten ejecutar el modelo en equipos con poca RAM/VRAM, aceptando una pérdida de calidad notable (KLD 0,1756 y 0,2334 respectivamente).
- Integración en pipelines de generación de texto con endpoints compatibles: el repositorio está marcado como `endpoints_compatible`, lo que facilita su uso en servicios de inferencia compatibles con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente al BF16 de referencia sobre texto turco retenido:

| Archivo | Tamaño | KLD media ↓ | Mismo token top ↑ | PPL ↓ |
|---|---:|---:|---:|---:|
| Q8_0 | 9,60 GB | 0,0019 | 96,5 % | 19,84 |
| Q6_K | 7,42 GB | 0,0130 | 91,8 % | 20,02 |
| Q5_K_M | 6,44 GB | 0,0141 | 91,5 % | 20,03 |
| Q4_K_M | 5,53 GB | 0,0191 | 90,8 % | 20,04 |
| Q4_K_S | 5,27 GB | 0,0203 | 90,6 % | 20,12 |
| Q4_0 | 5,25 GB | 0,0284 | 88,7 % | 20,30 |
| IQ4_XS | 5,00 GB | 0,0217 | 89,7 % | 20,14 |
| Q3_K_L | 4,86 GB | 0,0338 | 88,1 % | 20,39 |
| Q3_K_M | 4,51 GB | 0,0370 | 87,7 % | 20,43 |
| IQ3_M | 4,25 GB | 0,0539 | 86,4 % | 20,69 |
| IQ3_XS | 3,95 GB | 0,0659 | 85,7 % | 20,94 |
| Q2_K | 3,57 GB | 0,1070 | 80,5 % | 21,93 |
| IQ2_M | 3,31 GB | 0,1756 | 74,4 % | 23,32 |
| IQ2_S | 3,09 GB | 0,2334 | 71,4 % | 24,78 |

## Requisitos de hardware

- VRAM estimada: según el archivo elegido, entre 3,09 GB (IQ2_S) y 9,60 GB (Q8_0) solo para pesos, más 1–2 GB de margen para la caché de contexto (~0,15 MB por token; ~1,2 GB para 8.192 tokens con caché F16).
- GPU recomendadas: Q8_0 para GPUs de 12 GB o más; Q6_K para 10 GB; Q4_K_M para 8 GB; IQ3_M para 6 GB; IQ2_M para 5 GB.
- GPU de consumo: cabe en GPUs de 8 GB con Q4_K_M (5,53 GB) y en GPUs de 6 GB con IQ3_M (4,25 GB); también en GPUs de 5 GB con IQ2_M.
- Despliegue: llama.cpp ≥ b13263 (requisito explícito); el repositorio está marcado como `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor señala que las cuantizaciones IQ son más lentas en CPU que las Q*_K, y que Q4_0 es rápido en ARM y algunas CPUs por repacking online.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio repositorio ofrece comparación interna entre cuantizaciones del mismo modelo (ver tabla de benchmarks), pero no frente a otros modelos de 9B de otros desarrolladores.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no incluye plantilla conversacional ni ajuste por instrucciones; usarlo directamente como asistente producirá resultados pobres.
- Riesgo de alucinación: inherente a un modelo base sin ajuste de alineamiento; no hay datos sobre mitigaciones.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Licencia bilge-community-1.0: incluye reglas de uso aceptable (§8) y términos de uso adicionales (https://bilge.gov.tr/terms-of-use/#bilge-9b-base). Si se integra en un producto para terceros, hay que informar a los usuarios de esas restricciones. No es una licencia permisiva tipo Apache o MIT.
- El repositorio no es oficial de TÜBİTAK ni está respaldado, probado o certificado por TÜBİTAK BİLGEM; "Tübitak Bilge" es marca registrada de TÜBİTAK BİLGEM (ver TRADEMARK.md).
- Las cuantizaciones de 3 bits o menos (Q3, IQ3, Q2, IQ2) degradan notablemente la calidad (KLD de 0,05 a 0,23 y coincidencia top-1 de 86 % a 71 %); no son recomendables para producción sensible a calidad.
- La caché de contexto consume ~0,15 MB por token con caché F16; contextos largos pueden agotar la memoria disponible si no se ajusta el margen.
- Requiere llama.cpp ≥ b13263; versiones anteriores pueden no cargar los archivos correctamente.
- No se dispone de datos sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yagizyaman/Akort-Bilge-9B-base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Términos de uso: https://bilge.gov.tr/terms-of-use/#bilge-9b-base
- Repositorio de la herramienta Akort: https://github.com/Yaman-yagiz/akort
- Pull request de llama.cpp mencionado: https://github.com/ggml-org/llama.cpp/pull/34408
