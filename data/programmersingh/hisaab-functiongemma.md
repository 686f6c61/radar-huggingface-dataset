# programmersingh/hisaab-functiongemma

## Resumen

Hisaab FunctionGemma 270M es un ajuste fino (fine-tune) del modelo google/functiongemma-270m-it, un transformer decoder-only de 270 millones de parametros especializado en function calling. Lo desarrolla el usuario de Hugging Face programmersingh como cerebro de Hisaab, una aplicacion didactica de seguimiento de gastos presentada en DevFest Nepal 2026. El modelo convierte frases en lenguaje natural como "spent 800 on cold coffee yesterday" en llamadas a funciones estructuradas (anadir, listar, borrar, resumir y compartir gastos), solicita aclaracion cuando falta el importe o el concepto y responde a conversacion trivial con una frase breve.

Su relevancia practica reside en que es un modelo diminuto (270M parametros) disenado para ejecutarse integramente en el navegador mediante Transformers.js sobre WebGPU o WASM, con un fichero ONNX cuantizado a 4 bits de aproximadamente 430 MB. Esto permite desplegar un asistente conversacional con tool calling sin backend ni coste de inferencia en servidor.

El entrenamiento varia deliberadamente el nombre de la app, la moneda (12 divisas), las categorias, los nombres de herramientas y sus descripciones, de modo que el modelo aprende a leer las herramientas que se le declaran en lugar de memorizar una aplicacion concreta. Solo soporta ingles y esta sujeto a la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), ajuste fino de google/functiongemma-270m-it |
| Parametros totales | 270 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX q4f16 (4 bits, ~430 MB); pesos PyTorch a precision completa en `pytorch/` |
| Idiomas soportados | Ingles unicamente |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma) |
| Formato de pesos | ONNX (Transformers.js), safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un transformer decoder-only de la familia Gemma 3 con 270 millones de parametros, y se somete a un ajuste fino completo (full fine-tune) durante 1 epoca con learning rate 5e-5, calculando la perdida unicamente sobre los turnos generados por el propio modelo. Se conserva el checkpoint con menor perdida de validacion (paso 300 de 516).

Los datos de entrenamiento consisten en 6.000 conversaciones generadas sinteticamente, mas 300 para validacion y 500 para test. El generador varia la redaccion, el system prompt, los nombres y descripciones de las herramientas y el esquema de categorias, con el objetivo de que el modelo generalice a nuevas formas de preguntar y a nuevas aplicaciones. La conversion a ONNX se realiza escribiendo los pesos ajustados en el grafo q4f16 de onnx-community/functiongemma-270m-it-ONNX con los mismos ajustes de 4 bits. El modelo emite las llamadas con tokens especiales de funcion (apertura y cierre de function call y de function response) y las fechas se pasan como palabras del usuario ("yesterday", "28 nov", "last friday"), que la aplicacion convierte a fechas reales.

## Capacidades

- Generacion de llamadas a funciones (function calling) en el formato de chat de FunctionGemma: anadir gasto, listar gastos, borrar gasto, resumir totales y compartir.
- Extraccion de argumentos estructurados: importe, categoria, fecha (en palabras del usuario) y nota.
- Solicitud de aclaracion cuando falta el importe o el concepto del gasto.
- Conversacion trivial breve (small talk) en una frase.
- Manejo de multiples divisas (12) con centimos cuando corresponde.
- Generalizacion a esquemas de herramientas y categorias distintos de los de entrenamiento.
- Ejecucion en navegador mediante Transformers.js sobre WebGPU o WASM (CPU).
- Soporte de conversaciones multi-turno con respuesta de herramienta enviada como mensaje `tool`.
- No dispone de vision, audio, modo de razonamiento extendido ni capacidades multilingues.

## Casos de uso

- Aplicacion web de finanzas personales sin backend: el modelo corre en el navegador del usuario con el fichero ONNX q4f16 (~430 MB) sobre WebGPU, convirtiendo frases como "taxi 12 dollars yesterday" en llamadas `addExpense` sin enviar datos a un servidor.
- Prototipado rapido de asistentes con tool calling: cualquier app que declare herramientas en el formato de chat de FunctionGemma puede reutilizar el modelo renombrando la app, la moneda y las categorias en el system prompt.
- Demostraciones y docencia: por su tamano y su ejecucion local, sirve para ensenar function calling y despliegue en navegador en talleres y charlas (fue creado para DevFest Nepal 2026).
- Registro de gastos por voz o texto en movil: integrado en una PWA, permite dictar o escribir un gasto y obtener la llamada estructurada para persistirla localmente.
- Clasificacion y enrutado de intenciones: distingue entre anadir, listar, borrar, resumir y conversacion trivial, lo que permite dirigir cada peticion al flujo adecuado de la aplicacion.
- Extraccion de entidades en textos cortos de gasto: importe, categoria, fecha relativa y nota, con validacion posterior en codigo antes de actuar.
- Asistente de consulta de totales: responde a peticiones de resumen con llamadas de totalizacion (95% de acierto en el conjunto de test del autor), utiles para paneles de gasto.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de test de 679 turnos con redacciones, system prompts, nombres de herramientas y esquemas de categorias no vistos en entrenamiento. Un turno se considera correcto solo si coinciden el nombre de la herramienta y todos los argumentos.

