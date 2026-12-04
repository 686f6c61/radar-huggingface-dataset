# render-attribution/RA-GRPO-TikZ-4B

## Resumen

RA-GRPO-TikZ-4B es un adaptador LoRA sobre el modelo base SciTikZer-4B, desarrollado por el equipo de render-attribution, que convierte imagenes en codigo TikZ/LaTeX compilable. El adaptador se entrena con una variante de GRPO denominada RA-GRPO (render-attributed GRPO), presentada en el articulo "Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing" (arXiv:2612.00307). El problema que aborda es la atribucion de credito a nivel de elemento renderizado: en lugar de asignar una unica recompensa a la secuencia completa, cada elemento dibujado en la imagen generada se rastrea hasta el codigo que lo produjo y se compara con el elemento de referencia correspondiente.

El modelo base SciTikZer-4B es un modelo vision-lenguaje de aproximadamente 4.000 millones de parametros orientado a image-to-text, y el adaptador LoRA (rango 32 sobre el modelo de lenguaje) se aplica sin fusionar. La relevancia actual radica en que la generacion automatica de figuras cientificas en TikZ es una tarea con alta exigencia de fidelidad visual y compilabilidad, y este trabajo demuestra que una senal de recompensa mas fina que la de GRPO estandar mejora simultaneamente la similitud perceptual y la tasa de compilacion.

Segun la model card, en el conjunto de test DaTikZ-v3 el adaptador reduce LPIPS (x100) de 48,2 con GRPO a 44,8 y eleva la tasa de compilacion del 92,1% al 96,1%, superando tambien a IR4RL en las siete metricas evaluadas. El modelo se distribuye con licencia Apache 2.0 y solo como adaptador PEFT (0,3 GB), por lo que requiere descargar el modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo vision-lenguaje SciTikZer-4B |
| Parametros totales | no disponible (modelo base de 4B; el adaptador LoRA no declara recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (max_model_len usado en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |
| Rango LoRA | 32 (sobre el modelo de lenguaje) |
| Modelo base | JackieLin0123/SciTikZer-4B |
| Tamano del repositorio | 0,3 GB |
| Pipeline | image-text-to-text |
| Entrenamiento | 200 pasos con RA-GRPO |

## Arquitectura y entrenamiento

El adaptador se monta sobre SciTikZer-4B, un modelo vision-lenguaje de 4.000 millones de parametros que recibe una imagen y emite codigo TikZ/LaTeX. El adaptador LoRA de rango 32 se aplica unicamente sobre el modelo de lenguaje y se mantiene sin fusionar en todas las evaluaciones del articulo, lo que permite intercambiarlo o desactivarlo sin alterar los pesos base.

El entrenamiento usa RA-GRPO durante 200 pasos. La innovacion central es la atribucion de credito a nivel de render: cada elemento renderizado de la salida se rastrea hasta el fragmento de codigo que lo dibujo, se empareja con el elemento de referencia que deberia reproducir y se puntua. Esa puntuacion se asigna a los tokens responsables de dibujar dicho elemento, se estandariza sobre las 8 muestras del grupo y se mezcla al 50% con la ventaja GRPO convencional. El objetivo es corregir la asignacion uniforme de recompensa de GRPO, que no distingue que tokens concretos contribuyeron a un error visual localizado. No se detalla en la informacion disponible el volumen ni la composicion del dataset de entrenamiento mas alla del uso de DaTikZ-v3 para evaluacion.

## Capacidades

- Generacion de codigo TikZ/LaTeX compilable a partir de una imagen de entrada (image-to-code).
- Reproduccion fiel de figuras, diagramas y esquemas cientificos en formato vectorial.
- Razonamiento visual orientado a estructura: identifica elementos, relaciones espaciales y estilos para traducirlos a comandos TikZ.
- Salida de codigo completo y autocontenido, pensado para compilar directamente.
- Soporte de prompt de sistema especifico para forzar estructura y compilabilidad.
- Integracion con vLLM mediante LoRARequest para servir el adaptador en produccion.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking o agentes multi-paso: no disponible.

## Casos de uso

- Digitalizacion de figuras cientificas: dado el PDF rasterizado o captura de una figura de un paper, el modelo genera el TikZ equivalente editable, lo que permite reutilizar diagramas en publicaciones propias con calidad vectorial.
- Migracion de figuras de Word/PowerPoint a LaTeX: convertir imagenes de esquemas en codigo TikZ para integrarlas en articulos o tesis sin depender de capturas de baja resolucion.
- Generacion de diagramas para documentacion tecnica: a partir de un boceto o captura, producir codigo TikZ que se versiona en Git junto con el resto de la documentacion, con diffs legibles.
- Reproduccion de figuras de articulos en revision: reconstruir figuras de trabajos previos en TikZ para comparaciones controladas o para reimplementar experimentos con estilo homogeneo.
- Creacion de material docente: transformar imagenes de libros o apuntes en codigo TikZ para generar transparencias y ejercicios personalizados con estilos consistentes.
- Pipeline de publicacion automatizada: integrar el adaptador en vLLM detras de un servicio que reciba imagenes de autores y devuelva TikZ compilado, con validacion de compilacion como paso de CI antes de aceptar la figura.
- Benchmarking de metodos de image-to-code: servir como referencia reproducible (adaptador + decode.py del repositorio) para comparar nuevas tecnicas de RL sobre la misma base SciTikZer-4B.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test DaTikZ-v3:

| Metrica | GRPO | RA-GRPO | IR4RL |
|---|---|---|---|
| LPIPS (x100) | 48,2 | 44,8 | peor que RA-GRPO en las 7 metricas |
| Tasa de compilacion | 92,1% | 96,1% | no disponible |

El resto de las siete metricas evaluadas se detalla en las tablas completas del articulo, no incluidas en la informacion proporcionada.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el modelo base SciTikZer-4B debe descargarse aparte (tamano no especificado en la informacion disponible, coherente con un modelo de 4B).
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4B en precision completa se requiere aproximadamente 8-10 GB, y menos con cuantizacion, aunque no se confirman cuantizaciones soportadas.
- GPU recomendadas: el ejemplo oficial usa vLLM con `enforce_eager=True`, lo que sugiere compatibilidad con GPUs de datacenter (A100, H100) y posiblemente consumer de gama alta (RTX 4090, 24 GB) al tratarse de un modelo de 4B.
- Cabe en GPU consumer: probablemente si, en tarjetas con al menos 8-12 GB de VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM con soporte LoRA (`enable_lora=True`, `max_lora_rank=32`, `max_model_len=16384`). Otros motores (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RA-GRPO-TikZ-4B | 4B (base) + LoRA r32 | 16.384 | Image-to-TikZ con RL atribuido al render | Apache 2.0 | Hugging Face (adaptador) |
| SciTikZer-4B (base) | 4B | no disponible | Image-to-TikZ supervisado | no disponible | Hugging Face |
| Variante GRPO del mismo base | 4B (base) + LoRA | 16.384 | Image-to-TikZ con GRPO estandar | no disponible | no disponible |
| IR4RL | no disponible | no disponible | Image-to-code con RL | no disponible | no disponible |

La comparativa cuantitativa completa (siete metricas frente a GRPO e IR4RL) figura en el articulo; en la informacion disponible solo se confirman LPIPS y tasa de compilacion.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar SciTikZer-4B y aplicar el adaptador sin fusionar para reproducir los resultados.
- El entrenamiento se limita a 200 pasos; no se documenta la robustez fuera de la distribucion de DaTikZ-v3.
- No se declaran idiomas soportados; el prompt de referencia esta en ingles y no hay evidencia de comportamiento en castellano.
- Riesgo de alucinacion visual: el modelo puede generar codigo TikZ que compile pero no reproduzca fielmente la imagen de entrada; la tasa de compilacion del 96,1% implica que aproximadamente 4 de cada 100 salidas no compilan y requieren validacion.
- No se especifican sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 del adaptador es permisiva para uso comercial, pero la licencia del modelo base debe verificarse por separado, ya que no se detalla en la informacion disponible.
- El ejemplo de vLLM usa `enforce_eager=True` y `temperature=0`, lo que limita el throughput y la diversidad; para produccion habria que ajustar estos parametros y validar el impacto en calidad.
- No hay informacion sobre cuantizaciones soportadas, por lo que el despliegue en hardware limitado requiere prueba empirica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/render-attribution/RA-GRPO-TikZ-4B
- Modelo base: https://huggingface.co/JackieLin0123/SciTikZer-4B
- Articulo: https://arxiv.org/abs/2612.00307
- Codigo: https://github.com/render-attribution/render-attribution
- Pagina del proyecto: https://render-attribution.github.io
