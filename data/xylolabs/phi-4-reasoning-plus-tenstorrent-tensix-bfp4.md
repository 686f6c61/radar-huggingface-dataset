# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs, optimizada especificamente para las NPU Tensix de Tenstorrent mediante el formato de coma flotante en bloque BFP4. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) especializado en razonamiento, y esta version preserva la arquitectura original mientras reduce el peso de los pesos mediante cuantizacion selectiva: las capas MLP en bfloat4_b, las capas de atencion en bfloat8_b y el resto en bf16.

La relevancia de esta ficha radica en que es una de las pocas distribuciones publicas de un modelo de razonamiento de Microsoft empaquetado para hardware de inferencia no convencional (Tensix, dentro del ecosistema tt-metal y TTNN). El paquete cuantizado ocupa 11,03 GB empaquetados, frente a los 29,3 GB del repositorio completo en safetensors, lo que facilita el despliegue en aceleradores con memoria limitada.

La cuantizacion mantiene una divergencia KL media de 0,0211821047483 respecto a BF16, medida sobre 14.528 posiciones de una referencia en ingles y coreano, un valor cercano al 0,014722 de una cuantizacion Q4_K_M del mismo checkpoint. La licencia es MIT, heredada del modelo original, y el idioma declarado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: microsoft/Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP), BFP8 (bfloat8_b en atencion), bf16 en el resto; referencia Q4_K_M del mismo checkpoint |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos quant4.json e index de safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a microsoft/Phi-4-reasoning-plus, un transformer denso de aproximadamente 14,7 mil millones de parametros orientado a razonamiento multi-paso y con modo de pensamiento explicito. Esta version no reentrena el modelo: aplica una cuantizacion de coma flotante en bloque (block floating point) sobre los pesos originales, diferenciando por tipo de capa. Las capas MLP se almacenan en bfloat4_b (BFP4), las capas de atencion en bfloat8_b (BFP8) y el resto de tensores permanecen en bf16. El empaquetado se realiza con las herramientas tensix-bfp-gptq v0.1.0 (pack_tensix.py y verify_grid.py) y se materializa en tensores TTNN con layout TILE y memoria DRAM del dispositivo Tensix.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; esos datos corresponden a la model card de Microsoft, no incluida aqui. La innovacion tecnica destacable es el uso de BFP4/BFP8 por capas para reducir el peso a 11,03 GB empaquetados manteniendo una divergencia KL baja frente a BF16, ademas de la verificacion de round-trip entre los pesos empaquetados y los tensores TTNN.

## Capacidades

- Generacion de texto y razonamiento multi-paso con bloque de pensamiento previo a la respuesta (etiquetas think).
- Razonamiento matematico y resolucion de problemas, heredado del modelo base Phi-4-reasoning-plus.
- Generacion de codigo y explicaciones tecnicas.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, vision ni audio para esta cuantizacion.
- Capacidad de ejecucion en NPU Tensix mediante TTNN, ademas de inferencia estandar con transformers en bfloat16.

## Casos de uso

- Razonamiento asistido en entornos con NPU Tenstorrent: desplegar el modelo en aceleradores Tensix para tareas de analisis y respuesta razonada, aprovechando el empaquetado BFP4/BFP8 y los scripts de pack y verificacion incluidos.
- Generacion de codigo en pipelines internos: usar el modo de pensamiento para producir explicaciones y parches en ingles, integrándolo en herramientas de revision o documentacion tecnica.
- Tutoria y explicacion de problemas matematicos: el modelo genera un bloque de razonamiento antes de la respuesta, util para entornos educativos que requieran mostrar el proceso.
- Prototipado de agentes de razonamiento: emplear la ventana de generacion configurable (max_new_tokens hasta 4096 en el ejemplo de la model card) para tareas de planificacion en varios pasos.
- Investigacion en cuantizacion de bajo bit: servir como referencia para estudiar el impacto de BFP4/BFP8 por capas comparando la divergencia KL frente a BF16 y Q4_K_M.
- Despliegue en hardware con memoria limitada: los 11,03 GB empaquetados permiten ejecutar el modelo en dispositivos donde el checkpoint BF16 completo (29,3 GB) no cabria.
- Evaluacion comparativa de hardware: medir latencia y throughput en Tensix frente a GPU usando el mismo checkpoint cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad publicado es la divergencia KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) | 11,03 | 0,0211821047483 |
| Q4_K_M del mismo checkpoint original | no disponible | 0,014722 |
| BF16 original | no disponible | 0 |

La KL se calculo sobre 14.528 posiciones de una referencia en ingles y coreano de 16 secuencias.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete bfp4 ocupa 11,03 GB empaquetados; en ejecucion con transformers y dtype bfloat16 se requiere memoria adicional para activaciones y cache KV, por lo que conviene prever margen sobre esos 11 GB.
- GPU recomendadas: no especificadas en la informacion disponible; al cargarse con device_map="auto" en bfloat16, el modelo encaja en GPU con al menos 16-24 GB de memoria, aunque este dato no lo confirma el autor.
- Cabe en GPU consumer: probablemente en tarjetas de 24 GB (por ejemplo, RTX 4090), si bien no hay confirmacion oficial en la informacion proporcionada.
- Opciones de despliegue: transformers (ejemplo incluido), TTNN sobre NPU Tensix con pack_tensix.py y verify_grid.py; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 (este) | 14,66 B | no disponible | BFP4/BFP8 por capas | MIT | Hugging Face |
| microsoft/Phi-4-reasoning-plus (base) | 14,66 B | no disponible | BF16 | MIT | Hugging Face |
| Q4_K_M del mismo checkpoint | 14,66 B | no disponible | Q4_K_M | MIT | Referenciado en la model card |

No se dispone de datos de rendimiento de tareas para comparar con modelos de la misma categoria; la unica metrica comparable es la divergencia KL frente a BF16.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: inherente a los modelos de razonamiento; el bloque de pensamiento no garantiza correccion factual.
- La cuantizacion BFP4/BFP8 introduce degradacion respecto a BF16 (KL media de 0,0212), superior a la de Q4_K_M (0,0147) en la referencia medida.
- La evaluacion de calidad se limita a 14.528 posiciones de un conjunto en ingles y coreano; no cubre tareas de codigo, matematicas ni dominios especializados.
- El modelo esta optimizado para Tensix; fuera de ese hardware se ejecuta como un checkpoint bfloat16 estandar, sin las ventajas de memoria del empaquetado.
- No se documentan sesgos especificos de esta cuantizacion; deben asumirse los del modelo base.
- Licencia MIT permite uso comercial, pero conviene revisar el aviso NOTICE y la licencia Apache 2.0 de las herramientas pack_tensix.py y verify_grid.py.
- No se especifica la longitud de contexto soportada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas (pack_tensix.py, verify_grid.py): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/LICENSE
