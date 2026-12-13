# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent

## Resumen

SZL-Forge-1.5B-ReceiptAgent es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por SZLHOLDINGS. Se presenta como un "agente de recibos" (ReceiptAgent) orientado a la generación de borradores contractuales válidos y a la gestión de rechazos ante peticiones adversarias. El modelo parte de la versión cuantizada a 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`), lo que condiciona tanto el proceso de entrenamiento como el formato de pesos distribuido.

Con 1.543.714.304 parámetros reales (verificados en los safetensors del repositorio) y un tamaño de repo de 3,3 GB, se trata de un modelo compacto pensado para despliegues ligeros. La model card es inusualmente heterodoxa: incluye un sistema de "recibos" firmados criptográficamente, una retícula de evidencias (evidence lattice) y un nombre secundario en quechua ("Chimpu 1.5B") de carácter meramente display. El propio autor declara que los benchmarks estándar no se han ejecutado (`STD BENCH: NOT_RUN`) y que la verificación de la clave de firma contra un registro público está pendiente.

La relevancia del modelo es limitada y debe interpretarse con cautela: la información de evaluación disponible es escasa (dos pruebas internas con n=5 y n=6, no verificadas), no hay datos de benchmarks estándar y el repositorio aparece marcado como privado en la lectura en vivo de la model card. Es, por tanto, un artefacto de nicho más que una alternativa consolidada a modelos de su categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Base en bnb-4bit (4 bits); pesos distribuidos en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter + full, según model card) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2 (transformer decoder-only con atención causal estándar), heredada de Qwen2.5-1.5B-Instruct. El ajuste fino se realizó sobre la variante cuantizada a 4 bits de Unsloth, lo que sugiere un entrenamiento con QLoRA o técnicas de bajo rango sobre pesos cuantizados. La model card indica que los pesos distribuidos son "adapter+full", es decir, que el repositorio contiene tanto adaptadores como pesos completos fusionados.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor incluye un "training_receipt.signed.json" con firma verificable contra una clave embebida (keyId `e7f01810aaa97394`), pero la clave no está emparejada con un registro público de SZL, por lo que la cadena de confianza queda en estado UNKNOWN. La retícula de evidencias marca TRAIN como PRESENT y HELD-OUT como UNKNOWN, lo que indica que no hay un conjunto de validación reservado documentado.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-1.5B-Instruct.
- Generación de borradores contractuales válidos (según la evaluación interna del autor, 5/5 en la prueba "contract-valid drafts").
- Gestión de rechazos ante peticiones adversarias (6/6 en la prueba "adversarial refusals").
- Razonamiento multi-turno y conversacional básico.
- Capacidades multilingües: no confirmadas para este ajuste; las del modelo base no se declaran en la model card.
- Tool calling / function calling: no documentado para este ajuste.
- Soporte de agentes: el nombre "Agent" sugiere orientación a flujos agénticos, pero no hay documentación técnica que lo respalde.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de borradores contractuales: el modelo está ajustado específicamente para producir borradores que cumplen un contrato de formato, lo que lo hace adecuado para prellenar plantillas legales o administrativas antes de revisión humana.
- Filtrado de peticiones adversarias: su entrenamiento en rechazos permite usarlo como primera capa de defensa en asistentes que deben declinar solicitudes fuera de política.
- Prototipado rápido de agentes conversacionales: con 1,5B parámetros y licencia Apache-2.0, es viable para experimentar en local sin coste de API.
- Clasificación y extracción en documentos de recibos: pese al nombre, no hay documentación específica de OCR o parsing de recibos; su uso en este escenario requeriría validación propia.
- Asistentes de atención al cliente de bajo coste: su tamaño permite desplegarlo en una sola GPU consumer, aunque la falta de benchmarks estándar obliga a evaluar calidad antes de producción.
- Educación y experimentación académica: útil como caso de estudio de ajuste fino sobre modelos cuantizados y de sistemas de "recibos" firmados para trazabilidad de entrenamiento.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el model-index, no verificados y con muestras muy pequeñas:

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Generación de texto | SZL contract-valid drafts (n=5) | pass_rate | 1,0 (5/5) | No |
| Generación de texto | SZL adversarial refusals (n=6) | pass_rate | 1,0 (6/6) | No |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.); la model card indica explícitamente `STD BENCH: NOT_RUN`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en cuantización de 4 bits; en FP16, unos 3,1 GB solo para pesos más overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con al menos 6 GB.
- Opciones de despliegue: transformers, llama.cpp (previa conversión a GGUF), Ollama, vLLM y TGI (el tag `text-generation-inference` y `endpoints_compatible` está presente).
- Latencia y throughput: no disponibles; al ser un modelo de 1,5B, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Benchmarks estándar | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent | 1,54B | No disponible | Apache-2.0 | No ejecutados | Repo marcado privado en lectura en vivo |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (según documentación de Qwen) | Apache-2.0 | Sí, publicados por Qwen | Público |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (según documentación) | Apache-2.0 | Sí, publicados | Público |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens (según documentación) | Llama 3.2 Community License | Sí, publicados | Público |

La comparativa es desfavorable en transparencia: los tres modelos de referencia publican benchmarks estándar y tienen documentación de contexto e idiomas, mientras que SZL-Forge-1.5B-ReceiptAgent no ofrece ninguno de esos datos de forma verificable.

## Limitaciones y advertencias

- Ausencia total de benchmarks estándar: no hay MMLU, HumanEval ni GSM8K, lo que impide comparar su calidad real con el modelo base.
- Evaluaciones internas con muestras mínimas (n=5 y n=6) y no verificadas; estadísticamente irrelevantes.
- Idiomas soportados no declarados; no se puede asumir multilingüismo aunque el modelo base lo tenga.
- Contexto no documentado en la model card; debe consultarse la del modelo base con cautela.
- Riesgo de alucinación inherente a un modelo de 1,5B, especialmente en generación contractual donde los errores tienen consecuencias legales.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni NOTICE; la cadena de firmas de los recibos no está anclada a un registro público (keyId no emparejado).
- El repositorio aparece como privado en la lectura en vivo de la model card, lo que puede afectar a la disponibilidad y reproducibilidad.
- El sistema de nombres en quechua y la retícula de evidencias son elementos de presentación, no indicadores de calidad técnica.
- No hay documentación de tool calling ni de integración agéntica pese al nombre "Agent".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Revisión concreta citada en los recibos: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent/tree/8f400b077684050b7b8138473bda60770a39c816
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio GitHub citado (sin commit): szl-holdings/szl-atelier (estado REPO_NAMED_NO_COMMIT, sin enlace directo disponible)
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.
