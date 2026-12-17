# sina-gto/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

`kanana-1.5-8b-instruct-2505-Persona-LORA` es un adaptador LoRA publicado por el usuario sina-gto sobre el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`, un modelo de lenguaje de 8.000 millones de parametros desarrollado por Kakao Corp. El adaptador se ha entrenado con Unsloth y TRL para especializar el comportamiento del modelo base en un estilo de "persona" concreto, segun indica el nombre del repositorio.

El modelo base Kanana 1.5 es un transformer decoder-only de la familia instruct, orientado a generacion de texto y conversacion en ingles y coreano (aunque la model card del adaptador solo declara `en`). El adaptador ocupa aproximadamente 0,1 GB en el repositorio, lo que confirma que se trata de pesos LoRA y no de un modelo completo.

Es relevante porque muestra un flujo de trabajo reproducible de ajuste fino ligero sobre un modelo instruct de 8B con licencia Apache 2.0, util para desarrolladores que quieran personalizar el tono o el rol de un asistente sin reentrenar el modelo completo. No obstante, el repositorio no incluye informacion sobre el dataset de entrenamiento, hiperparametros ni evaluaciones, por lo que su calidad y comportamiento real no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Kanana 1.5 8B) + adaptador LoRA |
| Parametros totales | 8B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar, no detallada aqui) |
| Idiomas soportados | en (segun la model card del adaptador) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); libreria transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `kakaocorp/kanana-1.5-8b-instruct-2505`, un transformer decoder-only de 8B parametros de la familia Kanana 1.5 de Kakao Corp. El adaptador LoRA se entreno con Unsloth (que segun la model card acelera el entrenamiento 2x) y TRL, lo que indica un pipeline estandar de fine-tuning supervisado (SFT) con `peft`/LoRA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni sobre la configuracion del LoRA (rango, alpha, modulos objetivo). El nombre "Persona-LORA" sugiere que el objetivo es ajustar el estilo o rol del asistente, pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base instruct Kanana 1.5 8B.
- Razonamiento y respuesta a instrucciones en ingles (idioma declarado en la model card).
- Ajuste de estilo o "persona" mediante el adaptador LoRA (segun el nombre del repositorio; sin documentacion adicional).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Asistentes conversacionales con tono personalizado: el adaptador permite aplicar un estilo o rol concreto sobre el modelo base sin reentrenar los 8B parametros, reduciendo coste y tiempo de iteracion.
- Prototipado rapido de chatbots de dominio: cargar el modelo base en transformers y aplicar el LoRA con `peft` para experimentar con variantes de persona en entornos de investigacion.
- Fine-tuning ligero en hardware consumer: al ser un adaptador LoRA de ~0,1 GB, se puede entrenar y distribuir en GPUs de gama media (por ejemplo RTX 3090/4090 con cuantizacion 4-bit via Unsloth).
- Evaluacion comparativa de tecnicas de personalizacion: usar este adaptador como referencia frente a otros LoRA o frente al modelo base sin ajustar.
- Integracion en pipelines de text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` indican compatibilidad con despliegue en TGI y endpoints gestionados.
- Educacion y experimentacion con LoRA: ejemplo practico de fine-tuning con Unsloth + TRL sobre un modelo instruct de 8B con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base 8B en FP16: ~16 GB; en cuantizacion 4-bit (GPTQ/AWQ/bitsandbytes): ~5-6 GB.
- El adaptador LoRA anade un consumo minimo (~0,1 GB en disco; en memoria, unos cientos de MB segun rango).
- GPU recomendadas para FP16: A100 40GB, H100, L40S, RTX 4090 (24 GB) con margen.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers + peft (carga del adaptador), text-generation-inference (tag `text-generation-inference`), vLLM (con soporte LoRA), llama.cpp/Ollama si se fusiona el adaptador en el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kanana-1.5-8b-instruct-2505-Persona-LORA (este) | 8B + LoRA | no disponible | Apache 2.0 | Adaptador de persona sobre Kanana 1.5 8B |
| kakaocorp/kanana-1.5-8b-instruct-2505 (base) | 8B | no disponible | Apache 2.0 | Modelo instruct original sin personalizacion |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Alternativa popular de 8B instruct |
| Qwen2.5 7B Instruct | 7B | 128K | Apache 2.0 | Alternativa Apache 2.0 de tamano similar |

La comparativa se basa en caracteristicas generales de categoria; no hay datos de rendimiento del adaptador para comparar en benchmarks.

## Limitaciones y advertencias

- No hay documentacion sobre el dataset de entrenamiento del LoRA, por lo que se desconocen sesgos introducidos y posibles sobreajustes a la persona objetivo.
- Riesgo de alucinacion heredado del modelo base; el adaptador no mitiga este comportamiento y podria acentuarlo si el dataset de persona contiene afirmaciones no verificadas.
- La model card declara solo ingles (`en`), aunque el modelo base Kanana soporta coreano; el adaptador podria degradar el rendimiento en coreano.
- Longitud de contexto no documentada en el repositorio del adaptador; debe consultarse la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base y los datos de entrenamiento del LoRA sean compatibles con uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni de pruebas en produccion.
- El adaptador requiere cargar el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505` para funcionar; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/sina-gto/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
