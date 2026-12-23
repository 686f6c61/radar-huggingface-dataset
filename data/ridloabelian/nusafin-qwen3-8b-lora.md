# ridloabelian/nusafin-qwen3-8b-lora

## Resumen

NusaFin-8B v1.0 LoRA es un adaptador PEFT (LoRA) sobre el modelo base Qwen/Qwen3-8B, desarrollado por Ridlo Abelian como parte de la suite NusaStack v2.4. Está especializado en razonamiento financiero, contabilidad SAK EMKM, fiscalidad para pymes indonesias (PP 55/2022, PPh 21 TER, PPh 23, PMK 131/2024 con PPN 11/12 y Coretax), reconciliación de pagos QRIS, marketplace y BI-FAST, evaluación de crédito KUR, cálculo de DSCR y BEP, detección de fraude OJK y generación de SQL verificado mediante ejecución real en SQLite (text-to-SQL).

El modelo resuelve un problema muy concreto: la falta de asistentes en indonesio que combinen conocimiento normativo contable-fiscal con capacidad de ejecutar consultas SQL verificables sobre bases de datos de pymes. El adaptador se distribuye en formato safetensors con PEFT y requiere cargar el modelo base Qwen3-8B (Apache-2.0) para su uso. El repositorio ocupa 0,4 GB, lo que corresponde únicamente a los pesos del adaptador LoRA.

La relevancia actual radica en su enfoque "verifiable clean-room": el conjunto de evaluación nusafin-bench contiene 2.340 preguntas verificadas con Python y sqlite3, sin fugas entre particiones, y el adaptador demuestra mejoras sustanciales frente al Qwen3-8B sin ajustar en métricas de exactitud verificable y pureza de idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3-8B) |
| Parametros totales | No disponible (adaptador LoRA de rango r=32; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | Adaptador en safetensors; existe version GGUF Q4_K_M + lora-f16 en ridloabelian/nusafin-qwen3-8b-gguf |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32) entrenado sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. El entrenamiento se realizó en una NVIDIA A100-SXM4-40GB (39,5 GB de VRAM) en precisión nativa bf16 durante 2 épocas, con 226 pasos de optimizador, tamaño de lote efectivo de 16 y tasa de aprendizaje de 0,00015, alcanzando una pérdida de validación de 1,0835.

El conjunto de datos de entrenamiento y evaluación es nusafin-bench, un dataset "clean-room" de 2.340 preguntas verificadas mediante Python y sqlite3, con cero fugas entre particiones. La innovación técnica principal es el enfoque de "Live SQLite Execution-Verified Text-to-SQL": el modelo genera consultas SQL que se validan ejecutándolas contra una base de datos SQLite real, lo que permite una evaluación objetiva y verificable. El adaptador también se entrenó para mantener la pureza del idioma indonesio en las etiquetas think y evitar la deriva hacia otros idiomas.

## Capacidades

- Generación de texto y razonamiento financiero en indonesio.
- Contabilidad conforme a SAK EMKM (norma contable para pymes indonesias).
- Cálculo y razonamiento fiscal: PP 55/2022, PPh 21 TER, PPh 23, PMK 131/2024 (PPN 11/12) y Coretax.
- Reconciliación de pagos QRIS, marketplace y BI-FAST.
- Evaluación de crédito KUR al 6 %, cálculo de DSCR y punto de equilibrio (BEP).
- Detección de fraude según criterios OJK.
- Generación de SQL verificado mediante ejecución en SQLite (text-to-SQL).
- Modo de razonamiento con etiquetas think en indonesio (pureza del 100 % según la model card).
- Abstención estricta cuando falta información o no procede generar SQL.
- Soporte de conversación multi-turno (pipeline text-generation, conversacional).
- No se menciona soporte de tool calling, function calling ni capacidades de visión o audio en la información disponible.

## Casos de uso

