# ridloabelian/nusafin-qwen3-8b-lora

## Resumen
NusaFin-8B v1.0 LoRA (`ridloabelian/nusafin-qwen3-8b-lora`) es un adaptador LoRA sobre `Qwen/Qwen3-8B` orientado a razonamiento financiero, contabilidad SAK EMKM, fiscalidad de pymes indonesias, reconciliación de QRIS/marketplace/BI-FAST, evaluación de crédito KUR y detección de fraude OJK. Lo desarrolla Ridlo Abelian como parte de la suite NusaStack v2.4 y del benchmark NusaBench 1.0, y está diseñado para operar en bahasa Indonesia.

Su relevancia actual reside en que demuestra un caso de especialización vertical con LoRA de rango 32 entrenado en una única NVIDIA A100-SXM4-40GB durante 2 épocas (226 pasos de optimizador, `effective_bs=16`, `lr=0.00015`, `val_loss=1.0835`), mejorando la precisión exacta verificable en el benchmark no visto de 13,89% a 63,06% (+49,17 pp) respecto al Qwen3-8B sin ajustar. Incluye además generación de SQL verificada por ejecución sobre SQLite (`text_to_sql_umkm`), un mecanismo de abstención estricta ante información faltante y una pureza del 100% en bahasa indonesio en las etiquetas think.

