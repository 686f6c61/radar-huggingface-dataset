# oguzkagangocmez/kd-depth-students

## Resumen

kd-depth-students es una familia de tres redes neuronales pequenas (3,15 millones de parametros) para estimacion de profundidad monocular metrica en escenas de interior. Las desarrolla oguzkagangocmez en el marco de un proyecto de la asignatura CS466 Deep Learning de la Universidad Ozyegin (otoño de 2026). El problema que abordan es el coste de las etiquetas de profundidad reales: en lugar de entrenar con el conjunto completo de NYU Depth V2, cada variante aprende con solo el 1 %, el 5 % o el 25 % de las etiquetas reales, apoyandose en destilacion de conocimiento desde Depth Anything V2 Small como profesor sobre las imagenes sin etiquetar.

El interes practico esta en la relacion entre precision y coste: con un 5 % de etiquetas (2.312 imagenes) se alcanza un AbsRel de 0,155 en test, frente a 0,150 del mismo estudiante entrenado con todas las etiquetas. El modelo es un encoder-decoder tipo FastDepth con backbone MobileNetV3-Large, 0,74 GFLOPs a 256x192 y 8,5 ms por imagen en una GPU Apple M4 Pro, lo que lo hace apto para despliegue en dispositivos con recursos limitados.

La licencia es MIT para pesos y codigo, aunque hereda terminos de Depth Anything V2 Small (Apache-2.0), del dataset NYU Depth V2 (uso de investigacion) y de los pesos ImageNet de torchvision. No se usaron los profesores Base ni Large de Depth Anything V2, que tienen licencia CC-BY-NC-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo FastDepth; encoder MobileNetV3-Large preentrenado en ImageNet, decoder con concatenacion de skips en strides 16, 8, 4 y 2 y convoluciones depthwise-separables; salida sigmoide escalada a 0,001-10 m |
| Parametros totales | 3,15 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 3x192x256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT (pesos y codigo); terminos heredados: profesor Depth Anything V2 Small Apache-2.0, dataset NYU Depth V2 de investigacion, backbone ImageNet de torchvision |
| Formato de pesos | safetensors, cargados via `modeling.py` con `huggingface_hub` |

## Arquitectura y entrenamiento

El estudiante sigue el diseno FastDepth: un encoder MobileNetV3-Large inicializado con pesos ImageNet y un decoder ligero que combina caracteristicas a cuatro escalas (strides 16, 8, 4 y 2) mediante concatenacion y convoluciones depthwise-separables. La cabeza de salida aplica una sigmoide reescalada al rango metrico 0,001-10 m. El coste computacional es de 0,74 GFLOPs a 256x192, ocho veces menor que el del profesor.

El entrenamiento combina tres perdidas: SILog sobre las imagenes etiquetadas, L1 invariante a escala y desplazamiento respecto a la profundidad inversa del profesor en todas las imagenes, y una perdida de bordes multi-escala por coincidencia de gradientes. Se entrenan 24.000 pasos con batch 8 y AdamW con schedule one-cycle. En las variantes de 5 % y 25 %, el peso del profesor decae a cero durante la segunda mitad del entrenamiento y se desactiva sobre las imagenes etiquetadas. Los tres modelos publicados son la semilla 0, seleccionada en validacion (1.000 imagenes de 25 habitaciones reservadas) antes de una unica ejecucion de test.

## Capacidades

- Estimacion de profundidad monocular metrica en escenas de interior, con salida en metros en el rango 0,001-10 m.
- Prediccion a resolucion nativa de 256x192, con reescalado a 640x480 en la evaluacion.
- Inferencia por lotes: `model(x)` acepta tensores `(B, 3, 192, 256)` en [0, 1] y devuelve `(B, 192, 256)`.
- Aprendizaje con pocas etiquetas: las tres variantes permiten elegir el compromiso entre coste de anotacion y precision.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de regresion densa.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Robotica de interior con presupuesto de computo ajustado: el modelo proporciona mapas de profundidad metricos a 8,5 ms por imagen en una M4 Pro, adecuado para bucles de control en tiempo real en robots moviles que operan en habitaciones.
- Realidad aumentada en interiores: la profundidad metrica permite colocar objetos virtuales con escala correcta en escenas domesticas capturadas con camaras tipo Kinect, sin necesidad de sensores de profundidad dedicados.
- Navegacion asistida para personas con discapacidad visual: un modelo de 3,15 M de parametros puede ejecutarse en hardware embebido y estimar distancias a obstaculos en interiores hasta 10 m.
- Reconstruccion 3D de interiores a bajo coste: combinado con la pose de camara, los mapas de profundidad densos permiten generar nubes de puntos de habitaciones a partir de video monocular.
- Prototipado rapido en investigacion: las tres variantes con 1 %, 5 % y 25 % de etiquetas sirven como linea base para estudiar destilacion semi-supervisada en profundidad sin entrenar desde cero.
- Preprocesado en pipelines de vision para interiores: segmentacion de suelo, deteccion de obstaculos o estimacion de volumen de objetos en imagenes de NYU-like, donde el modelo cabe en memoria de GPUs de consumo.
- Educacion y experimentacion: el repositorio incluye codigo, logs y memoria del proyecto, lo que facilita reproducir el entrenamiento con recursos modestos.

