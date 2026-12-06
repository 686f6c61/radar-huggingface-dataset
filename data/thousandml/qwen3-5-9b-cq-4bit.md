# thousandml/Qwen3.5-9B-CQ-4bit

## Resumen

Qwen3.5-9B-CQ-4bit es una cuantizacion a 4 bits del modelo multimodal Qwen3.5-9B de Alibaba Qwen, realizada por thousandml mediante su metodo propietario CQ. El modelo base procesa texto e imagenes (pipeline image-text-to-text) y esta publicado bajo licencia Apache 2.0. La cuantizacion CQ no requiere datos de calibracion, lo que simplifica el proceso de compresion frente a metodos como GPTQ o AWQ.

La relevancia de esta ficha radica en que reduce el peso del modelo base a aproximadamente 8 GB de repositorio, manteniendo las capas lineales en 4 bits mientras embeddings, normas, capa de salida y encoder de vision permanecen en 16 bits. Ademas, incorpora una verificacion automatica de error por matriz: cualquier matriz cuya metrica de error supere -22 dB (NMSE) se mantiene en 16 bits, lo que actua como red de seguridad frente a degradaciones severas.

El ecosistema asociado incluye el plugin CQ para vLLM, el sistema de adaptadores GCMP (alternativa a LoRA) y la herramienta Training Factory, ambos de thousandml. Esto permite servir el modelo con una API compatible con OpenAI y ajustarlo con adaptadores sobre la base cuantizada congelada. El modelo esta pensado para desarrolladores que necesitan desplegar un modelo multimodal de 9B en hardware mas modesto sin renunciar al soporte de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen); detalles internos del base no disponibles |
| Parametros totales | 2.061.668.080 segun safetensors del repo (el autor indica que el conteo real es mayor; el Hub cuenta tensores empaquetados en 4 bits) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit en capas lineales; embeddings, normas, capa de salida y encoder de vision en 16 bits; matrices con error superior a -22 dB (NMSE) se mantienen en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); componentes CQ y GCMP bajo licencia de Training Factory |
| Formato de pesos | safetensors (empaquetado 4-bit propietario CQ) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3.5-9B original, un transformer multimodal que acepta entradas de texto e imagen. La model card no detalla la arquitectura interna del base (numero de capas, atencion, etc.), por lo que esos datos figuran como no disponibles. La innovacion principal reside en el esquema de cuantizacion CQ: se comprimen las capas lineales a 4 bits sin calibracion y se conserva en 16 bits todo lo sensible a la precision (embeddings, normalizaciones, cabeza de salida y encoder visual). El control de calidad por matriz con umbral de -22 dB NMSE evita que matrices problematicas degraden la calidad global.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo etapas de RLHF o DPO; estos datos no aparecen en la informacion proporcionada. Respecto al ajuste fino, thousandml ofrece GCMP, un mecanismo de adaptadores que entrena menos parametros que LoRA manteniendo la base congelada en CQ 4-bit, con soporte para servir multiples adaptadores en un mismo servidor vLLM.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3.5-9B base.
- Procesamiento de imagenes: el pipeline es image-text-to-text y el encoder de vision se mantiene en 16 bits, por lo que conserva la capacidad multimodal.
- Codigo y matematicas: presumiblemente soportadas por el base, aunque no se detallan en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Ajuste fino con adaptadores GCMP sobre la base cuantizada.
- Servido mediante API compatible con OpenAI a traves de vLLM.

## Casos de uso

- Despliegue multimodal en hardware limitado: al ocupar aproximadamente 8 GB en repositorio, permite servir un modelo de texto e imagen de 9B en GPUs de gama consumer alta, usando vLLM con el plugin CQ.
- Asistentes con entrada de imagenes: clasificacion o descripcion de imagenes en flujos de atencion al cliente, aprovechando el encoder de vision en 16 bits.
- Ajuste fino por dominio con GCMP: entrenar adaptadores ligeros sobre la base congelada para tareas especificas (soporte, documentacion tecnica) sin reentrenar el modelo completo.
- Servido multi-tenant con adaptadores: un unico servidor vLLM puede atender varios adaptadores GCMP, seleccionando cada uno por nombre en la peticion, util para equipos que comparten infraestructura.
- Prototipado rapido con API OpenAI-compatible: integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI cambiando solo la URL base.
- Investigacion en cuantizacion: evaluar el impacto del esquema CQ frente a otros metodos de 4 bits en tareas multimodales.
- Pipelines de vision por computadora con LLM: combinar entrada de imagen y texto para generacion de descripciones o extraccion de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8.0 GB; en ejecucion con vLLM hay que sumar overhead de KV cache y activaciones, por lo que se recomienda al menos 16 GB de VRAM para contextos moderados.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para uso individual.
- Cabe en GPU consumer: si, en RTX 4090 y probablemente en GPUs de 16 GB con contextos cortos; en 12 GB puede ser ajustado.
- Opciones de despliegue: vLLM con el plugin CQ (imagen Docker `thousandml/cq:4bit-main` o Training Factory instalado). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota para WSL2: anadir `-e VLLM_WSL2_ENABLE_PIN_MEMORY=1` al ejecutar en Windows con WSL2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-CQ-4bit | 9B (base), repo 8 GB | no disponible | Texto e imagen | Apache 2.0 | Hugging Face, vLLM con plugin CQ |
| Qwen3.5-9B (base) | 9B | no disponible | Texto e imagen | Apache 2.0 | Hugging Face |
| Otras cuantizaciones 4-bit de Qwen3.5-9B (GPTQ/AWQ) | 9B | no disponible | Texto e imagen | Apache 2.0 | Hugging Face, vLLM estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El conteo de parametros mostrado por el Hub (2.061.668.080) no refleja el tamano real del modelo, ya que cuenta los tensores empaquetados en 4 bits; no debe usarse para estimar la capacidad del modelo.
- La cuantizacion a 4 bits puede introducir degradaciones en tareas sensibles a la precision, aunque el umbral de -22 dB NMSE mitiga los casos mas graves.
- Los kernels nativos de CQ requieren una verificacion de licencia de ThousandML (gratuita durante el acceso temprano), lo que introduce una dependencia de terceros en produccion.
- El despliegue esta ligado al plugin CQ de vLLM; no se documenta soporte para otros runtimes (llama.cpp, Ollama, TGI).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas especificas de esta cuantizacion.
- La licencia Apache 2.0 cubre los pesos, pero Training Factory y los componentes CQ/GCMP tienen su propia licencia, que debe revisarse para uso comercial.
- El modelo base Qwen3.5-9B no esta detallado en la informacion disponible; conviene consultar su model card original para conocer contexto, idiomas y limitaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Qwen3.5-9B-CQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de Training Factory: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
