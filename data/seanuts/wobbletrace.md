# Seanuts/WobbleTrace

## Resumen

WobbleTrace es un modelo de difusion de imagenes publicado por el usuario Seanuts en Hugging Face, presentado como un fine-tune de InstructPix2Pix construido sobre Stable Diffusion 1.5. Su proposito concreto es transformar una imagen de entrada en un boceto dibujado a mano de estilo minimalista, imitando deliberadamente el trazo torpe e impreciso de una persona que dibuja con la mano no dominante. Es, por tanto, un modelo de edicion de imagen instruccional (image-to-image guiado por texto) y no un modelo de lenguaje.

El repositorio, de 4,2 GB, contiene pesos compatibles con el ecosistema de Stable Diffusion 1.5 e incluye flujos de trabajo para ComfyUI, lo que sugiere que el autor lo orienta a la generacion practica de ilustraciones y assets visuales. La model card es muy breve y no aporta informacion sobre el dataset de entrenamiento, el numero de pasos, la licencia ni los idiomas de los prompts.

La relevancia de este modelo es acotada: cubre un nicho estetico muy especifico (bocetos "mal trazados" con wobble) dentro del ecosistema de fine-tunes de SD 1.5. No obstante, la ausencia de licencia declarada, de documentacion tecnica y de cualquier metrica de evaluacion limita seriamente su uso en produccion sin una validacion previa por parte del equipo que lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente, fine-tune de InstructPix2Pix sobre Stable Diffusion 1.5 (U-Net + VAE + text encoder CLIP) |
| Parametros totales | no disponible (arquitectura SD 1.5, en torno a 0,98 mil millones en el U-Net; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; limite tipico de 77 tokens de prompt en CLIP, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (formato nativo de difusion; admite fp16 y, previsiblemente, cuantizaciones de la comunidad, no documentadas) |
| Idiomas soportados | no disponible (los prompts de InstructPix2Pix suelen funcionar mejor en ingles, sin confirmacion del autor) |
| Licencia | no disponible |
| Formato de pesos | no disponible de forma explicita; el tamano del repo (4,2 GB) y la base SD 1.5 sugieren safetensors y/o checkpoint de difusion |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura de difusion latente de Stable Diffusion 1.5, con un U-Net que opera en el espacio latente de un VAE y un text encoder CLIP para condicionar las instrucciones. Sobre esa base se aplica el esquema InstructPix2Pix, que permite editar una imagen de entrada siguiendo una instruccion textual en lugar de generar desde cero. El autor no detalla el proceso de fine-tuning: no se indica el dataset, el numero de imagenes, los pasos de entrenamiento, la tasa de aprendizaje ni si se emplearon tecnicas como LoRA, DreamBooth o entrenamiento completo del U-Net.

La innovacion declarada es puramente estetica: el modelo aprende a reproducir el "wobble" y el trazo deficiente de una mano no dominante, lo que exige un dataset de pares imagen original / boceto torpe generado de forma controlada. No hay informacion sobre el volumen de esos pares ni sobre la metodologia de generacion de los bocetos de referencia. Tampoco se documenta el uso de RLHF, DPO ni ninguna fase de alineacion, algo poco habitual en modelos de difusion y que, en cualquier caso, el autor no menciona.

## Capacidades

- Edicion de imagen guiada por instruccion textual (image-to-image con prompt), heredada de InstructPix2Pix.
- Conversion de fotografias o ilustraciones en bocetos minimalistas dibujados a mano.
- Reproduccion de un estilo de trazo deliberadamente imperfecto ("wobble"), con lineas temblorosas y poco precisas.
- Integracion con ComfyUI mediante los flujos de trabajo incluidos en el repositorio.
- Generacion de variantes estilisticas a partir de la misma imagen de entrada, segun el prompt.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision comprensiva, tool calling, agentes ni modo de razonamiento.
- Capacidades multilingues no confirmadas.

## Casos de uso

- Generacion de bocetos para ilustracion editorial: el modelo convierte una fotografia o un render en un boceto con aspecto manual, util como base para articulos, fanzines o material didactico que busque una estetica "hecha a mano".
- Prototipado rapido de concept art: un disenador puede pasar una imagen de referencia por WobbleTrace para obtener una version esquematica y explorar direcciones visuales antes de invertir tiempo en un dibujo detallado.
- Assets para videojuegos con estetica de cuaderno: util para crear texturas, iconos o ilustraciones de interfaz con un aire de boceto imperfecto coherente con la direccion artistica de un titulo indie.
- Material educativo sobre dibujo: el modelo puede generar ejemplos de "como no trazar" para ilustrar ejercicios de caligrafia o de practica de linea.
- Contenido para redes sociales: conversion rapida de fotos personales en bocetos con estilo reconocible, aprovechando el flujo de ComfyUI para procesar lotes.
- Exploracion de estilo en pipelines de difusion: sirve como nodo intermedio en un grafo de ComfyUI que combine varios modelos, usando su salida como entrada de un paso posterior de coloreado o de upscaling.
- Pruebas de concepto en investigacion sobre estilos de trazo: permite generar corpus sinteticos de bocetos con un sesgo estilistico controlado para experimentos de percepcion visual o de evaluacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al derivar de SD 1.5, el modelo deberia caber en torno a 4-6 GB en fp16 con optimizaciones, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles por parte del autor; por herencia de SD 1.5, una RTX 3060 de 12 GB o superior resulta holgada, y una RTX 4090 o A100 permitirian lotes mayores y mayor resolucion.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 6 GB o mas, si bien no esta confirmado.
- Opciones de despliegue: ComfyUI (flujos incluidos en el repositorio), y previsiblemente Automatic1111, Diffusers y otros frontends compatibles con SD 1.5, sin confirmacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parametros | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WobbleTrace | Stable Diffusion 1.5 + InstructPix2Pix | Edicion imagen a imagen | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| InstructPix2Pix original | Stable Diffusion 1.5 | Edicion imagen a imagen | ~0,98 mil millones (U-Net) | 77 tokens CLIP | CreativeML Open RAIL-M (segun el proyecto original) | Hugging Face, ampliamente adoptado |
| Stable Diffusion 1.5 | Difusion latente | Texto a imagen | ~0,98 mil millones (U-Net) | 77 tokens CLIP | CreativeML Open RAIL-M | Hugging Face, muy extendido |
| ControlNet (variantes de linea) | Stable Diffusion 1.5 | Control estructural | ~0,36 mil millones adicionales | 77 tokens CLIP | CreativeML Open RAIL-M (segun variante) | Hugging Face |

La comparativa se limita a la familia SD 1.5 porque el autor no declara metricas propias ni una licencia que permita situarlo con precision frente a alternativas. Cualquier comparacion de calidad seria especulativa.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor, lo que bloquea su adopcion en produccion.
- Ausencia total de documentacion tecnica: sin dataset, sin hiperparametros, sin evaluacion, la reproducibilidad es nula.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede introducir elementos no presentes en la imagen de entrada o deformar la estructura original.
- Sesgos desconocidos: al no publicarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, etnia o estilo.
- Idiomas no confirmados: los prompts en castellano podrian degradar el resultado si el entrenamiento fue solo en ingles.
- Herencia de las limitaciones de SD 1.5: resolucion nativa de 512x512, contexto de prompt corto y menor calidad que modelos mas recientes.
- Cero traccion en la comunidad (0 descargas, 0 likes): no hay evidencia externa de calidad ni de estabilidad.
- Sin garantias de mantenimiento: la ultima actualizacion del repositorio no implica soporte activo.
- El estilo "poorly traced" es intencionalmente imperfecto; no debe usarse cuando se requiera fidelidad estructural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Seanuts/WobbleTrace
- InstructPix2Pix (paper y proyecto de referencia): https://www.timothybrooks.com/instruct-pix2pix
- Repositorio de InstructPix2Pix: https://github.com/timothybrooks/instruct-pix2pix
- Stable Diffusion 1.5 en Hugging Face: https://huggingface.co/runwayml/stable-diffusion-v1-5
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- No se han encontrado en la informacion disponible otros enlaces (papers, blogs, demos) asociados especificamente a WobbleTrace.
