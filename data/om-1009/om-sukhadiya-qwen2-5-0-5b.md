# om-1009/om-sukhadiya-qwen2.5-0.5b

## Resumen

Om Sukhadiya Assistant es un ajuste fino supervisado (SFT) del modelo Qwen2.5-Coder-0.5B-Instruct, desarrollado por el usuario om-1009. Se trata de un modelo especializado de muy pequeno tamano (494 millones de parametros) disenado para actuar como asistente personal de Om Sukhadiya y proporcionar informacion sobre la ubicacion del campus de Mediadesign Hochschule (MDH) en Berlin. El modelo parte de la base instructiva de Qwen2.5-Coder, orientada originalmente a generacion de codigo, y se ha adaptado mediante LoRA y SFT para tareas conversacionales muy acotadas.

Con apenas 0.5B de parametros, el modelo esta pensado para ejecutarse en hardware muy modesto, incluso en CPU o en GPUs de consumo con poca VRAM. Su relevancia es limitada fuera del caso de uso concreto para el que fue entrenado, pero resulta un ejemplo representativo de como un modelo base pequeno puede especializarse rapidamente mediante SFT para un dominio cerrado. La licencia Apache 2.0 facilita su reutilizacion y experimentacion.

El modelo se distribuye en formatos safetensors y GGUF, lo que permite su uso tanto en frameworks de inferencia estandar como en herramientas de escritorio como LM Studio. Su ventana de contexto hereda la del modelo base Qwen2.5, aunque la model card no la especifica de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5, no confirmada) |
| Tipos de cuantizacion | GGUF (se menciona el archivo om-assistant-qwen2.5-0.5b.gguf); safetensors en precision original |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2.5, un transformer decoder-only con atencion causal estandar. Parte del checkpoint Qwen/Qwen2.5-Coder-0.5B-Instruct, un modelo instructivo de 0.5B parametros orientado a generacion de codigo. Sobre esa base se aplico un ajuste fino supervisado (SFT) mediante LoRA, segun indican las etiquetas de la model card (sft, lora). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La innovacion tecnica es minima: se trata de una especializacion de dominio mediante fine-tuning ligero sobre un modelo base ya existente. El objetivo del ajuste es que el modelo responda como asistente personal de Om Sukhadiya y proporcione detalles de ubicacion del campus MDH Berlin (Franklinstrasse 28-29, 10587 Berlin). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a respuestas de asistente personal.
- Respuesta a preguntas sobre la ubicacion del campus de Mediadesign Hochschule (MDH) Berlin.
- Personalizacion como asistente del autor del modelo (Om Sukhadiya).
- Hereda del base Qwen2.5-Coder-0.5B-Instruct cierta capacidad de generacion de codigo, aunque el SFT puede haberla degradado.
- Soporte de plantilla de prompt ChatML (indicado en la model card para LM Studio).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Asistente personal de Om Sukhadiya: el modelo responde a preguntas sobre el propio autor y su contexto, gracias al SFT especifico aplicado sobre la base instructiva.
- Informacion de ubicacion del campus MDH Berlin: puede responder consultas sobre la direccion Franklinstrasse 28-29, 10587 Berlin, util para orientar a visitantes o estudiantes.
- Demostracion de fine-tuning con LoRA: sirve como ejemplo didactico de como especializar un modelo de 0.5B mediante SFT para un dominio cerrado.
- Despliegue en entornos con recursos minimos: con 494M de parametros cabe en CPU o GPUs de consumo, permitiendo prototipos locales sin infraestructura dedicada.
- Chatbot de escritorio con LM Studio: la model card documenta el uso directo en LM Studio con plantilla ChatML y temperatura 0.1-0.3, adecuado para pruebas locales.
- Pruebas de integracion con endpoints compatibles: la etiqueta endpoints_compatible sugiere que puede servirse en infraestructuras de inferencia estandar para experimentacion.
- Base para futuros ajustes: al estar bajo Apache 2.0 y en formato safetensors, puede reutilizarse como punto de partida para otros SFT de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494M parametros), menos de 0.5 GB en cuantizacion GGUF de 4 bits.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, GTX 1660) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 1-2 GB de VRAM libre, e incluso en Raspberry Pi o sistemas embebidos con la cuantizacion adecuada.
- Opciones de despliegue: LM Studio (documentado en la model card), llama.cpp para GGUF, y frameworks compatibles con safetensors como Transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en hardware moderno, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| om-1009/om-sukhadiya-qwen2.5-0.5b | 494M | no disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen2.5-Coder-0.5B-Instruct (base) | 0.5B | 32K (segun Qwen, no confirmado en esta ficha) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | 32K (segun Qwen, no confirmado en esta ficha) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8K (segun Hugging Face) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar de la familia Qwen2.5 y alternativas pequenas; no se dispone de datos de rendimiento comparativo para este ajuste concreto.

## Limitaciones y advertencias

- Modelo altamente especializado: su utilidad fuera del caso de uso (asistente de Om Sukhadiya y ubicacion MDH Berlin) es muy limitada.
- Riesgo de alucinacion elevado en temas generales, dado el reducido tamano (0.5B) y el SFT estrecho.
- Solo soporta ingles segun la etiqueta de idioma; no se garantiza calidad en castellano u otros idiomas.
- El SFT sobre un modelo orientado a codigo puede haber degradado sus capacidades originales de programacion.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5 hereda los sesgos potenciales de los datos de entrenamiento originales.
- La longitud de contexto no se especifica en la model card; conviene verificar el limite real antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo contiene informacion personal del autor; conviene revisar implicaciones de privacidad.
- No apto para tareas que requieran razonamiento complejo, tool calling o agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/om-1009/om-sukhadiya-qwen2.5-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Familia Qwen2.5: https://huggingface.co/Qwen
- LM Studio: https://lmstudio.ai
