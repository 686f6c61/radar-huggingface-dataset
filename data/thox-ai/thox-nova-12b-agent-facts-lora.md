# Thox-ai/thox-nova-12b-agent-facts-lora

## Resumen

`thox-nova-12b-agent-facts-lora` es un adaptador LoRA (PEFT) publicado por Thox-ai sobre el modelo base `google/gemma-4-12b-it`. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con un conjunto de datos denominado THOX-facts para el agente Nova, con el objetivo de inyectar hechos y conocimiento de dominio sobre los productos y la propia empresa Thox en un modelo conversacional de 12.000 millones de parametros.

El repositorio ocupa 0,9 GB y contiene unicamente los pesos del adaptador (no el modelo base completo), junto con los ficheros de evaluacion de las puertas de factualidad de THOX. El adaptador no se ha publicado como modelo listo para produccion: la propia model card indica que falla las puertas de factualidad de empresa (media 1,442 frente a un umbral de 3,0 en 13 prompts) y que no debe promocionarse ni publicarse como release.

Es relevante ahora porque ejemplifica una practica creciente: publicar adaptadores LoRA especificos de dominio acompanados de evaluaciones de factualidad verificables, en lugar de modelos completos. Para desarrolladores, sirve como referencia para entender como se evalua la factualidad de un adaptador y para reproducir el pipeline PEFT sobre Gemma 4 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso `google/gemma-4-12b-it` |
| Parametros totales | No disponible el numero exacto del adaptador; el modelo base es de 12.000 millones de parametros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun el campo `language: en`) |
| Licencia | `gemma` (Gemma Terms of Use) |
| Formato de pesos | `safetensors` (adapter PEFT, r=16, alpha=32) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA con rango r=16 y alpha=32 sobre el modelo base `google/gemma-4-12b-it`, un transformer denso de 12.000 millones de parametros. El entrenamiento se realizo por SFT (supervised fine-tuning) sobre un conjunto de datos llamado THOX-facts orientado al agente Nova. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas posteriores como RLHF o DPO.

La innovacion practica del repositorio no esta en la arquitectura (LoRA estandar) sino en su sistema de evaluacion: incluye ficheros de "puertas de factualidad" (`thox_factuality_gate.json` y `thox_gate_company.json`) que registran respuestas por prompt, puntuaciones medias, umbrales y veredicto. Segun estos datos, el adaptador obtiene 2,154 sobre 3,0 en la suite de producto (12 prompts) y 1,442 sobre 3,0 en la suite de empresa (13 prompts), con 0 respuestas fabricadas en ambas, lo que indica que aunque no inventa hechos, la calidad de las respuestas factuales queda por debajo del umbral exigido.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Gemma 4 12B.
- Conversacion multi-turno (tag `conversational`).
- Inyeccion de hechos especificos del dominio THOX/Nova Agent mediante el adaptador LoRA.
- Evaluaciones de factualidad integradas en el repositorio con resultados por prompt.
- Hereda del modelo base las capacidades de razonamiento, codigo y matematicas no verificadas especificamente para el adaptador.
- Soporte de tool calling, agentes y thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Reproducir el pipeline de evaluacion de factualidad: cargar el adaptador con `PeftModel.from_pretrained` y ejecutar los ficheros `thox_factuality_gate.json` y `thox_gate_company.json` para validar el comportamiento frente a un umbral de 3,0 por respuesta, util como plantilla para construir gates de factualidad propios.
- Investigacion en fine-tuning de dominio: servir como caso de estudio de un adaptador LoRA r=16, alpha=32 sobre un modelo de 12B, comparando el efecto en factualidad antes y despues del SFT.
- Base para experimentos internos de Thox-ai: el propio autor lo etiqueta como `not-for-release` y lo destina a iteracion interna, por lo que su uso practico inmediato es como punto de partida para reentrenar o corregir el adaptador.
- Auditoria de alucinacion: los ficheros de evaluacion permiten medir la tasa de respuestas fabricadas (0 en ambas suites) y comparar tecnicas de mitigacion de alucinacion en modelos conversacionales.
- Fine-tuning adicional: dado que es un adaptador PEFT de 0,9 GB, puede fusionarse o combinarse con otros adaptadores sobre Gemma 4 12B en entornos con GPUs de 24 GB o superiores, reduciendo el coste frente a reentrenar el modelo completo.
- Docencia y prototipado: ejemplo didactico de como publicar un adaptador PEFT con su evaluacion en Hugging Face Hub y de como documentar el estado `not-for-release`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son las puertas de factualidad internas de THOX:

| Fichero de gate | Suite | Prompts | Puntuacion media | Umbral | Respuestas fabricadas | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | producto | 12 | 2,154 | 3,0 | 0 | FAIL |
| `thox_gate_company.json` | empresa | 13 | 1,442 | 3,0 | 0 | FAIL |

## Requisitos de hardware

- VRAM estimada para el modelo base (12.000 millones de parametros): aproximadamente 24 GB en fp16/BF16; 12-14 GB en cuantizacion de 8 bits; 7-9 GB en cuantizacion de 4 bits. El adaptador LoRA anade menos de 1 GB.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia sin cuantizar; L40S o A6000 (48 GB) como alternativas; RTX 4090 (24 GB) cabe en fp16 al limite y con holgura en precision reducida o cuantizada.
- GPUs de consumo: cabe en RTX 4090 (24 GB), RTX 3090 (24 GB), y en GPUs de 12-16 GB solo con cuantizacion de 4/8 bits del modelo base.
- Opciones de despliegue: transformers con la libreria `peft` (metodo documentado en la model card); llama.cpp, Ollama y vLLM requieren fusionar previamente el adaptador con el modelo base (`merge_and_unload`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Thox-ai/thox-nova-12b-agent-facts-lora` | Adaptador LoRA sobre 12B | No disponible | Adapter PEFT | `gemma` | Publico, estado `not-for-release` |
| `google/gemma-4-12b-it` (modelo base) | 12B | No disponible | Denso | `gemma` | Publico |
| Adaptadores LoRA de dominio genericos sobre Gemma | Variable | No disponible | Adapter PEFT | Variable | No disponible como comparativa concreta |

No se han identificado modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no supera sus propias puertas de factualidad: puntuacion media 2,154/3,0 en producto y 1,442/3,0 en empresa. El autor lo etiqueta explicitamente como `not-for-release` y recomienda no publicarlo ni promocionarlo.
- Solo soporta ingles (`language: en`); no hay evidencia de capacidades multilingues.
- La model card advierte que el texto original la describia como repositorio privado o interno, aunque ahora es publico en Hugging Face Hub; los terminos de licencia y los resultados de evaluacion siguen aplicandose.
- La licencia `gemma` impone restricciones de uso comercial y requiere cumplir los Gemma Terms of Use; hay que revisar dichos terminos antes de cualquier despliegue comercial.
- Riesgo de alucinacion: la suite de producto muestra puntuaciones por debajo del umbral aunque con 0 respuestas fabricadas; la calidad factual en dominios no cubiertos por THOX-facts no esta evaluada.
- No se publican datos de longitud de contexto efectiva del adaptador ni resultados de benchmarks estandar, por lo que no se puede garantizar rendimiento general.
- No dispone de evaluacion de tool calling ni de comportamiento agente, pese a su uso previsto en el agente Nova.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-agent-facts-lora
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Documentacion de Thox-ai: https://thox.ai/docs
