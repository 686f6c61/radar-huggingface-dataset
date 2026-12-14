# sebekblessing/image21-qnn-8elite

## Resumen

image21-qnn-8elite es una conversión del modelo de generación y edición de imágenes Qwen-Image 2.1 Turbo (en la variante empaquetada por Comfy-Org) a binarios de contexto QNN, compilados específicamente para la unidad neuronal Hexagon v79 del SoC Qualcomm Snapdragon 8 Elite (por ejemplo, el iQOO 13). Lo publica el usuario sebekblessing y su objetivo es llevar la inferencia de difusión de imágenes de 768x768 píxeles directamente al móvil, sin depender de servicios en la nube: genera una imagen desde un prompt en 8 pasos y edita una imagen de 768x768 a partir de una instrucción.

El paquete combina dos componentes: un lector de prompts basado en el modelo de lenguaje de Qwen3-VL-8B (con su torre de visión para edición) y un modelo de dibujo cuantizado a 4 bits en bloques de 32, repartido en 32 ficheros. Incluye además una variante "Small" con el lector de Qwen3-VL-2B y un proyector entrenado con 35 000 prompts que mapea las características del modelo de 2B a las del 8B, reduciendo el tiempo de lectura del prompt de unos 7 s a unos 2 s.

Es relevante porque demuestra un pipeline completo de difusión cuantizada y compilada para NPU móvil, con un consumo de memoria de unos 2,6 GB durante el dibujo, cargando los ficheros uno a uno. El repositorio ocupa 29,3 GB e incluye los scripts de construcción en `build/`. La licencia es Qwen Research, por lo que el uso queda restringido a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (modelo de dibujo) con lector de prompts basado en Qwen3-VL-8B (LLM + torre de visión) y variante Small con Qwen3-VL-2B más proyector; compilado como binarios de contexto QNN para Hexagon v79 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo de dibujo: 4 bits en bloques de 32; lector: 8 bits por canal con rotación de Hadamard; tabla q8 (`qwen_table_q8.raw`, `qwen2b_table_q8.raw`) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (uso no comercial únicamente) |
| Formato de pesos | Binarios QNN (`.bin`), tablas `.raw`, tokenizador JSON y `manifest.json` con tamaños y SHA-256; conversión previa a ONNX |

## Arquitectura y entrenamiento

El sistema es un pipeline de difusión para texto-a-imagen y edición de imágenes. El modelo de dibujo se distribuye en 32 bloques (`sp0.bin` a `sp31.bin`) con pesos cuantizados a 4 bits en bloques de 32, y se ejecuta en 8 pasos de muestreo definidos por los 8 niveles de ruido de `sigmas.txt`. El codificador y decodificador de imagen (`enc.bin`, `dec.bin`) corresponden a `taeqi2_1`. La lectura del prompt la realiza el modelo de lenguaje de Qwen3-VL-8B en 8 bits (`r0.bin` a `r3.bin`), y para edición se añade la torre de visión (`vis.bin`).