| Modelo | Turnos correctos |
|---|---|
| FunctionGemma 270M sin ajuste | 36,0% (150 turnos) |
| Version anterior (v1), fichero de navegador | 47,1% (679 turnos) |
| Este ajuste fino (PyTorch) | 64,9% (679 turnos) |
| Este ajuste fino, fichero de navegador (ONNX q4f16, Transformers.js en CPU) | 58,5% (679 turnos), 1,4 s por turno en un M1 |

Desglose por tipo de peticion con el fichero de navegador: altas simples 47%, dos altas en un mensaje 18%, listados 81%, totales 95%, borrados 45%, peticion de importe faltante 95%, conversacion trivial 78%.

## Requisitos de hardware

- Inferencia en navegador: fichero ONNX q4f16 de aproximadamente 430 MB; requiere WebGPU o WASM (CPU). En un Apple M1 el autor reporta 1,4 s por turno en CPU.
- VRAM estimada: no disponible de forma explicita; por el tamano del fichero cuantizado, cabe holgadamente en GPUs de consumo con 2-4 GB libres.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para ejecucion en navegador; para PyTorch, una GPU de consumo con al menos 2-4 GB de VRAM es suficiente dado el tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060 en adelante, Apple Silicon, integradas con WebGPU).
- Opciones de despliegue: Transformers.js (WebGPU/WASM) es el soportado oficialmente; los pesos PyTorch permiten otras conversiones y despliegues, aunque no se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1,4 s por turno en CPU (M1) con el fichero de navegador; no se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Function calling | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Hisaab FunctionGemma 270M | 270M | No disponible | Si, especializado | Gemma Terms of Use | Si (ONNX q4f16, ~430 MB) |
| google/functiongemma-270m-it (base) | 270M | No disponible | Si | Gemma Terms of Use | Si (via ONNX de onnx-community) |
| Modelos de 7B+ con tool calling (p. ej. Qwen, Llama) | 7B o mas | Mayor | Si | Variable | No practico en navegador |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de comparacion publicado es el modelo base, sobre el que este ajuste mejora del 36,0% al 64,9% en turnos correctos (PyTorch) y al 58,5% en la version de navegador.

## Limitaciones y advertencias

- Solo ingles: no comprende ni genera otros idiomas.
- Fiabilidad limitada en redacciones poco habituales: 18% en dos altas en un mismo mensaje y 45% en borrados segun el test del autor.
- Las frases generadas por el propio modelo son a veces incoherentes; se recomienda construir confirmaciones y totales en el codigo de la aplicacion a partir de los resultados de las herramientas.
- Requiere practicamente el system prompt y las declaraciones de herramientas del autor (o muy similares); con prompts mucho mas cortos o descripciones escuetas tiende a responder en palabras en lugar de llamar a una herramienta.
- Riesgo de alucinacion en argumentos: importes, categorias o fechas pueden ser incorrectos; conviene validar las llamadas antes de ejecutar acciones irreversibles.
- Las fechas se devuelven como palabras del usuario y deben convertirse a fechas reales en la aplicacion.
- Licencia Gemma Terms of Use, incluida la Gemma Prohibited Use Policy; el uso comercial esta sujeto a dichos terminos.
- Modelo de 270M parametros: no apto para razonamiento complejo ni tareas generales de generacion de texto.
- No se documenta la longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/programmersingh/hisaab-functiongemma
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Grafo ONNX de referencia: https://huggingface.co/onnx-community/functiongemma-270m-it-ONNX
- Repositorio de entrenamiento y herramientas: https://github.com/theprogrammersingh/hisaab/tree/solution/training
- Declaracion de herramientas (tools.json): https://github.com/theprogrammersingh/hisaab/blob/solution/training/tools.json
- Aplicacion Hisaab: https://hisaab.programmersingh.dev
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