El adaptador se distribuye en formato safetensors/PEFT (tamaño de repositorio 0,4 GB) bajo licencia Apache-2.0, con una variante GGUF + Ollama (`Q4_K_M` + `lora-f16`) publicada por separado y un dataset de evaluación de 2.340 preguntas verificado en Python/`sqlite3` sin fugas entre splits.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, r=32) sobre transformer Qwen3-8B |
| Parametros totales | 8B en el modelo base; tamaño de repo del adaptador 0,4 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` + `lora-f16` (variante publicada aparte); safetensors en bf16 (`native_bf16_lora` en entrenamiento) |
| Idiomas soportados | id (bahasa indonesia) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en el repositorio `nusafin-qwen3-8b-gguf` |

## Arquitectura y entrenamiento
El modelo es un ajuste fino mediante LoRA (rango 32) sobre el backbone `Qwen/Qwen3-8B` de Qwen, un transformer denso de 8.000 millones de parámetros con licencia Apache-2.0. El entrenamiento se realizó en precisión bf16 nativa sobre una NVIDIA A100-SXM4-40GB (uso de VRAM de 39,5 GB), durante 2 épocas, con 226 pasos de optimizador, tamaño de batch efectivo de 16 y tasa de aprendizaje de 0,00015, alcanzando una pérdida de validación de 1.0835.

El ajuste se apoya en el dataset `ridloabelian/nusafin-bench`, compuesto por 2.340 preguntas verificadas mediante Python y `sqlite3`, sin fugas entre particiones. Los dominios cubiertos incluyen SAK EMKM, PP 55/2022, PPh 21 TER, PPh 23, PMK 131/2024, PPN 11/12 Coretax, reconciliación QRIS/marketplace/BI-FAST, crédito KUR 6% con DSCR y BEP y detección de fraude OJK. Una innovación destacada es la ejecución en vivo de SQLite como criterio de verificación del text-to-SQL, así como una métrica de pureza idiomática que evalúa que las etiquetas think y el razonamiento intermedio se mantengan en bahasa indonesio sin deriva a otros idiomas.

## Capacidades
- Razonamiento financiero y contable en bahasa indonesio: cálculo y explicación de partidas bajo SAK EMKM, con completitud de pasos de rúbrica del 87,13% (frente al 19,56% del base).
- Fiscalidad de pymes indonesias: PP 55/2022, PPh 21 TER, PPh 23, PMK 131/2024 y PPN 11/12 Coretax.
- Reconciliación de medios de pago: QRIS, marketplace y BI-FAST.
- Evaluación de crédito: KUR con interés del 6%, ratios DSCR y cálculo de BEP.
- Detección de fraude OJK, con precisión del 100% en el dominio evaluado (`n = 60`).
- Generación de SQL verificado por ejecución en SQLite: 66,67% de precisión ejecutada en `text_to_sql_umkm` (`n = 60`), frente al 0,00% del base.
- Abstención estricta ante información faltante o SQL inseguro: 100% en el subconjunto de 40 preguntas.
- Control idiomático estricto en bahasa indonesio: 100% de pureza en etiquetas think y 0% de deriva a otros idiomas.
- Soporte de tool calling, función de agente y razonamiento multi-paso derivado del modelo base Qwen3.

## Casos de uso
- Asesoría contable para pymes indonesias: el modelo genera registros y explicaciones bajo SAK EMKM y completa rúbricas de pasos contables, adecuado para asistir a gestores sin formación contable formal.
- Gestión fiscal de facturación y declaraciones: cálculo de PPh 21 TER, PPh 23 y PPN 11/12 con requisitos de Coretax, útil en software de gestión fiscal para pymes.
- Conciliación bancaria automatizada: reconciliación de transacciones QRIS, marketplace y BI-FAST, verificando descuadres y generando informes.
- Análisis de solicitudes de crédito KUR: cálculo de DSCR y BEP con el 6% de interés, empleado en sistemas de originación para cooperativas y microfinancieras.
- Detección de fraude financiero con criterios OJK: triaje de consultas sospechosas con abstención ante datos incompletos, lo que reduce falsos positivos en atención al cliente.
- Chat-to-SQL sobre bases SQLite de gestión: generación de consultas verificadas por ejecución sobre tablas de contabilidad, integrable en paneles internos para consultas ad hoc.
- Asistente de atención al cliente en bahasa indonesio: respuestas mantenidas íntegramente en el idioma sin deriva, con citas de normativa fiscal indonesia.

## Benchmarks y rendimiento
Evaluación sobre 360 preguntas no vistas (60 por dominio en 6 dominios):

| Metrica (n = 360 no vistas) | Qwen3-8B sin ajustar | NusaFin-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Precision exacta verificable global | 13,89% | 63,06% | +49,17 pp |
| Precisión de ejecución SQLite (`text_to_sql_umkm`, n = 60) | 0,00% | 66,67% | +66,67 pp |
| Pureza de etiquetas think en bahasa indonesio | 0,00% | 100,00% | +100,00 pp |
| Tasa de deriva a otros idiomas (menor mejor) | 36,11% | 0,00% | -36,11 pp |
| Completitud de pasos de rúbrica | 19,56% | 87,13% | +67,57 pp |
| Detección de fraude OJK y abstención (n = 60) | 71,67% | 100,00% | +28,33 pp |
| Abstención estricta ante información/SQL faltante (n = 40) | 86,84% | 100,00% | +13,16 pp |

## Requisitos de hardware
- Inferencia del adaptador sobre Qwen3-8B en bf16: se requieren aproximadamente 16 GB de VRAM para los pesos del backbone, más los 0,4 GB del adaptador.
- Variante cuantizada GGUF `Q4_K_M` + `lora-f16`: cabe en GPUs de consumo con 8 GB de VRAM (RTX 3070/4060 Ti o superior) y en placas Apple Silicon con 8-16 GB de memoria unificada.
- GPU recomendadas: A100-SXM4-40GB fue la utilizada para entrenamiento; para producción se sugiere L4/A10G (24 GB) con cuantización o A100/H100 para bf16 a plena velocidad.
- Despliegue: vLLM o TGI con el adaptador PEFT acoplado al Qwen3-8B; llama.cpp u Ollama con la variante GGUF publicada en `ridloabelian/nusafin-qwen3-8b-gguf`.
- Latencia y throughput: no disponible en la información proporcionada.
- Entrenamiento de referencia: 2 épocas, 226 pasos de optimizador, batch efectivo 16, sobre 39,5 GB de VRAM en A100-40GB.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| NusaFin-8B v1.0 LoRA (este) | 8B (adaptador r=32 de ~0,4 GB) | no disponible | 63,06% precisión exacta verificable en `nusafin-bench` (n = 360) | apache-2.0 | Especializado en finanzas pymes indonesias, SAK EMKM, Coretax, SQL verificado por ejecución |
| Qwen/Qwen3-8B (base) | 8B | no disponible | 13,89% en `nusafin-bench` | apache-2.0 | Modelo de propósito general; 0% SQLite ejecutado y 36,11% de deriva idiomática en este dominio |
| No disponible | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la información proporcionada |

## Limitaciones y advertencias
- Especialización estricta: el ajuste está orientado a finanzas y fiscalidad indonesias; fuera de ese dominio el rendimiento y la utilidad esperados se degradan respecto al Qwen3-8B sin ajustar.
- Idioma único: la model card declara únicamente `id` como idioma soportado, aunque técnicamente el modelo base es multilingüe.
- Rendimiento todavía imperfecto: la precisión exacta verificable alcanza el 63,06% y la precisión de ejecución SQL el 66,67%, lo que aconseja validación humana en producción para consultas fiscales o SQL.
- Riesgo de alucinación en normativa fiscal (Coretax, PPN 11/12, PMK 131/2024) no cubierta por el benchmark: conviene revisar las salidas con un contable antes de decisiones relevantes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del Qwen3-8B base; conviene revisar las restricciones adicionales del backbone.
- Uso de etiquetas think: el autor incide en la pureza idiomática de las etiquetas think; si la aplicación requiere consumir la respuesta final, conviene controlar el formato de salida para no exponer razonamiento interno.
- No hay datos publicados de longitud de contexto ni de throughput; no se debe asumir una ventana concreta sin comprobación empírica.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-gguf
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusafin-bench
- Space de prueba: https://huggingface.co/spaces/ridloabelian/nusafin-playground
- Repositorio en GitHub: https://github.com/ridloabelian/nusafin
- Paper técnico (arXiv:2612.31735): https://arxiv.org/abs/2612.31735
- Perfil de Google Scholar: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil de ORCID: https://orcid.org/0009-0004-6302-5608