## Benchmarks y rendimiento

Resultados en el conjunto de test de NYU Depth V2 (654 imagenes, recorte Eigen, 0,001-10 m, profundidad metrica sin escalado por imagen). La prediccion a 256x192 se reescala a 640x480.

| Variante | Etiquetas reales | AbsRel test ↓ | RMSE test ↓ | delta1 test ↑ | Mismo estudiante solo con etiquetas (AbsRel) |
|---|---|---|---|---|---|
| small-1pct | 1 % (462 imagenes) | 0,166 | 0,581 | 0,753 | 0,195 |
| small-5pct | 5 % (2.312) | 0,155 | 0,553 | 0,778 | 0,166 |
| small-25pct | 25 % (11.562) | 0,151 | 0,542 | 0,788 | 0,154 |
| Estudiante con todas las etiquetas | 100 % | 0,150 | no disponible | no disponible | no aplica |
| Profesor Depth Anything V2 Small (escala y desplazamiento ajustados por imagen) | no aplica | 0,062 | no disponible | no disponible | no aplica |

El resultado del profesor requiere la profundidad real en test, por lo que constituye solo una cota superior. La media de tres semillas para small-5pct es 0,158 de AbsRel; la variacion entre semillas es de 0,001-0,004.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 3,15 M de parametros y activaciones a 256x192; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA o Metal; el autor reporta 8,5 ms por imagen a batch 1 en una Apple M4 Pro. En A100 o H100 la latencia sera menor, aunque no se publican cifras.
- Cabe en GPU de consumo: si, incluidas GTX 1050, RTX 3050, RTX 4090 y GPUs integradas con soporte PyTorch.
- Opciones de despliegue: PyTorch nativo mediante `modeling.py` y `huggingface_hub`; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (son herramientas orientadas a LLM).
- Latencia y throughput: 8,5 ms por imagen en M4 Pro GPU a batch 1; el profesor tarda 45 ms a su resolucion de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AbsRel NYU test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kd-depth-students small-5pct | 3,15 M | 256x192 | 0,155 | MIT | Hugging Face |
| Depth Anything V2 Small (profesor) | no disponible en la informacion | resolucion propia del modelo | 0,062 (con escala y desplazamiento ajustados por imagen) | Apache-2.0 | Hugging Face |
| FastDepth (referencia arquitectonica) | no disponible en la informacion | no disponible | no disponible | no disponible | codigo publico |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; las cifras del profesor no son directamente comparables porque usan la profundidad real en test para ajustar escala y desplazamiento.

## Limitaciones y advertencias

- Entrenado y evaluado solo en NYU Depth V2 (interior, camara Kinect, hasta 10 m); la escala metrica aprendida no transfiere a exteriores ni a otras camaras sin fine-tuning.
- El error crece con la distancia: por encima de unos 6 m es mucho mayor que en rango cercano.
- Una sola semilla por modelo; la variacion entre semillas es de 0,001-0,004 AbsRel, por lo que diferencias pequenas entre variantes deben interpretarse con cautela.
- No apto para uso critico en seguridad.
- Riesgo de alucinacion geometrica: al ser un modelo de regresion densa, puede producir profundidades plausibles pero incorrectas en regiones ocluidas, reflectantes o con poca textura.
- Sesgos derivados del dataset: escenas domesticas y de oficina de NYU, iluminacion y distribucion de objetos propias de ese corpus.
- Restricciones de licencia: aunque los pesos son MIT, el dataset NYU Depth V2 esta pensado para investigacion y el profesor Depth Anything V2 Small es Apache-2.0; conviene revisar los terminos heredados antes de uso comercial.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita el despliegue en runtimes que no sean PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzkagangocmez/kd-depth-students
- Repositorio del proyecto (codigo, logs y memoria): https://github.com/oguz-kagan-gocmez-edu/knowledge-distillation-depth
- Paper Depth Anything V2 (NeurIPS 2024): https://arxiv.org/abs/2406.09414
- Paper NYU Depth V2 (ECCV 2012): https://cs.nyu.edu/~silberman/papers/indoor_seg_support.pdf
- Paper MobileNetV3 (ICCV 2019): https://arxiv.org/abs/1905.02244
- Paper FastDepth (ICRA 2019): https://arxiv.org/abs/1903.03273
