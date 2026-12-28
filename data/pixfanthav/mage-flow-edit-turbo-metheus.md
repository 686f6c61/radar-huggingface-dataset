# Pixfanthav/Mage-Flow-Edit-Turbo-Metheus

## Resumen

Mage-Flow Edit-Turbo-Metheus es una conversion del modelo de edicion de imagen Mage-Flow, desarrollado originalmente por Microsoft, realizada por el usuario Pixfanthav para su aplicacion Metheus (antes Kroma). El modelo esta disenado para ejecutar tareas de image-to-image en la NPU de telefonos con procesador Snapdragon, y los archivos se distribuyen en un formato especifico del motor de Metheus.

La relevancia de esta ficha es limitada pero concreta: no es un modelo pensado para uso general en servidores o pipelines convencionales, sino un paquete de pesos reorganizados y cuantizados (fp16 e int8) para una app movil de terceros. Incluye el transformer de imagen, el VAE exportado a ONNX y las partes correspondientes a Qwen3-VL-4B (encoder de texto y vision) segun el esquema del motor.

El modelo hereda el aviso de Microsoft sobre Mage-Flow, que lo declara de proposito exclusivamente investigador y no destinado a despliegue en productos o servicios, lo que conviene tener en cuenta pese a la etiqueta MIT del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion image-to-image con encoder de texto Qwen3-VL-4B y VAE en ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 e int8 (variantes transformer y transformer_i8; text_encoder y text_encoder_q8) |
| Idiomas soportados | No disponible |
| Licencia | MIT (Mage-Flow); Apache 2.0 para las partes de Qwen3-VL-4B |
| Formato de pesos | ONNX y pesos en formato propio del motor Metheus (layout reorganizado) |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre la arquitectura interna de Mage-Flow ni sobre su proceso de entrenamiento (datos, numero de tokens, tecnicas de alineacion). La informacion disponible indica que se trata de un modelo de edicion de imagen (pipeline image-to-image) basado en los pesos que Comfy-Org publica de Mage-Flow, originalmente creado por Microsoft.

La conversion realizada por Metheus modifica todos los archivos: los pesos se almacenan en otro formato numerico o se reorganizan al layout del motor, y el VAE se exporta a ONNX. El repliegue estructural incluye un transformer de imagen en fp16 (o sus bloques en 8 bits en transformer_i8), un text_encoder basado en la ultima capa y la normalizacion final de Qwen3-VL-4B (el resto de capas se comparte desde Krea-2-Turbo-Kroma), una parte de vision de Qwen3-VL-4B y el VAE.

## Capacidades

- Edicion de imagen image-to-image: transformacion de imagenes de entrada segun instrucciones, segun el pipeline declarado.
- Ejecucion en NPU de Snapdragon: orientado a inferencia local en moviles mediante la app Metheus.
- Dos modos de precision: fp16 e int8 para el transformer, y fp16 o 8 bits para el text encoder.
- Componente de vision heredado de Qwen3-VL-4B para el procesamiento de imagenes de entrada.
- No se documentan capacidades de tool calling, agentes, audio ni generacion de texto conversacional.

## Casos de uso

- Edicion de fotos en movil sin conexion: la app Metheus descarga los pesos y ejecuta la edicion localmente en la NPU del Snapdragon, sin enviar imagenes a la nube.
- Prototipado de retoque asistido por instrucciones en dispositivos de gama alta con Snapdragon, aprovechando la variante int8 para menor consumo de memoria.
- Pruebas de investigacion sobre modelos de difusion en NPUs moviles, evaluando el rendimiento de Mage-Flow en un entorno distinto al habitual de GPU.
- Integracion dentro de un flujo personal de generacion y edicion de imagenes desarrollado por el autor de Metheus, donde el layout de ficheros es compatible por diseno.
- Evaluacion comparativa de cuantizacion fp16 frente a int8 en el transformer, para medir impacto en calidad y velocidad en dispositivo.
- Uso educativo para estudiar como se empaqueta un modelo de difusion con encoder multimodal (Qwen3-VL-4B) para un motor movil con VAE en ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 14,1 GB, con variantes fp16 e int8 que reducen el peso de forma significativa.
- Hardware objetivo: NPU de telefonos con procesador Snapdragon (requisito de la app Metheus).
- GPU dedicadas (A100, H100, RTX 4090): no aplica para el uso previsto; los pesos en layout propio de Metheus no estan pensados para cargarse en otros motores.
- Opciones de despliegue: unicamente la aplicacion Metheus (https://github.com/Pixfanthav/Metheus). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Mage-Flow Edit-Turbo-Metheus | Image-to-image, pesos para NPU movil | MIT + Apache 2.0 (Qwen3-VL-4B) | Hugging Face, 42 descargas | Layout propietario de Metheus |
| Comfy-Org/Mage-Flow | Image-to-image (pesos originales) | Segun Mage-Flow de Microsoft (aviso de uso investigador) | Hugging Face (Comfy-Org) | Modelo base del que derivan estos pesos |
| Mage-Flow (Microsoft) | Modelo de edicion de imagen | Uso investigador declarado | Microsoft dejo de alojar los pesos | Declarado no apto para producto o servicio |

## Limitaciones y advertencias

- Los ficheros estan en el layout propio del motor Metheus y no se pueden cargar en otras herramientas; la app los descarga manualmente.
- Aviso de Microsoft: los modelos Mage se publican solo para fines de investigacion y no estan destinados al despliegue en productos o servicios. Pese a la etiqueta MIT en el repositorio de Hugging Face, conviene atender esta restriccion.
- Licencias mixtas: Mage-Flow es MIT, pero las partes de Qwen3-VL-4B (text_encoder, text_encoder_q8 y vision) son Apache License 2.0; deben consultarse LICENSE, LICENSE-Qwen3-VL y NOTICE.
- Proyecto independiente: Metheus no esta hecho ni respaldado por los creadores de Mage-Flow.
- Sin informacion sobre idiomas soportados, sesgos, alucinaciones ni comportamiento fuera de la app.
- Repositorio muy reciente (creado el 24 de diciembre de 2026) y con pocas descargas (42), por lo que no hay verificacion comunitaria relevante.

## Enlaces

- Hugging Face: https://huggingface.co/Pixfanthav/Mage-Flow-Edit-Turbo-Metheus
- Repositorio de Metheus (antes Kroma): https://github.com/Pixfanthav/Metheus
- Modelo base en Comfy-Org: https://huggingface.co/Comfy-Org/Mage-Flow