La variante Small sustituye el lector de 8B por el de Qwen3-VL-2B (`s0.bin`, `s1.bin`) más un proyector (`proj.bin`) entrenado sobre 35 000 prompts para alinear las características del 2B con las del 8B. La conversión consistió en exportar los pesos originales a ONNX, cuantizarlos (4 bits en bloques para el dibujo, 8 bits por canal con rotación de Hadamard para el lector) y compilarlos para la NPU. Antes de noviembre de 2026 el repositorio contenía una compilación de 4 pasos basada en el modelo base con el LoRA turbo de Viggle fusionado; la guía de construcción explica cómo regenerarla. No se detallan en la información disponible los datos de entrenamiento originales ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen a 768x768 píxeles en 8 pasos de muestreo.
- Edición de imágenes de 768x768 guiada por instrucción en lenguaje natural, mediante la torre de visión del lector.
- Lectura de prompts con un modelo de lenguaje de 8B (variante Standard) o de 2B con proyector (variante Small).
- Ejecución local en la NPU Hexagon v79 del Snapdragon 8 Elite, sin conexión a servicios externos.
- Carga secuencial de ficheros para limitar el uso de memoria (unos 2,6 GB durante el dibujo).
- Dos perfiles de descarga: Standard (14,9 GB, con edición) y Small (8,2 GB, solo prompts).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de imágenes en el propio dispositivo: la app Anima descarga los binarios y produce una imagen de 768x768 desde un prompt en unos 2 minutos y medio, sin enviar datos a la nube, lo que resulta adecuado para contenido privado.
- Edición fotográfica rápida en móvil: con la variante Standard y la torre de visión, el usuario puede modificar una imagen de 768x768 mediante una instrucción, con un tiempo de unos 5 minutos por edición.
- Prototipado de experiencias creativas offline: desarrolladores que quieran integrar generación de imágenes en apps Android para el Snapdragon 8 Elite pueden reutilizar los binarios y el manifiesto con SHA-256 para la descarga verificada.
- Investigación en inferencia en NPU: el repositorio y los scripts de `build/` permiten reproducir la conversión a ONNX, la cuantización y la compilación QNN, útil para estudiar el rendimiento de difusión cuantizada en Hexagon.
- Evaluación de la variante Small para prompts: cuando la latencia de lectura importa (unos 2 s frente a unos 7 s), la variante de 8,2 GB con el proyector de 35 000 prompts ofrece resultados cercanos a Standard para generación sin edición.
- Demostraciones y ferias sin conectividad: al ejecutarse íntegramente en el dispositivo, el modelo sirve para mostrar generación de imágenes en entornos con red limitada o requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los tiempos indicados por el autor: unos 2 minutos y medio por imagen, unos 5 minutos por edición, lectura de prompt de unos 7 s (Standard) y unos 2 s (Small), y un pico de memoria de aproximadamente 2,6 GB durante el dibujo.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon 8 Elite con NPU Hexagon v79 (por ejemplo, iQOO 13); los binarios QNN no son portables a otras NPU sin recompilación.
- Memoria: unos 2,6 GB durante el dibujo, gracias a la carga de ficheros uno a uno.
- Almacenamiento: 14,9 GB para la descarga Standard y 8,2 GB para la Small; el repositorio completo ocupa 29,3 GB.
- GPU de escritorio: no disponible; el paquete está compilado para NPU móvil, no para CUDA.
- Opciones de despliegue: app Anima para Android (descarga y ejecución integradas); los scripts de `build/` permiten regenerar los binarios desde los pesos originales.
- Latencia y throughput: aproximadamente 2,5 minutos por imagen de 768x768 y 5 minutos por edición en el dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Pasos | Licencia | Despliegue |
|---|---|---|---|---|---|
| image21-qnn-8elite | Difusión cuantizada para NPU móvil | 768x768 | 8 | Qwen Research (no comercial) | Snapdragon 8 Elite (QNN) |
| Qwen-Image 2.1 Turbo (original) | Difusión | no disponible | no disponible | Qwen Research | GPU/servidor |
| Comfy-Org/Qwen-Image-2.1 | Difusión empaquetada | no disponible | no disponible | según modelo original | ComfyUI |

No se dispone de datos de benchmarks que permitan comparar la calidad de salida entre estas variantes; el autor indica que las imágenes pueden diferir ligeramente de las de los modelos originales.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial; cualquier despliegue comercial requiere licencia aparte.
- Dependencia total del hardware: los binarios están compilados para Hexagon v79 y no funcionan en otras NPU o GPU sin recompilación.
- La cuantización a 4 bits del modelo de dibujo y a 8 bits del lector puede introducir diferencias de calidad respecto a los modelos originales.
- La variante Small solo genera imágenes desde prompt; la edición requiere la descarga Standard.
- Tiempos de inferencia elevados para uso interactivo (minutos por imagen o edición).
- No se documentan idiomas soportados ni evaluación de sesgos; el riesgo de alucinación visual o de interpretación errónea de prompts no está cuantificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria publicada.
- El contenido del repositorio cambió en noviembre de 2026 (de una compilación de 4 pasos a la actual de 8 pasos), lo que puede afectar a la reproducibilidad de resultados anteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebekblessing/image21-qnn-8elite
- Modelo original: https://huggingface.co/Qwen/Qwen-Image-2.1
- Empaquetado Comfy-Org: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Licencia: https://huggingface.co/sebekblessing/qwen-image-2.1-qnn-8elite/blob/main/LICENSE
- App Anima para Android: https://github.com/adiirfan/anima-android
- Guía de construcción: `build/README.md` dentro del repositorio
