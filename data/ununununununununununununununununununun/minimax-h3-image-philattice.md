# ununununununununununununununununununun/MiniMax-H3-Image-Philattice

## Resumen

MiniMax-H3-Image Philattice es una cuantizacion del modelo de difusion texto-a-imagen MiniMax-H3-Image, publicada por el usuario ununununununununununununununununununun. El modelo base lo desarrolla MiniMaxAI y esta orientado a la generacion de imagenes a partir de descripciones textuales. Esta version concreta aplica el esquema de cuantizacion Philattice, un metodo de doble flujo (una corriente base de 4 bits mas una corriente residual de baja precision), y esta empaquetada para ejecutarse en Apple Silicon mediante MLX y el nodo de ComfyUI Philattice.

La propuesta principal es hacer viable un modelo grande en hardware de consumo: el DiT (Diffusion Transformer) tiene 33.100 millones de parametros (unos 20.000 millones de pesos tras el plegado de AdaLN), y mediante streaming de bloques desde el SSD hacia la GPU Metal, el modelo cabe en un Mac de 16 GB de RAM unificada. Se ofrecen tres niveles de cuantizacion (Standard a 7,5 bits por peso, Light a 6,5 y Compact a 5,5) que reducen el DiT desde 17,6 GiB hasta 12,9 GiB en disco.

Es relevante ahora porque demuestra una via practica para ejecutar generadores de imagen de gran escala en portatiles con memoria unificada limitada, a costa de velocidad de lectura de disco y de cierta perdida de fidelidad respecto al modelo en bf16. La ficha se centra en los datos publicados; muchos parametros del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) del modelo base MiniMax-H3-Image, cuantizado con Philattice |
| Parametros totales | 33.100 millones (DiT); ~20.000 millones de pesos efectivos tras plegado de AdaLN |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Philattice dual-stream: Standard (7,5 bits/peso), Light (6,5 bits/peso), Compact (5,5 bits/peso); inferencia en int8 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (license: other) |
| Formato de pesos | Pesos MLX cuantizados (Philattice), distribuidos para el nodo ComfyUI Philattice; tamano del repo 73,5 GB |

## Arquitectura y entrenamiento

El modelo base es un generador texto-a-imagen basado en un Diffusion Transformer (DiT) de 33.100 millones de parametros. Sobre ese modelo, esta publicacion aplica cuantizacion Philattice de doble flujo: una corriente base de 4 bits combinada con una corriente residual de baja precision, lo que da lugar a tres niveles de bits por peso (7,5, 6,5 y 5,5). El DiT se lee desde el SSD bloque a bloque, un decodificador Metal desempaqueta cada bloque en la GPU y MLX lo ejecuta en int8. Esto permite que los ~20.000 millones de pesos efectivos tras el plegado de AdaLN quepan en un Mac de 16 GB.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de entrenamiento especificas. La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion y el pipeline de streaming desde disco con decodificacion en Metal. El nodo ComfyUI incluye ademas, desde la version 0.3.0, un modo opcional de kernels MSL (int8, Apple silicon) que acelera el DiT entre un 17 y un 21 por ciento a 1024² y 2048² con salida identica bit a bit.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline de difusion del modelo base.
- Generacion a resoluciones de 768², 1024² y 2048² segun los benchmarks publicados.
- Ejecucion en Apple Silicon (MLX) con streaming de pesos desde SSD, pensada para Macs de 16 GB.
- Integracion con ComfyUI mediante el nodo Philattice · MiniMax-H3 (MLX).
- Modo opcional de kernels MSL para acelerar el DiT en int8 en Apple silicon.
- Tres niveles de cuantizacion para equilibrar tamano en disco, velocidad y fidelidad (PSNR frente a bf16).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de imagenes en portatiles Apple Silicon: permite crear imagenes de 1024² o 2048² en un MacBook Air de 16 GB sin GPU dedicada, gracias al streaming del DiT desde SSD y a la cuantizacion Compact.
- Prototipado de pipelines de difusion en local: desarrolladores que quieran experimentar con un DiT de gran escala en su propia maquina pueden usar el nodo ComfyUI Philattice y alternar entre niveles Standard y Compact segun el equilibrio deseado entre fidelidad y tamano.
- Creacion de contenido visual para blogs o documentacion: el modelo genera imagenes a partir de descripciones textuales, util para ilustrar articulos tecnicos sin depender de servicios en la nube.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar los tres niveles Philattice (7,5, 6,5 y 5,5 bits/peso) frente al modelo bf16 midiendo PSNR y tiempos, como hace la propia model card.
- Pruebas de rendimiento en hardware de consumo: util para medir latencias reales de un DiT de 33.100 millones de parametros en memoria unificada y estudiar el cuello de botella de lectura de disco.
- Flujos de trabajo artisticos en ComfyUI: al integrarse como nodo, encaja en grafos existentes para generar variaciones de imagen con prompts y resoluciones ajustables.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en un MacBook Air M5 de 16 GB:

