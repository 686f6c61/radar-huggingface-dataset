# rahul21chavan/deepseek-r1-8b-lora

## Resumen

`rahul21chavan/deepseek-r1-8b-lora` es un adaptador LoRA (estilo QLoRA) entrenado sobre la version cuantizada a 4 bits del modelo de razonamiento destilado DeepSeek-R1-Distill-Llama-8B. Lo publica Rahul Chavan, data scientist centrado en ingenieria de IA generativa, como experimento de aprendizaje de ajuste fino eficiente, no como modelo listo para produccion.

El repositorio contiene unicamente los pesos del adaptador y el tokenizador (13,7 MB de pesos LoRA, segun la model card), mientras que el modelo base se descarga por separado. La arquitectura subyacente es un transformer causal de la familia Llama adaptado por DeepSeek mediante destilacion de su modelo de razonamiento R1, con los pesos base congelados en 4 bits mediante bitsandbytes y adaptadores de rango muy bajo sobre las proyecciones de atencion.

Su relevancia es acotada: sirve como referencia practica de un flujo de trabajo QLoRA con Unsloth y TRL sobre un modelo de razonamiento de 8.000 millones de parametros, y como base de partida para quien quiera reproducir o extender experimentos de ajuste fino con recursos reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Llama destilada de DeepSeek-R1) con adaptadores LoRA sobre atencion |
| Parametros totales | 8B en el modelo base (no disponible el conteo exacto de parametros entrenables del adaptador) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | Base de 4 bits (bitsandbytes); adaptador LoRA en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |

Detalles del adaptador declarados en la model card:

