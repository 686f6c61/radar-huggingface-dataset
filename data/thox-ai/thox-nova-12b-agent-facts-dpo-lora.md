# Thox-ai/thox-nova-12b-agent-facts-dpo-lora

## Resumen

thox-nova-12b-agent-facts-dpo-lora es un adaptador LoRA (PEFT) desarrollado por Thox-ai sobre el modelo base google/gemma-4-12b-it. Se trata de un ajuste fino orientado a mejorar la factualidad del modelo en el dominio de "hechos" de la empresa THOX (producto y datos corporativos), entrenado mediante DPO (Direct Preference Optimization) sobre el conjunto denominado THOX-facts (Nova Agent). El adaptador tiene rango r=16 y alpha=32, y ocupa 0.4 GB en el repositorio.

El modelo es relevante como ejemplo de adaptación ligera y específica de dominio sobre un modelo de 12B, con un enfoque centrado en reducir fabricaciones (alucinaciones) en preguntas factuales sobre la compañía. Sin embargo, la propia model card indica que el adaptador no supera los umbrales de calidad establecidos por THOX: ambas puertas de evaluación (producto y compañía) obtienen veredicto FAIL, y el estado declarado es "not-for-release" (uso interno, no publicar ni promocionar).

Aunque el repositorio es público en Hugging Face (nota de visibilidad del 2026-12-23), las limitaciones de uso y los resultados de evaluación siguen aplicando. El adaptador está etiquetado únicamente para inglés y hereda la licencia Gemma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12b-it) con adaptador LoRA (PEFT) |
| Parametros totales | 12B en el modelo base; adaptador LoRA r=16, alpha=32 (tamano de repo 0.4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | gemma (licencia Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/gemma-4-12b-it, un modelo transformer de 12B de parametros. La adaptación se realiza mediante LoRA con rango r=16 y alpha=32, lo que permite ajustar el modelo con un coste de almacenamiento reducido (0.4 GB en el repositorio) sin modificar los pesos originales del modelo base.

El entrenamiento se ha realizado con DPO (Direct Preference Optimization) sobre el conjunto de datos THOX-facts, dentro del proyecto Nova Agent de Thox-ai. El objetivo es mejorar la factualidad del modelo en preguntas sobre hechos de la compañía y de producto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o SFT.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 4 12B IT.
- Ajuste especifico para responder a preguntas factuales sobre productos y datos corporativos de THOX (dominio THOX-facts).
- Capacidad de razonamiento y generacion de codigo heredada del modelo base (no evaluada de forma especifica en este adaptador).
- Soporte multilingue limitado al ingles segun la model card.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- No se documenta un modo de razonamiento explicito (thinking mode) en la informacion proporcionada.

## Casos de uso

- Asistente interno de soporte sobre productos THOX: el adaptador se integraria sobre gemma-4-12b-it para responder consultas del equipo interno sobre caracteristicas y datos de producto, aprovechando el ajuste DPO en el dominio THOX-facts. Debe usarse solo en entornos internos dado el veredicto FAIL de las puertas de evaluacion.
- Evaluacion de tecnicas de DPO para reduccion de alucinaciones: el adaptador sirve como caso de estudio de un pipeline DPO con puertas de factualidad medibles (mean score 2.206 y 1.827 frente a umbral 3.0) para investigar por que el ajuste no alcanza el umbral.
- Base para iteraciones de ajuste fino: al ser un LoRA r=16 sobre un 12B, permite experimentar con nuevos datasets de hechos corporativos y comparar contra esta linea base fallida antes de promover un adaptador a produccion.
- Investigacion sobre adaptadores PEFT de dominio: util para estudiar el comportamiento de LoRA de rango bajo en tareas de factualidad y medir la degradacion o mejora respecto al modelo base.
- Prototipado de agentes conversacionales en ingles: el modelo base Gemma 4 12B IT permite conversaciones multi-turno; el adaptador anade el sesgo hacia hechos THOX, aunque sin garantia de calidad por el FAIL declarado.
- Referencia de gobernanza de modelos: el repositorio documenta un flujo de puertas de evaluacion (gate files con prompts, scores y veredictos) que puede replicarse como plantilla para control de calidad de adaptadores internos.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles son las puertas de factualidad de THOX, copiadas el 2026-12-23 desde los ficheros del repositorio:

| Fichero de puerta | Suite | Prompts | Puntuacion media | Umbral | Prompts con respuesta fabricada | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | product | 12 | 2.206 | 3.0 | 1 | FAIL |
| `thox_gate_company.json` | company | 13 | 1.827 | 3.0 | 0 | FAIL |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base gemma-4-12b-it. En precision bf16, un modelo de 12B requiere aproximadamente 24 GB de VRAM solo para pesos, mas overhead de contexto y KV cache; el adaptador LoRA anade un coste minimo adicional (0.4 GB en disco).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o similares para inferencia en bf16 con contexto amplio. En consumer GPU, una RTX 4090 (24 GB) puede ser justa para bf16 sin cuantizar; con cuantizacion a 8 bits o 4 bits del modelo base es viable en GPUs de 16-24 GB.
- Cabe en consumer GPU: si, con cuantizacion del modelo base (por ejemplo, 4 bits) en GPUs de 16 GB o superiores; en bf16 requiere GPUs de 24 GB o mas.
- Opciones de despliegue: el adaptador se carga con PEFT (`PeftModel.from_pretrained`) sobre transformers; para serving se puede fusionar el adaptador con el modelo base y desplegar con vLLM, TGI o llama.cpp (este ultimo tras conversion a GGUF del modelo fusionado). Ollama es posible tras conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-nova-12b-agent-facts-dpo-lora | 12B (base) + LoRA r=16 | No disponible | FAIL en puertas THOX (2.206 / 1.827 vs umbral 3.0) | gemma | Publico en HF, estado not-for-release |
| google/gemma-4-12b-it (modelo base) | 12B | No disponible | No disponible en esta ficha | gemma | Publico en HF |
| Otros adaptadores LoRA de dominio sobre Gemma | Variable | No disponible | No disponible | gemma (heredada) | Variable |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Estado declarado "not-for-release": la model card indica explicitamente que el adaptador falla la puerta de hechos de la compania THOX y que no debe publicarse ni promocionarse. Aunque el repositorio es publico, el uso en produccion no esta respaldado por los resultados de evaluacion.
- Ambas puertas de factualidad obtienen veredicto FAIL: puntuacion media de 2.206 (producto) y 1.827 (compania) frente a un umbral de 3.0, con 1 prompt con respuesta fabricada en la suite de producto.
- Riesgo de alucinacion: el ajuste DPO no ha logrado eliminar las fabricaciones en el dominio objetivo; persiste al menos una respuesta fabricada en la evaluacion de producto.
- Idioma: solo ingles segun la model card; no hay soporte documentado para castellano u otros idiomas.
- Licencia: licencia Gemma del modelo base, con las restricciones de uso comercial que esta establece; es necesario revisar los terminos de la licencia Gemma antes de cualquier uso comercial.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar google/gemma-4-12b-it y aplicar el LoRA con PEFT.
- Longitud de contexto y cuantizaciones: no documentadas en la informacion disponible, lo que dificulta planificar despliegues con contextos largos.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; se heredan los del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-agent-facts-dpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Documentacion de Thox: https://docs.thox.ai
