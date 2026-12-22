# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate

## Resumen

Chimpu qwen35-0.8b-v3-candidate (repo `SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate`) es un adaptador PEFT entrenado sobre el modelo base `unsloth/Qwen3.5-0.8B`, desarrollado por SZL Holdings. El adaptador esta orientado a tareas de agente de recibos (ReceiptAgent), es decir, procesamiento y gestion automatizada de documentos de tipo recibo o justificante. Se distribuye como adaptador LoRA/PEFT en formato safetensors, no como modelo completo.

Es relevante porque ejemplifica un caso de ajuste fino verticalizado sobre un modelo pequeno de 0,8B parametros, pensado para despliegue ligero en entornos con recursos limitados. Sin embargo, el propio autor declara que el estado del entrenamiento es "MEASURED_SMOKE_COMPLETED_NOT_QUALIFIED" y los resultados de evaluacion son de 3/6 en la bateria de pruebas, por lo que debe considerarse una version candidata y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only (base: `unsloth/Qwen3.5-0.8B`) |
| Parametros totales | 0,8B en el modelo base; parametros del adaptador: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (biblioteca `peft`) montado sobre el checkpoint `unsloth/Qwen3.5-0.8B`, por lo que hereda la arquitectura transformer decoder-only del modelo base. El repositorio ocupa 22,0 GB, lo que sugiere que incluye artefactos adicionales (banners, recibos de evaluacion, posibles checkpoints intermedios) mas alla del adaptador en si.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el entrenamiento se ejecuto en el marco de una doctrina SFT (`SZLHOLDINGS/szl-1-doctrine-sft`) y una fase de verticales (`SZLHOLDINGS/verticals-sft-v1`), pero no detalla hiperparametros ni datos. El informe de entrenamiento (`training_report.json`) tiene estado `MEASURED_SMOKE_COMPLETED_NOT_QUALIFIED`, lo que indica que la prueba de humo se completo pero no alcanzo el umbral de calidad exigido.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Especializacion declarada en tareas de agente de recibos (ReceiptAgent), segun el nombre del repositorio.
- Capacidad de razonamiento, codigo, matematicas, vision o audio: no disponible (no documentadas en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Extraccion de campos de recibos: el adaptador puede usarse para generar respuestas estructuradas a partir de texto de recibos (fecha, importe, comercio, conceptos) en un pipeline de OCR + LLM, siempre que se valide la salida porque el estado de calidad es candidato.
- Clasificacion de documentos contables: con un prompt de sistema adecuado, el adaptador puede etiquetar recibos por categoria de gasto en flujos de contabilidad automatizada.
- Asistente conversacional de gastos: integrado sobre el modelo base Qwen3.5-0.8B, puede mantener conversaciones breves sobre justificantes en aplicaciones de gestion de gastos personales o de empresa.
- Preprocesamiento en pipelines de facturacion: util como primer filtro para normalizar texto de recibos antes de pasarlo a un modelo mayor o a un sistema de reglas.
- Prototipado rapido de agentes documentales: por su tamano reducido (0,8B), permite iterar en local sobre arquitecturas de agente sin requerir GPU de gama alta.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye recibos de evaluacion (`eval_battery.json`, `estate-battery`) que lo convierten en un caso de estudio para metodologias de evaluacion reproducible de adaptadores.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la bateria de evaluacion propia del autor, con puntuacion 3/6 en todas las ejecuciones registradas:

| Recibo | Puntuacion | Estado | Modelo / carril | Curriculum |
|---|---|---|---|---|
| eval_battery.json | 3/6 | MEASURED | SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate | - |
| eval_battery_lane5_final.json | 3/6 | MEASURED | .../final | SZLHOLDINGS/szl-1-doctrine-sft |
| eval_battery_steward_root.json | 3/6 | MEASURED | SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate | SZLHOLDINGS/verticals-sft-v1 |
| estate-battery (dataset frontier-54-runs) | 3/6 | MEASURED | SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 0,8B, la inferencia en FP16 requiere aproximadamente 1,6-2 GB de VRAM para los pesos del modelo base, mas el adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base en cuantizacion; no hay recomendaciones especificas del autor.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que se cargue el modelo base junto con el adaptador.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar primero `unsloth/Qwen3.5-0.8B` y aplicar el adaptador con la libreria `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria (adaptadores LoRA para agentes de recibos sobre modelos de 0,8B). Como referencia estructural, el modelo base `unsloth/Qwen3.5-0.8B` es el punto de comparacion natural, pero no se han publicado metricas comparativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL ReceiptAgent qwen35-0.8b-v3-candidate | 0,8B (base) + adaptador | no disponible | 3/6 en bateria propia | apache-2.0 | Hugging Face (adaptador PEFT) |
| unsloth/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de adaptadores LoRA para recibos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de calidad: el autor declara explicitamente `MEASURED_SMOKE_COMPLETED_NOT_QUALIFIED` y un resultado de 3/6 en la bateria de evaluacion; no debe usarse en produccion sin validacion adicional.
- Version candidata: el nombre del repositorio incluye "v3-candidate", lo que indica que no es una version estable.
- Riesgo de alucinacion: al ser un modelo de 0,8B ajustado con LoRA, la tendencia a inventar campos o importes en tareas de extraccion es alta y requiere validacion post-procesado.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; el modelo base Qwen3.5-0.8B tiene capacidades multilingues, pero el adaptador no documenta que idiomas cubre.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `unsloth/Qwen3.5-0.8B` antes de desplegar.
- Dependencia del modelo base: el adaptador no es autonomo; requiere descargar y cargar el checkpoint base, lo que anade complejidad de despliegue.
- Documentacion incompleta: la model card no detalla datos de entrenamiento, hiperparametros ni contexto maximo, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de SZL Holdings: https://github.com/szl-holdings
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/receipts/eval_battery.json
- Dataset de benchmarks: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs
