# strangelab/BiRefNet-matting-FP16-ComfyUI

## Resumen

BiRefNet-matting-FP16-ComfyUI es un empaquetado en un unico archivo safetensors de 444 MB del modelo BiRefNet-matting original de ZhengPeng7, adaptado por strangelab para su uso directo en ComfyUI como nodo de generacion de mascaras (matting) y eliminacion de fondos. El modelo resuelve el problema de separar el primer plano del fondo en imagenes con bordes suaves (pelo, plumas, transparencias), produciendo una mascara alfa de alta calidad en lugar de una segmentacion binaria.

La relevancia de este empaquetado radica en que reduce el peso del modelo a la mitad (444 MB frente a los 885 MB del modelo original) manteniendo una precision practicamente identica en la metrica de error alfa (soft alpha MAE de 0,1104 frente a 0,1104 en el conjunto de 39 fotos de seleccion), lo que facilita su despliegue en entornos con recursos limitados como GPUs de consumo o incluso CPU. Se distribuye con licencia MIT y esta orientado a flujos de trabajo de edicion de imagen y generacion de contenido en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (red de segmentacion de resolucion dual basada en transformer, heredada del modelo base ZhengPeng7/BiRefNet-matting) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (unico formato publicado en este repositorio) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (archivo unico de 444 MB, libreria diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de ZhengPeng7/BiRefNet-matting, una red de segmentacion de imagen basada en transformer con mecanismo de resolucion dual (BiRefNet), disenada especificamente para tareas de matting de alta precision. La arquitectura combina un backbone de vision con modulos de agregacion multi-escala para preservar detalles finos en los bordes, lo que la hace adecuada para separar sujetos con contornos complejos como pelo o pelaje.

El empaquetado de strangelab no modifica la arquitectura ni el entrenamiento del modelo base: se limita a convertir los pesos a FP16 y a consolidarlos en un unico archivo safetensors compatible con el nodo de carga de ComfyUI. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de refinamiento posteriores (RLHF, DPO u otras), ya que la model card no detalla el proceso de entrenamiento del modelo original.

## Capacidades

- Generacion de mascaras alfa (alpha matting) de alta precision para separar primer plano y fondo en imagenes.
- Segmentacion de sujetos con bordes suaves, adecuada para pelo, pelaje, plumas y objetos semitransparentes.
- Eliminacion de fondos (background removal) en flujos de trabajo de ComfyUI mediante nodos de carga de un solo archivo.
- Integracion directa con ComfyUI 0.49.0 y con el plugin ComfyUI-RMBG, con resultados de mascara identicos al modelo original en el conjunto de prueba (39 de 39 mascaras de 8 bits coincidentes).
- Procesamiento a resolucion de 1024 px en los benchmarks publicados.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Eliminacion de fondos en produccion de contenido grafico: el modelo genera una mascara alfa limpia que permite sustituir el fondo de fotos de producto o retratos en un pipeline de ComfyUI, con un error alfa global (whole alpha MAE) de 0,0095 en el conjunto de 39 fotos de seleccion.
- Recorte de mascotas y animales: el empaquetado esta especialmente orientado a cutouts de animales (soft alpha MAE de 0,0893 en las 4 fotos de animales del conjunto AIM-500), donde los contornos de pelaje son criticos.
- Automatizacion de catalogos de e-commerce: procesamiento por lotes de imagenes de producto para generar fondos transparentes antes de componerlas sobre fondos de marca, aprovechando el bajo peso del modelo (444 MB) para ejecutarlo en GPUs de consumo.
- Integracion en flujos de generacion de imagen con IA: uso de la mascara alfa como entrada para inpainting, composicion o control de regiones en pipelines de difusion dentro de ComfyUI.
- Edicion de video cuadro a cuadro: extraccion de mascaras por fotograma para rotoscopia asistida, con un tiempo de calentamiento mediano de 7,4-7,8 segundos por imagen en CPU Apple M4 (seis hilos) a 1024 px.
- Prototipado en equipos sin GPU dedicada: al estar en FP16 y pesar 444 MB, el modelo puede ejecutarse en CPU para pruebas y validacion antes de desplegar en un entorno con GPU.
- Comparacion y seleccion de modelos de matting: el repositorio incluye mediciones frente a variantes V2 Lite, V2 DIS5K y V2 HRSOD, lo que permite usar estos datos para elegir el modelo adecuado segun el equilibrio entre precision y tiempo de inferencia.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index declarado por el autor (no verificados). Las mediciones se realizaron con ComfyUI 0.49.0 a 1024 px, FP32, en CPU Apple M4 con seis hilos, sobre el conjunto nobg/AIM-500.

Conjunto de 39 fotos de seleccion:

| Modelo | Tamano (bytes) | Soft alpha MAE | Whole alpha MAE | Tiempo mediano (s) |
|---|---|---|---|---|
| ComfyUI blueprint (referencia) | 444.473.596 | 0,128624 | 0,014310 | 7,603 |
| Compact matting (este empaquetado) | 444.473.596 | 0,110422 | 0,009509 | 7,373 |
| Original matting | 884.878.856 | 0,110428 | 0,009511 | 7,589 |
| V2 Lite DIS5K | 70.840.762 | 0,280189 | 0,039442 | 3,019 |
| V2 DIS5K | 624.812.706 | 0,287903 | 0,041369 | 8,210 |
| V2 HRSOD | 624.812.706 | 0,310858 | 0,042626 | 8,559 |

Conjunto de 16 fotos adicionales sin grupo transparente dedicado:

| Modelo | Soft alpha MAE | Whole alpha MAE | Tiempo mediano (s) |
|---|---|---|---|
| ComfyUI blueprint | 0,136237 | 0,005801 | 7,566 |
| Compact matting | 0,125290 | 0,005078 | 7,776 |

Desglose por categoria (conjunto de 16 fotos, soft alpha MAE):

| Categoria | Compact matting | ComfyUI blueprint |
|---|---|---|
| Retrato (4 fotos) | 0,127798 | 0,115863 |
| Animal (4 fotos) | 0,089340 | 0,099962 |
| Opaco (4 fotos) | 0,165973 | 0,177464 |
| Otros-STM (4 fotos) | 0,118048 | 0,151661 |

Otros datos declarados: 26 de 39 fotos con menor error soft que el blueprint en el conjunto de seleccion; 11 de 16 en el conjunto adicional; 0 mascaras nativas identicas al matting original en el conjunto de seleccion; 39 de 39 mascaras de 8 bits identicas al matting original al usar el plugin ComfyUI-RMBG a 1024 px en FP16 sobre Apple M4 Metal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos ocupa 444 MB en FP16, por lo que la huella en memoria es reducida y cabe en GPUs con 4 GB o menos.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; el modelo se ha validado en CPU Apple M4 (seis hilos) y en Apple M4 Metal mediante ComfyUI-RMBG.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: ComfyUI (nodo de carga de safetensors de un solo archivo), plugin ComfyUI-RMBG; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: tiempo mediano de calentamiento de 7,37-7,78 segundos por imagen a 1024 px en CPU Apple M4 con seis hilos; no se publican datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Tamano | Soft alpha MAE (39 fotos) | Tiempo mediano (s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-matting-FP16-ComfyUI (este) | 444 MB | 0,110422 | 7,373 | MIT | Hugging Face |
| BiRefNet-matting original | 885 MB | 0,110428 | 7,589 | MIT (segun modelo base) | Hugging Face (ZhengPeng7) |
| BiRefNet V2 Lite DIS5K | 71 MB | 0,280189 | 3,019 | no disponible | Hugging Face |
| BiRefNet V2 DIS5K | 625 MB | 0,287903 | 8,210 | no disponible | Hugging Face |
| BiRefNet V2 HRSOD | 625 MB | 0,310858 | 8,559 | no disponible | Hugging Face |

El empaquetado de strangelab iguala en precision al modelo original con la mitad de peso y un tiempo de inferencia ligeramente inferior, mientras que las variantes V2 son mas rapidas (V2 Lite) pero con un error alfa entre 2,5 y 2,8 veces mayor.

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados (campo `verified: false` en el model-index) y se han medido en CPU Apple M4, por lo que el rendimiento en GPU puede diferir.
- El modelo esta orientado a matting de animales y objetos; su comportamiento en escenas complejas con multiples sujetos o fondos muy texturizados no esta documentado.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en imagenes con personas de distintos tonos de piel u otras caracteristicas demograficas.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de mascaras incorrectas en imagenes fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base ZhengPeng7/BiRefNet-matting antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del empaquetado.
- Al ser un archivo unico en FP16, no se ofrecen variantes cuantizadas (INT8, GGUF) en este repositorio.
- La fecha de creacion del repositorio (2026-12-18) es posterior a la fecha actual en algunos contextos, lo que puede indicar metadatos inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/BiRefNet-matting-FP16-ComfyUI
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet-matting
- Dataset de evaluacion: https://huggingface.co/datasets/nobg/AIM-500
- Plugin ComfyUI-RMBG: no disponible (mencionado en la model card sin enlace)
- Paper de BiRefNet: no disponible en la informacion proporcionada
