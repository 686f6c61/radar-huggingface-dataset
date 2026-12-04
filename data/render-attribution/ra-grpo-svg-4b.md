# render-attribution/RA-GRPO-SVG-4B

## Resumen

RA-GRPO-SVG-4B es un adaptador LoRA para el modelo VFIG-4B (XunmeiLiu/VFIG-4B) especializado en la conversion de imagenes a codigo SVG. Lo publica el equipo render-attribution como artefacto de investigacion asociado al articulo "Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing" (arXiv:2612.00307), y su aportacion principal es el metodo de entrenamiento RA-GRPO, que sustituye la senal de recompensa global de GRPO por una atribucion a nivel de elemento renderizado.

El adaptador se entrena durante 150 pasos con rango 32 sobre el modelo de lenguaje del VFIG-4B. La innovacion consiste en trazar cada elemento SVG renderizado hasta el codigo que lo dibujo, emparejarlo con el elemento de referencia que deberia reproducir y puntuarlo; esa puntuacion se estandariza sobre las 8 muestras del grupo y se mezcla al 50 % con la ventaja estandar de GRPO. El resultado es una mejora medible en metricas perceptivas: en VFIG-Bench, LPIPS (x100) baja de 20,6 con GRPO a 15,9 con RA-GRPO, un 23 % menos, partiendo de 23,4 en el modelo inicial.

