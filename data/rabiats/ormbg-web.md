# RabiatS/ormbg-web

## Resumen

ORMbg-web es un paquete de pesos ONNX derivado de Open Remove Background Model (ormbg), un modelo de segmentacion de imagenes especializado en eliminar el fondo de fotografias. Lo publica el desarrollador RabiatS como copia fija de dos ficheros del repositorio `onnx-community/ormbg-ONNX` para la herramienta Rabiat's Background Remover, una aplicacion que ejecuta la inferencia integramente en el navegador del usuario sin subir la imagen a ningun servidor.

El modelo original lo desarrolla Marvin Schirrmacher, se distribuye bajo licencia Apache 2.0 y produce una mascara de segmentacion a partir de una entrada RGB de 1024 x 1024 pixeles escalada al rango 0..1. El repo pesa 0,1 GB y ofrece dos variantes: `model_fp16.onnx` (88 MB) para GPU via WebGPU y `model_int8.onnx` (44 MB) para CPU via WebAssembly.

Su relevancia en open source radica en que permite procesamiento de imagen en el cliente (privacidad por diseno, sin coste de servidor) con dos artefactos ligeros y una licencia permisiva, aunque el autor advierte de que fue entrenado mayoritariamente con fotografias de personas y rinde mejor en ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion de imagenes ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 1024 x 1024 RGB) |
| Tipos de cuantizacion | FP16 (`model_fp16.onnx`) e INT8 (`model_int8.onnx`) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`, `onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se especifica si es un U-Net, una variante de Transformer de vision u otra topologia), ni el numero de parametros, ni el volumen de tokens o imagenes de entrenamiento. La model card indica que el modelo fue entrenado mayoritariamente con fotografias de personas, motivo por el cual su comportamiento es mejor en retratos y figuras humanas que en otros tipos de imagen.

Tampoco se documenta el proceso de optimizacion o ajuste con RLHF/DPO, que no aplica a un modelo de segmentacion. La innovacion tecnica relevante en este repo concreto es el empaquetado para la web: exportacion a ONNX en dos precisiones, una FP16 de 88 MB para ejecucion en GPU via WebGPU y otra INT8 de 44 MB para ejecucion en CPU mediante WebAssembly. El autor indica que los pesos no se han modificado y que se trata de una copia fija de `onnx-community/ormbg-ONNX` en el commit `034e2d884afbab897e10e78fc5bb566b29533fd6`.

## Capacidades

- Eliminacion de fondo en fotografias: entrada RGB de 1024 x 1024 normalizada a 0..1, salida como mascara de segmentacion.
- Segmentacion de imagenes orientada a sujetos humanos, por el sesgo de distribucion del entrenamiento.
- Ejecucion en el cliente (navegador): GPU con WebGPU para FP16 y CPU con WebAssembly para INT8, sin subir imagenes a ningun servidor.
- Inferencia offline una vez descargados los pesos, al no depender de un endpoint remoto.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision multimodal de entrada multiple ni reconocimiento de voz.
- No se documenta soporte de peticiones por lotes ni resoluciones distintas de 1024 x 1024.

## Casos de uso

- Herramienta web de recorte de fondo para usuarios finales: el modelo se ejecuta dentro del navegador con `model_int8.onnx` sobre WebAssembly (44 MB), de modo que la imagen nunca sale del dispositivo; encaja en un flujo de privacidad por diseno para aplicaciones fotograficas de consumo.
- Retoque de fotos de perfil y avatares de personales: al estar entrenado mayormente con fotografias de personas, es adecuado para generar avatares con fondo transparente en sitios web o redes sociales a resolucion 1024 x 1024.
- Automatizacion de catalogos de e-commerce con modelos humanos: un pipeline puede separar fondos de fotos de modelos, maniquies o uso de producto en escena, aligerando el trabajo de edicion manual; conviene validar la calidad en productos no humanos, donde el rendimiento no esta garantizado.
- Integracion en editores de imagen del lado del cliente: aplicaciones tipo editor ligero pueden ofrecer la funcion de quitar fondo sin backend, con `model_fp16.onnx` (88 MB) y WebGPU para acelerar la inferencia en equipos con GPU compatible.
- Preprocesado en pipelines de vision por computador: la mascara se puede usar para recortar la region de interes antes de pasar la imagen a un clasificador, un sistema de deteccion facial o un modelo de recomendacion de vestimenta.
- Prototipado de investigacion en segmentacion: el repo es un punto de partida reproducible para comparar FP16 frente a INT8 en navegador, medir latencias en WebGPU frente a WebAssembly y evaluar la degradacion de calidad al cuantizar.
- Aplicaciones de privacidad en entornos sanitarios o legales: al no requerir subida de imagenes a servidores, puede integrarse en flujos donde las fotografias de personas no pueden salir de la red local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas (IoU, Dice, F1, mAP) ni latencias ni tasas de acierto para las variantes FP16 e INT8, por lo que no es posible presentar una tabla comparativa con numeros.