| Metrica | Philattice Standard | Philattice Compact | Anionex INT8-ConvRot |
|---|---|---|---|
| Pesos del DiT en disco | 17,55 GiB | 12,89 GiB | 19,54 GiB |
| 1024² extremo a extremo | 33,8 s | 33,3 s | 34,0 – 34,7 s |
| 2048² extremo a extremo | 107,2 s | 105,5 s | 117,0 s |
| PSNR frente a bf16 (teacher-forced) | 46,5 dB | 38,7 dB | 49,1 dB |

Comparativa del modo `standard` frente a `msl` (misma sesion, intercalada):

| Tamano | DiT standard | DiT msl | Nota |
|---|---|---|---|
| 768² (4 + 3 ejecuciones) | 18,72 ± 0,04 s | 18,78 ± 0,03 s | iguales |
| 1024² (2 + 2 ejecuciones) | 26,17 ± 0,13 s | 20,49 ± 0,04 s | msl ~28 % mas rapido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que es un modelo de generacion de imagen.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo esta disenado para caber en un Mac de 16 GB de memoria unificada mediante streaming del DiT desde SSD; el DiT ocupa entre 12,89 GiB (Compact) y 17,55 GiB (Standard) en disco.
- GPU recomendadas: Apple Silicon (serie M) con MLX y Metal; los benchmarks se hicieron en un MacBook Air M5 de 16 GB.
- Cabe en GPU de consumo: si, en Apple Silicon de 16 GB; no se documenta soporte para GPU NVIDIA o AMD en la informacion disponible.
- Opciones de despliegue: nodo ComfyUI Philattice · MiniMax-H3 (MLX) con modo opcional `kernels=msl`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 1024² en 33,3–33,8 s y 2048² en 105,5–107,2 s extremo a extremo en el M5 Air; el paso del DiT requiere leer ~18 GB de pesos desde SSD (~3,1 s por paso) y `msl` solo aporta mejora cuando la GPU es el cuello de botella (aproximadamente 900–950 px y superiores).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (1024²) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image Philattice (este) | DiT 33,1 B | no disponible | 33,3–33,8 s; PSNR 38,7–46,5 dB | MiniMax-H3-Image Community License | Hugging Face, MLX/ComfyUI |
| Anionex INT8-ConvRot (h3-image-mlx) | DiT 33,1 B | no disponible | 34,0–34,7 s; PSNR 49,1 dB | misma licencia base | GitHub/MLX |
| MiniMax-H3-Image (bf16 original) | DiT 33,1 B | no disponible | referencia de fidelidad | MiniMax-H3-Image Community License | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de territorio: el uso en la Union Europea, el Reino Unido, Estados Unidos y la Republica de Corea no esta permitido bajo esta licencia; no se deben descargar, usar ni redistribuir los archivos en esos territorios.
- Uso comercial restringido: ofrecer un servicio alojado sobre estos pesos, o superar 1 millon de USD de ingresos anualizados, requiere autorizacion escrita separada de MiniMax (seccion IV de la licencia).
- Prohibicion de usar los pesos o sus salidas para mejorar otro modelo de IA (se aplica la Acceptable Use Policy, Exhibito A).
- Los archivos estan modificados (cuantizados con Philattice) y no son los pesos originales de MiniMax.
- Perdida de fidelidad: el nivel Compact baja a 38,7 dB de PSNR frente a bf16, frente a 46,5 dB de Standard y 49,1 dB de Anionex.
- Cuello de botella de disco: cada paso del DiT lee ~18 GB desde SSD, lo que limita el rendimiento y hace que las aceleraciones de computo no se noten por debajo de ~900 px.
- Rendimiento dependiente del hardware: los tiempos se midieron en un unico MacBook Air M5 con limitaciones termicas (SMC power cap) y no son extrapolables a otros equipos.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible, pero son inherentes a los modelos generativos de imagen.
- Idiomas soportados: no disponible.
- Soporte limitado a Apple Silicon y ComfyUI/MLX; no se documentan otras plataformas de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ununununununununununununununununununun/MiniMax-H3-Image-Philattice
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Nodo ComfyUI Philattice: https://github.com/ununununununun/comfyui-minimax-h3-philattice
- Implementacion Anionex MLX: https://github.com/Anionex/h3-image-mlx
