# textclf/Qwen3-Coder-Next-TQ-4bit

## Resumen

Qwen3-Coder-Next-TQ-4bit es una cuantizacion a 4 bits del modelo Qwen3-Coder-Next, desarrollado originalmente por el equipo Qwen de Alibaba. La cuantizacion la firma el usuario textclf utilizando CQ, el esquema de cuantizacion de ThousandML que no requiere datos de calibracion. El modelo base es un mixture of experts (MoE) orientado a generacion de codigo, con 80.000 millones de parametros totales, aproximadamente 3.000 millones activos por token y una ventana de contexto de 262.144 tokens.

El objetivo de esta version es reducir el coste de despliegue del modelo original manteniendo la calidad: las capas lineales, incluidos todos los expertos enrutados, se almacenan en CQ de 4 bits, mientras que embeddings, normalizaciones, routers y la capa de salida permanecen en 16 bits. Ademas, cualquier matriz cuya metrica de error normalizado supere -22 dB se conserva automaticamente en 16 bits, lo que actua como red de seguridad frente a degradaciones localizadas.

Es relevante ahora porque permite servir un modelo de codigo de escala 80B en infraestructura mucho mas modesta que la requerida por los pesos en bf16, con una API compatible con OpenAI a traves de vLLM y un plugin de cuantizacion especifico. El repositorio ocupa 41,8 GB y la licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture of experts (qwen3_next), cuantizado con CQ |
| Parametros totales | 80.000 millones (modelo base); el Hub reporta 752.270.080 por contar tensores empaquetados en 4 bits |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | CQ 4-bit en capas lineales y expertos enrutados; 16-bit en embeddings, norms, routers y capa de salida; fallback automatico a 16-bit si el error supera -22 dB (NMSE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); componentes CQ y GCMP bajo licencia de Training Factory |
| Formato de pesos | safetensors |
| Tamano del repositorio | 41,8 GB |
| Libreria | transformers (inferencia recomendada con vLLM y plugin CQ) |
| Modelo base | Qwen/Qwen3-Coder-Next |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-Next es un transformer de tipo mixture of experts con 80.000 millones de parametros totales y unos 3.000 millones activos por token, disenado especificamente para tareas de codigo. La cuantizacion CQ actua sobre las capas lineales, incluidos todos los expertos enrutados, mientras que los componentes sensibles a la precision (embeddings, capas de normalizacion, routers de enrutamiento y capa de salida) se mantienen en 16 bits. CQ no necesita datos de calibracion, lo que simplifica el proceso de cuantizacion y evita sesgos derivados de un corpus de calibracion concreto.

Tras la cuantizacion, cada matriz se verifica y, si su error cuadratico medio normalizado supera el umbral de -22 dB, se conserva en 16 bits y se carga automaticamente. Esto implica que el tamano efectivo puede variar respecto a los 41,8 GB del repositorio segun cuantas matrices hayan quedado en alta precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card original de Qwen3-Coder-Next, no incluida en la informacion proporcionada. La innovacion tecnica destacable de esta version es el propio esquema CQ junto con GCMP, un sustituto de LoRA que permite fine-tuning sobre la base congelada en 4 bits y servir multiples adaptadores desde un unico servidor vLLM.

## Capacidades

- Generacion de codigo en multiples lenguajes, heredada del modelo base Qwen3-Coder-Next.
- Razonamiento multi-paso y resolucion de tareas de programacion complejas gracias a la ventana de 262.144 tokens.
- Soporte de tool calling y function calling, con parser `qwen3_coder` integrado en vLLM mediante `--enable-auto-tool-choice`.
- Capacidad de actuar como agente: el contexto largo permite mantener historiales extensos de herramientas, resultados y trazas de ejecucion.
- Fine-tuning mediante adaptadores GCMP sobre la base cuantizada, con seleccion de adaptador por peticion.
- Servicio con API compatible con OpenAI a traves de vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base es principalmente de codigo).
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede mantener el contexto de un repositorio completo gracias a los 262.144 tokens de ventana, lo que permite responder sobre varios ficheros y dependencias sin truncar.
- Generacion de codigo en produccion: la integracion con vLLM y el parser de tool calling permiten conectarlo a pipelines de CI/CD para generar parches, tests o migraciones de forma automatizada.
- Agentes autonomos de refactorizacion: el soporte de multi-step reasoning y function calling facilita tareas de analisis, edicion y verificacion iterativa sobre bases de codigo grandes.
- Atencion a desarrolladores mediante chat: un endpoint compatible con OpenAI permite desplegar un asistente interno que responde sobre APIs, documentacion y errores de compilacion.
- Fine-tuning por dominio con GCMP: equipos que necesitan un modelo especializado en su stack pueden entrenar adaptadores ligeros sobre la base congelada en 4 bits y servirlos junto al modelo base en un solo servidor.
- Revision de codigo automatizada: el contexto largo permite pasar diffs extensos junto con el codigo circundante para detectar problemas de seguridad, rendimiento o estilo.
- Generacion de documentacion tecnica: a partir de ficheros fuente y comentarios, el modelo puede producir referencias y guias con coherencia sobre proyectos de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 41,8 GB en disco; en inferencia, la VRAM necesaria es del orden de 42-50 GB para pesos y overhead, aunque puede ser mayor si algunas matrices se cargan en 16 bits por el fallback de error.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con GPUs de 24-48 GB.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en una sola unidad; seria necesario repartir el modelo entre varias GPUs o recurrir a esquemas de offload.
- Opciones de despliegue: vLLM con el plugin CQ (imagen Docker `thousandml/cq:4bit-main` o Training Factory instalado). No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- En Windows con WSL2 se requiere la variable `VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-TQ-4bit | 80B totales, ~3B activos | 262.144 | CQ 4-bit | Apache 2.0 | Hugging Face, vLLM con plugin CQ |
| Qwen3-Coder-Next (base) | 80B totales, ~3B activos | 262.144 | bf16 | Apache 2.0 | Hugging Face |
| Alternativas de codigo de escala similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre esta cuantizacion y el modelo base ni con otras alternativas, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Al ser una cuantizacion a 4 bits, existe una perdida de precision frente al modelo base; el umbral de -22 dB mitiga casos extremos, pero no garantiza paridad exacta.
- El recuento de parametros del Hub (752.270.080) no refleja el tamano real del modelo, ya que cuenta tensores empaquetados en 4 bits; no debe usarse para estimar requisitos de memoria.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs o funciones poco documentadas.
- No hay informacion sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos del ingles.
- El modelo esta orientado a codigo; su uso para tareas generales de lenguaje puede ser inferior al de modelos generalistas.
- La licencia Apache 2.0 cubre los pesos, pero los componentes nativos CQ y GCMP de ThousandML requieren una comprobacion de licencia, gratuita durante el acceso temprano, y estan sujetos a la licencia de Training Factory.
- El despliegue depende del ecosistema de ThousandML (plugin CQ, imagen Docker, Training Factory); no se documenta compatibilidad con otros runners.
- El repositorio no incluye informacion sobre el dataset de entrenamiento ni sobre evaluaciones de calidad tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textclf/Qwen3-Coder-Next-TQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Training Factory (GitHub): https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de Training Factory: https://github.com/thousandml/training-factory/issues
- Imagen Docker CQ 4-bit: docker.io/thousandml/cq:4bit-main
- Contacto: contact@thousandml.com
