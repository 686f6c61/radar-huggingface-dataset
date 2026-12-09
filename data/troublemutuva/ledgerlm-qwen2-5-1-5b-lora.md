# TroubleMutuva/ledgerlm-qwen2.5-1.5b-lora

## Resumen

ledgerlm-qwen2.5-1.5b-lora es un ajuste fino (LoRA) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario TroubleMutuva en Hugging Face. El modelo base es la version Instruct de 1.500 millones de parametros de la familia Qwen2.5 de Alibaba, cuantizada en 4 bits (bnb-4bit) por Unsloth para acelerar el entrenamiento. El ajuste se realizo con las herramientas de Unsloth y TRL, lo que permite un entrenamiento aproximadamente 2 veces mas rapido que con el flujo estandar.

Se trata de un modelo pequeno (1.5B parametros) orientado a generacion de texto en ingles, con licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en hardware modesto. El nombre "ledgerlm" sugiere una especializacion en tareas de contabilidad o finanzas, aunque la model card no detalla el dataset de entrenamiento ni el proposito concreto del ajuste.

Por su tamano y su naturaleza de ajuste LoRA sobre un modelo Instruct, resulta relevante para desarrolladores que necesitan un modelo ligero, desplegable en GPU de consumo, y que quieran partir de una base ya ajustada en lugar de entrenar desde cero. No obstante, la informacion publicada es muy escasa: no hay benchmarks, no se describe el dataset y el repositorio tiene 0 descargas, lo que indica que es un experimento reciente y poco validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.500 millones (aproximado, heredado del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | El modelo base se entreno en bnb-4bit; el repositorio contiene safetensors. No se especifican otras cuantizaciones publicadas |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion por causalidad. El entrenamiento se realizo con Unsloth y TRL, partiendo de la version cuantizada en 4 bits del modelo base (unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit). La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se detalla la configuracion de LoRA (rango, alpha, modulos objetivo).

La innovacion tecnica destacable es el uso de Unsloth, que optimiza el entrenamiento de modelos Qwen2 mediante kernels personalizados y reduccion de memoria, permitiendo entrenar aproximadamente 2 veces mas rapido. Sin embargo, al no publicarse detalles del dataset ni del proceso, no es posible evaluar la calidad o el sesgo del ajuste.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, gracias al ajuste Instruct del modelo base.
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad limitada por los 1.5B parametros).
- Soporte de tool calling y function calling: no confirmado en la model card; el modelo base Qwen2.5 lo soporta, pero no se verifica en este ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: la model card solo declara ingles; el modelo base soporta multiples idiomas, pero no se garantiza en este ajuste.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion y extraccion de entidades en documentos financieros: el nombre "ledgerlm" sugiere un ajuste orientado a contabilidad; podria usarse para extraer importes, fechas y conceptos de facturas o extractos, aunque no hay validacion publicada.
- Generacion de respuestas en ingles para asistentes conversacionales ligeros: al ser un modelo de 1.5B, cabe en GPU de consumo y permite latencia baja en conversaciones multi-turno.
- Prototipado rapido de pipelines de generacion de texto: su licencia Apache 2.0 y su tamano permiten integrarlo en entornos de desarrollo sin coste de licencia.
- Fine-tuning adicional sobre tareas especificas: al ser un ajuste LoRA, sirve como punto de partida para nuevos ajustes con Unsloth o TRL.
- Educacion e investigacion: util para experimentar con tecnicas de ajuste eficiente en hardware limitado (una sola GPU de 8-16 GB).
- Generacion de codigo simple en ingles: puede asistir en tareas de autocompletado o explicacion de fragmentos, aunque con limitaciones propias de un modelo de 1.5B.
- Despliegue en entornos con restricciones de privacidad: al ser pequeno, puede ejecutarse en local sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en cuantizacion 4 bits (heredada del modelo base), y alrededor de 6-8 GB en FP16 para los 1.5B parametros.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100. Cabe en GPU de consumo con 8 GB o mas.
- Cabe en consumer GPU: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ledgerlm-qwen2.5-1.5b-lora | 1.5B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens | Apache 2.0 | Hugging Face |

El modelo comparte arquitectura y tamano con Qwen2.5-1.5B-Instruct, pero carece de la documentacion y validacion del modelo original. Frente a Llama 3.2 1B y SmolLM2-1.7B, ofrece una licencia permisiva (Apache 2.0) y un tamano similar, aunque sin benchmarks publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad; el rendimiento real es desconocido.
- El dataset de entrenamiento no esta documentado, por lo que no se pueden evaluar sesgos ni alucinaciones.
- El modelo solo declara soporte de ingles; el uso en castellano no esta garantizado.
- Al ser un ajuste LoRA sobre un modelo de 1.5B, la capacidad de razonamiento complejo y matematicas es limitada.
- El repositorio tiene 0 descargas y 0 likes, lo que indica falta de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar que el ajuste no introduzca datos con derechos de terceros.
- La cuantizacion 4 bits del modelo base puede introducir perdida de precision respecto al modelo original en FP16.
- No se confirma soporte de tool calling ni de agentes en este ajuste concreto.

## Enlaces

- [Hugging Face: TroubleMutuva/ledgerlm-qwen2.5-1.5b-lora](https://huggingface.co/TroubleMutuva/ledgerlm-qwen2.5-1.5b-lora)
- [Modelo base: unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit](https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit)
- [Repositorio de Unsloth](https://github.com/unslothai/unsloth)
- [Repositorio de TRL](https://github.com/huggingface/trl)
