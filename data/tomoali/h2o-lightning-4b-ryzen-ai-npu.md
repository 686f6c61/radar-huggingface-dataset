# Tomoali/h2o-lightning-4b-ryzen-ai-npu

## Resumen

H2O-Lightning-4B es un modelo de decisión de 4.000 millones de parámetros desarrollado por H2O.ai, afinado a partir de Qwen/Qwen3.5-4B. No está pensado para generar texto libre, sino para responder preguntas cerradas sobre texto e imágenes: sí/no, elección entre opciones, puntuaciones y localización de elementos mediante cajas delimitadoras (bounding boxes). Esta ficha describe la conversión no oficial publicada por Tomoali para ejecutar el modelo sobre la NPU XDNA 2 de los procesadores AMD Ryzen AI, empleando ONNX Runtime GenAI y Ryzen AI Software 1.9.0.

La conversión cuantiza el modelo de lenguaje a int4 asimétrico (k_quant en bloques de 128) y exporta el codificador visual a la NPU, con un total de 5,42 GB distribuidos en 42 archivos. El repositorio de Hugging Face contiene únicamente los artefactos ONNX y el manifiesto; los pesos oficiales, el tokenizador y el shim se descargan aparte mediante los scripts del repositorio de GitHub.

Su relevancia radica en que permite ejecutar un modelo multimodal de decisión en hardware de consumo con NPU integrada, sin GPU dedicada, con latencias medidas muy inferiores a la referencia en PyTorch sobre CPU (por ejemplo, 15,5 s frente a 158,9 s en capturas de 1920×1080). Es un artefacto de nicho, ligado a Windows 11 y a una versión concreta del SDK de AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador visual), exportado a ONNX para NPU XDNA 2 |
| Parametros totales | 4B (modelo base h2oai/h2o-lightning-4b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 tokens por lectura (prompt head en NPU) |
| Tipos de cuantizacion | int4 asimétrico k_quant, bloques de 128; cabeza de cajas en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con componentes MIT de AMD para el codificador visual) |
| Formato de pesos | ONNX (onnxruntime-genai), int4 para el LM y el codificador visual |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de H2O.ai afinado desde Qwen/Qwen3.5-4B, especializado como modelo de decisión: responde preguntas de sí/no, selección múltiple, puntuación y localización espacial. La conversión de Tomoali mantiene la estructura del modelo pero la adapta al runtime de NPU: el modelo de lenguaje usa cuantización int4 asimétrica en bloques de 128, incluida la prompt head, exportada con el builder de ONNX Runtime GenAI 0.14.1 desde PyPI. Las constantes de normalización y decaimiento se restauran a float32 antes de la exportación.

El codificador visual deriva del export de AMD `amd/Qwen3.5_4B_rai_1.9.0_npu`, cuyos 297 pesos visuales son idénticos bit a bit a los de h2o-lightning-4b. Las imágenes se rellenan con sus propios grupos de parches; la interpolación posicional y el cos/sin rotatorio se ejecutan en CPU con frecuencias en float32 de referencia. Por encima de 8.192 parches, se recurre al codificador oficial en PyTorch sobre CPU. La fusión de tokens de Ryzen AI 1.9.0 ejecuta las lecturas de prompt y de tokens de caja en la NPU, compartiendo buffers de pasado y presente en memoria de NPU. Esta versión es de lectura unidireccional; la bidireccional requiere la etiqueta `rai-1.8.0` con Ryzen AI Software 1.8.0. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Respuesta a preguntas de sí/no sobre texto e imágenes.
- Selección entre opciones (choice questions).
- Puntuación (score questions) con salida calibrada.
- Localización de elementos mediante cajas delimitadoras (box questions) con IoU medible.
- Procesamiento de imágenes de hasta 8.192 parches en NPU (y superiores en CPU).
- Procesamiento de capturas de pantalla de escritorio y de herramientas ofimáticas y de TI.
- Ejecución local en NPU sin GPU dedicada.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modo de pensamiento explícito.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo responde preguntas de sí/no y localiza elementos sobre capturas de pantalla, lo que permite verificar si un botón aparece, si un texto es correcto o dónde está un control concreto, con IoU ≥ 0,5 en 50 de 54 elementos visibles.
- Asistentes de soporte sobre documentación web: con 1.081 de 1.105 respuestas correctas en 100 capturas de páginas públicas y de oficina, sirve para responder consultas cerradas sobre contenido visual de páginas.
- Moderación y clasificación de imágenes: las preguntas de elección y puntuación permiten clasificar capturas según criterios predefinidos sin generar texto libre.
- Extracción de datos de formularios y herramientas internas: las 78 pantallas de herramientas ofimáticas y de TI del conjunto de prueba muestran un rendimiento de 839/853 aciertos, adecuado para validación de formularios.
- Despliegue en portátiles y equipos de sobremesa con Ryzen AI: al ejecutarse en NPU con 7,4 GB de memoria privada del worker y 4,3 GB del motor, encaja en equipos de 32 GB sin GPU dedicada.
- Verificación visual en pipelines de CI: la API `/v1/systemone` en `http://127.0.0.1:8741` permite integrar el modelo como servicio local en pruebas automatizadas de regresión visual.
- Análisis de accesibilidad: la localización de cajas y la presencia con Brier 0,033 permiten comprobar la disposición de elementos en interfaces.

