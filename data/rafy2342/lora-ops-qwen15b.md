# rafy2342/lora-ops-qwen15b

## Resumen

`rafy2342/lora-ops-qwen15b` es un repositorio de Hugging Face que no contiene un modelo entrenado, sino un flujo de trabajo reproducible de fine-tuning con QLoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario rafy2342 con licencia Apache-2.0 y está etiquetado como `peft`, `lora`, `qlora` y `llmops`. Su propósito es servir de receta de referencia para adaptar un modelo de 1.500 millones de parámetros en una sola GPU.

El repositorio incluye tres piezas de código: un script de entrenamiento (`train/train_lora.py`) que carga el modelo base en 4 bits, aplica un adaptador LoRA de rango 16 y registra el experimento con MLflow; un comparador de evaluación (`eval/compare.py`) que mide la tasa de validez de esquema y el solapamiento entre las salidas del modelo base y las del adaptador; y un fragmento de despliegue con vLLM que permite intercambiar múltiples adaptadores LoRA sin reiniciar el servidor.

La relevancia de este repositorio es metodológica más que de rendimiento: documenta un ciclo completo de entrenamiento, evaluación y servicio para adaptadores pequeños, pero no publica los pesos del adaptador ni resultados medidos sobre datos reales. Cualquier evaluación de calidad debe realizarse ejecutando el propio pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA de rango 16 no declara recuento en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4 bits (bitsandbytes) para el modelo base; el adaptador se entrena en precision estandar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para el codigo; el modelo base se rige por la licencia de investigacion de Qwen (segun la model card) |
| Formato de pesos | No se publican pesos del adaptador; la configuracion de ejemplo esta en `adapter/adapter_config.example.json` |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura nueva: el adaptador LoRA se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El entrenamiento se realiza con QLoRA, es decir, el modelo base se carga cuantizado a 4 bits mediante bitsandbytes y solo se actualizan los parámetros del adaptador de rango 16. El script `train/train_lora.py` orquesta el entrenamiento con las librerías `transformers`, `peft`, `trl` y `datasets`, y registra métricas y artefactos en MLflow.

La innovación técnica del repositorio no está en el algoritmo de adaptación, sino en la integración del ciclo MLOps: entrenamiento trazado con MLflow, evaluación comparativa base frente a adaptador mediante `eval/compare.py`, y despliegue multi-LoRA con vLLM para intercambiar adaptadores sin reiniciar el servidor. No se documentan datos de entrenamiento concretos (número de tokens, composición del dataset ni si hubo RLHF o DPO); el usuario debe aportar su propio fichero JSONL.

## Capacidades

- Generación de texto en el modelo base Qwen2.5-1.5B-Instruct (el adaptador hereda estas capacidades y las modula según el dataset de ajuste).
- Fine-tuning parametrizado mediante LoRA de rango 16 con cuantización 4 bits del modelo base.
- Evaluación automática de salidas mediante tasa de validez de esquema y solapamiento entre base y adaptador.
- Servicio multi-LoRA con vLLM, que permite cargar y descargar adaptadores en caliente.
- Trazabilidad de experimentos con MLflow.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible en la información proporcionada para el adaptador; dependen del modelo base y del dataset usado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Ajuste de un modelo pequeño a un dominio concreto en una sola GPU: el script `train/train_lora.py` permite entrenar un adaptador LoRA de rango 16 sobre un JSONL propio con el modelo base en 4 bits, lo que reduce el consumo de VRAM a niveles de GPU de consumo.
- Evaluación comparativa base frente a adaptador en pipelines de CI: `eval/compare.py` calcula la tasa de validez de esquema y el solapamiento entre las salidas del modelo base y las del adaptador, lo que permite detectar regresiones antes de desplegar.
- Servicio multi-tenant con adaptadores intercambiables: el fragmento de vLLM (`serving/vllm-serve.sh`) permite atender a varios clientes con adaptadores distintos sin reiniciar el servidor, útil en plataformas que ofrecen fine-tuning como servicio.
- Prototipado de asistentes de dominio con presupuesto reducido: al partir de un modelo de 1.500 millones de parámetros, el coste de entrenamiento y de inferencia es bajo, adecuado para pruebas de concepto antes de escalar a modelos mayores.
- Trazabilidad de experimentos en equipos de ML: la integración con MLflow permite versionar hiperparámetros, datasets y métricas de cada ejecución de ajuste.
- Formación y transferencia de conocimiento: el repositorio sirve como material didáctico para explicar el ciclo completo de QLoRA, desde la carga en 4 bits hasta el despliegue con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El fichero `results/sample-compare.json` se genera ejecutando `eval/compare.py` sobre fixtures sintéticos y no constituye una medición real del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen2.5-1.5B-Instruct y de la cuantización elegida.
- VRAM estimada para entrenamiento QLoRA: no disponible en la información proporcionada; el uso de 4 bits en el modelo base y un adaptador de rango 16 sugiere que cabe en una GPU de consumo, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponibles en la información proporcionada.
- Opciones de despliegue: vLLM (incluido en `serving/vllm-serve.sh` con soporte multi-LoRA). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| rafy2342/lora-ops-qwen15b | 1.500 M (base) + adaptador LoRA rango 16 | No disponible | Apache-2.0 (codigo) | No se publican pesos del adaptador |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | No disponible en la informacion proporcionada | Licencia de investigacion de Qwen | Pesos publicados en Hugging Face |
| Adaptadores LoRA genericos sobre Qwen2.5-1.5B | 1.500 M (base) + adaptador | Depende del base | Variable segun autor | Habitualmente publicados en Hugging Face |

La comparativa se limita a estos tres casos porque la información proporcionada no incluye otros modelos comparables. La diferencia clave es que este repositorio publica el código del pipeline, no los pesos del adaptador.

## Limitaciones y advertencias

- Los pesos del adaptador no están incluidos en el repositorio: deben generarse ejecutando `train/train_lora.py`, que requiere una GPU.
- Las predicciones de `eval/fixtures/` son muestras escritas a mano para probar el comparador; la propia model card advierte que no son salidas medidas del modelo.
- `results/sample-compare.json` se genera sobre fixtures sintéticos y no debe interpretarse como rendimiento real.
- La licencia Apache-2.0 cubre el código, pero el modelo base Qwen2.5-1.5B-Instruct se rige por la licencia de investigación de Qwen; hay que revisarla antes de redistribuir pesos derivados.
- Sesgos conocidos: no disponibles en la información proporcionada; dependen del modelo base y del dataset de ajuste.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- El repositorio no documenta datos de entrenamiento ni hiperparámetros más allá del rango 16 y la cuantización 4 bits, lo que dificulta reproducir resultados concretos.

## Enlaces

- Hugging Face: https://huggingface.co/rafy2342/lora-ops-qwen15b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
