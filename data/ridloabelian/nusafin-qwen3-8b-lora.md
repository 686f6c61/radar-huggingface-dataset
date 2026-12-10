# ridloabelian/nusafin-qwen3-8b-lora

## Resumen

NusaFin-8B v1.0 LoRA es un adaptador PEFT (LoRA de rango 32) entrenado sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario ridloabelian bajo licencia Apache-2.0. El modelo está especializado en razonamiento financiero y contable para el contexto normativo indonesio: contabilidad SAK EMKM, fiscalidad para pymes (PP 55/2022, PPh 21 TER, PPh 23, PMK 131/2024 con PPN y Coretax), conciliación de pagos QRIS, marketplace y BI-FAST, cálculo de créditos KUR al 6% con DSCR y punto de equilibrio, detección de fraude según criterios OJK y generación verificada de SQL sobre SQLite.

El adaptador se distribuye únicamente en indonesio y su valor diferencial es la verificación de ejecución: las consultas SQL generadas se validan contra una base SQLite real, y el modelo se entrena para abstenerse cuando falta información. Según la model card, se entrenó en una NVIDIA A100-SXM4-40GB durante 2 épocas (226 pasos de optimizador, batch efectivo de 16, learning rate 1,5e-4, val_loss de 1,0835).

Es relevante porque aborda un nicho muy concreto (contabilidad y fiscalidad de pymes indonesias) con un conjunto de evaluación limpio y verificable de 2.340 preguntas, y porque demuestra que un LoRA sobre un modelo de 8B puede pasar de un 13,89% a un 63,06% de precisión exacta verificable en el benchmark no visto de 360 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | adaptador en safetensors; version GGUF Q4_K_M con lora-f16 publicada aparte |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en el repositorio nusafin-qwen3-8b-gguf |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. No se modifican los pesos base: el adaptador se carga con la librería PEFT. El entrenamiento se realizó en precisión bf16 nativa sobre una NVIDIA A100-SXM4-40GB (39,5 GB de VRAM), durante 2 épocas, con 226 pasos de optimizador, batch efectivo de 16 y learning rate de 1,5e-4, alcanzando un val_loss de 1,0835.

El conjunto de datos de evaluación asociado, ridloabelian/nusafin-bench, contiene 2.340 preguntas verificadas con Python y sqlite3, sin filtraciones entre particiones (0 fugas entre splits). El entrenamiento parece orientado a formato y verificación: la model card reporta una pureza del 100% en las etiquetas think en indonesio y una tasa de deriva a otros idiomas del 0%, lo que sugiere un trabajo explícito de alineación de idioma y de estructura de razonamiento. No se detalla en la información disponible si hubo RLHF o DPO.

## Capacidades

- Razonamiento contable conforme a SAK EMKM (normativa contable para pymes indonesias).
- Cálculo fiscal: PP 55/2022, PPh 21 con tarifa TER, PPh 23 y PPN 11/12 bajo PMK 131/2024 y Coretax.
- Conciliación de pagos QRIS, marketplace y BI-FAST.
- Evaluación de créditos KUR al 6%, cálculo de DSCR y punto de equilibrio (BEP).
- Detección de fraude según criterios OJK, con capacidad de abstención cuando la información es insuficiente.
- Generación de SQL para SQLite con verificación de ejecución (text-to-SQL sobre el dominio text_to_sql_umkm).
- Razonamiento multi-paso con etiquetas think en indonesio.
- Abstención estricta ante falta de información o ante SQL no verificable.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Asesoría contable para pymes: el modelo responde consultas sobre registro de asientos y presentación de estados financieros bajo SAK EMKM, con pasos de razonamiento explícitos que facilitan la auditoría de la respuesta.
- Cálculo de obligaciones fiscales: dado un perfil de empresa y una operación, calcula PPh 21 con TER, PPh 23 o PPN 11/12 conforme a la normativa citada, lo que permite integrarlo en herramientas de predeclaración.
- Conciliación de cobros: recibe extractos de QRIS, marketplace y BI-FAST y genera la lógica de conciliación contra los registros contables, apoyándose en su capacidad de generar SQL verificable.
- Análisis de viabilidad de crédito KUR: calcula DSCR y punto de equilibrio a partir de datos de flujo de caja para apoyar la decisión de concesión de microcréditos al 6%.
- Detección de indicios de fraude: evalúa operaciones y documentación frente a criterios OJK y se abstiene cuando faltan datos, lo que reduce falsos positivos en revisión manual.
- Generación de consultas SQLite en producción: el modelo produce SQL que se valida por ejecución contra una base SQLite real, adecuado para asistentes de análisis de datos internos con salvaguarda de abstención.
- Formación y soporte interno: al responder en indonesio y con estructura de pasos, sirve como base para un asistente de formación de personal administrativo en normativa fiscal y contable.

## Benchmarks y rendimiento

Evaluación sobre benchmark no visto (n = 360, 60 preguntas por cada uno de 6 dominios), según la model card:

| Metrica (n = 360 no visto) | Qwen3-8B sin ajustar | NusaFin-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Precision exacta verificable global | 13,89% | 63,06% | +49,17 pp |
| Precision de ejecucion SQLite (text_to_sql_umkm, n = 60) | 0,00% | 66,67% | +66,67 pp |
| Pureza de etiquetas think en indonesio | 0,00% | 100,00% | +100,00 pp |
| Tasa de deriva a otros idiomas (menor es mejor) | 36,11% | 0,00% | -36,11 pp |
| Completitud de pasos de rubrica | 19,56% | 87,13% | +67,57 pp |
| Dominio de fraude OJK y abstencion (n = 60) | 71,67% | 100,00% | +28,33 pp |
| Abstencion estricta ante falta de informacion o SQL (n = 40) | 86,84% | 100,00% | +13,16 pp |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en el repositorio; requiere cargar además el modelo base Qwen3-8B.
- Inferencia en bf16 del modelo base: aproximadamente 16 GB de VRAM, más el adaptador.
- Cuantización Q4_K_M (GGUF publicada aparte): aproximadamente 5-6 GB de VRAM, viable en GPU de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090.
- GPU recomendadas: A100-SXM4-40GB o H100 para entrenamiento y despliegue en bf16; RTX 4090 para inferencia cuantizada de alta velocidad.
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF; vLLM o TGI con el adaptador PEFT sobre el modelo base; transformers con PEFT para prototipado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaFin-8B v1.0 LoRA | 8B (base) + LoRA r=32 | no disponible | Finanzas y fiscalidad indonesia, text-to-SQL verificado | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3-8B | 8B | no disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Alternativas especializadas en contabilidad indonesia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros adaptadores del mismo nicho no está disponible en la información proporcionada; el único contraste documentado es frente al modelo base sin ajustar, con una mejora de 49,17 puntos porcentuales en precisión exacta verificable.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en indonesio; su uso en castellano u otros idiomas no está soportado y probablemente produzca resultados deficientes.
- La normativa fiscal y contable citada es específica de Indonesia y puede cambiar; el modelo no incorpora actualizaciones automáticas de la legislación.
- Riesgo de alucinación en cálculos numéricos y referencias normativas, aunque el diseño de abstención mitiga parte del problema en los dominios evaluados.
- La precisión de ejecución SQLite es del 66,67%, por lo que aproximadamente un tercio de las consultas generadas no se validan por ejecución; es imprescindible un paso de verificación en producción.
- El adaptador requiere cargar el modelo base Qwen3-8B, lo que incrementa los requisitos de memoria frente a un modelo ya fusionado.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantías sobre la exactitud fiscal; la responsabilidad del cumplimiento normativo recae en el integrador.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía inexistente.
- No se documentan evaluaciones de sesgo ni de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-lora
- Version GGUF + Ollama: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-gguf
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusafin-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusafin-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusafin
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
