# Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tensix-BFP4-MLP es una cuantización del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer denso de 14.659.507.200 parámetros orientado a razonamiento, desarrollado originalmente por Microsoft. Esta variante no modifica la arquitectura ni el entrenamiento, sino que transforma los pesos a formatos de bloque de coma flotante (block floating point) propios del hardware Tensix: bfloat4_b para las capas MLP y bfloat8_b para la atención, manteniendo el resto en bf16.

El interés de esta ficha es doble. Por un lado, documenta una alternativa de despliegue de un modelo de razonamiento de 14,7B parámetros sobre hardware no convencional (NPUs Tensix) mediante la librería tt-metal y el paquete ttnn. Por otro, ofrece una cuantización mixta que reduce el tamaño empaquetado a 11,03 GB frente a los aproximadamente 29,3 GB del repositorio completo, con una divergencia medida de 0,0211821047483 de KL media respecto a BF16 sobre 14.528 posiciones de un conjunto de referencia en inglés y coreano.

La relevancia actual radica en que el modelo conserva la licencia MIT del original y el pipeline de generación de texto, lo que facilita su uso comercial, y en que el ecosistema de cuantización para NPUs está menos cubierto que el de GPUs. No obstante, el modelo está etiquetado únicamente para inglés y su ejecución óptima requiere hardware Tenstorrent, aunque los pesos pueden cargarse en transformers con dtype bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (modelo base Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | block floating point: bfloat4_b en MLP, bfloat8_b en atencion, resto bf16; carpeta bfp4/ |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, con metadatos de cuantizacion en quant4.json y model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de Phi-4-reasoning-plus de Microsoft, con 14.659.507.200 parámetros. La model card de esta variante no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí. Lo que sí se documenta es el proceso de cuantización: Xylolabs aplica su herramienta tensix-bfp-gptq (versión v0.1.0) para convertir las matrices del MLP al formato bfloat4_b y las de atención a bfloat8_b, dejando el resto de tensores en bf16. Los pesos se empaquetan en safetensors con un índice que mapea cada tensor a su shard y un fichero quant4.json que indica el formato de cada capa.

La innovación técnica principal es el uso de block floating point (BFP) nativo de Tensix, que agrupa valores en bloques con un exponente compartido y mantiene una precisión efectiva superior a la de una cuantización escalar uniforme de 4 bits. La model card reporta una KL media de 0,0211821047483 frente a BF16, ligeramente peor que la de un Q4_K_M del mismo checkpoint original (0,014722), pero con la ventaja de ser directamente compatible con las primitivas ttnn.bfloat4_b y ttnn.bfloat8_b. Se incluyen scripts pack_tensix.py y verify_grid.py para empaquetar y verificar la ida y vuelta de los pesos sobre dispositivo.

## Capacidades

- Generación de texto con bloque de razonamiento previo a la respuesta: el modelo escribe un bloque de pensamiento antes de contestar, según indica la model card.
- Razonamiento multi-paso y matemáticas, heredado del modelo base Phi-4-reasoning-plus.
- Generación de código y resolución de problemas algorítmicos, como parte de las capacidades del modelo original.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizador, con roles user y assistant.
- Ejecución sobre NPUs Tenstorrent Tensix mediante ttnn, con conversión directa de tensores a bfloat4_b y bfloat8_b en memoria DRAM del dispositivo.
- Compatibilidad con transformers para carga en bfloat16 y ejecución en GPU o CPU, aunque sin las ventajas de la cuantización BFP.
- Capacidades multilingües limitadas: la etiqueta de idioma es únicamente en; el conjunto de referencia de la KL incluye coreano, pero no se declara soporte oficial.

## Casos de uso

- Despliegue de razonamiento sobre NPUs Tenstorrent: el modelo está pensado para ejecutarse en aceleradores Tensix mediante ttnn, empaquetando las matrices con pack_tensix.py y verificando con verify_grid.py; es adecuado cuando se quiere evitar dependencia de GPUs NVIDIA en el centro de datos.
- Asistentes de resolución de problemas técnicos: gracias al bloque de razonamiento previo, puede emplearse en herramientas internas que requieren justificar cada paso antes de dar una respuesta, con max_new_tokens de 4096 según el ejemplo de la model card.
- Generación de código en entornos con licencia permisiva: al conservar MIT, puede integrarse en productos comerciales sin obligación de apertura, siempre que se respete el aviso NOTICE de los cambios.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de BFP4 frente a Q4_K_M y BF16 usando la métrica de KL reportada, útil en equipos que investigan formatos de bajo bit.
- Prototipado de pipelines de razonamiento en inglés: con temperature 0.8, top_k 50 y top_p 0.95, el modelo es utilizable en tareas de análisis y síntesis de documentación técnica en inglés.
- Investigación en hardware heterogéneo: permite estudiar el comportamiento de un modelo de 14,7B parámetros en un sustrato distinto de CUDA, comparando latencia y precisión con las versiones en GPU.
- Docencia y experimentación con block floating point: los scripts de verificación y el fichero quant4.json facilitan explicar cómo se empaquetan bloques BFP y cómo se valida la ida y vuelta de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo reportado es la divergencia KL respecto a BF16:

| Metrica | Valor |
|---|---|
| KL media bfp4/ vs BF16 | 0,0211821047483 |
| KL media Q4_K_M vs BF16 | 0,014722 |
| Posiciones evaluadas | 14.528 |
| Conjunto de referencia | 16 secuencias en ingles y coreano |
| Tamano empaquetado bfp4/ | 11,03 GB |

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible de forma oficial; con pesos empaquetados de 11,03 GB, una GPU con 16 GB o más podría alojar la versión bfp4/ si el runtime lo permite, pero la model card no lo garantiza.
- GPU recomendadas: no especificadas para esta variante; el modelo base Phi-4-reasoning-plus de 14,7B suele requerir GPUs de 24 GB o más en bf16.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y modelos con 24 GB o más para la variante bf16; para bfp4/ se requiere soporte de ttnn o conversión previa.
- Opciones de despliegue: transformers con dtype bfloat16 y device_map auto; ttnn sobre Tenstorrent Tensix con ttnn.open_device y ttnn.as_tensor; scripts pack_tensix.py y verify_grid.py del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tensix-BFP4-MLP (este) | 14.659.507.200 | no disponible | MIT | safetensors BFP4/BFP8, Tensix | Cuantizacion para NPU Tenstorrent, KL 0,0212 |
| microsoft/Phi-4-reasoning-plus | 14.659.507.200 | no disponible | MIT | safetensors bf16 | Modelo base original, sin cuantizar |
| Q4_K_M del mismo checkpoint | 14.659.507.200 | no disponible | MIT | GGUF Q4_K_M | KL 0,014722, orientado a llama.cpp |

No se dispone de datos de benchmarks de tareas para establecer una comparación de rendimiento con alternativas; la comparación se limita a formato, licencia y divergencia KL.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés; el soporte de otros idiomas, incluido el coreano presente en el conjunto de referencia, no está declarado oficialmente.
- La cuantización BFP4 introduce una degradación medible (KL 0,0212 frente a BF16), superior a la de Q4_K_M (0,014722); en tareas sensibles a precisión numérica puede ser insuficiente.
- La ejecución óptima requiere hardware Tenstorrent Tensix y la librería ttnn; en GPU o CPU se pierde la ventaja del formato y debe cargarse en bfloat16.
- No se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada; al ser un modelo de razonamiento, el bloque de pensamiento previo puede contener errores que no siempre se reflejan en la respuesta final.
- La licencia MIT permite uso comercial, pero los scripts pack_tensix.py y verify_grid.py están bajo Apache 2.0 y los cambios deben registrarse en NOTICE.
- El repositorio tiene 158 descargas y 0 likes en el momento de la consulta, lo que indica adopción limitada y poca validación comunitaria.
- La model card fue recortada el 2026-11-28 y el repositorio renombrado el 2026-11-27; las rutas de descarga deben apuntar a la carpeta bfp4/ actual.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/LICENSE