Es relevante ahora porque la generacion de graficos vectoriales a partir de imagenes es una tarea con salida estructurada y verificable, donde el refuerzo con recompensas finas supera al refuerzo con recompensa agregada. El repositorio es pequeno (0,3 GB) y se distribuye como adaptador PEFT en safetensors, pensado para aplicarse sin fusionar sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre el modelo de lenguaje de VFIG-4B; pipeline image-text-to-text |
| Parametros totales | no disponible (el adaptador LoRA no declara recuento; el modelo base VFIG-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16384 tokens (valor configurado en el ejemplo de vLLM con `max_model_len=16384`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre la parte de lenguaje de VFIG-4B, un modelo multimodal de 4B parametros orientado a image-to-code. Se evalua siempre sin fusionar (`unmerged`) sobre el modelo base, tal como se describe en la model card. El entrenamiento se realizo con RA-GRPO durante 150 pasos: por cada imagen se generan 8 muestras, cada elemento renderizado se atribuye al fragmento de codigo que lo produjo, se empareja con su elemento de referencia y se puntua; esa puntuacion se estandariza sobre el grupo de 8 muestras y se combina al 50 % con la ventaja de GRPO. El objetivo es corregir el reparto difuso de credito que sufren las recompensas globales de imagen completa.

La model card no detalla la composicion del dataset de entrenamiento ni el volumen de tokens, pero si referencia el codigo de entrenamiento (`train/configs/svg.yaml ragrpo`) y el decodificador exacto del articulo (`eval/decode.py`). La decodificacion recomendada usa temperatura 0, `max_tokens` de 6144, `repetition_penalty` de 1.0 y `enforce_eager=True` en vLLM.

## Capacidades

- Conversion de imagen a codigo SVG: genera el marcado vectorial completo de una imagen de entrada.
- Uso del `viewBox` ajustado al tamano real de la imagen de entrada (se indica W y H en el prompt).
- Refuerzo con atribucion visual fina: el entrenamiento RA-GRPO premia elementos individuales correctamente reproducidos, no solo la similitud global.
- Integracion como adaptador PEFT: se carga sobre VFIG-4B sin fusionar, compatible con vLLM y `enable_lora`.
- Generacion de salidas largas: el ejemplo oficial permite hasta 6144 tokens de salida.
- Capacidad multimodal de entrada (image-text-to-text) heredada del modelo base.
- Soporte de tool calling, agentes, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Vectorizacion automatica de logotipos e iconos: a partir de un PNG o JPG se obtiene un SVG editable con `viewBox` ajustado a las dimensiones de origen, util para equipos de diseno que necesitan assets vectoriales rapidos.
- Conversion de capturas de interfaz a SVG: reconstruir mockups o diagramas de baja fidelidad en formato vectorial para documentacion tecnica y guias de estilo.
- Generacion de graficos para publicacion: transformar figuras rasterizadas en SVG escalables que mantengan nitidez en impresion y en pantallas de alta densidad.
- Pipeline de assets para web: integrar el adaptador en un servicio de vLLM que reciba imagenes subidas y devuelva SVG optimizados, reduciendo el trabajo manual de vectorizacion.
- Investigacion en RL para generacion de codigo estructurado: reutilizar el adaptador y el metodo RA-GRPO como linea base para experimentos de atribucion fina en tareas image-to-code.
- Prototipado de ilustraciones vectoriales: generar borradores SVG a partir de bocetos que luego un disenador refina en Figma o Inkscape.
- Evaluacion comparativa de metodos de refuerzo: usar el adaptador como referencia reproducible (temperatura 0, decodificacion fija) en pruebas con VFIG-Bench y SVG-Bench Emoji.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de VFIG-Bench con la metrica LPIPS (x100):

| Metrica | Modelo inicial | GRPO | RA-GRPO (este adaptador) |
|---|---|---|---|
| LPIPS (x100) en VFIG-Bench | 23,4 | 20,6 | 15,9 |

La model card afirma que RA-GRPO supera a GRPO en todas las metricas de VFIG-Bench, VFIG-OOD y SVG-Bench Emoji, pero las tablas completas no se incluyen en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 4B en bf16, se situa en torno a 8-10 GB para pesos, mas el coste de cache KV para contexto de hasta 16384 tokens.
- GPU recomendadas: A100 o H100 para despliegue con vLLM y lotes grandes; RTX 4090 (24 GB) suficiente para inferencia individual con el adaptador.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM para el modelo base y el adaptador; en GPUs de 8 GB requeriria cuantizacion del modelo base (no documentada para este adaptador).
- Opciones de despliegue: vLLM con `enable_lora=True`, `max_lora_rank=32` y `enforce_eager=True` es la ruta documentada. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RA-GRPO-SVG-4B | 4B (base) + LoRA r32 | 16384 tokens | Image-to-SVG con RL y atribucion fina | cc-by-4.0 | Hugging Face (adaptador PEFT) |
| VFIG-4B (modelo base) | 4B | no disponible | Image-to-code multimodal | no disponible | Hugging Face |
| GRPO-SVG-4B (variante del paper) | 4B (base) + LoRA | no disponible | Image-to-SVG con GRPO estandar | no disponible | no disponible como artefacto separado en la informacion proporcionada |

No se dispone de comparativas con otros modelos de image-to-SVG en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigacion con 24 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion externa.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene verificar la licencia del modelo base VFIG-4B, que no se detalla en la informacion disponible.
- El adaptador debe aplicarse sin fusionar sobre VFIG-4B; fusionarlo puede alterar el comportamiento observado en las evaluaciones del paper.
- La decodificacion recomendada es temperatura 0 con parametros concretos; desviarse de ellos (por ejemplo, cambiar `repetition_penalty` o el limite de tokens) puede degradar la calidad del SVG generado.
- Riesgo de alucinacion en elementos visuales: el modelo puede generar formas que no existen en la imagen de entrada o omitir detalles finos.
- Idiomas soportados no documentados; el prompt de ejemplo esta en ingles.
- Sin datos publicados sobre sesgos, robustez ante imagenes ruidosas o rendimiento fuera de los benchmarks del paper.
- El contexto de 16384 tokens limita la complejidad de las imagenes de entrada y la longitud del SVG de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/render-attribution/RA-GRPO-SVG-4B
- Modelo base VFIG-4B: https://huggingface.co/XunmeiLiu/VFIG-4B
- Paper: https://arxiv.org/abs/2612.00307
- Codigo: https://github.com/render-attribution/render-attribution
- Pagina del proyecto: https://render-attribution.github.io
