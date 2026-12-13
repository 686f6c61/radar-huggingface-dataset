# txqz/AR-15-lora

## Resumen

AR-15-lora es un adaptador LoRA de tipo PEFT para el modelo de generacion imagen-a-3D TRELLIS.2-4B de Microsoft. Lo publica el usuario txqz en Hugging Face y esta entrenado especificamente para el submodelo de flujo disperso `ss_flow_img_dit_1_3B_64_bf16`, que forma parte del pipeline de TRELLIS.2. No es un modelo autonomo: requiere cargar el modelo base y aplicar el adaptador sobre la capa de flujo correspondiente.

El adaptador se ha entrenado con la herramienta `trellis2-train` sobre el dataset `txqz/AR-15-trellis2`, lo que sugiere un ajuste orientado a la generacion de geometria 3D de un objeto concreto (por el nombre, un rifle AR-15). Se trata, por tanto, de un caso de personalizacion de un modelo generativo 3D mediante fine-tuning ligero, no de un modelo de proposito general.

Su relevancia es acotada: es un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, y sin model card extendida ni resultados de evaluacion. Resulta util como ejemplo practico de como aplicar LoRA sobre los modulos de atencion y MLP del DiT de flujo de TRELLIS.2 para especializar la generacion de mallas 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre DiT de flujo disperso de TRELLIS.2 (`ss_flow_img_dit_1_3B_64_bf16`) |
| Parametros totales | no disponible (el adaptador usa rank 8 y alpha 16; el modelo base TRELLIS.2-4B tiene 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en bf16 segun el nombre del checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`ss_lora/adapter-<step>.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 8 y alpha 16 aplicado sobre los modulos `to_qkv`, `to_out`, `to_q`, `to_kv`, `mlp.mlp.0` y `mlp.mlp.2` del DiT de flujo disperso de TRELLIS.2. Estos modulos corresponden a las proyecciones de atencion (query, key, value, salida) y a las capas densas del bloque MLP, lo que es coherente con un fine-tuning estandar de bajo rango sobre un transformer de difusion.

El entrenamiento se realizo con `trellis2-train` sobre el dataset `txqz/AR-15-trellis2`, con 1500 pasos a batch 1 x 4 y learning rate 0.0001. Se publican checkpoints cada 500 pasos (`adapter-<step>.safetensors`) junto con `ss_lora/config.json`. No se documenta el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un adaptador de generacion 3D. La carga se hace inyectando un `peft.LoraConfig(r=8, lora_alpha=16, target_modules=[...])` en el flujo con `inject_adapter_in_model` y aplicando despues `set_peft_model_state_dict` con el safetensors.

## Capacidades

- Generacion de geometria 3D a partir de imagenes (pipeline image-to-3d) mediante el modelo base TRELLIS.2-4B.
- Especializacion en un objeto concreto (AR-15) gracias al ajuste LoRA sobre el flujo disperso.
- Integracion con el ecosistema PEFT: el adaptador se puede cargar, combinar y descargar sin modificar los pesos del modelo base.
- Checkpoints intermedios cada 500 pasos para comparar el grado de especializacion.
- No se documentan capacidades de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Generacion de assets 3D de un objeto especifico: el adaptador permite producir mallas del objeto del dataset de entrenamiento a partir de una imagen de entrada, usando TRELLIS.2-4B como base y el LoRA como especializacion.
- Prototipado de pipelines image-to-3D: sirve como ejemplo reproducible de como inyectar un LoRA en el DiT de flujo de TRELLIS.2 mediante `inject_adapter_in_model`.
- Investigacion en fine-tuning de modelos generativos 3D: permite estudiar el efecto del rango (8), alpha (16) y numero de pasos (1500) sobre la calidad de la geometria generada.
- Creacion de variantes de un objeto para entornos de simulacion o videojuegos, siempre que el objeto coincida con el dominio del dataset de entrenamiento.
- Evaluacion comparativa de checkpoints: los adaptadores cada 500 pasos permiten medir la evolucion de la especializacion sin reentrenar.
- Docencia y experimentacion con PEFT: caso minimo de adaptador LoRA sobre un modelo de difusion 3D, util para explicar el flujo de entrenamiento y carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base TRELLIS.2-4B (4B parametros) y del pipeline completo de image-to-3D, no solo del adaptador.
- El adaptador en si ocupa 0.3 GB en el repositorio, por lo que su carga adicional es minima.
- GPU recomendadas: no disponible. Para el modelo base de 4B se requeriria, como referencia general, una GPU con suficiente VRAM para el pipeline completo; no se especifica en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `peft` sobre el modelo base TRELLIS.2; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de generacion 3D de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| txqz/AR-15-lora | no disponible (LoRA r=8 sobre base de 4B) | no disponible | Adaptador LoRA image-to-3D | no disponible | Hugging Face |
| microsoft/TRELLIS.2-4B | 4B | no disponible | Modelo base image-to-3D | no disponible | Hugging Face |
| Otros adaptadores LoRA para TRELLIS.2 | no disponible | no disponible | LoRA | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el modelo base `microsoft/TRELLIS.2-4B` y el checkpoint `ss_flow_img_dit_1_3B_64_bf16` no es funcional.
- Especializacion muy estrecha: el nombre y el dataset sugieren un dominio limitado a un objeto concreto; el rendimiento fuera de ese dominio no esta documentado.
- Sin model card extendida: no hay informacion sobre sesgos, datos de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base y del dataset.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Riesgo de sobreajuste al dataset de entrenamiento y de generar geometria poco diversa.
- No se documentan idiomas ni capacidades de texto, por lo que no debe evaluarse como modelo linguistico.
- El contenido del objeto (un arma) puede estar sujeto a restricciones legales o de politica de uso en determinados contextos; conviene revisar las condiciones del modelo base y de la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/txqz/AR-15-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/txqz/AR-15-trellis2
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
