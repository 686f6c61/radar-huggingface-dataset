# pawanpaudel93/Inkling-2-Mini-int4-ov

## Resumen

Inkling-2-Mini-int4-ov es una conversion a formato OpenVINO IR del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario pawanpaudel93. Se trata de una cuantizacion int4 de los pesos de los expertos enrutados de un modelo de arquitectura MoE (mezcla de expertos), pensada para ejecucion en CPU mediante OpenVINO GenAI. El repositorio ocupa 14,1 GB y el artefacto principal (openvino_model.xml/.bin) pesa 13,07 GiB.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion no convencional (no usa NNCF, sino un exportador propio con busqueda de recorte por minimos cuadrados por grupo); por otro, demuestra la viabilidad de ejecutar un modelo MoE grande en hardware de consumo sin GPU, usando el runtime de Intel. La model card indica que la salida greedy en CPU con cache KV en f16 fue identica token a token durante 512 tokens a la del plugin VULKAN de OpenVINO en navegador.

Conviene subrayar que esta publicacion es una conversion, no un modelo nuevo: el modelo base lo desarrolla thinkingmachines, y la licencia Apache-2.0 se hereda de este. La model card no proporciona informacion sobre idiomas soportados, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun la estructura de pesos del IR (128 expertos enrutados por capa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 asimetrico (expertos enrutados, u4 por fila de salida), int8 asimetrico (resto de lineales, embedding y cabeza de salida), f16 para escalas y puntos cero, f32 para normas, router, convoluciones y puertas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | OpenVINO IR (openvino_model.xml / .bin), tokenizer y detokenizer de OpenVINO |
| Tamano del artefacto | 13,07 GiB (IR principal); repositorio completo: 14,1 GB |
| Precision de cache KV | f16 (KV_CACHE_PRECISION=f16 en rt_info) |
| Modalidad | Solo texto (el encoder de vision y los pesos MTP no se exportan) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con capas de mezcla de expertos: el IR exportado contiene 128 expertos enrutados por capa, cada uno con proyecciones gate, up y down. La conversion preserva la atencion como ScaledDotProductAttention con cache KV con estado (stateful KV cache). No se exportan el encoder de vision ni los pesos MTP (multi-token prediction), por lo que esta variante es estrictamente de texto.

La cuantizacion la realiza un exportador propio, no NNCF, y el IR no lleva metadatos de NNCF. La receta leida de las constantes del IR es la siguiente: los expertos enrutados (gate, up, down; 128 por capa) se cuantizan a u4 asimetrico con un grupo por fila de salida (el grupo abarca toda la entrada) y el rango se elige por grupo mediante una busqueda de recorte por minimos cuadrados; ocupan 11,40 GiB. El resto de lineales, el embedding y la cabeza de salida se cuantizan a u8 asimetrico por fila de salida con rango min-max; ocupan 1,48 GiB. Las escalas son f16 y los puntos cero u4 o u8 (uno por fila). Normas, router, convoluciones y puertas se mantienen en f32 (169 MiB). No se uso datos de calibracion. Las herramientas empleadas fueron OpenVINO y openvino-tokenizers 2026.4.1, transformers 5.24.0 y PyTorch 2.15.0+cpu.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la model card indica uso conversacional, con plantilla de chat incluida (chat_template.jinja).
- Razonamiento y generacion de codigo: capacidades propias del modelo base; la model card de esta conversion no las detalla.
- Sin soporte de vision en esta variante: el encoder de vision no se exporta.
- Sin soporte de MTP (multi-token prediction) en esta variante: los pesos MTP no se exportan.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Ejecucion en CPU con OpenVINO GenAI: capacidad operativa destacada de esta conversion.

## Casos de uso

- Inferencia en CPU sin GPU: el modelo se ejecuta con OpenVINO GenAI sobre CPU usando el pipeline LLMPipeline, lo que permite desplegar generacion de texto en servidores sin acelerador dedicado. Es adecuado porque el IR esta optimizado para el runtime de Intel y usa cache KV en f16.
- Prototipado en portatiles y estaciones de trabajo: con 13,07 GiB de IR y ejecucion en CPU, sirve para experimentar con un MoE cuantizado en entornos donde no hay VRAM suficiente para el modelo en precision completa.
- Demos en navegador: la model card documenta el uso en Cascadia Web Playground mediante el plugin OpenVINO VULKAN (rama pawan/inkling, aun no publicada), lo que permite ejecutar el modelo en la GPU del navegador.
- Generacion de texto conversacional en aplicaciones de escritorio: la plantilla de chat incluida y el pipeline text-generation permiten integrar el modelo en asistentes locales que no dependen de la nube.
- Evaluacion de recetas de cuantizacion: al documentar una receta u4/u8 sin calibracion con busqueda de recorte por minimos cuadrados, el repositorio sirve como referencia para ingenieros que quieran replicar el proceso sobre otros MoE.
- Pruebas de paridad numerica entre backends: la model card verifica que la salida greedy en CPU coincide token a token con la del plugin VULKAN durante 512 tokens, lo que lo hace util como caso de prueba de portabilidad entre backends de OpenVINO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medida de rendimiento documentada es cualitativa: coincidencia token a token entre la salida greedy en CPU (cache KV f16) y la del plugin VULKAN de OpenVINO en navegador durante 512 tokens. No se aportan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto principal pesa 13,07 GiB y la ejecucion documentada es en CPU, no en GPU.
- GPU recomendadas: no disponible. La model card solo menciona ejecucion en CPU y en la GPU del navegador via plugin VULKAN.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la via documentada es CPU.
- Opciones de despliegue: OpenVINO GenAI 2026.4.1 (LLMPipeline sobre CPU); plugin openvino-vulkan-plugin para navegador (rama no publicada).
- Latencia y throughput estimados: no disponible.
- Requisito de software: pip install openvino-genai==2026.4.1 y huggingface_hub.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni rendimiento de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base thinkingmachines/Inkling-2-Mini en su formato original (no cuantizado), del que esta publicacion es una conversion.

| Modelo | Formato | Cuantizacion | Modalidad | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-int4-ov | OpenVINO IR | int4 expertos / int8 resto | Solo texto | Apache-2.0 |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible (incluye vision y MTP segun la exportacion) | Apache-2.0 |

## Limitaciones y advertencias

- Es una conversion, no un modelo entrenado: cualquier sesgo o limitacion del modelo base se hereda sin cambios.
- Solo texto: el encoder de vision y los pesos MTP no se exportan, por lo que no hay capacidades multimodales ni de prediccion multi-token.
- Sin datos de calibracion: la cuantizacion usa rangos elegidos por busqueda de recorte por minimos cuadrados y min-max, sin calibrar con datos reales; esto puede degradar la calidad en dominios alejados de la distribucion de pesos.
- Plantilla de chat problematica: chat_template.jinja usa la etiqueta generation, que algunos motores Jinja no parsean; puede requerir ajustes en produccion.
- Soporte de navegador incompleto: la ruta VULKAN necesita la rama pawan/inkling del plugin, aun no publicada.
- Licencia: Apache-2.0 permite uso comercial, pero la model card advierte que la carpeta de exportacion no incluye LICENSE ni NOTICE propios; debe consultarse el repositorio del modelo base para el texto legal.
- Idiomas, contexto y benchmarks no documentados: no hay informacion para evaluar el rendimiento multilingue ni la ventana de contexto real.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pawanpaudel93/Inkling-2-Mini-int4-ov
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Plugin OpenVINO VULKAN: https://github.com/pawanpaudel93/openvino-vulkan-plugin
- OpenVINO GenAI (dependencia): no disponible como enlace en la informacion proporcionada
