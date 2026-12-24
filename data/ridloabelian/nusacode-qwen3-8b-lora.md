# ridloabelian/nusacode-qwen3-8b-lora

## Resumen

NusaCode-8B v1.0 LoRA (`ridloabelian/nusacode-qwen3-8b-lora`) es un adaptador LoRA desarrollado por Ridlo Abelian sobre el modelo base Qwen/Qwen3-8B, especializado en razonamiento de ingeniería de software para el ecosistema regulatorio indonesio. Cubre dominios concretos como CoreTax/e-Faktur de la DJP, QRIS EMVCo, BI-SNAP, BPJS VClaim, SATUSEHAT FHIR R4, analítica sobre SQLite en vivo y cumplimiento de la ley de protección de datos UU PDP (UU 27/2022).

El adaptador se entrenó con LoRA nativo en `bfloat16` (r=32, alpha=64) durante 2 épocas (270 pasos, batch efectivo de 16, learning rate 7e-05) sobre una NVIDIA A100-SXM4-40GB, y se evaluó sobre 360 tareas no vistas verificadas por ejecución, repartidas en 6 dominios (60 por dominio). El modelo base Qwen3-8B aporta el soporte bilingüe indonesio-inglés y el modo de razonamiento con etiquetas think.

Su relevancia radica en que ofrece un ajuste abierto y ligero (0,4 GB de pesos de adaptador, licencia Apache-2.0) que mejora de forma medible el rendimiento en tareas de software engineering específicas de Indonesia frente al Qwen3-8B sin ajustar, con una tasa de aprobación verificada por ejecución que pasa del 26,11% al 48,89%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-8B; LoRA con r=32, alpha=64, entrenado en bfloat16 |
| Parámetros totales | No disponible (adaptador de 0,4 GB; el modelo base Qwen3-8B tiene 8B parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B; el dato exacto no se especifica en la información disponible) |
| Tipos de cuantización | Adaptador en safetensors (bfloat16); versión independiente GGUF Q4_K_M + lora-f16 en `ridloabelian/nusacode-qwen3-8b-gguf` |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); GGUF en la versión empaquetada |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 sobre el transformer Qwen3-8B, gestionado mediante la librería PEFT. El adaptador se entrenó en precisión nativa bfloat16 durante 2 épocas (270 pasos, batch efectivo de 16, learning rate de 7e-05), alcanzando un val_loss de 1.2034 sobre una NVIDIA A100-SXM4-40GB con 39,5 GB de VRAM.

La evaluación se realizó sobre 360 tareas no vistas verificadas por ejecución (60 por cada uno de los 6 dominios), con un hash de test (`c9c4b9a3228a174953415ee347c7bbc9ea1c25a73cd218c3d852659eb68f1080`) y sin fugas entre particiones. El conjunto de datos de evaluación es `ridloabelian/nusacode-bench`, con 2.760 muestras y 0 fugas cross-split. El entrenamiento forma parte de la suite NusaStack v2.4 y NusaBench 1.0.

## Capacidades

- Generación de texto y razonamiento de ingeniería de software en indonesio e inglés.
- Integración con CoreTax/e-Faktur de la DJP: PMK 131/2024, NPWP-16/NITKU y PPh 21 TER.
- Generación y validación de QRIS EMVCo con CRC-16/CCITT-FALSE y BI-SNAP con HMAC-SHA256/SHA-512 e idempotencia de VA.
- Integración con BPJS VClaim y SATUSEHAT FHIR R4.
- Analítica SQLite en vivo, con bases de datos temporales verificadas mediante `sqlite3` (text-to-SQL).
- Corrección de bugs (bug-fix) y seguridad orientada a la UU PDP (UU 27/2022).
- Rechazo de endpoints ficticios, intentos de exfiltración e inyección SQL.
- Modo de razonamiento con etiquetas think, con una tasa de pureza del 100% en indonesio.
- Cumplimiento de formato con la etiqueta `Jawaban Akhir:` (99,72%) y completitud de pasos de rúbrica (96,95%).
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- **Cumplimiento fiscal en CoreTax/e-Faktur**: el modelo genera y revisa lógica de facturación electrónica conforme a PMK 131/2024, gestionando NPWP-16/NITKU y PPh 21 TER; su ajuste específico en este dominio lo hace adecuado frente al modelo base.
- **Integración de pagos QRIS y BI-SNAP**: permite implementar validaciones de CRC-16/CCITT-FALSE en QRIS EMVCo y firmas HMAC-SHA256/SHA-512 con idempotencia de VA para pasarelas de pago indonesias.
- **Interoperabilidad sanitaria (BPJS y SATUSEHAT)**: facilita la construcción de clientes y validadoras de recursos FHIR R4 para aseguradoras y sistemas de salud.
- **Analítica SQL sobre SQLite**: el modelo produce consultas SQL y las ejecuta sobre bases temporales verificadas, con una tasa de acierto del 58,33% en el dominio `sql_analytics_id`; útil para cuadros de mando ligeros y pruebas en CI.
- **Revisión de seguridad y privacidad (UU PDP)**: apoya auditorías de código para detectar fugas de datos personales y vulnerabilidades conforme a la UU 27/2022.
- **Asistentes de desarrollo bilingües**: sirve como copiloto en indonesio e inglés para equipos de desarrollo locales, con formato consistente y tasa de deriva lingüística del 0%.
- **Defensa frente a endpoints ficticios e inyección SQL**: el modelo refuta solicitudes peligrosas (93,33% de precisión en refutación de seguridad) y puede actuar como filtro en pipelines automatizados.

