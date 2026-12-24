# Twist1979/GonzaLomo-v50-70p_FinePorn-v7-30p_Uncensored-NVFP4

## Resumen
GonzaLomo-v50-70p_FinePorn-v7-30p_Uncensored-NVFP4 es un LoRA de generacion texto-a-imagen publicado por el usuario Twist1979 sobre el modelo base krea/Krea-2-Turbo. Se trata de la fusion de dos adaptadores previos, GonzaLomo v5 y FinePorn v7 (ambos fuera de BF16), combinados con proporciones 70/30 respectivamente, con el objetivo de transferir sus estilos y características visuales al modelo base.

El resultado se proceso posteriormente con una reduccion de rechazos ("refusal reduction v2 full rank") y se cuantizo a NVFP4, lo que permite, segun el autor, ejecutarlo junto con CLIP dentro de 12 GB de VRAM. El autor reporta rostros naturales, buen tratamiento de piel, iluminacion y bokeh, pero no publica métricas cuantitativas ni evaluaciones comparativas.

Su relevancia es limitada: se trata de un adaptador de nicho con 0 descargas y 0 likes en el momento de la consulta, creado el 24/12/2026, y distribuido bajo la licencia comunitaria krea2-community-license. No dispone de informacion sobre idiomas ni de una documentacion tecnica detallada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de difusion) sobre el modelo base krea/Krea-2-Turbo; pipeline text-to-image |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de cuantizacion de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | krea2-community-license |
| Formato de pesos | no disponible (distribuido en la libreria diffusers; detalles en la pestana Files & versions) |

## Arquitectura y entrenamiento
El artefacto es un LoRA orientado a la generacion de imagenes por difusion, que actua como adaptador sobre Krea-2-Turbo. No se trata de un modelo de lenguaje ni de un transformer independiente, sino de un conjunto de pesos de adaptacion estilo LoRA que se aplica sobre el modelo base. La model card indica que GonzaLomo v5 y FinePorn v7 se encontraban ambos en BF16 y que se fusionaron al 70% y 30% respectivamente para producir el adaptador combinado.

Tras la fusion, el autor aplico un procedimiento que denomina "refusal reduction v2 full rank" y, posteriormente, una cuantizacion del resultado a NVFP4. No se documentan tamaños de dataset, numero de imagenes de entrenamiento, pasos de entrenamiento, learning rate ni composicion del conjunto de datos. Tampoco se detalla si se uso RLHF, DPO ni decodificacion especulativa (ni aplica en el contexto de difusion). La model card menciona ademas que el autor reviso una ficha de Civitai cuyo etiquetado consideraba incorrecto, pero no se ofrecen cifras de validacion.

## Capacidades
- Generacion de imagenes a partir de texto (text-to-image) mediante el modelo base Krea-2-Turbo y el pipeline de diffusers.
- Control de estilo mediante palabras de disparo ("trigger words"): Krea 2 Turbo, GonzaLomo, FinePorn y ReDefined.
- Transferencia de características visuales obtenidas de los dos adaptadores fusionados (70% GonzaLomo, 30% FinePorn).
- Segun el autor, buenos resultados en rostros naturales, textura de piel, iluminacion y desenfoque de fondo (bokeh).
- Ejecucion con CLIP dentro de 12 GB de VRAM debido a la cuantizacion NVFP4.
- Reduccion de rechazos ("refusal reduction") aplicada para atenuar filtros de contenido del modelo base.
- Capacidades multilingues, tool calling, razonamiento, agentes, vision, audio y modo de pensamiento: no disponibles (no aplican a un LoRA de texto-a-imagen).

## Casos de uso
- Ilustracion de personajes con rostros realistas: el autor destaca rostros naturales y buen tratamiento de piel, por lo que el LoRA se usaria para generar retratos consistentes con la estetica de los adaptadores fusionados en flujos locales dentro de ComfyUI.
- Pruebas de estilo en estudios de fotografia digital: se aplicaria para generar pruebas de concepto de iluminacion, bokeh y ambientacion antes de una sesion real, reduciendo el coste de maquetacion.
- Generacion de material de caracter conceptual: el LoRA permite fijar un estilo concreto con las palabras de disparo, útil para explorar variaciones de un mismo personaje con prompts parcialmente compartidos.
- Flujos de trabajo en ComfyUI con presupuesto de VRAM ajustado: al estar cuantizado a NVFP4 y caber con CLIP en 12 GB, es adecuado para equipos con GPU de gama media-alta (por ejemplo, RTX 3060 de 12 GB o RTX 4070) sin recurrir a cuantizaciones adicionales.
- Investigacion sobre fusion de LoRAs: sirve como ejemplo practico de merge 70/30 de dos adaptadores BF16 seguido de reduccion de rechazos y cuantizacion NVFP4, util para replicar pipelines de fusion.
- Experimentacion sobre comportamiento de filtros de contenido: el proceso de "refusal reduction" aplicado permite estudiar el efecto de estas tecnicas sobre el comportamiento del modelo base, con las advertencias legales oportunas segun la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye imagenes de ejemplo de salida y afirmaciones cualitativas del autor sobre calidad de rostros, piel, iluminacion y bokeh, sin datos numericos, FID, evaluaciones humanas ni comparaciones medidas.

