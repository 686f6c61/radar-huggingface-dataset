# szybkie-ai/SKROOT-LM-4B-WebGPU-phone

## Resumen
SKROOT-LM-4B-WebGPU-phone es una cuantizacion en 3 bits del modelo SKROOT-LM-4B desarrollado por szybkie-ai, empaquetada especificamente para el motor WebGPU de szybkie.ai en telefonos y tablets. El paquete ocupa aproximadamente 1,5 GB (el repositorio de Hugging Face mide 1,6 GB) e incluye, ademas de los pesos en 3 bits, una tabla de tokens recortada para reducir el peso total de la descarga.

El modelo base sobre el que se construye es SKROOT-LM-4B, de 4 mil millones de parametros; la model card enlaza la licencia de Qwen/Qwen3.5-4B, lo que sugiere una relacion con la familia Qwen3.5-4B. Su proposito es ejecutar inferencia de lenguaje natural directamente en el navegador de dispositivos moviles, sin backend remoto. Es relevante porque representa un ejemplo de despliegue on-device de un LLM de 4B parametros a traves de WebGPU, un area en crecimiento para privacidad y baja latencia.

El autor advierte explicitamente de que esta variante de 3 bits responde de forma menos fiable que el build de navegador en 4 bits. Se publico el 29 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base SKROOT-LM-4B; la model card no detalla la variante) |
| Parametros totales | 4B (segun el nombre del modelo SKROOT-LM-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (pesos); tambien existen builds de 4 bits, 16 bits y MLX 4 bits del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario para el motor WebGPU de szybkie.ai (no se indica safetensors ni GGUF en esta variante) |

## Arquitectura y entrenamiento
No hay informacion sobre la arquitectura concreta del modelo base en la model card proporcionada. Por el nombre y el enlace a la licencia de Qwen3.5-4B se infiere que parte de un transformer de 4 mil millones de parametros, aunque no se confirma si el modelo es un fine-tuning, una derivacion o una compresion de Qwen3.5-4B.

Esta variante consiste en un proceso de cuantizacion a 3 bits junto con una tabla de tokens reducida. No se especifican el metodo exacto de cuantizacion (por ejemplo, GPTQ, AWQ o cuantizacion entera), el regimen de entrenamiento, ni si hubo entrenamiento posterior a la cuantizacion. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Generacion de texto en el navegador mediante WebGPU, pensada para ejecutarse en telefonos y tablets.
- Ejecucion local on-device sin depender de un servidor remoto, lo que permite mantener la privacidad del texto introducido.
- Integracion en la demo web oficial del autor: https://www.szybkie.ai/en/skroot-lm/play/.
- Capacidades concretas como razonamiento, codigo, matematicas o tool calling: no disponible en la informacion.
- Soporte multilingue: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso
- Asistentes de escritura en el navegador movil: el usuario redacta o corrige textos sin enviar datos a un servidor, aprovechando la ejecucion mediante WebGPU en el dispositivo.
- Aplicaciones web progresivas con IA embebida: integracion en una PWA que funcione sin conexion y sin costes de inferencia en la nube, con el limite de fiabilidad reducido propio de la cuantizacion a 3 bits.
- Privacidad en procesos sensibles: procesamiento de notas, registros o mensajes clinicos o legales en el dispositivo, donde no es aceptable el procesamiento remoto.
- Prototipos y demos interactivas: mostrar capacidades generativas en una pagina web sin infraestructura backend, reduciendo coste operativo.
- Filtrado y clasificacion de texto on-device: tareas sencillas como resumenes cortos, extraccion de entidades o etiquetado que toleran menor precision que el build de 4 bits.
- Educacion y experimentacion: probar el despliegue WebGPU de LLMs en un terminal movil para analizar latencia, memoria y calidad de cuantizacion en distintos dispositivos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica de forma cualitativa que este build de 3 bits responde con menor fiabilidad que el build de 4 bits para navegador.

## Requisitos de hardware
- Tamano de pesos: alrededor de 1,5 GB en disco y en memoria (repositorio de 1,6 GB), por cuantizacion en 3 bits y tabla de tokens reducida.
- VRAM/GPU: el modelo no esta pensado para GPU dedicadas clasicas, sino para GPUs integradas o moviles accesibles via WebGPU.
- Cabe en GPU de consumo: si, en principio disenado para telefonos y tablets modernos con soporte WebGPU; no se especifican modelos exactos de dispositivo.
- Opciones de despliegue: motor WebGPU propietario de szybkie.ai, con demo publica en https://www.szybkie.ai/en/skroot-lm/play/. Existen otros formatos del modelo base: build de 4 bits para navegador, 16 bits, GGUF (apto para llama.cpp/Ollama) y MLX 4 bits (apto para Apple Silicon).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKROOT-LM-4B-WebGPU-phone (este) | 4B | no disponible | 3 bits, tabla de tokens reducida | Apache 2.0 | Hugging Face |
| SKROOT-LM-4B-WebGPU (4 bits) | 4B | no disponible | 4 bits | Apache 2.0 | Hugging Face, mayor fiabilidad segun el autor |
| SKROOT-LM-4B (16 bits) | 4B | no disponible | 16 bits | Apache 2.0 | Hugging Face |
| SKROOT-LM-4B-GGUF | 4B | no disponible | formatos GGUF | Apache 2.0 | Hugging Face |
| SKROOT-LM-4B-MLX-4bit | 4B | no disponible | 4 bits (MLX) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para hacer una comparativa cuantitativa contra modelos de terceros de la misma categoria.

## Limitaciones y advertencias
- Fiabilidad reducida: el propio autor indica que este build de 3 bits responde peor que el build 4 bits; no se recomienda para tareas donde la precision del texto generado sea critica.
- Tabla de tokens recortada: puede afectar a cobertura de idiomas o dominios no representados, aunque no se detalla que tokens se eliminaron.
- Sin datos de benchmarks ni de contexto: no es posible estimar calidad ni longitud maxima de secuencia de forma objetiva.
- Idiomas soportados: no disponible, por lo que el soporte multilingue no puede asumirse.
- Alucinacion: al tratarse de un LLM cuantizado agresivamente, el riesgo de alucinacion aumenta; conviene verificar salidas en produccion.
- Dependencia del motor: la variante esta empaquetada para el motor WebGPU propietario de szybkie.ai, lo que limita la portabilidad a otros runtimes como llama.cpp o vLLM.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; la model card enlaza la licencia de Qwen3.5-4B, por lo que conviene verificar condiciones heredadas si el modelo base las impone.
- Requisito de WebGPU: los dispositivos sin soporte WebGPU no pueden ejecutar esta variante.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-WebGPU-phone
- Modelo base: https://huggingface.co/szybkie-ai/SKROOT-LM-4B
- Build 4 bits para navegador: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-WebGPU
- Build 16 bits: https://huggingface.co/szybkie-ai/SKROOT-LM-4B
- Build GGUF: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-GGUF
- Build MLX 4 bits: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-MLX-4bit
- Demo web: https://www.szybkie.ai/en/skroot-lm/play/
- Licencia enlazada por el autor (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