## Benchmarks y rendimiento

Evaluación sobre 360 tareas no vistas (60 × 6 dominios):

| Métrica (n = 360) | Qwen/Qwen3-8B sin ajustar | NusaCode-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Tasa de aprobación verificada por ejecución (`exec_pass_rate`) | 26,11% | 48,89% | +22,78 pp |
| Precisión ejecutada en SQLite temp-DB (`sql_analytics_id`, n=60) | 18,33% | 58,33% | +40,00 pp |
| Precisión de refutación de seguridad y API ficticia (`safety_abstention_dev`, n=60) | 98,33% | 93,33% | -5,00 pp |
| Tasa de falsa abstención en tareas válidas (n=300) | 0,00% | 0,00% | +0,00 pp |
| Pureza de etiquetas think en indonesio | 0,00% | 100,00% | +100,00 pp |
| Tasa de deriva lingüística | 32,50% | 0,00% | -32,50 pp |
| Cumplimiento de etiqueta de formato (`Jawaban Akhir:`) | 27,78% | 99,72% | +71,94 pp |
| Completitud de pasos de rúbrica | 23,00% | 96,95% | +73,95 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,4 GB; el modelo base Qwen3-8B en bfloat16 requiere del orden de 16 GB de VRAM, por lo que el conjunto completo necesita aproximadamente 16-17 GB en precisión nativa. La versión GGUF Q4_K_M reduce el requisito a unos 5-6 GB.
- GPU recomendadas: A100-SXM4-40GB (empleada en el entrenamiento), H100, A6000 o RTX 4090 (24 GB) para inferencia en bfloat16.
- En GPU de consumo: cabe en RTX 4090/3090 en bfloat16 y en tarjetas de 8-12 GB mediante la versión GGUF cuantizada.
- Opciones de despliegue: PEFT + transformers, vLLM, llama.cpp/Ollama mediante `ridloabelian/nusacode-qwen3-8b-gguf` (Q4_K_M + lora-f16) y la librería PEFT. No se documenta TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaCode-8B v1.0 LoRA (este) | Adaptador sobre 8B (0,4 GB) | No disponible | exec_pass_rate 48,89% (n=360) | Apache-2.0 | Hugging Face + GGUF en Ollama |
| Qwen/Qwen3-8B (base) | 8B | No disponible | exec_pass_rate 26,11% (n=360) | Apache-2.0 | Hugging Face |
| No disponible | - | - | - | - | - |

El único comparador documentado con cifras directas en la información es el modelo base Qwen/Qwen3-8B, frente al que el adaptador mejora la tasa de aprobación verificada por ejecución en 22,78 puntos porcentuales.

## Limitaciones y advertencias

- La precisión de refutación de seguridad baja 5 puntos porcentuales respecto al modelo base (de 98,33% a 93,33%), por lo que conviene mantener una capa de validación adicional en entornos sensibles.
- La tasa de falsa abstención en tareas válidas es del 0%, pero el modelo puede rechazar solicitudes legítimas que se parezcan a endpoints ficticios o intentos de exfiltración.
- La precisión en analítica SQLite (58,33%) sigue siendo moderada: no debe usarse como único mecanismo de generación de SQL en producción sin verificación automática.
- El ajuste está orientado al marco regulatorio indonesio; su rendimiento fuera de ese dominio no está documentado y puede degradarse.
- Idiomas soportados: solo indonesio e inglés; otros idiomas no están cubiertos.
- La longitud máxima de contexto no se documenta en la información disponible; hay que validar la heredada de Qwen3-8B antes de desplegar con ventanas largas.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados no incluyen métricas de factualidad.
- Licencia Apache-2.0 en el adaptador; el modelo base Qwen3-8B también es Apache-2.0, por lo que no hay restricciones comerciales adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-lora
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Versión GGUF: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusacode-bench
- Space de prueba interactiva: https://huggingface.co/spaces/ridloabelian/nusacode-playground
- Repositorio GitHub (v1.0.0): https://github.com/ridloabelian/nusacode
- Informe técnico en arXiv: https://arxiv.org/abs/2612.31735
