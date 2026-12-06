# rehanmk/era-agent-v2-lora

## Resumen

era-agent-v2-lora es un ajuste fino (LoRA) publicado por el usuario rehanmk sobre el modelo base unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit, que a su vez es una version cuantizada en 4 bits del Qwen2.5-Coder-7B-Instruct de Alibaba. El resultado es un adaptador orientado a generacion de texto y, por herencia del modelo base, a tareas de codigo, entrenado con la libreria Unsloth y el stack TRL.

El modelo se distribuye como repositorio de 0,2 GB en formato safetensors, lo que sugiere que se trata de pesos LoRA (adaptador) y no de un modelo completo fusionado. La model card es minima: no documenta el dataset de entrenamiento, el numero de pasos, la composicion de datos ni resultados de evaluacion, por lo que la mayor parte de las capacidades tecnicas deben inferirse del modelo base Qwen2.5-Coder-7B.

Su relevancia es limitada y muy especifica: es un artefacto de experimentacion personal con cero descargas y cero likes en el momento de la consulta. Resulta util como ejemplo de pipeline de fine-tuning con Unsloth sobre Qwen2.5-Coder, pero no como modelo listo para produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA sobre Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7,6 mil millones (heredados del modelo base; el adaptador LoRA anade una fraccion no especificada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-Coder-7B; no verificada en este ajuste) |
| Tipos de cuantizacion | El modelo base de partida esta en 4 bits (bnb-4bit); el adaptador se publica en safetensors sin cuantizar |
| Idiomas soportados | en (segun la model card); el modelo base soporta oficialmente 29 idiomas, incluido el espanol |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB, compatible con transformers y text-generation-inference) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only con atencion por grupos de consultas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE, con 28 capas, 28 cabezas de atencion y 4 cabezas KV. El ajuste se realizo mediante LoRA sobre una version del modelo base cuantizada en 4 bits con bitsandbytes, usando Unsloth (que segun la model card acelera el entrenamiento 2x) y TRL.

No hay informacion publica sobre el dataset de entrenamiento, el numero de tokens vistos, la mezcla de datos, la presencia de RLHF o DPO, ni la configuracion exacta de LoRA (rango, alpha, modulos objetivo). La model card no documenta ninguna innovacion tecnica adicional mas alla del uso de Unsloth. El nombre "era-agent" sugiere un ajuste orientado a comportamiento agentico, pero esto no esta confirmado por ningun dato del repositorio.

## Capacidades

- Generacion de texto y codigo: hereda del modelo base Qwen2.5-Coder-7B-Instruct, especializado en generacion, explicacion y reparacion de codigo en decenas de lenguajes.
- Razonamiento matematico basico y resolucion de problemas de programacion.
- Soporte de tool calling y function calling, heredado del modelo base Instruct.
- Capacidad de agentes y razonamiento multi-paso, presumiblemente reforzada por el ajuste (no verificada).
- Capacidades multilingues del modelo base (29 idiomas), aunque la model card declara solo ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido con etiquetas think en este ajuste.

## Casos de uso

- Prototipado de asistentes de codigo: el adaptador puede cargarse sobre el modelo base en 4 bits para experimentar con respuestas especializadas sin reentrenar desde cero.
- Investigacion de fine-tuning: sirve como referencia reproducible de un pipeline Unsloth + TRL sobre Qwen2.5-Coder para comparar hiperparametros y tecnicas de LoRA.
- Generacion de codigo en entornos de desarrollo internos: integrable en editores o pipelines de CI/CD mediante la API de transformers o TGI, siempre con validacion humana.
- Automatizacion de tareas de refactorizacion: el modelo base es competente en transformaciones de codigo; el ajuste puede haberse orientado a este tipo de tareas (no confirmado).
- Experimentos de agentes con tool calling: aprovechando el soporte nativo del modelo base para llamadas a funciones en flujos multi-paso.
- Base para nuevos ajustes: al ser un adaptador pequeno (0,2 GB), es barato de versionar y combinar con otros adaptadores LoRA en investigacion.
- Educacion y demos: util para mostrar el ciclo completo de entrenamiento y publicacion de un modelo en Hugging Face con coste minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo completo en 4 bits: aproximadamente 5-6 GB de pesos, mas overhead de contexto (unos 8-10 GB en total con contexto moderado).
- VRAM en fp16/bf16: aproximadamente 15-16 GB de pesos.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para fp16; RTX 3060 12 GB o superior para 4 bits; A100/H100 para despliegues con contexto largo o alto throughput.
- Cabe en GPU de consumo: si, en 4 bits cabe en GPUs de 8-12 GB con contexto reducido.
- Opciones de despliegue: transformers (con bitsandbytes), text-generation-inference, vLLM (previa fusion del adaptador), llama.cpp/Ollama (requiere conversion a GGUF), Unsloth para carga rapida.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| era-agent-v2-lora | 7,6 B (base) | 32 768 (heredado) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32 768 | apache-2.0 | Hugging Face, ampliamente usado |
| DeepSeek-Coder-V2-Lite-Instruct | 16 B (MoE, 2,4 B activos) | 128 000 | licencia propia | Hugging Face |
| CodeLlama-7B-Instruct | 6,7 B | 16 384 | licencia Llama 2 | Hugging Face |

El ajuste no aporta ventajas documentadas frente al modelo base; su interes es experimental. Para produccion, Qwen2.5-Coder-7B-Instruct sin ajustar o CodeLlama son opciones mas contrastadas y con evaluaciones publicas.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, hiperparametros y evaluacion: no es posible verificar que el ajuste mejore al modelo base ni que no introduzca regresiones.
- Riesgo de alucinacion y de sobreajuste a un dataset desconocido, potencialmente sesgado.
- La model card declara solo ingles; el comportamiento en espanol u otros idiomas no esta verificado y puede degradarse respecto al modelo base.
- Al ser un adaptador LoRA, requiere cargar el modelo base (4 bits) para su uso; no es un modelo autonomo.
- Licencia apache-2.0 declarada, pero conviene verificar la compatibilidad con la licencia del modelo base y de los datos de entrenamiento, no documentados.
- Cero descargas y cero likes: sin evidencia de uso en comunidad ni validacion externa.
- No apto para produccion sin una evaluacion propia exhaustiva en la tarea objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/rehanmk/era-agent-v2-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Qwen2.5-Coder (modelo original): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
