# Seobin1107/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

Kanana 1.5 8B Instruct 2505 Persona LoRA es un adaptador LoRA (finetune) publicado por el usuario Seobin1107 sobre el modelo base kakaocorp/kanana-1.5-8b-instruct-2505, desarrollado originalmente por Kakao Corp. El adaptador está entrenado con Unsloth y orientado a la personalización de la persona del modelo en tareas de generación de texto en inglés.

Es relevante porque permite aplicar un ajuste ligero sobre un instruct model de 8B parámetros sin necesidad de reentrenar el modelo completo: el repo ocupa 0,1 GB, frente a la huella completa del modelo base. La ficha resulta útil para desarrolladores que quieran aplicar notebooks o adaptadores LoRA sobre checkpoints instruct existentes, aunque la model card es mínima y no detalla el dataset de entrenamiento, hiperparámetros ni benchmarks.

Al ser un adaptador LoRA, conviene evaluar su calidad como finetune experimental: tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia Apache 2.0 es compatible con uso comercial en los términos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer tipo Llama (modelo base kakaocorp/kanana-1.5-8b-instruct-2505) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base declara 8B en su nombre) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base soporta cuantizacion via transformers/TGI/Ollama, no detallado aqui) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); libreria transformers |
| Libreria | transformers, text-generation-inference, unsloth, trl |
| Tamano del repo | 0.1 GB |
| Modelo base | kakaocorp/kanana-1.5-8b-instruct-2505 |
| Datos de descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre el modelo base kakocorp/kanana-1.5-8b-instruct-2505, que es un transformer decoder-only tipo Llama. El adaptador se entrenó con Unsloth (según la model card, "2x faster") y el stack incluye TRL y transformers. La model card no detalla rango de LoRA, parámetros de entrenamiento, número de tokens vistos ni composición del dataset; solo declara idioma inglés.

No se especifican técnicas de alineación adicionales (RLHF/DPO) en la información disponible, ni innovaciones como decodificación especulativa o atención lineal. Se desconoce si el adaptador modifica solo proyecciones q/k/v/o o también MLP o capas de embedding. La ausencia de información sobre el corpus de "persona" hace imposible evaluar sesgos o cobertura temática del finetune.

## Capacidades

- Generación de texto en inglés sobre el checkpoint instruct base.
- Presumible ajuste de persona/estilo conversacional (por el sufijo "Persona-LORA"), sin detalles documentados.
- Herencia de las capacidades del modelo base kakaocorp/kanana-1.5-8b-instruct-2505 (razonamiento, código, matemáticas) sujeta a posible degradación por el finetune.
- Compatible con `text-generation-inference` y con el ecosistema transformers; endpoints compatible según metadatos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card; no hay evidencia de otros idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Experimentación de personalización sin reentrenar el base: cargar el adaptador LoRA con PEFT y comparar respuestas frente al modelo original en tareas de conversación; útil por el bajo peso (0,1 GB).
- Prototipado de chatbots con estilo concreto: el sufijo "Persona" sugiere uso para fijar tono/voz; adecuado en investigación y demos, no en producción sin evaluación.
- Evaluación comparativa de LoRA vs base: integrar el adaptador en benchmarks de generación en inglés (MMLU, HumanEval) para medir degradación o mejora.
- Fine-tuning reproducible en notebooks: el repo declara uso de Unsloth y TRL, por lo que sirve como referencia de hiperparámetros para ajustar otros modelos de 8B.
- Despliegue ligero con TGI: al ser compatible con text-generation-inference y transformers, puede servirse sobre una sola GPU consumer cargando el base en cuantización y aplicando el adaptador.
- Investigación de sesgos y alineación: usar el adaptador para estudiar cómo un finetune pequeño altera el comportamiento del modelo en inglés (persona, seguridad, respuestas en dominios sensibles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones contra otros modelos; tampoco hay datos de descargas que permitan inferir adopción.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base (8B) junto con el adaptador:
  - FP16/BF16: ~16 GB de VRAM.
  - INT8: ~8-9 GB.
  - INT4 (GGUF/AWQ/GPTQ): ~5-6 GB.
  - El adaptador LoRA añade una fracción mínima (repo de 0,1 GB).
- GPU recomendadas: A100 40GB, H100 80GB (servido con TGI o vLLM); RTX 4090 (24GB) en BF16/INT8; RTX 4080/3090 (16-24GB) en INT8/INT4.
- En consumer GPU: sí cabe en RTX 4090/3090 (FP16), RTX 4080/4070 Ti (INT8/INT4) y GPUs de 12 GB con cuantización INT4.
- Opciones de despliegue: transformers + PEFT (merge o carga de adaptador), text-generation-inference (soporte declarado), vLLM (mediante merge del adaptador), llama.cpp/Ollama (requiere exportar un modelo cuantizado fusionado para GGUF). Unsloth para reentrenamiento o exportación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| Seobin1107/kanana-1.5-8b-instruct-2505-Persona-LORA | Adaptador LoRA sobre base 8B | no disponible | LoRA | apache-2.0 | no disponible | Hugging Face |
| kakaocorp/kanana-1.5-8b-instruct-2505 | 8B | no disponible en esta ficha | Instruct | apache-2.0 (según adaptador) | no disponible | Hugging Face |
| Otros instruct 8B tipo Llama de dominio público | 8B | 8K-128K según variante | Instruct | varía | no disponible | Hugging Face |

No es posible una comparativa cuantitativa rigurosa con los datos proporcionados: no hay benchmarks, ni contexto, ni tamaño exacto de parámetros activos del adaptador.

## Limitaciones y advertencias

- Model card mínima: no hay información sobre dataset, hiperparámetros LoRA, prompt template ni evaluación; el uso en producción requiere validación propia.
- Riesgo de alucinación herencia del modelo base instruct; no se ha medido el impacto del finetune.
- Idioma declarado solo inglés; comportamiento en castellano u otros idiomas no garantizado.
- Sesgos: desconocidos; el ajuste "Persona" puede introducir estilos o valores específicos sin documentar.
- Licencia apache-2.0 compatible con uso comercial, pero debe respetarse también la licencia del modelo base kakaocorp/kanana-1.5-8b-instruct-2505.
- Al ser un adaptador LoRA, hay que cargarlo con PEFT sobre el base; no funciona como modelo standalone sin fusionar o sin especificar `base_model`.
- Cero descargas y cero likes: sin evidencia de validación comunitaria.
- Compatibilidad TGI/endpoints declarada en metadatos, pero sin configuración probada documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Seobin1107/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth (repo): https://github.com/unslothai/unsloth
- TRL: no disponible
- Paper: no disponible
- Blog o demo: no disponible
