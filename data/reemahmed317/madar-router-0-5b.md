# ReemAhmed317/madar-router-0.5b

## Resumen

madar-router-0.5b es un adaptador LoRA publicado por el usuario ReemAhmed317 en Hugging Face, entrenado mediante SFT (supervised fine-tuning) con TRL sobre una base que la model card identifica como kjarni-ai_Qwen2.5-0.5B-Instruct_1796777047, es decir, un modelo Qwen2.5-0.5B-Instruct. El repositorio contiene unicamente los pesos del adaptador (8.798.208 parametros en formato safetensors), no el modelo completo, por lo que su uso requiere cargar la base Qwen2.5-0.5B-Instruct y aplicar el adaptador mediante PEFT.

El nombre del modelo sugiere un uso como "router" o enrutador, aunque la model card no documenta esta funcion ni el dataset de entrenamiento. La informacion disponible es muy limitada: no se especifican idiomas, licencia, composicion de datos ni resultados de evaluacion. El repositorio es de 0.1 GB y no registra descargas ni likes en el momento de la consulta.

Por su tamano (0.5B de parametros en la base) y su naturaleza de adaptador LoRA, el modelo esta orientado a experimentacion ligera, clasificacion o enrutamiento de consultas en entornos con recursos limitados, mas que a tareas de generacion de alta calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 8.798.208 (solo adaptador LoRA); base Qwen2.5-0.5B-Instruct de aproximadamente 0.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base Qwen2.5-0.5B-Instruct soporta 32.768 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible; el repo incluye safetensors y GGUF |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT 0.18.1) sobre una base Qwen2.5-0.5B-Instruct. La arquitectura subyacente es un transformer decoder-only con atencion causal estandar, propio de la familia Qwen2.5. El entrenamiento se realizo con SFT usando TRL 0.23.1, Transformers 5.18.0, PyTorch 2.13.0+cu130, Datasets 4.8.4 y Tokenizers 0.23.3.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, ni si hubo etapas de RLHF o DPO. La model card no incluye informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional, heredada de la base Qwen2.5-0.5B-Instruct.
- Posible funcion de enrutamiento o clasificacion de consultas, sugerida por el nombre "router", aunque no documentada.
- Soporte de tool calling: no disponible de forma explicita en la model card; la base Qwen2.5-Instruct lo soporta, pero no se confirma que el adaptador lo preserve.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Enrutamiento de consultas en un pipeline RAG: el modelo podria clasificar la intencion del usuario y dirigir la peticion al submodelo o herramienta adecuada, aprovechando su tamano reducido para baja latencia.
- Clasificacion de tickets de soporte: con un adaptador SFT pequeno se puede afinar para etiquetar categorias de incidencias en un sistema de atencion al cliente.
- Prototipado rapido de asistentes conversacionales: al ser un LoRA sobre 0.5B, permite iterar en local con recursos minimos antes de escalar a modelos mayores.
- Filtrado y preprocesado de prompts: decidir si una consulta requiere un modelo grande o puede resolverse con uno pequeno.
- Experimentacion academica con PEFT/TRL: sirve como ejemplo reproducible de un flujo SFT con Unsloth y TRL.
- Despliegue en edge o CPU: la base de 0.5B cuantizada en GGUF puede ejecutarse en dispositivos con poca memoria, aunque no se confirma el soporte del adaptador en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la base Qwen2.5-0.5B-Instruct en fp16 ocupa aproximadamente 1 GB; el adaptador LoRA anade unos 35 MB en fp32 (8.798.208 parametros x 4 bytes).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090); tambien cabe en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU.
- Opciones de despliegue: transformers + PEFT (fusionando el adaptador), vLLM tras fusion, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. El repo incluye un archivo GGUF, pero no se detalla si corresponde al adaptador o al modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| madar-router-0.5b | 8.798.208 (adaptador) sobre base 0.5B | no disponible | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0.5B | 32.768 tokens | Apache 2.0 (segun el modelo original) | Hugging Face |
| SmolLM2-360M-Instruct | 0.36B | 8.192 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa se basa en caracteristicas generales de los modelos alternativos; no hay datos de rendimiento del modelo evaluado para contrastar.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido.
- No se documenta el dataset de entrenamiento, por lo que se desconocen sesgos introducidos por el SFT.
- Riesgo de alucinacion inherente a la base Qwen2.5-0.5B, agravado por la falta de evaluacion del adaptador.
- El modelo es un adaptador: no funciona de forma autonoma sin cargar la base Qwen2.5-0.5B-Instruct.
- La model card contiene referencias incompletas ("fine-tuned version of [None]"), lo que dificulta la trazabilidad.
- Sin descargas ni likes, no hay evidencia de validacion por la comunidad.
- Idiomas soportados no confirmados; el comportamiento multilingue depende de la base.
- No se especifican hiperparametros del LoRA (r, alpha, dropout), lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ReemAhmed317/madar-router-0.5b
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- Qwen2.5-0.5B-Instruct (base probable): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
