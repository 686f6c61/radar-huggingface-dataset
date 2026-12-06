# thousandml/Qwen3.8-27B-CQ-4bit

## Resumen

Qwen3.8-27B-CQ-4bit es una version cuantizada a 4 bits del modelo multimodal Qwen3.8-27B, desarrollado originalmente por el equipo Qwen (Alibaba) y cuantizado por thousandml mediante su metodo propietario CQ (Calibration-free Quantization). El modelo base es un transformer multimodal de 27 000 millones de parametros que procesa texto e imagenes, y esta cuantizacion reduce el peso del repositorio a 18 GB manteniendo las capas lineales en 4 bits mientras preserva embeddings, normas, capa de salida y codificador de vision en 16 bits.

La relevancia de esta ficha reside en que CQ no requiere datos de calibracion, lo que simplifica el proceso de cuantizacion, y en que el autor verifica cada matriz tras la cuantizacion, manteniendo en 16 bits aquellas cuyo error supera -22 dB (NMSE). Ademas, el ecosistema incluye GCMP, un sustituto de LoRA que permite afinar adaptadores sobre la base congelada en 4 bits y servir multiples adaptadores desde un unico servidor vLLM.

El checkpoint se distribuye en formato safetensors con licencia Apache 2.0, heredada del modelo base, y esta pensado para despliegue en produccion mediante vLLM con el plugin CQ. El conteo de parametros que muestra el Hub (2 589 119 216) no refleja el tamano real del modelo, ya que cuenta los tensores empaquetados en 4 bits y no los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagenes), familia qwen3_5 |
| Parametros totales | 27 000 millones (modelo base); el Hub reporta 2 589 119 216 por el empaquetado 4-bit |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit en capas lineales; embeddings, normas, capa de salida y codificador de vision en 16-bit; matrices con error superior a -22 dB (NMSE) retenidas en 16-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que acepta entradas de texto e imagen, con un codificador de vision dedicado que en esta cuantizacion se mantiene integramente en 16 bits. La cuantizacion CQ actua exclusivamente sobre las capas lineales, aplicando 4 bits sin necesidad de datos de calibracion, y realiza una comprobacion posterior por matriz: aquellas cuyo error normalizado de error cuadratico medio supera el umbral de -22 dB se conservan en 16 bits y se cargan automaticamente. Este mecanismo de fallback selectivo protege las capas mas sensibles sin intervencion manual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable es el ecosistema de ajuste GCMP, presentado como sustituto de LoRA que entrena muchos menos parametros, mantiene la base congelada en CQ 4-bit y permite servir multiples adaptadores simultaneamente desde un mismo servidor vLLM, seleccionando el adaptador por nombre en cada peticion.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Procesamiento multimodal de imagenes junto a texto, gracias al codificador de vision conservado en 16 bits.
- Servicio mediante API compatible con OpenAI a traves de vLLM con el plugin CQ.
- Ajuste fino con adaptadores GCMP sobre la base cuantizada congelada, con soporte de datos en JSONL (texto plano o mensajes de chat).
- Servicio multi-adaptador: un unico servidor vLLM puede atender varios adaptadores GCMP, seleccionados por nombre en cada peticion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal en produccion: el modelo acepta texto e imagenes y puede servirse con vLLM mediante una API compatible con OpenAI, lo que permite integrarlo en aplicaciones existentes sin reescribir el cliente.
- Ajuste fino eficiente por dominio: con GCMP se entrena un adaptador sobre la base congelada en 4 bits, reduciendo el coste de entrenamiento frente a LoRA y evitando duplicar el modelo completo por cada caso de uso.
- Servicio multi-tenant con adaptadores: un unico servidor vLLM puede atender varios adaptadores GCMP seleccionados por nombre en cada peticion, adecuado para desplegar variantes especializadas por cliente o departamento sin multiplicar la infraestructura.
- Inferencia con restricciones de memoria: al ocupar 18 GB el repositorio cuantizado, el modelo puede alojarse en GPUs de menor capacidad que las necesarias para los pesos en 16 bits, facilitando el despliegue en entornos con VRAM limitada.
- Prototipado rapido de aplicaciones texto-imagen: la API compatible con OpenAI permite lanzar un endpoint local con un solo comando Docker y validar casos de uso multimodales antes de invertir en infraestructura.
- Pipelines de investigacion con requisitos de reproducibilidad: el formato safetensors y la verificacion por matriz con umbral de error documentado facilitan auditar que capas quedaron en 4 bits y cuales en 16 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18 GB, por lo que se necesita al menos esa cantidad mas el overhead de vLLM y del contexto; no se dispone de cifras exactas de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; 18 GB de pesos exceden la VRAM de la mayoria de GPUs de consumo, aunque no se dispone de datos oficiales de despliegue en estas.
- Opciones de despliegue: vLLM con el plugin CQ, mediante la imagen Docker `docker.io/thousandml/cq:4bit-main` o con Training Factory instalado. En Windows con WSL2 debe anadirse la variable `VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thousandml/Qwen3.8-27B-CQ-4bit | 27 000 M (base) | no disponible | CQ 4-bit | Apache 2.0 | Hugging Face, via vLLM con plugin CQ |
| Qwen/Qwen3.8-27B (base) | 27 000 M | no disponible | 16-bit | Apache 2.0 | Hugging Face |
| Alternativas de 27B cuantizadas a 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision en las capas lineales; el autor mitiga el riesgo reteniendo en 16 bits las matrices con error superior a -22 dB, pero no se publican evaluaciones de degradacion de calidad frente al modelo base.
- El conteo de parametros mostrado en el Hub no corresponde al tamano real del modelo, lo que puede inducir a error al planificar recursos.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- El uso de los pesos esta cubierto por Apache 2.0, pero Training Factory y sus componentes compilados CQ y GCMP tienen su propia licencia, y los kernels nativos requieren una comprobacion de licencia de ThousandML (gratuita durante el acceso anticipado).
- El despliegue requiere el plugin CQ de ThousandML; no se documenta compatibilidad con otros runners como llama.cpp, Ollama o TGI.
- En Windows con WSL2 es necesario configurar `VLLM_WSL2_ENABLE_PIN_MEMORY=1`, lo que anade complejidad operativa.
- No se han publicado resultados de benchmarks que permitan validar el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Qwen3.8-27B-CQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