## Requisitos de hardware

- Tamanos de artefacto: `onnx/model_fp16.onnx` ocupa 88 MB y `onnx/model_int8.onnx` ocupa 44 MB; el repo completo ocupa 0,1 GB.
- VRAM estimada: no disponible de forma explicita; con una unica entrada de 1024 x 1024 RGB y pesos de 44-88 MB, el consumo de memoria es bajo y apto para hardware consumer, aunque la reserva depende de la implementacion de WebGPU.
- GPU: no se especifican modelos concretos. Cabe esperar compatibilidad con cualquier navegador que implemente WebGPU (Chromium moderno en RTX 4090, H100, A100 o GPUs integradas); las GPU dedicadas reduciran la latencia frente a integradas, sin cifras publicadas.
- CPU: la variante INT8 mediante WebAssembly esta disenada para ejecutarse sin GPU; el rendimiento concreto en laptops y moviles no se documenta.
- Opciones de despliegue: inferencia en navegador con ONNX Runtime Web (WebGPU para FP16 y WebAssembly para INT8). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Variantes de cuantizacion | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RabiatS/ormbg-web | ONNX | FP16, INT8 | 1024 x 1024 RGB | Apache 2.0 | Hugging Face (repo, 0 descargas) |
| schirrmacher/ormbg (modelo original) | no disponible en la informacion | no disponible | 1024 x 1024 RGB segun el derivado | Apache 2.0 | Hugging Face |
| onnx-community/ormbg-ONNX | ONNX | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos sobre alternativas de segmentacion de personas (por ejemplo, SAM, BiRefNet o U2Net) que permitan comparar parametros, contexto o rendimiento con cifras verificadas; dichos datos figuran como "no disponible".

## Limitaciones y advertencias

- Sesgo de dominio documentado por el autor: el modelo se entreno mayormente con fotografias de personas, por lo que su calidad puede degradarse en objetos, animales, paisajes, ilustraciones o imagenes medicas.
- Entrada fija: se espera una imagen RGB de 1024 x 1024 escalada a 0..1; no se documenta soporte para otras resoluciones ni para mascaras de multiples sujetos.
- Riesgo de alucinacion de mascara: al ser un modelo de segmentacion, puede generar bordes erroneos, huecos en cabello o ropa y falsos positivos con fondos complejos; no se documentan metricas de IoU ni advertencias especificas del autor.
- Ausencia de benchmarks: no hay numeros que validen el rendimiento ni el impacto de la cuantizacion INT8 frente a FP16.
- Licencia Apache 2.0: permite uso comercial y redistribucion con atribucion y satisfaccion de sus condiciones; los pesos proceden de `schirrmacher/ormbg`, igualmente Apache 2.0.
- Repo no oficial y de uso personal: se trata de una copia fija del autor RabiatS con 0 descargas, mantenida unicamente para garantizar que la herramienta dependiente no cambie; no hay garantias de mantenimiento, soporte ni actualizaciones.
- Disponibilidad futura de la copia: si el repositorio se elimina, el commit fijado en `onnx-community/ormbg-ONNX` sigue siendo la referencia upstream, pero no hay compromiso explicito de permanencia.
- Ejecucion en navegador: la variante FP16 requiere WebGPU, cuya disponibilidad depende del navegador y del sistema operativo; los equipos sin soporte deben usar INT8 en WebAssembly, con calidad y latencia no documentadas.

## Enlaces

- Hugging Face del derivado: https://huggingface.co/RabiatS/ormbg-web
- Modelo base (original): https://huggingface.co/schirrmacher/ormbg
- Repositorio ONNX del que se copian los ficheros: https://huggingface.co/onnx-community/ormbg-ONNX
- Commit fijado: `034e2d884afbab897e10e78fc5bb566b29533fd6`
- Herramienta que utiliza el modelo: https://www.rabiatsadiq.com/tools/background-remover/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
