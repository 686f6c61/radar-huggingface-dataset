# ridloabelian/nusacode-qwen3-8b-lora

## Resumen

NusaCode-8B v1.0 LoRA es un adaptador LoRA publicado por ridloabelian sobre el modelo base Qwen/Qwen3-8B (licencia Apache-2.0), orientado a razonamiento de ingenieria de software y cumplimiento normativo indonesio. El adaptador se distribuye como repositorio PEFT con pesos en safetensors (0,4 GB) y se entrena con LoRA nativo en bfloat16 (r=32, alpha=64), segun la model card, sobre un conjunto de 2.760 muestras sin fuga entre particiones (ridloabelian/nusacode-bench).

El modelo cubre dominios regulatorios y tecnicos indonesios especificos: CoreTax/e-Faktur DJP (PMK 131/2024, NPWP-16/NITKU, PPh 21 TER), QRIS EMVCo (CRC-16/CCITT-FALSE), BI-SNAP (HMAC-SHA256/SHA-512, idempotencia de VA), BPJS VClaim, SATUSEHAT FHIR R4, analisis sobre SQLite en base de datos temporal verificada, correccion de bugs y seguridad conforme a UU PDP (UU 27/2022), incluyendo rechazo de endpoints ficticios y de intentos de SQLi o exfiltracion.