| Ajuste | Valor |
|---|---|
| Modelo base | `unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit` |
| Metodo | LoRA sobre base 4 bits (estilo QLoRA) |
| Rango (r) / alpha / dropout | 4 / 16 / 0 |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj` (solo atencion) |
| Tarea | Causal language modelling |

## Arquitectura y entrenamiento

El adaptador se entrena con Unsloth y Hugging Face TRL sobre `unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit`, una version cuantizada a 4 bits con bitsandbytes del modelo `deepseek-ai/DeepSeek-R1-Distill-Llama-8B`. El procedimiento es QLoRA: pesos base congelados en 4 bits, adaptadores de rango 4, alpha 16, dropout 0 y aplicados exclusivamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. No se aplican adaptadores a las capas MLP ni a las capas de salida.

No se documenta en la informacion disponible el conjunto de datos de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones tecnicas propias mas alla del uso del pipeline Unsloth/TRL. La model card declara explicitamente que es un experimento de aprendizaje de ajuste fino eficiente y que no se publicaron metricas de evaluacion.

## Capacidades

- Generacion de texto causal en ingles, heredada del modelo base.
- Razonamiento multi-paso propio de la familia DeepSeek-R1: la model card del adaptador no detalla el modo de razonamiento, pero el base es de tipo reasoning; las etiquetas think del base aplican segun su model card.
- Soporte teorico de conversacion multi-turno (`conversational` en los tags).
- Compatible con text-generation-inference segun los tags del repositorio.
- No hay informacion sobre tool calling, function calling, capacidades de agente, vision, audio ni soporte multilingue distinto del ingles.

## Casos de uso

- Experimentacion academica con QLoRA: el repositorio sirve para reproducir un flujo de ajuste fino de un modelo de razonamiento de 8B con rank 4 y base en 4 bits, util para estudiar el impacto del rango y los modulos objetivo.
- Punto de partida para ajustes posteriores: al ser un adaptador PEFT sobre la base de Unsloth, se puede cargar y continuar el entrenamiento con datos propios en lugar de empezar desde cero.
- Evaluacion comparativa frente al modelo base: la propia model card recomienda comparar el adaptador con el base sobre la tarea concreta antes de confiar en el, lo que convierte al modelo en una pieza de pipelines de evaluacion.
- Prototipado de asistentes de razonamiento en ingles con hardware modesto: la base en 4 bits permite cargar el modelo en GPUs de consumo con bitsandbytes, aunque el adaptador en si no aporta garantias de calidad.
- Docencia y demostracion de PEFT: el tamano del adaptador (13,7 MB) y la configuracion sencilla (r=4, alpha=16) lo hacen adecuado para explicar conceptos de LoRA/QLoRA en aula o talleres.
- Integracion en entornos de investigacion con TGI: el tag `text-generation-inference` sugiere compatibilidad con despliegues de inferencia gestionados, siempre que se anada el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones de evaluacion no estan documentadas.

## Requisitos de hardware

- GPU con CUDA obligatoria: la model card indica que el modelo necesita una GPU CUDA porque el base esta cuantizado con bitsandbytes.
- VRAM estimada: el modelo base tiene 8B parametros en 4 bits, lo que supone aproximadamente 4-5 GB de pesos mas overhead de activaciones y contexto; una estimacion practica ronda 6-10 GB segun longitud de contexto y batch.
- GPU recomendadas: cualquier GPU CUDA con al menos ~8-10 GB de VRAM; tarjetas como RTX 3060 Ti 16 GB, RTX 4070/4080/4090 o profesionales como A100 y H100 pueden ejecutarlo sin problema. Las RTX de 8 GB pueden quedar justas segun la longitud de contexto.
- Cabe en GPU de consumo: si, en GPU CUDA con 8 GB o mas (preferiblemente 12-16 GB para contexto largo).
- Opciones de despliegue: transformers + peft + accelerate + bitsandbytes segun el codigo de la model card; compatible con text-generation-inference segun tags. No se indica soporte GGUF ni llama.cpp porque el adaptador depende de bitsandbytes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rahul21chavan/deepseek-r1-8b-lora | Adaptador sobre 8B | no disponible | QLoRA (adaptador) | Apache-2.0 | Repo de Hugging Face con 0 descargas y 0 likes |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | no disponible en esta ficha | Modelo completo destilado | MIT (segun el repositorio oficial de DeepSeek) | Publico en Hugging Face |
| unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit | 8B (4 bits) | no disponible en esta ficha | Modelo completo cuantizado | Apache-2.0 | Publico en Hugging Face |

El adaptador anade un ajuste de 13,7 MB sobre una base ya disponible; su valor diferencial frente al base solo puede verificarse mediante evaluacion propia, ya que no hay datos publicados.

## Limitaciones y advertencias

- Modelo experimental: la model card lo describe como un experimento de aprendizaje, no como un modelo listo para produccion.
- Sin evaluacion publicada: no hay benchmarks, dataset de entrenamiento documentado ni comparativa con el base; no se puede afirmar mejora alguna sobre la base.
- Hereda los sesgos y limitaciones del modelo base DeepSeek-R1-Distill-Llama-8B.
- Riesgo de alucinacion: inherente a un modelo de generacion de 8B con ajuste de rango 4; el ajuste LoRA sobre atencion no mitiga el riesgo y puede degradar el comportamiento original si el entrenamiento fue corto o sesgado.
- Solo ingles: los tags declaran unicamente `en`; no hay soporte multilingue documentado.
- Dependencia de CUDA y bitsandbytes: no es ejecutable directamente en CPU ni mediante formatos GGUF sin trabajo adicional.
- Licencia: el adaptador es Apache-2.0, pero el modelo base tiene su propia licencia; la model card recomienda consultar los terminos del modelo base antes de usarlo comercialmente.
- Repositorio con 0 descargas y 0 likes y fecha de actualizacion posterior a la de creacion; sin comunidad que valide su calidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/rahul21chavan/deepseek-r1-8b-lora
- Modelo base (DeepSeek oficial): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Modelo base cuantizado de Unsloth: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Autor (GitHub): https://github.com/rahul21chavan
- Autor (portfolio): https://rahul21chavan.github.io
- Autor (LinkedIn): https://www.linkedin.com/in/rahulchavan01