- Asistencia contable para pymes indonesias: el modelo puede generar asientos y estados conforme a SAK EMKM a partir de descripciones en indonesio, aprovechando su entrenamiento específico en la norma.
- Cálculo fiscal automatizado: interpreta consultas sobre PPh 21 TER, PPh 23 y PPN 11/12 bajo PMK 131/2024 y Coretax, reduciendo errores en la liquidación de impuestos de pequeñas empresas.
- Reconciliación de cobros QRIS y marketplace: el modelo puede cruzar transacciones de pagos QRIS, marketplace y BI-FAST contra registros contables y señalar discrepancias.
- Generación de SQL sobre bases de datos de pymes: gracias a la capacidad text-to-SQL verificada por ejecución en SQLite, puede traducir preguntas de negocio en consultas SQL ejecutables y comprobadas.
- Evaluación de solicitudes de crédito KUR: calcula DSCR y BEP para determinar la viabilidad de un préstamo KUR al 6 %, con abstención cuando faltan datos.
- Detección de fraude financiero: aplica criterios OJK para identificar patrones sospechosos en transacciones y alertar al analista.
- Chatbot de atención al usuario financiero en indonesio: mantiene conversaciones multi-turno con contexto y pureza de idioma, adecuado para soporte a pymes.
- Verificación de cumplimiento normativo: responde consultas sobre obligaciones fiscales y contables con abstención explícita cuando la información es insuficiente.

## Benchmarks y rendimiento

Evaluación sobre conjunto no visto (n = 360 preguntas, 60 por cada uno de 6 dominios):

| Metrica (n = 360 unseen) | Qwen/Qwen3-8B sin ajustar | NusaFin-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exactitud verificable global | 13,89 % | 63,06 % | +49,17 pp |
| Exactitud de ejecución SQLite (text_to_sql_umkm, n = 60) | 0,00 % | 66,67 % | +66,67 pp |
| Pureza de etiquetas think en indonesio | 0,00 % | 100,00 % | +100,00 pp |
| Tasa de deriva a no indonesio (menor es mejor) | 36,11 % | 0,00 % | -36,11 pp |
| Completitud de pasos de rúbrica | 19,56 % | 87,13 % | +67,57 pp |
| Dominio de fraude OJK y abstención (n = 60) | 71,67 % | 100,00 % | +28,33 pp |
| Abstención estricta por falta de información o SQL (n = 40) | 86,84 % | 100,00 % | +13,16 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,4 GB en disco; el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM, en cuantización Q4_K_M alrededor de 5-6 GB y en Q8 alrededor de 9 GB.
- GPU recomendadas: NVIDIA A100-SXM4-40GB fue la utilizada para el entrenamiento; para inferencia son adecuadas A100, H100, L40S, RTX 4090 (24 GB) y RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 12 GB o más usando cuantización Q4_K_M; también en equipos con 8 GB mediante cuantizaciones más agresivas.
- Opciones de despliegue: vLLM, llama.cpp, Ollama (existe versión GGUF Q4_K_M + lora-f16 en ridloabelian/nusafin-qwen3-8b-gguf), TGI y PEFT con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaFin-8B v1.0 LoRA | 8B (base) + LoRA r=32 | No disponible | Finanzas y contabilidad indonesia, text-to-SQL | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3-8B | 8B | No disponible | Propósito general multilingüe | Apache-2.0 | Hugging Face |
| Modelos financieros en indonesio específicos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa más relevante es frente al Qwen/Qwen3-8B sin ajustar, ya que el adaptador mejora la exactitud verificable en +49,17 pp y la pureza de idioma en +100 pp. No se dispone de datos de otros modelos financieros en indonesio comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en indonesio; su uso en otros idiomas no está soportado y la model card reporta una tasa de deriva a no indonesio del 0 % tras el ajuste, lo que sugiere un comportamiento deliberadamente restringido al indonesio.
- Es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3-8B, lo que implica aceptar también la licencia del modelo base.
- El conocimiento normativo (SAK EMKM, PP 55/2022, PMK 131/2024, Coretax) está limitado a la fecha de entrenamiento; cambios legislativos posteriores no estarán reflejados.
- Riesgo de alucinación en cálculos fiscales y contables: aunque el modelo incorpora abstención estricta (100 % en el conjunto de evaluación), en producción pueden aparecer respuestas incorrectas y se recomienda verificación humana.
- La evaluación se realizó sobre un conjunto de 360 preguntas; el rendimiento en dominios no cubiertos por nusafin-bench no está medido.
- La exactitud de ejecución SQLite es del 66,67 %, por lo que aproximadamente un tercio de las consultas generadas en el dominio text_to_sql_umkm pueden fallar en ejecución.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base.
- No se dispone de información sobre sesgos demográficos o culturales más allá de la evaluación de deriva de idioma.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-lora
- Versión GGUF + Ollama: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-gguf
- Dataset nusafin-bench: https://huggingface.co/datasets/ridloabelian/nusafin-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusafin-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusafin
- Informe técnico arXiv: https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
