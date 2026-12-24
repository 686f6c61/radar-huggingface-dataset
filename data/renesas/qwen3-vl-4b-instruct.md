# Renesas/Qwen3-VL-4B-Instruct

## Resumen

Renesas/Qwen3-VL-4B-Instruct es un paquete de despliegue de inferencia en el borde (on-device) del modelo vision-language Qwen3-VL-4B-Instruct de Qwen, adaptado por Renesas para ejecutarse íntegramente en la NPU del SoC para automoción Renesas R-Car X5H. El codificador de visión y el modelo de lenguaje se ejecutan en un único clúster NPX6 de la NPU, sin offloading a CPU ni a GPU. El repositorio no distribuye pesos estándar (safetensors o GGUF), sino un runner compilado para la placa junto con los artefactos cuantizados.

La relevancia de esta publicación radica en que demuestra que un VLM de 4.000 millones de parámetros puede ejecutar tareas de descripción y análisis de imágenes en hardware embebido de grado automoción con latencias de cientos de milisegundos y una tasa de decodificación de 22,7 tokens/s, lo que habilita casos de uso en vehículos y sistemas empotrados donde no hay acelerador externo disponible.

El modelo es un Transformer decoder-only con codificador de visión integrado, derivado directamente de Qwen3-VL-4B-Instruct bajo licencia Apache 2.0. El despliegue es de carga fija: tamaño de entrada prefijado (imagen de 640 × 512 en las mediciones) y un runner propietario de Renesas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only vision-language con codificador de visión integrado |
| Parámetros totales | 4B (según el modelo base Qwen3-VL-4B-Instruct; no se desglosa en la ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W8A16 para visión; W4A16 para las 36 capas de prefill; decodificación con pesos W4 e int8 en la caché K/V |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de despliegue propietario (runner NPU para R-Car X5H); no se publican safetensors ni GGUF |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 11,5 GB |
| Hardware objetivo | Renesas R-Car X5H con xOS v4.38 y un clúster NPX6 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-VL-4B-Instruct, un Transformer decoder-only con codificador de visión integrado que realiza generación autorregresiva de lenguaje condicionada por imagen. Renesas no ha realizado fine-tuning: los tags `base_model:finetune` indican derivación del checkpoint original de Qwen, y el trabajo de Renesas consiste en la cuantización por etapas y el mapeo de operadores a la NPU.

La estrategia de cuantización es mixta y específica de hardware: el codificador de visión opera en W8A16, las 36 capas del prefill del modelo de lenguaje en W4A16, y la fase de decodificación mantiene pesos W4 con caché K/V en int8. No se documentan datos de entrenamiento, composición de dataset ni procesos de RLHF/DPO en esta publicación, ya que corresponden al modelo base de Qwen y no se detallan en la ficha de Renesas.

## Capacidades

- Comprensión de imagen y generación de texto a partir de ella (image-text-to-text).
- Generación de texto autorregresiva en modo instruct (seguimiento de instrucciones del nombre del modelo).
- Descripción de imágenes y respuestas de longitud corta en carga fija (11 tokens de respuesta en el benchmark publicado).
- Ejecución íntegra en NPU sin descarga a CPU (visión, prefill y decodificación en un solo clúster NPX6).
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no documentadas en la ficha de Renesas; dependen del modelo base y no está verificada su disponibilidad en este despliegue.

## Casos de uso

- Análisis de imagen en vehículo: clasificación o descripción de escenas y objetos a partir de fotogramas de cámara, ejecutando el VLM en la NPU del R-Car X5H con un coste de 459,6 ms de vision+prefill y 22,7 tokens/s de decodificación, lo que permite respuestas de pocas palabras en tiempo casi interactivo.
- Sistemas de ayuda a la conducción (ADAS) de baja latencia: interpretación de señales, paneles o matrículas en un SoC de cabina, sin depender de internet ni de GPU, al ejecutarse todo en un único clúster NPX6.
- Documentación de incidencias con imagen en flotas: describir daños o anomalías visuales y emitir un texto corto estructurado desde la unidad del vehículo, aprovechando que el modelo cabe en el almacenamiento de la placa (aproximadamente 11 GB de archivo).
- Validación de calidad de imagen en cadena de producción embebida: inspección visual automatizada con un presupuesto fijo de cálculos por imagen, al estar el modelo cuantizado a W4A16 en prefill.
- Asistente de cabina con entrada visual: respuestas breves a comandos del ocupante acompañados de una imagen de la pantalla o del exterior, con la privacidad de no enviar datos fuera del vehículo.
- Prototipado de aplicaciones de visión en electrodomésticos o equipos industriales con NPU: integración del runner Renesas en un Linux embebido para funciones de captioning y preguntas sobre imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Renesas publica únicamente mediciones de latencia y rendimiento de inferencia en placa, realizadas con hardware-in-the-loop, sin trazado, a 850 MHz y batch size 1, sobre una imagen de 640 × 512 y una respuesta de 11 tokens:

| Tipo | Precisión / cuantización | Dispositivo | Offloading | TTFT: visión + prefill (tiempo de NPU) | Tasa de decodificación |
|---|---|---|---:|---:|---:|
| Solo NPU | Visión W8A16; prefill de 36 capas W4A16; decodificación con pesos W4 y caché K/V int8 | R-Car X5H | Visión, prefill y decodificación en NPU | 459,6 ms | 22,7 tokens/s |

## Requisitos de hardware

- Hardware obligatorio: placa Renesas R-Car X5H con xOS v4.38 y un clúster NPX6 libre.
- VRAM estimada: no disponible; el despliegue no usa GPU, todo el cómputo va a la NPU del SoC.
- GPU recomendadas: no aplica; no se documenta ejecución en GPU con este paquete.
- Almacenamiento: aproximadamente 11 GB para el archivo descargado y los ficheros extraídos, más hasta 6 GB temporales para la ejecución por defecto.
- Acceso: es necesario acceso root en la placa para instalar y ejecutar el runner.
- Despliegue: instalación mediante un script Linux (`qwen3-vl-4b-runner-0.1.0-Linux.sh`) y `setup_npu.sh`; no requiere paso de compilación en la placa ni vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 459,6 ms (visión + prefill) y 22,7 tokens/s de decodificación para la carga fija medida.
- Verificación: `run_demo.sh` y `run_demo.sh --all` comparan resultados con salidas de referencia e imprimen `RESULT: PASS` en caso favorable.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas en la ficha de Renesas. Como referencia de categoría, el modelo base Qwen3-VL-4B-Instruct es un VLM de 4B parámetros bajo Apache 2.0, pero no se han medido en las mismas condiciones ni con el mismo hardware:

| Modelo | Parámetros | Contexto | Rendimiento publicado en esta ficha | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen3-VL-4B-Instruct | 4B | No disponible | 459,6 ms TTFT (visión+prefill), 22,7 tokens/s en R-Car X5H | Apache 2.0 | Paquete NPU para X5H |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible | No disponible | Apache 2.0 | Pesos estándar en Hugging Face |
| Otras alternativas de VLM de 4B para borde | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Carga fija: el paquete usa un tamaño de entrada prefijado y un runner proporcionado; no es un despliegue generalista.
- Dependencia estricta de hardware: solo funcional en R-Car X5H con xOS v4.38 y un clúster NPX6 disponible; no es portable a GPU ni a otras NPU.
- Sin datos de calidad: no hay benchmarks de precisión publicados, por lo que no se puede verificar la degradación introducida por W8A16/W4A16 y la caché K/V int8.
- Idioma y sesgos: no se detallan idiomas soportados ni sesgos conocidos en la ficha; deben asumirse los del modelo base Qwen3-VL-4B-Instruct.
- Riesgo de alucinación: inherente a los VLM generativos, agravado en respuestas cortas de 11 tokens medidas.
- Licencia: Apache 2.0 en el modelo, pero el runner y los scripts de instalación son propiedad de Renesas y no se especifica su licencia en la información disponible; revisar los términos antes de uso comercial.
- Requiere acceso root en la placa y espacio en disco de aproximadamente 11 GB más 6 GB temporales.
- Repositorio sin datos de uso: 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Renesas/Qwen3-VL-4B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web oficial de Renesas: https://www.renesas.com/en
- Productos de Renesas: https://www.renesas.com/en/products
- Microcontroladores y microprocesadores de Renesas: https://www.renesas.com/en/products/microcontrollers-microprocessors
- Wikipedia sobre Renesas Electronics: https://en.wikipedia.org/wiki/Renesas_Electronics