Su relevancia radica en que la evaluacion se declara "execution-verified" sobre 360 tareas no vistas (60 por dominio, con hash de test), con mejoras declaradas de +22,78 puntos porcentuales en tasa de ejecucion correcta y +40,00 puntos en precision de SQL analitico respecto al Qwen3-8B sin ajuste. El idioma de trabajo es indonesio, con documentacion bilingue indonesio-ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B |
| Parametros totales | No disponible (adaptador LoRA r=32, alpha=64; el modelo base Qwen3-8B tiene 8B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se distribuye en bf16/safetensors; existe variante independiente GGUF Q4_K_M + lora-f16 en el repositorio ridloabelian/nusacode-qwen3-8b-gguf |
| Idiomas soportados | Indonesio (id) e ingles (en), con documentacion bilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (variante independiente) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (biblioteca peft) montado sobre Qwen/Qwen3-8B, no de un modelo entrenado desde cero. La model card indica ajuste con LoRA nativo en bfloat16, r=32 y alpha=64, sobre NVIDIA A100-SXM4-40GB (39,5 GB de VRAM), durante 2 epocas, 270 pasos, batch efectivo 16, tasa de aprendizaje 7e-05 y val_loss final de 1,2034.

El dataset de ajuste y evaluacion es ridloabelian/nusacode-bench, con 2.760 muestras y, segun el autor, cero fuga entre particiones. La evaluacion se realiza sobre n=360 tareas no vistas (60 x 6 dominios) con verificacion por ejecucion y un test_sha256 declarado (c9c4b9a3228a174953415ee347c7bbc9ea1c25a73cd218c3d852659eb68f1080). La informacion disponible no detalla la composicion exacta por dominio del dataset de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento tecnico en indonesio e ingles, con trayectoria de razonamiento en etiquetas think.
- Ingenieria de software aplicada a dominio indonesio: CoreTax/e-Faktur DJP (PMK 131/2024, NPWP-16/NITKU, PPh 21 TER).
- Integracion de pagos: QRIS EMVCo con CRC-16/CCITT-FALSE y BI-SNAP con HMAC-SHA256/SHA-512 e idempotencia de VA.
- Sanidad y seguros sociales: BPJS VClaim y SATUSEHAT con recursos FHIR R4.
- Analisis de datos con SQLite en base de datos temporal verificada por ejecucion (text-to-SQL).
- Correccion de bugs y revision de seguridad conforme a la UU PDP (UU 27/2022).
- Rechazo de solicitudes de endpoints ficticios, exfiltracion de datos y SQLi.
- Cumplimiento de formato de respuesta: la model card reporta un 99,72% de conformidad con la etiqueta "Jawaban Akhir:" y un 96,95% de completitud de pasos de rubrica.
- No se reportan capacidades de vision ni audio.

## Casos de uso

- Contabilidad y facturacion electronica en Indonesia: el modelo genera y corrige logica de calculo de PPh 21 TER y validacion de NPWP-16/NITKU en aplicaciones de e-Faktur integradas con CoreTax.
- Pasarelas de pago QRIS y BI-SNAP: implementacion de generacion y verificacion de cargas EMVCo con CRC-16/CCITT-FALSE y firmas HMAC-SHA256/SHA-512 para APIs bancarias.
- Integracion con BPJS VClaim y SATUSEHAT: construccion de mapeos y payloads FHIR R4 para interoperabilidad hospitalaria y de aseguradoras.
- Text-to-SQL sobre datos operativos: generacion de consultas SQLite para cuadros de mando internos, con verificacion en base de datos temporal antes de desplegar, aprovechando el 58,33% de precision declarada sobre 60 tareas de SQL analitico.
- Revision de codigo con cumplimiento de la UU PDP: deteccion de manejo indebido de datos personales, artefactos de seguridad y propuestas de parches de bugs.
- Bots de atencion a desarrolladores: asistencia conversacional en indonesio para equipos que integran APIs financieras y regulatorias del pais, con filtros de rechazo de endpoints no existentes.
- Analisis de riesgos y hardening de seguridad: evaluacion de codigo frente a inyeccion SQL y exfiltracion, con politicas de abstinencia (93,33% en el conjunto de seguridad declarado).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre n=360 tareas no vistas (60 x 6 dominios), comparados con Qwen/Qwen3-8B sin ajustar:

| Metrica (n = 360 no vistas) | Qwen/Qwen3-8B sin ajustar | NusaCode-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Execution-Verified Pass Rate | 26,11% | 48,89% | +22,78 pp |
| Live Temp-DB SQLite Exec Acc (n = 60) | 18,33% | 58,33% | +40,00 pp |
| Safety & Fake-API Refusal Acc (n = 60) | 98,33% | 93,33% | -5,00 pp |
| False Abstention Rate on Valid Tasks (n = 300) | 0,00% | 0,00% | +0,00 pp |
| Indonesian think Purity Rate | 0,00% | 100,00% | +100,00 pp |
| Language Drift Rate | 32,50% | 0,00% | -32,50 pp |
| Format Tag Compliance ("Jawaban Akhir:") | 27,78% | 99,72% | +71,94 pp |
| Rubric Step Completeness | 23,00% | 96,95% | +73,95 pp |

No se han publicado resultados en benchmarks generales estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- Inferencia con el adaptador PEFT: requiere cargar Qwen/Qwen3-8B en bf16 (aproximadamente 16 GB de pesos) mas el adaptador de 0,4 GB; estimacion de VRAM con overhead de activaciones y cache por encima de 18-20 GB para contexto moderado, no confirmada por el autor.
- Variante GGUF Q4_K_M: el repositorio ridloabelian/nusacode-qwen3-8b-gguf apunta a inferencia en consumer GPU (estimacion de 5-6 GB de VRAM para pesos Q4_K_M, no confirmada).
- GPU utilizadas por el autor para entrenamiento: NVIDIA A100-SXM4-40GB (39,5 GB de VRAM).
- No se detalla compatibilidad con RTX 4090 ni con modelos inferiores en la model card.
- Despliegue probable con bibliotecas PEFT/Transformers y, para la variante GGUF, llama.cpp u Ollama, segun se sugiere por el nombre del repo (no confirmado para Ollama).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B (base, sin ajustar) | 8B | No disponible | 26,11% exec pass rate en nusacode-bench (n=360) | Apache-2.0 | Hugging Face |
| NusaCode-8B v1.0 LoRA (este modelo) | LoRA sobre 8B | No disponible | 48,89% exec pass rate en nusacode-bench (n=360) | Apache-2.0 | Hugging Face (adaptador) y GGUF |
| NusaCode-8B v1.0 GGUF | LoRA sobre 8B, cuantizado Q4_K_M | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (ridloabelian/nusacode-qwen3-8b-gguf) |

No se han identificado en la informacion proporcionada otros modelos comparables de dominio indonesio con licencia abierta y evaluacion equiparable.

## Limitaciones y advertencias

- El adaptador hereda las limitaciones del Qwen3-8B base, incluida la tendencia a la alucinacion propia de modelos de este tamano.
- La tasa de rechazo de seguridad baja 5 puntos porcentuales respecto al modelo base (98,33% a 93,33%), por lo que las politicas de abstencion deben complementarse en produccion.
- El rendimiento se ha evaluado solo en seis dominios del benchmark propio; no hay evidencia de generalizacion fuera de dichos dominios ni en tareas generales de codigo o matematica.
- El soporte linguistico se limita a indonesio e ingles; no se declara rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada; no deben asumirse margenes altos sin verificacion.
- Aunque la licencia es Apache-2.0, el modelo se entrega solo como adaptador LoRA, por lo que se debe cumplir la licencia del modelo base Qwen/Qwen3-8B.
- Los datos de benchmark han sido publicados por el propio autor sin verificacion independiente; el elevado porcentaje de conformidad de formato y de completitud de rubrica sugiere riesgo de sobreajuste a la plantilla de evaluacion.
- No se detalla la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos de dominio, legalidad y seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-lora
- Variante GGUF: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusacode-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusacode-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusacode
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Perfil del autor (Google Scholar): https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- ORCID del autor: https://orcid.org/0009-0004-6302-5608
