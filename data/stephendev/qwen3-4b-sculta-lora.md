# StephenDev/qwen3-4b-sculta-lora

## Resumen

`StephenDev/qwen3-4b-sculta-lora` es un ajuste fino mediante SFT (supervised fine-tuning) del modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, publicado por el usuario StephenDev en Hugging Face. Se trata de un adaptador LoRA (el repositorio ocupa 0,4 GB, coherente con pesos de adaptador y no con un modelo completo de 4.000 millones de parametros) entrenado con la libreria TRL sobre una version cuantizada en 4 bits del Qwen3-4B-Instruct-2507 preparada por Unsloth.

El modelo hereda la arquitectura y las capacidades del Qwen3-4B-Instruct-2507 de Alibaba Qwen, pero la model card no documenta el dataset de entrenamiento, el proposito del ajuste ni los hiperparametros utilizados. La relevancia de esta ficha es limitada: se trata de un experimento personal con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada de forma explicita y sin resultados de evaluacion publicados.

A efectos practicos, debe considerarse un adaptador LoRA experimental que requiere cargarse junto con el modelo base para su uso, y no un modelo autonomo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); el repositorio contiene un adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible en la model card; el modelo base Qwen3-4B tiene aproximadamente 4.000 millones de parametros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; heredada del modelo base Qwen3-4B-Instruct-2507 |
| Tipos de cuantizacion | El modelo base referenciado esta en bnb-4bit; el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card incluye el campo `licence: license` sin especificar) |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base en bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con SFT sobre `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, una version cuantizada en 4 bits del Qwen3-4B-Instruct-2507 de Qwen. El entrenamiento se realizo con TRL 1.20.0, Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3, segun las versiones de framework declaradas en la model card.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni los hiperparametros del ajuste (rango del LoRA, alpha, tasa de aprendizaje, epochs). Tampoco se describe ninguna innovacion tecnica propia: el valor del repositorio reside unicamente en el ajuste realizado sobre el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas, segun las capacidades del modelo base.
- Generacion de codigo, heredada del modelo base.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; depende de lo que conserve el ajuste respecto al modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking: no documentado en la model card.

## Casos de uso

- Prototipado de ajustes LoRA: el repositorio sirve como ejemplo reproducible de un pipeline SFT con Unsloth y TRL sobre un modelo cuantizado en 4 bits, util para desarrolladores que quieran replicar el flujo de entrenamiento.
- Experimentacion academica con adaptadores de bajo rango: permite estudiar el efecto de un ajuste SFT sobre un modelo base cuantizado sin necesidad de GPUs de gran memoria.
- Evaluacion comparativa de adaptadores: puede emplearse como punto de partida para medir degradacion o mejora respecto al Qwen3-4B-Instruct-2507 original en tareas concretas.
- Generacion de texto en entornos de recursos limitados: al cargarse sobre el modelo base en 4 bits, el conjunto cabe en GPUs de consumo, lo que facilita pruebas locales.
- Base para un ajuste posterior: el adaptador puede fusionarse con el modelo base y servir de punto de partida para un segundo ajuste con datos propios.
- Docencia y formacion: util como material didactico para explicar el formato de adaptadores LoRA y su carga con la libreria transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 4.000 millones de parametros en bnb-4bit, la huella aproximada del conjunto ronda los 3-4 GB de VRAM, aunque este dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, cabria esperar funcionamiento en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: previsiblemente si, segun el modelo base cuantizado en 4 bits; no confirmado.
- Opciones de despliegue: transformers (libreria declarada en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| StephenDev/qwen3-4b-sculta-lora | Adaptador LoRA sobre Qwen3-4B (aprox. 4.000 M en el base) | No disponible | No disponible | Hugging Face, 0 descargas | Ajuste SFT experimental sin documentar |
| Qwen3-4B-Instruct-2507 | Aprox. 4.000 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen) | Modelo base original, con model card completa |
| unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit | Aprox. 4.000 M (cuantizado 4 bits) | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Unsloth) | Version cuantizada usada como base del ajuste |

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el objetivo del ajuste, por lo que no es posible evaluar que comportamiento se ha modificado respecto al modelo base.
- No se declara una licencia concreta (`licence: license` sin especificar), lo que impide determinar si el uso comercial esta permitido.
- No hay resultados de benchmarks ni evaluaciones publicadas; el rendimiento real es desconocido.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.
- Al ser un adaptador LoRA, no funciona de forma autonoma: requiere cargar el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit` y aplicar el adaptador.
- Riesgo de alucinacion y sesgos: no evaluados; heredados del modelo base y potencialmente alterados por el ajuste SFT.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva tras el ajuste.
- No se recomienda su uso en produccion sin una evaluacion previa propia.

## Enlaces

- Hugging Face: https://huggingface.co/StephenDev/qwen3-4b-sculta-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
