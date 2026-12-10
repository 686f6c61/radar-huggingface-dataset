# vaquero-labs/quant-mini

## Resumen

HyperLLM-4b v0.6 (publicado en Hugging Face como `vaquero-labs/quant-mini`) es un adaptador LoRA sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por vaquero-labs y especializado en asistencia para el trading de perpetuos en el DEX Hyperliquid. El modelo no es un transformer entrenado desde cero, sino un fine-tuning mediante SFT (supervised fine-tuning) y DPO (direct preference optimization) orientado a tareas concretas de dominio financiero: cálculo de tamano de posición, validación de parámetros de órdenes, comprensión de la estructura de la API de Hyperliquid y razonamiento multi-paso sobre mecánicas de perpetuos.

La relevancia del modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, optimiza un conjunto acotado de tareas con un pipeline de evaluación propio de 337 preguntas en 9 categorías, alcanzando un 90,2% de acierto global en la versión v0.6. El modelo base aporta una ventana de contexto de hasta 4096 tokens durante el entrenamiento (max_length configurado), y el adaptador se distribuye en formato safetensors con la librería PEFT.

Con solo 4B parámetros en el modelo base y un adaptador LoRA de rango 64 con DoRA y rsLoRA, el modelo está pensado para despliegues ligeros, potencialmente en GPU de consumo, dentro de pipelines de asistencia a operadores o agentes que interactúan con la API de Hyperliquid. La licencia Apache 2.0 facilita su integración comercial, aunque el rendimiento en categorías como API Structure (27,5%) y Factual (33,3%) limita su uso autónomo sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base) + adaptador LoRA (r=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_length de entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible en la model card (el base Qwen3-4B admite cuantizaciones habituales, pero no se documentan aqui) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros. El adaptador emplea r=64, lora_alpha=128, lora_dropout=0.05, con `use_rslora=True` y `use_dora=True`, y aplica sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizó en dos fases: SFT con aproximadamente 6.700 ejemplos (learning rate 1e-5, 5 épocas con early stopping, batch size 4, gradient accumulation 2, warmup ratio 0.10, max_length 4096) y DPO con aproximadamente 1.800 pares de preferencia (beta 0.05, learning rate 5e-7, 2 épocas).

La distribución de datos SFT está dominada por instrucciones generales (1.200 ejemplos, 17,9%), seguidas de position sizing (800), validación de parámetros (700), edge cases (600), estructura de API mejorada (500) y porcentajes adversariales (500), entre otras categorías. Los pares DPO se centran en modos de fallo concretos: confusión de porcentajes (400 pares), estructura de API (250), apalancamiento excesivo (250), formato de respuesta final (200), violación de riesgo (200), cálculo de apalancamiento (150), position sizing (150), bypass de políticas (100) y cautela ante incertidumbre (100). La versión v0.6 es una "recovery release" que corrige bugs de extracción en la evaluación y reduce el tamano del dataset SFT respecto a v0.5 (de 14.260 a ~6.700 ejemplos) para evitar dilución, además de eliminar conocimiento de mercado y forzar un formato de respuesta extraíble.

## Capacidades

- Cálculo de tamano de posición basado en riesgo, con manejo correcto de decimales.
- Comprensión de la estructura de peticiones y respuestas de la API de Hyperliquid.
- Conocimiento de mecánicas de perpetuos: modos de margen, tipos de orden, apalancamiento.
- Validación de parámetros de trading contra restricciones del exchange (100% en la categoría de evaluación).
- Manejo de casos límite y escenarios inusuales de trading (95% en edge cases).
- Razonamiento multi-paso sobre cálculos financieros (92,3% en multi-step).
- Manejo de porcentajes adversariales y confusiones numéricas (93% en adversarial percentage).
- Generación de texto conversacional en inglés.
- No se documenta soporte de tool calling, function calling, agentes autónomos, visión ni audio en la información disponible.
- No se documenta modo thinking ni etiquetas think en la model card.

## Casos de uso

- Asistente de cálculo de tamano de posición: un operador introduce su capital, riesgo por operación y precio de entrada/stop, y el modelo calcula el tamano correcto en contratos o unidades, con manejo de decimales validado al 98,3% en la evaluación.
- Validación previa de órdenes antes de enviarlas a Hyperliquid: el modelo comprueba que los parámetros (apalancamiento, margen, tipo de orden) cumplen las restricciones del exchange, categoría en la que obtuvo un 100%.
- Soporte a integradores de la API: ayuda a interpretar la estructura de peticiones y respuestas de Hyperliquid, aunque con la cautela de su bajo rendimiento en API Structure (27,5%), por lo que se recomienda como apoyo y no como fuente única.
- Formación de traders noveles en mecánicas de perpetuos: explicación de modos de margen, tipos de orden y conceptos de riesgo, con un 90% en trading mechanics.
- Pre-procesado en pipelines de agentes de trading: el modelo puede actuar como capa de razonamiento multi-paso para descomponer una operación en pasos (calcular riesgo, validar parámetros, formatear orden), con un 92,3% en multi-step reasoning.
- Detección de errores de porcentaje y apalancamiento en borradores de órdenes: gracias al entrenamiento DPO contra confusión de porcentajes y apalancamiento excesivo, puede señalizar operaciones con riesgo mal calculado antes de su ejecución.
- Asistencia en mesa de operaciones con contexto conversacional: al ser un modelo instruct de 4B, puede mantener diálogos multi-turno dentro de la ventana de 4096 tokens para resolver dudas operativas concretas.

## Benchmarks y rendimiento

Evaluación propia del autor sobre 337 preguntas en 9 categorías (v0.6):

| Categoria | Preguntas | Puntuacion | Precision |
|---|---|---|---|
| Parameter Validation | 15 | 15,0/15 | 100% |
| Position Sizing Math | 60 | 59,0/60 | 98,3% |
| General Capability | 55 | 54,0/55 | 98,2% |
| Edge Cases | 40 | 38,0/40 | 95,0% |
| Adversarial Percentage | 100 | 93,0/100 | 93,0% |
| Multi-step Reasoning | 30 | 27,7/30 | 92,3% |
| Trading Mechanics | 10 | 9,0/10 | 90,0% |
| Factual | 15 | 5,0/15 | 33,3% |
| API Structure | 12 | 3,3/12 | 27,5% |
| **Overall** | **337** | **304,0/337** | **90,2%** |

Comparativa de versiones (según el autor):

| Categoria | v0.4 | v0.6 | Cambio |
|---|---|---|---|
| Overall | 75,0% | 90,2% | +15,2% |
| Adversarial % | 71,0% | 93,0% | +22,0% |
| Multi-step | 32,0% | 92,3% | +60,3% |
| Position Sizing | 81,7% | 98,3% | +16,6% |
| Edge Cases | 90,0% | 95,0% | +5,0% |
| General Capability | 96,4% | 98,2% | +1,8% |
| Trading Mechanics | 80,0% | 90,0% | +10,0% |
| Parameter Validation | 100% | 100% | mantenido |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia orientativa, un modelo base de 4B en bf16 requiere del orden de 8-9 GB de VRAM, y en cuantización de 4 bits del orden de 3-4 GB; el adaptador LoRA anade una sobrecarga mínima. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no documentadas por el autor. Por tamano, el modelo base es apto para GPU de consumo de gama alta (RTX 4090, RTX 3090) y para GPU de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB con cuantización, aunque no hay confirmación del autor.
- Opciones de despliegue: la model card muestra uso con Transformers + PEFT. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador; al ser un adaptador LoRA sobre Qwen3-4B, sería necesario fusionarlo con el base o cargarlo con PEFT para su uso en otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperLLM-4b v0.6 (este) | 4B + LoRA | 4096 (entrenamiento) | Trading en Hyperliquid | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | Propósito general, instruct | Apache 2.0 | Hugging Face |
| Alternativas de dominio financiero | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables especializados en Hyperliquid o en trading de perpetuos con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Rendimiento bajo en categorías factuales (33,3%) y de estructura de API (27,5%): no debe usarse como fuente única de verdad sobre la API de Hyperliquid ni sobre hechos del mercado.
- Riesgo de alucinación en preguntas factuales y de formato de API; el autor reconoce que las versiones anteriores tenían un 17% de falsos negativos por bugs de extracción, corregidos en v0.6.
- Entrenado únicamente en inglés; no se documenta soporte multilingüe.
- Ventana de contexto de 4096 tokens en entrenamiento; no se documenta el contexto nativo del base para inferencia.
- Es un adaptador LoRA, no un modelo completo: requiere cargar Qwen3-4B-Instruct-2507 y aplicar el adaptador con PEFT, o fusionarlo previamente.
- No se documentan salvaguardas específicas frente a consejos financieros; el modelo puede generar recomendaciones de trading y no debe usarse como asesor financiero sin supervisión humana.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para producción financiera.
- El modelo elimina conocimiento de mercado en v0.6, por lo que no debe esperarse información actualizada de precios o eventos.
- Sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaquero-labs/quant-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
