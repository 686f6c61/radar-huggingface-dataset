# SaarAI/AfriqueQwen3.5-4B-kin-sft-v3

## Resumen

AfriqueQwen3.5-4B-kin-sft-v3 es un ajuste fino supervisado (SFT) del modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, desarrollado por SaarAI con el objetivo de mejorar el rendimiento en kinyarwanda (codigo ISO `rw`). Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la familia Qwen3.5, con 4.539.265.536 parametros totales (aproximadamente 4,5 mil millones) y un repositorio de 9,1 GB en formato safetensors.

El modelo parte de una base instructiva multilingue entrenada para 50 idiomas africanos y aplica un ajuste fino completo (full-finetune) mediante llama-factory sobre un dataset SFT especifico de kinyarwanda. Esto lo convierte en una pieza relevante para la comunidad de PLN de bajos recursos, donde los modelos de proposito general suelen tener un rendimiento deficiente en idiomas con poca representacion en los corpus de preentrenamiento.

Es relevante ahora porque demuestra la viabilidad de especializar modelos de ~4B parametros en idiomas africanos concretos mediante SFT, manteniendo capacidades conversacionales y multilingues (rw, en) con una licencia permisiva CC-BY-4.0, aunque el acceso esta restringido en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; no se detalla la configuracion interna (numero de capas, atencion, etc.) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | kinyarwanda (rw), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3.5, que en su variante base es un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline `image-text-to-text`). El ajuste realizado por SaarAI es un full-finetune (no LoRA ni QLoRA) sobre el checkpoint instructivo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, que a su vez fue entrenado para 50 idiomas africanos. El entrenamiento se realizo con llama-factory, una herramienta estandar para SFT, lo que sugiere el uso de un dataset conversacional en formato instruccion-respuesta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset SFT de kinyarwanda, ni si se aplicaron tecnicas adicionales como RLHF, DPO o decodificacion especulativa. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste fino. La unica innovacion destacable es el propio proceso de especializacion de un modelo multilingue de 50 idiomas hacia un idioma concreto de bajos recursos.

## Capacidades

- Generacion de texto conversacional en kinyarwanda e ingles, con enfasis en el primero tras el SFT.
- Procesamiento multimodal image-text-to-text (heredado de la base Qwen3.5), aunque no se detalla el alcance real de la vision tras el ajuste.
- Razonamiento y respuesta a instrucciones en formato chat (pipeline `text-generation`, tag `conversational`).
- Capacidades multilingues limitadas a los idiomas declarados (rw, en); no se garantiza transferencia a otros idiomas africanos de la base.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Atencion al cliente en kinyarwanda: el modelo puede gestionar conversaciones multi-turno en rw para empresas que operan en Ruanda, aprovechando el SFT especifico frente a modelos genericos que degradan en este idioma.
- Traduccion asistida rw-en: util como motor de traduccion o post-edicion en pipelines de localizacion, dado que cubre ambos idiomas declarados.
- Generacion de contenido educativo: redaccion de materiales escolares y resumenes en kinyarwanda para plataformas de e-learning con recursos limitados.
- Asistentes conversacionales para ONG y administracion publica: despliegue de chatbots de informacion ciudadana en rw, donde la escasez de modelos especializados es critica.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer y resumir texto de formularios o capturas en entornos con documentacion bilingue rw/en.
- Investigacion en PLN de bajos recursos: servir como checkpoint de referencia para experimentos de SFT en idiomas africanos, comparando tecnicas de ajuste completo frente a PEFT.
- Moderacion y clasificacion de texto en rw: uso como base para tareas de etiquetado o filtrado de contenido en kinyarwanda tras un ajuste adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9 GB solo para pesos (4,54B parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda 12-16 GB minimo.
- En cuantizacion de 8 bits: ~5 GB de pesos; en 4 bits: ~2,5-3 GB de pesos (estimacion teorica, no se publican variantes cuantizadas oficiales).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en produccion con contexto largo y batching; L40S o RTX 6000 Ada como alternativas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16 con margen, y en RTX 3090/4080 (16-24 GB) con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving; llama.cpp/Ollama solo si se generan pesos GGUF propios, ya que el repo no los incluye.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| SaarAI/AfriqueQwen3.5-4B-kin-sft-v3 | 4,54B | no disponible | rw, en | CC-BY-4.0 | Restringido (gated) |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (base) | ~4B | no disponible | 50 idiomas africanos | no disponible | no disponible |
| Qwen3.5-4B (familia base) | ~4B | no disponible | multilingue | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo, lo que puede complicar su uso en pipelines automatizados.
- Sesgos conocidos: no documentados, pero al derivar de un modelo entrenado principalmente con datos multilingues, es probable que arrastre sesgos de esos corpus, especialmente en representacion de idiomas africanos.
- Riesgo de alucinacion: inherente a los modelos de ~4B parametros; no se han publicado evaluaciones de fidelidad en kinyarwanda.
- Limitaciones de contexto e idioma: solo se declaran rw y en; el rendimiento fuera de estos idiomas no esta garantizado. La longitud de contexto no se especifica, lo que impide planificar casos de uso con documentos largos.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones de la base McGill-NLP y de Qwen3.5, que pueden imponer terminos adicionales.
- Caveat para produccion: al ser un SFT de tercera generacion sobre una base instructiva, no se documentan evaluaciones de regresion; es recomendable validar el modelo en tareas concretas antes de desplegarlo, especialmente en vision, donde el ajuste pudo degradar capacidades de la base.
- No se publican variantes cuantizadas ni datos de throughput, lo que obliga a realizar pruebas de rendimiento propias.

## Enlaces

- Hugging Face: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-kin-sft-v3
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- llama-factory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
