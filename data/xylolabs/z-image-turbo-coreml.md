# Xylolabs/Z-Image-Turbo-CoreML

## Resumen

Xylolabs/Z-Image-Turbo-CoreML es una distribucion en Core ML del modelo de generacion de texto a imagen Tongyi-MAI/Z-Image-Turbo, convertida y cuantizada por Xylolabs para ejecutarse sobre la Apple Neural Engine. El paquete incluye pesos en 8 bits con el codificador de texto y el decodificador, y ocupa 10,6 GB en disco.

El objetivo es habilitar inferencia local de texto a imagen en hardware Apple Silicon sin depender de CUDA ni de servicios en la nube. Segun la model card, un Mac mini con M4 genera una imagen de 512 x 512 en 20,7 segundos y una de 1.024 x 1.024 en 99,7 segundos con 8 pasos.

Es relevante porque demuestra un flujo de despliegue en el que un modelo de difusion de la familia Z-Image se ejecuta en la Neural Engine con un consumo energetico medido (177 J y 821 J respectivamente), una via poco habitual frente a las implementaciones basadas en PyTorch o en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de difusion texto a imagen; pesos convertidos a Core ML para Neural Engine) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no indicado si es MoE) |
| Longitud de contexto | No disponible (entrada por prompt; resolucion de salida configurable en multiplos de 16 hasta 1.024 px) |
| Tipos de cuantizacion | Pesos en 8 bits; version FP32 del modelo original como referencia en la comparativa de fidelidad, y BF16 en los pesos originales |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete .mlpackage/.mlmodelc preparado para Neural Engine); libreria coreml |

## Arquitectura y entrenamiento

El modelo reproduce el pipeline texto a imagen de Tongyi-MAI/Z-Image-Turbo (codificador de texto, denoising y decodificador) y lo convierte a Core ML. Xylolabs aplica una cuantizacion a 8 bits de los pesos, manteniendo el codificador de texto y el decodificador dentro del paquete de 10,6 GB. No se detalla en la informacion disponible el numero de parametros, la composicion del dataset de entrenamiento, los tokens empleados ni si el modelo base uso RLHF o DPO.

La innovacion destacable es de despliegue: compilacion a Core ML con destino Neural Engine y un procedimiento de generacion de 8 pasos. Segun la model card, tras el primer paso de denoising el resultado es tan cercano al modelo original en FP32 como los propios pesos BF16 del original; las imagenes completas difieren algo mas en detalles pero muestran la misma escena. La documentacion remite a BENCHMARKS.md para las cifras y condiciones de esa evaluacion.

## Capacidades

- Generacion de imagenes a partir de un prompt de texto con resolucion configurable: cualquier ancho y alto multiplo de 16 hasta 1.024 x 1.024.
- Generacion reproducible mediante la opcion `--seed`.
- Ejecucion con 8 pasos de inferencia y salida en formato PNG via `generate.py`.
- Inferencia local en Apple Silicon sobre macOS 15 o posterior.
- No se documentan capacidades de vision de entrada, audio, tool calling ni agentes: el pipeline es exclusivamente text-to-image.

## Casos de uso

- Generacion de ilustraciones para prototipos en local: un Mac mini con M4 produce imagenes de 1.024 x 1.024 en 99,7 s sin acceso a GPU dedicada ni a API externa, adecuado para iterar assets de prueba en escritorio.
- Creacion de miniaturas y assets de baja resolucion: a 512 x 512 la latencia de 20,7 s y el consumo de 177 J permiten generar lotes pequenos de imagenes en portatiles o equipos de sobremesa Apple sin servidor.
- Automatizacion de contenidos offline: el script `generate.py` acepta prompts, tamano y semilla por linea de comandos, lo que permite integrarlo en scripts de generacion programada sin conexion.
- Prototipado de productos con texto a imagen en equipos de diseno: la salida PNG y la fidelidad cercana al original en FP32 tras el primer paso permiten validar estilos visuales antes de pasar a un entorno con GPU.
- Investigacion sobre cuantizacion y despliegue en Neural Engine: el paquete incluye BENCHMARKS.md con la comparativa frente a los pesos BF16 originales, util para medir el impacto de los 8 bits en un pipeline de difusion.
- Demostraciones educativas o internas: el procedimiento de ejemplo con `hf download` y un unico comando Python reduce la puesta en marcha a tres comandos en un equipo con macOS 15 o superior y unos 22 GB libres.

