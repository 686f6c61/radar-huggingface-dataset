# Pq234/gradio-ui

## Resumen

Pq234/gradio-ui no es un modelo de lenguaje, sino la model card de un sitio web desplegado como Space de Hugging Face que permite conversar en el navegador con modelos pequenos de terceros. El repositorio no contiene pesos: actua como indice y documentacion de una interfaz de chat construida con Gradio-Lite y Transformers.js, con ejecucion preferente en WebGPU y caida a CPU cuando WebGPU no esta disponible.

El sitio carga por defecto SmolLM2-360M-Instruct, y ofrece como alternativas SmolLM2-135M-Instruct y Qwen2.5-0.5B-Instruct en formato ONNX, ademas de permitir introducir otras referencias compatibles con navegador. Tambien incluye paginas auxiliares sobre especificaciones de chips, resumen de las librerias Gradio y ayuda.

Su relevancia es acotada: sirve como ejemplo de despliegue de inferencia en cliente (sin servidor de inferencia dedicado) y como punto de partida para demos educativas, pero no aporta arquitectura, entrenamiento ni evaluacion propios. Cualquier dato tecnico de los modelos subyacentes debe consultarse en sus respectivas model cards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio; interfaz Gradio-Lite con Transformers.js. Modelos subyacentes: SmolLM2 (transformer) y Qwen2.5 (transformer) |
| Parametros totales | No disponible en este repositorio (modelo por defecto: SmolLM2-360M-Instruct, 360 millones) |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No disponible en este repositorio (depende del modelo seleccionado) |
| Tipos de cuantizacion | No disponible; los modelos se cargan en ONNX/Transformers.js para ejecucion en navegador |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible para el repositorio; cada modelo cargado tiene su propia licencia |
| Formato de pesos | El repositorio no contiene pesos; los modelos se descargan en formato compatible con Transformers.js (ONNX) desde jsDelivr y Hugging Face |

## Arquitectura y entrenamiento

El repositorio es una aplicacion web estatica construida con Gradio-Lite y Transformers.js, pensada para ejecutarse en un Space estatico. La inferencia intenta primero WebGPU y, si no esta disponible, recurre a la CPU del dispositivo. El codigo y los archivos de modelo se descargan desde jsDelivr y Hugging Face en el momento de uso.

No hubo entrenamiento ni evaluacion por parte del autor: la model card indica explicitamente que no se realizo ningun proceso de entrenamiento o evaluacion para este proyecto. Las capacidades resultantes dependen integramente de los modelos de terceros seleccionados por el usuario (SmolLM2-360M-Instruct por defecto, SmolLM2-135M-Instruct y Qwen2.5-0.5B-Instruct en ONNX).

## Capacidades

- Chat de texto en el navegador con modelos pequenos de lenguaje.
- Seleccion de modelo por parte del usuario, incluyendo introducir referencias compatibles con navegador.
- Ejecucion local en cliente con WebGPU y fallback a CPU.
- Pagina de consulta de especificaciones de chips (sin tarjetas graficas NVIDIA ni AMD por ahora).
- Pagina resumen de las librerias Gradio.
- Paginas de ayuda y vision general de Spaces.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no disponibles en este repositorio; dependen del modelo elegido.

## Casos de uso

- Demos educativas de inferencia en navegador: permite mostrar como Transformers.js carga un modelo ONNX y ejecuta generacion de texto sin backend propio, usando WebGPU cuando el navegador lo soporta.
- Prototipado rapido de interfaces de chat: Gradio-Lite permite iterar sobre la UI sin desplegar un servidor de inferencia, util para validar flujos de conversacion antes de pasar a produccion.
- Pruebas de compatibilidad WebGPU: sirve para comprobar en distintos dispositivos si WebGPU esta disponible y como se comporta el fallback a CPU con modelos de 135M a 500M de parametros.
- Consulta de especificaciones de chips: la pagina de hardware permite comprobar datos basicos de una seleccion de chips durante tareas de documentacion o comparacion.
- Formacion sobre licencias de modelos: al obligar a revisar la licencia de cada modelo seleccionado, es util en talleres sobre uso responsable de modelos open source.
- Chat casual y experimentacion: conversaciones informales con modelos pequenos para explorar sus limites, sin uso profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se realizo entrenamiento ni evaluacion para este proyecto.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; la inferencia ocurre en el dispositivo del usuario via WebGPU o CPU. Con modelos de 135M a 500M de parametros en ONNX, el consumo de memoria es reducido, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible. La model card no especifica GPU compatibles; solo indica que se intenta WebGPU primero.
- Cabe en GPU de consumo: previsiblemente si en GPUs con WebGPU disponible, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: Gradio-Lite en Space estatico de Hugging Face; Transformers.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card advierte de que el primer uso de un modelo requiere una descarga grande y de que los modelos grandes pueden bloquear un telefono.
- Estado de pruebas: la model card indica que aun no se ha probado en un navegador.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no se han publicado comparativas con otras aplicaciones Gradio-Lite o demos de Transformers.js.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no debe tratarse como un modelo descargable.
- Los modelos pequenos (135M a 500M de parametros) suelen dar respuestas incorrectas; la model card lo advierte explicitamente.
- El primer uso de cada modelo implica una descarga grande en el navegador.
- Los modelos grandes pueden bloquear o hacer fallar un telefono.
- La aplicacion no se ha probado aun en un navegador.
- Solo se declara soporte de ingles.
- No debe usarse para decisiones medicas, legales, financieras ni de otro tipo importante.
- Cada modelo seleccionado tiene su propia licencia y limitaciones; debe revisarse su model card antes de usarlo.
- Los mensajes se procesan en el navegador, pero el codigo y los archivos de modelo se descargan de jsDelivr y Hugging Face, lo que implica trafico hacia esos servicios.
- No se especifica licencia para el repositorio, lo que dificulta determinar condiciones de reutilizacion comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pq234/gradio-ui
- Space del sitio web: https://huggingface.co/spaces/Pq234/gradio-ui
- SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Qwen2.5-0.5B-Instruct (ONNX): https://huggingface.co/onnx-community/Qwen2.5-0.5B-Instruct