## Requisitos de hardware
- VRAM estimada: segun el autor, el LoRA cuantizado a NVFP4 funciona junto con CLIP dentro de 12 GB de VRAM. No se detallan requisitos exactos del modelo base sin el adaptador ni el pico de memoria durante la generacion.
- GPU recomendadas: no disponibles de forma explicita; por el umbral de 12 GB mencionado, encaja en GPUs de gama media-alta con 12 GB o mas, como RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A6000 o H100.
- Cabe en GPU de consumo: si, segun la afirmacion del autor, en tarjetas de 12 GB o superiores.
- Opciones de despliegue: libreria diffusers (etiquetas de la model card) y ComfyUI (las imagenes de ejemplo indican "comfy" en el nombre de archivo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ambito | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twist1979/GonzaLomo-v50-70p_FinePorn-v7-30p_Uncensored-NVFP4 | LoRA de difusion texto-a-imagen (sobre Krea-2-Turbo) | Generacion de imagenes | no disponible | krea2-community-license | 0 descargas, 0 likes |
| krea/Krea-2-Turbo | Modelo base texto-a-imagen | Generacion de imagenes | no disponible | krea2-community-license (base) | Disponible en Hugging Face |
| GonzaLomo v5 (referenciado) | Adaptador/LoRA previo | Generacion de imagenes | no disponible | no disponible | no disponible |
| FinePorn v7 (referenciado) | Adaptador/LoRA previo | Generacion de imagenes | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos para comparar rendimiento entre estas alternativas; la unica distincion documentada es la proporcion de fusion (70% GonzaLomo, 30% FinePorn) y la cuantizacion NVFP4 del adaptador aqui descrito.

## Limitaciones y advertencias
- El autor aplico una reduccion de rechazos ("refusal reduction v2 full rank"), lo que puede provocar sesgos, contenido sensible o comportamientos no deseados segun el uso. Su uso debe cumplir la legislacion aplicable y las condiciones de la licencia.
- Licencia krea2-community-license: no es una licencia permisiva estandar; deben revisarse las restricciones de uso comercial, redistribucion y atribucion antes de poner el modelo en produccion. La licencia se enlaza a un PDF alojado en jsDelivr.
- Al ser un LoRA de nicho con 0 descargas y 0 likes, no existe validacion comunitaria ni evaluacion independiente de calidad o estabilidad.
- No hay datos de benchmarks; la calidad reportada (rostros, piel, iluminacion, bokeh) procede unicamente del autor y no está medida de forma objetiva.
- El proceso de cuantizacion a NVFP4 puede introducir degradacion de calidad frente al adaptador en BF16; no se documenta la magnitud de la perdida.
- La documentacion dehiperparametros (peso del LoRA, sampler, steps, CFG, resolucion) no está detallada en la model card, lo que dificulta reproducir las salidas mostradas en la galeria.
- Idiomas soportados no disponibles; al tratarse de texto-a-imagen, el idioma afecta al prompt y no al modelo.
- Riesgo de inconsistencia entre la ficha y el contenido real: la propia model card discute el etiquetado de una ficha externa (Civitai), lo que indica ambiguedad sobre nomenclatura y proporciones de los adaptadores originales.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Twist1979/GonzaLomo-v50-70p_FinePorn-v7-30p_Uncensored-NVFP4
- Ficha de archivos y versiones: https://huggingface.co/Twist1979/GonzaLomo-v50-70p_FinePorn-v7-30p_Uncensored-NVFP4/tree/main
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Licencia krea2-community-license (PDF): https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Referencia en Civitai citada por el autor: https://civitai.red/models/3075040/gonzalomo-redefined-krea-2?modelVersionId=3504172