## Benchmarks y rendimiento

Rendimiento de inferencia publicado en la model card (Mac mini con M4, de prompt a imagen, 8 pasos):

| Resolucion | Tiempo | Energia |
|---|---:|---:|
| 512 x 512 | 20,7 s | 177 J |
| 1.024 x 1.024 | 99,7 s | 821 J |

Fidelidad declarada frente al original: tras el primer paso de denoising la distancia respecto al modelo en FP32 es comparable a la de los pesos BF16 originales; las imagenes completas difieren algo mas en detalles pero representan la misma escena. Las cifras y condiciones estan en BENCHMARKS.md del repositorio.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware: Apple Silicon con macOS 15 o posterior.
- Disco: aproximadamente 22 GB libres, la mitad reservados para la copia que macOS prepara para la Neural Engine.
- VRAM estimada: no disponible; el paquete ocupa 10,6 GB (pesos en 8 bits con codificador de texto y decodificador) y la memoria unificada es la del entorno Apple Silicon, sin cifra publicada.
- GPU recomendada: M4 (medido en Mac mini con M4 en la model card).
- Incompatibilidad: no se contempla GPU NVIDIA ni CUDA; el destino de ejecucion es la Neural Engine.
- Despliegue: via `coremltools`, `numpy`, `pillow`, `tokenizers` y `huggingface_hub`, con el script `generate.py` incluido. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline Core ML de difusion).
- Latencia: 20,7 s para 512 x 512 y 99,7 s para 1.024 x 1.024 con 8 pasos; la primera generacion anade unos dos minutos mientras macOS prepara la copia para la Neural Engine.

## Comparativa con modelos similares

| Modelo | Formato / destino | Rango de resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Z-Image-Turbo-CoreML | Core ML, Neural Engine, pesos 8 bits | Multiplos de 16 hasta 1.024 x 1.024 | Apache-2.0 | Hugging Face (229 descargas, 1 like) |
| Tongyi-MAI/Z-Image-Turbo | Modelo base, pesos BF16/FP32 | No disponible | Apache-2.0 | Hugging Face |
| Otras alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Restriccion de plataforma: requiere Apple Silicon y macOS 15 o posterior; no funciona en Linux, Windows, CUDA ni GPU de otros fabricantes.
- Coste de arranque: la primera generacion tarda unos dos minutos mas por la preparacion de la copia para la Neural Engine, y se necesitan unos 22 GB de disco.
- Resolucion maxima de 1.024 x 1.024 y dimensiones en multiplos de 16.
- Ruido de cuantizacion: la propia model card reconoce diferencias algo mayores en detalles de la imagen completa respecto a FP32, aunque la escena sea la misma.
- Riesgo de alucinacion visual y sesgos: no se documenta evaluacion de sesgos ni de seguridad en la informacion disponible, y el modelo base puede heredar sesgos de su dataset de entrenamiento, no disponible.
- Idiomas: no se indica que idiomas soportan los prompts; no disponible.
- Licencia Apache-2.0 con ficheros LICENSE y NOTICE en el repositorio; no se detallan restricciones adicionales en la informacion disponible.
- No se publican datos de parametros, arquitectura interna ni benchmarks estandar, lo que limita la comparacion cuantitativa con otros modelos de texto a imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Z-Image-Turbo-CoreML
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/z-image-turbo-coreml/
- Repositorio de referencia de Xylolabs (imagenes de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Z-Image-Turbo-CoreML/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/Z-Image-Turbo-CoreML/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Z-Image-Turbo-CoreML/blob/main/NOTICE