## Benchmarks y rendimiento

Medido en un Ryzen AI 7 PRO 350 (32 GB, Windows 11 Home build 26300, driver NPU 32.0.20102.4480, Ryzen AI Software 1.9.0, modo de energía Default, CA, unidireccional). La referencia usa los pesos BF16 oficiales en PyTorch sobre CPU a través del mismo shim.

| Prueba | Este modelo | Referencia BF16 en CPU |
|---|---|---|
| 100 capturas × 12 preguntas (modo `aa`) | 1.081/1.105 correctas | 1.086/1.105 |
| Grupo 1 / grupo 2 / grupo 3 | 121/126, 121/126, 839/853 | 124/126, 123/126, 839/853 |
| Misma respuesta que la referencia (texto) | 21/23 | — |
| Misma respuesta que la referencia (pantalla) | 1.180/1.200 | — |
| Tiempo mediano, texto | 4,6 s | 15,9 s |
| Tiempo mediano, 1280×800 | 7,9 s | 45,7 s |
| Tiempo mediano, 1920×1080 | 15,5 s | 158,9 s |
| Tiempo mediano, herramientas ofimáticas y TI | 9,8 s | 56,4 s |
| Cajas: IoU ≥ 0,5 | 50/54 | 50/54 |
| Cajas: IoU medio | 0,843 | 0,859 |
| Cajas: Brier de presencia | 0,033 | 0,020 |
| Cajas: tiempo mediano | 22,0 s | 132,1 s |
| Modo Turbo, tres peticiones 1280×800 | 7,7–8,0 s | 8,0–8,3 s (Default) |

Memoria privada: worker de NPU 7,4 GB y motor 4,3 GB tras el arranque; en conjunto, motor, worker y shim alcanzan 13,4 GB en el pico durante las 126 peticiones. El servidor está listo 31 segundos tras el primer arranque y 24 segundos en los siguientes.

## Requisitos de hardware

- NPU XDNA 2 en un procesador AMD Ryzen AI con Windows 11 y el driver correspondiente.
- Ryzen AI Software 1.9.0, que crea un entorno virtual de Python.
- Memoria: worker de NPU 7,4 GB y motor 4,3 GB; pico conjunto de 13,4 GB con el shim. Se recomienda un equipo de 32 GB.
- No requiere GPU dedicada; el cómputo principal ocurre en la NPU.
- Despliegue mediante los scripts `setup.ps1` y `serve.ps1` del repositorio de GitHub, que levantan un servidor compatible con la API `/v1/systemone` en `http://127.0.0.1:8741`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este artefacto, que depende del runtime de Ryzen AI.
- Latencia mediana: 4,6 s (texto), 7,9 s (1280×800), 15,5 s (1920×1080), 9,8 s (herramientas), 22,0 s (cajas). El modo Turbo reduce ligeramente los tiempos en 1280×800.
- Tamaño del repositorio: 12,4 GB; artefactos NPU: 5,42 GB en 42 archivos (4,81 GB de lenguaje + 0,61 GB de visión).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H2O-Lightning-4B (NPU, esta ficha) | 4B | 4.096 tokens por lectura | Decisión multimodal en NPU XDNA 2 | Apache 2.0 | ONNX para Ryzen AI 1.9.0 |
| h2oai/h2o-lightning-4b | 4B | no disponible | Decisión multimodal en BF16 | Apache 2.0 | Pesos originales en Hugging Face |
| amd/Qwen3.5_4B_rai_1.9.0_npu | 4B | no disponible | Export de Qwen3.5 para NPU Ryzen AI | no disponible | ONNX para Ryzen AI 1.9.0 |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo generativo base | no disponible | Pesos originales en Hugging Face |

La comparación se limita a la familia de origen; no se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor la etiqueta explícitamente como no oficial y remite al archivo `NOTICE`.
- Dependencia estricta de Windows 11, un procesador Ryzen AI con NPU XDNA 2, su driver y Ryzen AI Software 1.9.0; no es portable a otros runtimes.
- Esta versión es de lectura unidireccional; la bidireccional exige la etiqueta `rai-1.8.0` con Ryzen AI Software 1.8.0.
- Contexto limitado a 4.096 tokens por lectura.
- El modelo es de decisión, no generativo: no produce texto libre ni razonamiento abierto.
- No se documentan sesgos conocidos, riesgos de alucinación ni cobertura idiomática; los idiomas figuran como no disponibles.
- El codificador visual funciona en NPU hasta 8.192 parches; por encima se ejecuta en CPU con PyTorch, con la penalización de latencia correspondiente.
- La licencia Apache 2.0 permite uso comercial, pero los componentes de AMD están bajo MIT y Ryzen AI Software se instala bajo su propia licencia de AMD; conviene revisar `NOTICE` y `LICENSE-AMD`.
- El rendimiento medido corresponde a un único equipo (Ryzen AI 7 PRO 350) y puede variar en otros modelos de NPU.
- El repositorio tiene 38 descargas y 0 likes, lo que indica validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tomoali/h2o-lightning-4b-ryzen-ai-npu
- Repositorio de código y configuración: https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Export visual de AMD: https://huggingface.co/amd/Qwen3.5_4B_rai_1.9.0_npu
- Modelo de origen de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de instalación de Ryzen AI Software: https://ryzenai.docs.amd.com/en/latest/inst.html
